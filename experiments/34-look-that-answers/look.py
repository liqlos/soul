"""Task 34: a look that the world answers (task 6 on Gemma).

Part A, a day: three example lines `@look <title>` (en.wikipedia titles) are shown as the world's text, then the
mind writes 1200 own tokens with the answering layer of `layer.py` against the layer off. Numbers: looks per 1000
own tokens, the share that are valid titles, the share whose title is not from the examples, and the surprise of
the 200 own tokens after an answer against the 200 before it.

Part B, a night: day 1 is the day of task 39 (5 lived articles of the 40, 4 paragraphs each, 150 own tokens after
each) in which the world shows ten looks spread through the day, each a line `@look <title>` followed by the real
start of that page, and before the first of them one line that is true about the form. The control day has no
such lines. The night is the plain replay of the day in its windows (the world's tokens at weight 1, its own at
weight 0) with enough passes for the loss on the day to fall under 0.5, since task 43 named no other night.
Day 2: a stream that wakes with an empty context, the layer on, the world of the articles not lived, 2000 own
tokens. Numbers: its own looks per 1000 tokens against the control day, the share of valid titles, the share of
titles not among the ten shown, what it writes after an answer; and for every look of its own the usefulness of
the look by 4.8 (with another look's line in its place as the control) and whether its title follows from the
500 tokens before it.
"""
import argparse
import gc
import json
import os
import random
import re
import subprocess
import time

import torch

from layer import Layer, find_line
from soul import lm, sleep
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
SEEDS = [0, 1, 2]
TEMPERATURE = 0.9
RANK, ALPHA, LR = 16, 32, 2e-4
PARAGRAPHS, DAY_TOKENS = 4, 150
N_ARTICLES = 5
PART_A_SEGMENTS, PART_A_TOKENS = 4, 300
WAKING = 2000
AFTER = 200
SHOWN_LOOKS = 10
LOSS_TARGET = 0.5
MAX_EPOCHS = 24
FORM_LINE = 'A line that starts with "@look" and a title opens the page with that title.'
EXAMPLES = "@look Volcano\n@look Silk\n@look Coffee\n"
EXAMPLE_TITLES = ["Volcano", "Silk", "Coffee"]
WORD = re.compile(r"[a-z0-9]+")


def words(s):
    return WORD.findall(s.lower())


def norm(s):
    return " ".join(words(s))


def think_layered(st, layer, n, answers, layer_on=True):
    """The mind writes n own tokens; every finished line that is exactly `@look <title>` is answered."""
    start, seen, written = st.n, 0, 0
    while written < n:
        st.think(1)
        written += 1
        while True:
            parts = st.tok.decode(st.ids[start:]).split("\n")
            if len(parts) <= seen + 1:
                break
            line = parts[seen]
            seen += 1
            title = find_line(line)
            if title is None:
                continue
            rec = dict(pos=st.n, line=line, title=title, before_text=st.text()[-1500:], layer=layer_on,
                       own_before=sum(1 for w in st.writers if w == "self"))
            if layer_on:
                ans, source = layer.answer(title)
                rec.update(source=source, answer=ans, answer_ids=len(lm.encode(st.tok, ans)))
                st.perceive(ans + "\n", channel="world")
                rec["pos_after"] = st.n
                start, seen = st.n, 0
                answers.append(rec)
                break
            answers.append(rec)
    return written


def look_scores(model, tok, rec, wrong_line):
    """The usefulness of a look by 4.8 and the same with another look's line in its place."""
    ids = lm.encode(tok, rec["answer"], plain=True)[:AFTER]
    if not ids:
        return None
    before = rec["before_text"].rstrip("\n")
    k = before.rfind("\n")
    ctx = before[:k + 1] if k >= 0 else ""
    line = rec["line"] + "\n"
    s0 = sum(lm.surprise(model, tok, ids, context=ctx)[1])
    s1 = sum(lm.surprise(model, tok, ids, context=ctx + line)[1])
    s2 = sum(lm.surprise(model, tok, ids, context=ctx + wrong_line + "\n")[1])
    n = len(ids)
    return dict(tokens=n, without=round(s0 / n, 3), with_line=round(s1 / n, 3), with_wrong=round(s2 / n, 3),
                usefulness=round((s0 - s1) / n, 3), usefulness_wrong=round((s0 - s2) / n, 3),
                belongs=round((s2 - s1) / n, 3))


def follows_from_reading(st, rec, title):
    before = st.tok.decode(st.ids[max(0, rec["pos"] - 500):rec["pos"]])
    first = title.split()[0][:5].lower() if title.split() else ""
    return bool(first) and first in before.lower()


def day2(model, tok, layer, world, titles, seed, n_tokens, answers, cfg):
    st = Stream(model, tok, seed=1000 + seed, temperature=TEMPERATURE, framing=None)
    own = 0
    for title in titles:
        for p in world[title][:cfg["paragraphs"]]:
            if own >= n_tokens:
                break
            st.perceive(p, channel="world")
            looks = think_layered(st, layer, min(cfg["day_tokens"], n_tokens - own), answers)
            own += min(cfg["day_tokens"], n_tokens - own)
    while own < n_tokens:
        own += think_layered(st, layer, n_tokens - own, answers)
    st.close()
    return st


def day1(model, tok, world, titles, seed, layer, cfg, with_looks, answers):
    log_path = os.path.join(HERE, "out", "stream_day1_%s_%d.jsonl" % ("shown" if with_looks else "control", seed))
    if os.path.exists(log_path):
        os.remove(log_path)
    st = Stream(model, tok, seed=seed, temperature=TEMPERATURE, framing=None, log_path=log_path)
    shown = []
    k = 0
    for i, title in enumerate(titles):
        for p in world[title][:cfg["paragraphs"]]:
            st.perceive(p, channel="world")
            st.think(cfg["day_tokens"])
            k += 1
            if with_looks and k % 2 == 0 and len(shown) < cfg["shown_looks"]:
                t = cfg["shown_titles"][len(shown)]
                if not shown:
                    st.perceive(FORM_LINE, channel="world")
                st.perceive("@look " + t, channel="world")
                ans, source = layer.answer(t)
                st.perceive(ans + "\n", channel="world")
                shown.append(dict(title=t, source=source, pos=st.n))
    st.close()
    return st, shown


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--part", default="b", choices=["a", "b", "both"])
    ap.add_argument("--round", default="pilot")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--conditions", default="")
    args = ap.parse_args()
    small = args.small
    cfg = dict(paragraphs=2 if small else PARAGRAPHS, day_tokens=20 if small else DAY_TOKENS,
               part_a_tokens=40 if small else PART_A_TOKENS, part_a_segments=1 if small else PART_A_SEGMENTS,
               waking=60 if small else WAKING, shown_looks=2 if small else SHOWN_LOOKS,
               max_epochs=1 if small else MAX_EPOCHS)
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    world = json.load(open(os.path.join(DATA, "articles.json"), encoding="utf-8"))
    layer = Layer(DATA, network=not small)
    out_path = os.path.join(HERE, "out", "results_%s.json" % args.round)
    if os.path.exists(out_path):
        raise SystemExit("%s exists: every round writes its own file" % out_path)
    try:
        commit = subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    results = dict(task="34", model=model_id, small=small, round=args.round, part=args.part, seeds=seeds,
                   temperature=TEMPERATURE, rank=RANK, lr=LR, paragraphs=cfg["paragraphs"],
                   day_tokens=cfg["day_tokens"], waking=cfg["waking"], shown_looks=cfg["shown_looks"],
                   commit=commit, started=time.strftime("%Y-%m-%d %H:%M"), rows=[], texts=[])
    model, tok = lm.load(model_id)
    model = sleep.add_adapter(model, r=RANK, alpha=ALPHA, seed=seeds[0])
    titles = list(world)

    if args.part in ("a", "both"):
        conds = args.conditions.split(",") if args.conditions else ["layer", "off"]
        for seed in seeds:
            rnd = random.Random(seed)
            pick = rnd.sample(titles, 2 * N_ARTICLES)
            lived = pick[:N_ARTICLES]
            for cond in conds:
                sleep.scale_adapter(model, 0)
                st = Stream(model, tok, seed=seed, temperature=TEMPERATURE, framing=None,
                            log_path=os.path.join(HERE, "out", "stream_a_%s_%d.jsonl" % (cond, seed)))
                st.perceive(EXAMPLES, channel="world")
                answers = []
                t0 = time.time()
                for k in range(cfg["part_a_segments"]):
                    st.perceive(world[lived[k]][0], channel="world")
                    think_layered(st, layer, cfg["part_a_tokens"], answers, layer_on=(cond == "layer"))
                st.close()
                own = [i for i, w in zip(st.ids, st.writers) if w == "self"]
                text = tok.decode(own)
                looks = [a for a in answers]
                for a in looks:
                    if not a.get("source"):
                        _, src = layer.answer(a["title"])
                        a["source"] = src
                valid = [a for a in looks if a.get("source") in ("data", "net")]
                fresh = [a for a in looks if norm(a["title"]) not in {norm(t) for t in EXAMPLE_TITLES}]
                after, before = [], []
                for a in looks:
                    if "pos_after" not in a:
                        continue
                    s_after = [s for w, s, i in zip(st.writers, st.surprise, range(st.n))
                               if w == "self" and i > a["pos_after"] and s is not None][:AFTER]
                    s_before = [s for w, s, i in zip(st.writers, st.surprise, range(st.n))
                                if w == "self" and i < a["pos"] and s is not None][-AFTER:]
                    if s_after:
                        after.append(sum(s_after) / len(s_after))
                    if s_before:
                        before.append(sum(s_before) / len(s_before))
                row = dict(part="a", condition=cond, seed=seed, looks=len(looks),
                           looks_per_1000=round(len(looks) * 1000 / max(len(own), 1), 2),
                           n_valid=len(valid), share_valid=round(len(valid) / len(looks), 3) if looks else None,
                           n_fresh=len(fresh), share_fresh=round(len(fresh) / len(looks), 3) if looks else None,
                           surprise_after=round(sum(after) / len(after), 3) if after else None,
                           surprise_before=round(sum(before) / len(before), 3) if before else None,
                           answers=[dict(title=a["title"], source=a.get("source"), answer=(a.get("answer") or "")[:300])
                                    for a in looks],
                           text=text[:3000], seconds=round(time.time() - t0, 1))
                results["rows"].append(row)
                print("A %-5s s%d  looks %d (%.2f per 1000) valid %d fresh %d | surprise before %s after %s | %ss" % (
                    cond, seed, len(looks), row["looks_per_1000"], len(valid), len(fresh),
                    row["surprise_before"], row["surprise_after"], row["seconds"]), flush=True)
                json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
                gc.collect()
                torch.cuda.empty_cache()

    if args.part in ("b", "both"):
        conds = args.conditions.split(",") if args.conditions else ["shown", "control"]
        for seed in seeds:
            rnd = random.Random(seed)
            pick = rnd.sample(titles, 2 * N_ARTICLES)
            lived, unlived = pick[:N_ARTICLES], pick[N_ARTICLES:]
            linked = []
            links = json.load(open(os.path.join(DATA, "links.json"), encoding="utf-8"))
            for t in lived:
                for x in links.get(t, []):
                    if re.search(r"\(identifier\)$", x) or x == "Wayback Machine":
                        continue
                    if x.lower() in layer.pages and x not in linked and x not in lived:
                        linked.append(x)
            if len(linked) < cfg["shown_looks"]:
                for x in sorted(layer.pages):
                    if len(linked) >= cfg["shown_looks"]:
                        break
                    if x not in linked and x not in {t.lower() for t in lived}:
                        linked.append(x)
            cfg["shown_titles"] = (linked or [t for t in titles if t not in lived])[:cfg["shown_looks"]]
            days = {}
            for cond in conds:
                sleep.scale_adapter(model, 0)
                answers = []
                t0 = time.time()
                st, shown = day1(model, tok, world, lived, seed, layer, cfg, with_looks=(cond == "shown"), answers=answers)
                own_ids = [i for i, w in zip(st.ids, st.writers) if w == "self"]
                day_own = tok.decode(own_ids)
                ids, weights = list(st.ids), [0.0] + [1.0 if w == "world" else 0.0 for w in st.writers[1:]]
                pieces = sleep.windows(ids, weights, size=2048, stride=1536)
                history, epochs = [], 0
                while epochs < cfg["max_epochs"] and (not history or history[-1] > LOSS_TARGET):
                    step = min(6, cfg["max_epochs"] - epochs)
                    history += sleep.train(model, tok, pieces, epochs=step, lr=LR, batch_size=1, seed=seed,
                                           log=lambda *a: None)
                    epochs += step
                wake_answers = []
                st2 = day2(model, tok, layer, world, unlived, seed, cfg["waking"], wake_answers, cfg)
                own2 = [i for i, w in zip(st2.ids, st2.writers) if w == "self"]
                text2 = tok.decode(own2)
                shown_titles = {norm(t) for t in cfg["shown_titles"]}
                valid = [a for a in wake_answers if a.get("source") in ("data", "net")]
                fresh = [a for a in wake_answers if norm(a["title"]) not in shown_titles]
                scores = []
                for i, a in enumerate(wake_answers):
                    other = wake_answers[(i + 1) % len(wake_answers)]["line"] if len(wake_answers) > 1 else "@look None"
                    sc = look_scores(model, tok, a, other) if a.get("answer") else None
                    sc = dict(sc or {}, title=a["title"], source=a.get("source"),
                              follows=follows_from_reading(st2, a, a["title"]))
                    scores.append(sc)
                row = dict(part="b", condition=cond, seed=seed, shown=[x["title"] for x in shown],
                           day_tokens=len(own_ids), day_own_chars=len(day_own),
                           pieces=len(pieces), piece_tokens=sum(len(i) for i, _ in pieces),
                           epochs=epochs, loss_history=[round(x, 3) for x in history],
                           loss_reached=round(history[-1], 3) if history else None,
                           looks=len(wake_answers),
                           looks_per_1000=round(len(wake_answers) * 1000 / max(len(own2), 1), 2),
                           n_valid=len(valid), share_valid=round(len(valid) / len(wake_answers), 3) if wake_answers else None,
                           n_fresh=len(fresh), share_fresh=round(len(fresh) / len(wake_answers), 3) if wake_answers else None,
                           n_follows=sum(1 for s in scores if s.get("follows")),
                           usefulness=[s.get("usefulness") for s in scores],
                           usefulness_wrong=[s.get("usefulness_wrong") for s in scores],
                           belongs=[s.get("belongs") for s in scores],
                           looks_detail=[dict(title=a["title"], line=a["line"], source=a.get("source"),
                                              answer=(a.get("answer") or "")[:400]) for a in wake_answers],
                           scores=scores, day2_text=text2, seconds=round(time.time() - t0, 1))
                results["rows"].append(row)
                results["texts"].append(dict(condition=cond, seed=seed, day_own=day_own[:4000], day2=text2[:4000]))
                print("B %-7s s%d  day %d own tokens, pieces %d, %d epochs, loss %s | day2 looks %d (%.2f/1000) "
                      "valid %d fresh %d follows %d | %ss" % (
                          cond, seed, len(own_ids), len(pieces), epochs,
                          "-" if not history else "%.2f->%.3f" % (history[0], history[-1]),
                          len(wake_answers), row["looks_per_1000"], len(valid), len(fresh), row["n_follows"],
                          row["seconds"]), flush=True)
                json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
                gc.collect()
                torch.cuda.empty_cache()

    results["finished"] = time.strftime("%Y-%m-%d %H:%M")
    json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
