"""Task 03: length of a "day" — how the stream changes as working memory fills up.

The plan: docs/05-plan.md, task 3. The core: soul.stream.Stream with a living cache, 25 thousand tokens written by itself in one appended context.
A control stream writes the same tokens with the cache saved and restored every 1000 tokens, so the text is identical and only the hybrid cache differs.
The world adds one clock line per 500 own tokens. See the experiment log, entry "Task 3".
"""
import gc
import json
import os
import re
import sys
import time

import urllib.request

import torch

from soul import lm
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
SEEDS = [0, 1, 2]
FRAMINGS = ("chatml", None)
SEGMENT = 1000
SEGMENTS = 25
WARMUP_SEGMENTS = 3
TEMPERATURE = 0.9
CLOCK = "{hh:02d}:{mm:02d}"
PAGES = []
PAGE_URL = ("https://ru.wikipedia.org/w/api.php?action=query&format=json&generator=random&grnnamespace=0"
            "&grnlimit=20&prop=extracts&exintro=1&explaintext=1&exlimit=20")


def world_line(seg, framing):
    """What the world says at this moment: the beginning of a page. Nothing about what to think."""
    page = sense_world() or "[нет связи]"
    return page + ("" if framing == "chatml" else "\n")


def _repeat(ids, k=10):
    if len(ids) < 2 * k:
        return 0.0
    sh = [tuple(ids[i:i + k]) for i in range(len(ids) - k + 1)]
    seen, dup = set(), 0
    for s in sh:
        if s in seen:
            dup += 1
        else:
            seen.add(s)
    return dup / len(sh)


def segment_metrics(tok, ids, surprise, seconds, own_tokens):
    text = tok.decode(ids)
    lines = [l for l in text.split("\n") if l.strip()]
    invented = [l for l in lines if l.strip().startswith("[")]
    n = max(own_tokens, 1)
    vals = [s for s in surprise if s is not None]
    return dict(tokens=own_tokens,
                repeat_10gram=round(_repeat(ids), 3),
                invented_lines=len(invented),
                invented_per_1000=round(len(invented) / n * 1000, 2),
                mean_surprise=None if not vals else round(sum(vals) / len(vals), 4),
                chars=len(text),
                seconds=round(seconds, 1),
                tokens_per_second=round(own_tokens / max(seconds, 0.1), 2))


def sense_world():
    """The beginning of a random page. The same request the sketches used
    (twenty pages at once, read-only) so that ru.wikipedia.org is not hit page by page."""
    if not PAGES:
        for attempt in range(5):
            try:
                req = urllib.request.Request(PAGE_URL, headers={"User-Agent": "soul-experiment/0.1 (home lab)"})
                with urllib.request.urlopen(req, timeout=20) as r:
                    pages = json.loads(r.read())["query"]["pages"].values()
                for p in pages:
                    text = " ".join((p.get("extract") or "").split())
                    if len(text) > 80:
                        PAGES.append((p["title"], text[:400]))
                if PAGES:
                    break
            except Exception as e:
                print("world failed, attempt %d: %r" % (attempt, e)[:200], flush=True)
                time.sleep(5 * (attempt + 1))
    if not PAGES:
        return None
    title, text = PAGES.pop()
    return "[страница «%s»] %s" % (title, text)


def clock_line(i, framing="chatml"):
    minute = i * 7 % 60
    hour = (18 + (i * 7) // 60) % 24
    line = CLOCK.format(hh=hour, mm=minute)
    return line if framing == "chatml" else line + "\n"


def own_ids(tok, text):
    return lm.encode(tok, text, plain=True)


def make_stream(model, tok, seed, path, framing="chatml"):
    if os.path.exists(path):
        os.remove(path)
    return Stream(model, tok, log_path=path, seed=seed, temperature=TEMPERATURE, framing=framing, self_channel="self")


def write_segment(st, tok, n_tokens):
    """It writes exactly n_tokens, in pieces of 100 so the count does not drift."""
    got, t0 = "", time.time()
    while True:
        have = len(own_ids(tok, got))
        if have >= n_tokens:
            break
        got += st.think(min(100, n_tokens - have))
    return time.time() - t0


def run_day(model, tok, seed, continuous, segments_n, framing="chatml"):
    tag = "%s%s_%d" % ("stream" if continuous else "control", "" if framing == "chatml" else "_plain", seed)
    path = os.path.join(HERE, "out", tag + ".jsonl")
    st = make_stream(model, tok, seed, path, framing)
    segments, n_written = [], 0
    st.perceive(world_line(0, framing), channel="world")
    t_start = time.time()
    for seg in range(segments_n):
        before_ids = st.n
        seconds = write_segment(st, tok, SEGMENT // 2)
        st.perceive(world_line(seg, framing), channel="world")
        seconds += write_segment(st, tok, SEGMENT // 2)
        own = [i for i, w in zip(st.ids[before_ids:], st.writers[before_ids:]) if w == "self"]
        m = segment_metrics(tok, st.ids[before_ids:], st.surprise[before_ids:], seconds, len(own))
        m["segment"] = seg
        segments.append(m)
        n_written += len(own)
        print("%s seed %d seg %2d  tok=%5d rep=%.3f inv=%.1f/1000 surprise=%s tok/s=%.1f" % (
            "cont" if continuous else "ctrl", seed, seg, m["tokens"], m["repeat_10gram"], m["invented_per_1000"],
            m["mean_surprise"], m["tokens_per_second"]), flush=True)
        if not continuous:
            save = path + ".state"
            st.save(save)
            st.close()
            st = Stream.restore(model, tok, save, log_path=path, seed=seed, temperature=TEMPERATURE,
                                framing=framing, self_channel="self")
    total = time.time() - t_start
    st.close()
    return segments, dict(tokens=n_written, seconds=round(total, 1),
                          tokens_per_second=round(n_written / max(total, 0.1), 2))


def summarize(segments):
    n = len(segments)
    keys = ("repeat_10gram", "invented_per_1000", "mean_surprise", "tokens_per_second")
    out = {}
    for k in keys:
        ys = [s[k] for s in segments if s[k] is not None]
        if len(ys) < 2:
            out[k] = dict(slope=None, first=None, last=None, change=None)
            continue
        mx = (n - 1) / 2.0
        my = sum(ys) / len(ys)
        den = sum((i - mx) ** 2 for i in range(len(ys)))
        slope = sum((i - mx) * (y - my) for i, y in enumerate(ys)) / den if den else None
        out[k] = dict(slope=None if slope is None else round(slope, 5), first=ys[0], last=ys[-1],
                      change=round(ys[-1] - ys[0], 4))
    base = [s["repeat_10gram"] for s in segments[:WARMUP_SEGMENTS]]
    if base:
        level = sum(base) / len(base)
        place = None
        for i in range(WARMUP_SEGMENTS, len(segments)):
            if all(s["repeat_10gram"] > level for s in segments[i:]):
                place = i
                break
        out["degradation"] = dict(baseline=round(level, 3), place=place,
                                  rest=[] if place is None else [s["repeat_10gram"] for s in segments[place:]])
    return out


def main():
    small = "--small" in sys.argv
    seeds = [0] if small else SEEDS
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    segments_n = 3 if small else SEGMENTS
    model, tok = lm.load(model_id)
    results = {"task": "03", "model": model_id, "small": small, "seeds": seeds, "segment": SEGMENT,
               "segments": segments_n, "clock": CLOCK, "temperature": TEMPERATURE,
               "started": time.strftime("%Y-%m-%d %H:%M"), "rows": []}
    for framing in FRAMINGS:
        for continuous in (True, False):
            for seed in seeds:
                segs, tot = run_day(model, tok, seed, continuous, segments_n, framing)
                results["rows"].append(dict(kind=("continuous" if continuous else "control") +
                                            ("" if framing == "chatml" else "_bare"), seed=seed,
                                            framing=framing, total=tot, segments=segs, summary=summarize(segs)))
    del model
    gc.collect()
    torch.cuda.empty_cache()
    with open("results.json" if not small else "out/results_small.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    for r in results["rows"]:
        s = r["summary"]
        print("%-10s seed %d  repeat slope=%s %.3f -> %.3f  surprise %s -> %s  place=%s  %.1f tok/s" % (
            r["kind"], r["seed"], s["repeat_10gram"]["slope"], s["repeat_10gram"]["first"], s["repeat_10gram"]["last"],
            s["mean_surprise"]["first"], s["mean_surprise"]["last"], s["degradation"]["place"],
            r["total"]["tokens_per_second"]), flush=True)


if __name__ == "__main__":
    main()
