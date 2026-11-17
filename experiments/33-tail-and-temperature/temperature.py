"""Task 33, second half (GPU): does a lower temperature move the point where the stream degrades?

The world is the English one of task 39 (`experiments/39-world-in-english/data/articles.json`, 40 en.wikipedia
articles; the seed picks 5 of them and their paragraphs are shown one at a time with 150 own tokens after each,
until 2000 own tokens are written). `framing=None`, temperatures 0.7, 0.9 and 1.0, three seeds.

Per 500 own tokens: `recur` (the share of 10-token shingles that already occurred earlier in the run), the
topic (five-letter stems of the text that belong to the lived articles, and to one article not lived), the
share of tail tokens (surprise above 6 nats) and the mean own surprise. Then the first segment whose `recur`
is above 0.1, and the first of three consecutive such segments.

    ./run.sh --small --round smallcheck          CPU, small model, 200 own tokens
    ./run.sh --round pilot --seeds 0             GPU, one seed, three temperatures (12 min)
    ./run.sh --round seeds3                      GPU, three seeds, three temperatures (35 min)
"""
import argparse
import json
import os
import re
import subprocess
import time

import torch

from soul import lm
from soul.stream import Stream

from words import STOP

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
TAIL = 6.0
SEGMENT = 500
SHINGLE = 10
OWN_TOTAL = 2000
PER_PARA = 150
TEMPS = [0.7, 0.9, 1.0]
SEEDS = [0, 1, 2]
WORD = re.compile(r"[a-z0-9]+", re.I)


def stems(text):
    return [w[:5] for w in (x.lower() for x in WORD.findall(text)) if len(w) >= 5 and w not in STOP]


def topic_of(text, current, foreign):
    ws = stems(text)
    if not ws:
        return None, None
    c, f = set(stems(current)), set(stems(foreign))
    return round(sum(w in c for w in ws) / len(ws), 3), round(sum(w in f for w in ws) / len(ws), 3)


def recur_share(ids, seen):
    if len(ids) < SHINGLE:
        return 0.0
    sh = [tuple(ids[i:i + SHINGLE]) for i in range(len(ids) - SHINGLE + 1)]
    dup = 0
    for s in sh:
        if s in seen:
            dup += 1
        else:
            seen.add(s)
    return dup / len(sh)


def run_one(model, tok, seed, temperature, articles, own_total, per_para, small):
    """A day: a paragraph of the world, then own tokens, until own_total own tokens are written.

    The measures are taken per SEGMENT own tokens (500; 100 in the small check), whatever the paragraph
    boundaries are, so that they read the stream and not the paragraphs.
    """
    segment = 100 if small else SEGMENT
    titles = list(articles)
    order = [titles[(seed + k) % len(titles)] for k in range(len(titles))]
    st = Stream(model, tok, framing=None, seed=seed, temperature=temperature,
                log_path=os.path.join(HERE, "out", "stream_%s_%d_%d.jsonl" % ("small" if small else "gemma", seed,
                                                                              int(temperature * 10))))
    seen, per_seg = set(), []
    written, step, pending_ids, pending_sur, last_title = 0, 0, [], [], titles[seed % len(titles)]
    t0 = time.time()
    while written < own_total:
        title = order[step % len(order)]
        para = articles[title][(step // len(order)) % len(articles[title])]
        st.perceive(para, channel="world")
        last_title = title
        step += 1
        n = min(per_para, own_total - written)
        st.think(n)
        written += n
        pending_ids += [i for i, w in zip(st.ids, st.writers) if w == "self"][-n:]
        pending_sur += [s for w, s in zip(st.writers, st.surprise) if w == "self"][-n:]
        while len(pending_ids) >= segment:
            ids, sur = pending_ids[:segment], pending_sur[:segment]
            pending_ids, pending_sur = pending_ids[segment:], pending_sur[segment:]
            text = tok.decode(ids)
            foreign = titles[(titles.index(last_title) + 1) % len(titles)]
            t_cur, t_for = topic_of(text, " ".join(articles[last_title]), " ".join(articles[foreign]))
            per_seg.append(dict(segment=len(per_seg), written=len(per_seg) * segment + segment,
                                article=last_title, recur=round(recur_share(ids, seen), 3),
                                topic_current=t_cur, topic_foreign=t_for,
                                tail_share=round(sum(1 for s in sur if s > TAIL) / len(sur), 3),
                                own_surprise=round(sum(sur) / len(sur), 3), tokens=len(ids)))
    seconds = time.time() - t0
    st.close()
    points = {}
    for width in (1, 3):
        points["first_above_%d" % width] = None
        for i in range(len(per_seg) - width + 1):
            if all(s["recur"] > 0.1 for s in per_seg[i:i + width]):
                points["first_above_%d" % width] = per_seg[i]["written"]
                break
    return dict(seed=seed, temperature=temperature, seconds=round(seconds, 1), tokens=st.n,
                tokens_per_second=round(own_total / max(seconds, 0.1), 1), points=points, segments=per_seg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--round", default="pilot")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--temps", default="")
    args = ap.parse_args()
    small = args.small
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    temps = [float(x) for x in args.temps.split(",")] if args.temps else ([0.7, 1.0] if small else TEMPS)
    own_total = 200 if small else OWN_TOTAL
    per_para = 50 if small else PER_PARA
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    articles = json.load(open(os.path.join(DATA, "articles.json"), encoding="utf-8"))
    out_path = os.path.join(HERE, "out", "results_%s.json" % args.round)
    if os.path.exists(out_path):
        raise SystemExit("%s exists: every round writes its own file" % out_path)
    try:
        commit = subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    results = dict(task="33", model=model_id, small=small, round=args.round, commit=commit, tail=TAIL,
                   segment=SEGMENT, shingle=SHINGLE, own_total=own_total, per_para=per_para,
                   seeds=seeds, temperatures=temps, started=time.strftime("%Y-%m-%d %H:%M"), rows=[])
    model, tok = lm.load(model_id)
    for seed in seeds:
        for temperature in temps:
            row = run_one(model, tok, seed, temperature, articles, own_total, per_para, small)
            results["rows"] = [r for r in results["rows"]
                               if (r["seed"], r["temperature"]) != (seed, temperature)] + [row]
            print("seed %d T %.1f: %.0f s (%.1f tok/s) | %s" % (
                seed, temperature, row["seconds"], row["tokens_per_second"], row["points"]), flush=True)
            for s in row["segments"]:
                print("   seg %d at %4d recur %.3f topic %s/%s tail %.2f surpr %.2f" % (
                    s["segment"], s["written"], s["recur"], s["topic_current"], s["topic_foreign"],
                    s["tail_share"], s["own_surprise"]), flush=True)
            json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
            torch.cuda.empty_cache() if torch.cuda.is_available() else None
    results["finished"] = time.strftime("%Y-%m-%d %H:%M")
    json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
