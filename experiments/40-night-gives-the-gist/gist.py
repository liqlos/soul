"""Task 40: which night gives the gist.

One day (the 30 diary lines of day 1 of task 39) is written into the adapter in six ways, and the day is read
the same way for every way: a `paraphrase` of the fact, the true gold word against nine wrong ones of the same
kind, scored by total surprise (`soul.lm.surprise`, plain text, no question anywhere). `same day` (all ten
candidates were trained equally) is binding; `other days` (the wrong words were never trained) is familiarity.

Conditions, all on the same 30 lines, rank 16, alpha 32, lr 2e-4, and every one of them makes the same number
of optimiser steps as `plain` (32; `plain_long` makes three times as many):
  no_night   the model as it is;
  plain      one item per diary line, weight 1 (as `stream` in task 39);
  plain_long `plain` with 24 epochs instead of 8;
  shuffled   no generation: every line once with the three lines that precede it in a new random order as
             context (weight 0), and once alone with nothing before it;
  hidden     no generation: every line with a random half of the other lines before it as context (weight 0),
             and 30 per cent of the words of its own first half dropped at random (the gold is kept);
  own        the being's own variations: for every line, eight continuations of 40 tokens at temperature 1.0
             from the line, each scored by 4.8 (the surprise of the line with nothing before it minus its
             surprise with the continuation before it); the positive ones are trained as items with weight
             score / the largest score of that line, on top of `plain`;
  outside    an upper bound, not a mechanism: five rewordings per line made beforehand by the served model.

Extra numbers, every cell: the per-token surprise of a second rewording of each lived fact that no condition
trains on (`data/reworded.json`), before and after the night; doubt (4.4) as the mean margin where the true word
won against where it lost; and "learning faster" (4.8) as the fall of surprise on the 30 lines of day 2 after
one pass of `plain` on them, on top of the night, against the same pass with no night.

Stages: `--stage own` only makes and scores the continuations (they are the same for every seed and are reused);
`--stage main` runs the conditions.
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

from soul import lm, sleep
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
DAY = 1
SEEDS = [0, 1, 2]
RANK, ALPHA, LR = 16, 32, 2e-4
STEPS = 32
EPOCHS_PLAIN = 8
CONDITIONS = ["no_night", "plain", "plain_long", "shuffled", "hidden", "own", "outside"]
OWN_N, OWN_LEN = 8, 40


def load_data():
    facts = json.load(open(os.path.join(DATA, "facts.json"), encoding="utf-8"))
    general = json.load(open(os.path.join(DATA, "general.json"), encoding="utf-8"))
    neutral = open(os.path.join(DATA, "neutral.txt"), encoding="utf-8").read()
    reworded = json.load(open(os.path.join(DATA, "reworded.json"), encoding="utf-8"))
    outside = json.load(open(os.path.join(DATA, "outside.json"), encoding="utf-8"))
    lived = [f for f in facts if f["day"] == DAY]
    unlived = [f for f in facts if f["day"] != DAY]
    return lived, unlived, general, neutral, reworded, outside


def plan_steps(n, target=STEPS, min_batch=8):
    """The smallest batch (from min_batch) and the epochs that make exactly `target` optimiser steps."""
    for b in range(min_batch, n + 1):
        batches = -(-n // b)
        if target % batches == 0:
            return b, target // batches
    return n, 1


def reseed_adapter(model, seed):
    """A fresh random start of the add-on for this seed (as `sleep.add_adapter(..., seed=seed)` would make it).

    The model is wrapped once, so the start is drawn again in place with peft's own initialiser.
    """
    torch.manual_seed(int(seed))
    n = 0
    for mod in model.modules():
        if hasattr(mod, "reset_lora_parameters") and "default" in getattr(mod, "lora_A", {}):
            mod.reset_lora_parameters("default", True)
            n += 1
    return n


# --------------------------------------------------------------------------- the items of the six nights
def ctx_item(tok, context, text, weight=1.0):
    """One item: context at weight 0 (it is only read), then the text at `weight`."""
    ids, w = [lm.start_id(tok)], [0.0]
    for part, wt in ((context, 0.0), (text, weight)):
        if part:
            p = lm.encode(tok, part)
            ids += p
            w += [wt] * len(p)
    return ids, w


def drop_words(text, rng, gold, p=0.3):
    """Drop the words of the first half of a text at random with probability p (the gold word is kept)."""
    words = text.split()
    half = len(words) // 2
    kept = [w for i, w in enumerate(words)
            if not (i < half and gold not in w and rng.random() < p)]
    return " ".join(kept)


def build_items(tok, name, lived, rng, own=None, outside=None, small=False):
    if name == "no_night":
        return []
    if name in ("plain", "plain_long"):
        return [sleep.item(tok, f["diary"]) for f in lived]
    if name == "shuffled":
        order = list(range(len(lived)))
        rng.shuffle(order)
        texts = [f["diary"] for f in lived]
        items = [sleep.item(tok, t) for t in texts]
        perm = [texts[i] for i in order]
        for pos, k in enumerate(order):
            context = "\n".join(perm[max(0, pos - 3):pos])
            if context:
                items.append(ctx_item(tok, context + "\n", texts[k]))
        return items
    if name == "hidden":
        items = []
        for f in lived:
            others = [g["diary"] for g in lived if g["id"] != f["id"]]
            half = rng.sample(others, len(others) // 2)
            rng.shuffle(half)
            items.append(ctx_item(tok, "\n".join(half) + "\n", drop_words(f["diary"], rng, f["gold"])))
        return items
    if name == "own":
        items = [sleep.item(tok, f["diary"]) for f in lived]
        for f in lived:
            for c in own["kept"].get(f["id"], []):
                items.append(sleep.item(tok, c["text"], weight=c["weight"]))
        return items
    if name == "outside":
        items = [sleep.item(tok, f["diary"]) for f in lived]
        for f in lived:
            for s in outside[f["id"]]:
                items.append(sleep.item(tok, s))
        return items
    raise ValueError(name)


# --------------------------------------------------------------------------- the being's own variations
def make_own(model, tok, lived, small=False):
    """Eight continuations of every line at temperature 1.0, and their usefulness by 4.8."""
    n, length = (1, 10) if small else (OWN_N, OWN_LEN)
    out = {"kept": {}, "dropped": {}, "rows": []}
    for f in lived:
        base = sum(lm.surprise(model, tok, f["diary"], plain=True)[1])
        scored = []
        for k in range(n):
            s = Stream(model, tok, framing=None, temperature=1.0, seed=7919 * (k + 1) + 31 * len(f["id"]))
            s.perceive(f["diary"], channel="world")
            text = s.think(length)
            s.close()
            _, with_ = lm.surprise(model, tok, f["diary"], context=text, plain=True)
            scored.append({"text": text, "score": round(base - sum(with_), 4),
                           "tokens": len(lm.encode(tok, text))})
        top = max([x["score"] for x in scored] + [0.0])
        keep = [i for i, x in enumerate(scored) if x["score"] > 0 and top > 0]
        out["kept"][f["id"]] = [dict(scored[i], weight=round(scored[i]["score"] / top, 4)) for i in keep]
        out["dropped"][f["id"]] = [x for i, x in enumerate(scored) if i not in keep]
        out["rows"] += [dict(id=f["id"], **x) for x in scored]
    return out


# --------------------------------------------------------------------------- the reading
def score_sentence(model, tok, sentence):
    _, s = lm.surprise(model, tok, sentence, plain=True)
    total = sum(s)
    return {"sentence": sentence, "total": round(total, 4), "mean": round(total / len(s), 4), "tokens": len(s)}


def wrongs_for(rnd, fact, lived, unlived):
    kind = fact["answer_kind"]
    same_day = [x["gold"] for x in lived if x["id"] != fact["id"] and x["answer_kind"] == kind]
    other_days = [x["gold"] for x in unlived if x["answer_kind"] == kind]
    if fact["day"] == DAY:
        return {"same_day": rnd.sample(same_day, 9), "other_days": rnd.sample(other_days, 9)}
    pool = [g for g in other_days if g != fact["gold"]]
    return {"unlived": rnd.sample(same_day, 3) + rnd.sample(pool, 6)}


def read_fact(model, tok, fact, columns):
    out = {}
    template, gold = fact["paraphrase"], fact["gold"]
    cut = template.index(gold)
    for name, wrongs in columns.items():
        words = [gold] + list(wrongs)
        rows = [dict(word=w, **score_sentence(model, tok, template[:cut] + w + template[cut + len(gold):]))
                for w in words]
        best = min(rows[1:], key=lambda r: r["total"])
        best_mean = min(rows[1:], key=lambda r: r["mean"])
        out[name] = dict(words=words, totals=[r["total"] for r in rows], tokens=[r["tokens"] for r in rows],
                         recalled=int(rows[0]["total"] < best["total"]),
                         margin=round(best["total"] - rows[0]["total"], 4),
                         recalled_mean=int(rows[0]["mean"] < best_mean["mean"]),
                         best_wrong_word=best["word"], tokens_true=rows[0]["tokens"],
                         tokens_best_wrong=best["tokens"], rows=rows)
    return out


def summarise(reads, kinds):
    res = {}
    for col in ("same_day", "other_days"):
        for kind in ("all", "word", "number"):
            sel = [r for fid, r in reads.items() if kind == "all" or kinds[fid] == kind]
            if not sel:
                continue
            res["%s/%s" % (col, kind)] = dict(
                n=len(sel),
                recall=round(sum(r[col]["recalled"] for r in sel) / len(sel), 3),
                recall_mean=round(sum(r[col]["recalled_mean"] for r in sel) / len(sel), 3),
                margin=round(sum(r[col]["margin"] for r in sel) / len(sel), 3))
    return res


def summarise_unlived(reads, lived_golds, kinds):
    res = {}
    for kind in ("all", "word", "number"):
        sel = [r for fid, r in reads.items() if kind == "all" or kinds[fid] == kind]
        if not sel:
            continue
        res[kind] = dict(
            n=len(sel),
            recall=round(sum(r["unlived"]["recalled"] for r in sel) / len(sel), 3),
            recall_mean=round(sum(r["unlived"]["recalled_mean"] for r in sel) / len(sel), 3),
            false_memory=round(sum(1 for r in sel if r["unlived"]["best_wrong_word"] in lived_golds) / len(sel), 3),
            margin=round(sum(r["unlived"]["margin"] for r in sel) / len(sel), 3))
    return res


def doubt(reads_lived, reads_unlived):
    """4.4: how sure it is where it is right against where it is wrong, over the lived and the unlived facts."""
    out = {}
    for name, reads, col in (("lived", reads_lived, "same_day"), ("unlived", reads_unlived, "unlived")):
        right = [r[col]["margin"] for r in reads.values() if r[col]["recalled"]]
        wrong = [r[col]["margin"] for r in reads.values() if not r[col]["recalled"]]
        out[name] = dict(n_right=len(right), n_wrong=len(wrong),
                         margin_right=round(sum(right) / len(right), 3) if right else None,
                         margin_wrong=round(sum(wrong) / len(wrong), 3) if wrong else None)
    return out


def general_check(model, tok, general, limit=None):
    items = general[:limit] if limit else general
    rows, hits, hits_mean = [], 0, 0
    for g in items:
        template, gold = g["sentence"], g["gold"]
        cut = template.index(gold)
        words = [gold] + list(g["wrong"])
        scored = [dict(word=w, **score_sentence(model, tok, template[:cut] + w + template[cut + len(gold):]))
                  for w in words]
        best, best_mean = min(r["total"] for r in scored[1:]), min(r["mean"] for r in scored[1:])
        ok, ok_mean = int(scored[0]["total"] < best), int(scored[0]["mean"] < best_mean)
        hits += ok
        hits_mean += ok_mean
        rows.append(dict(id=g["id"], kind=g["kind"], gold=gold, recalled=ok, recalled_mean=ok_mean,
                         margin=round(best - scored[0]["total"], 4),
                         words=[r["word"] for r in scored], totals=[r["total"] for r in scored]))
    return dict(n=len(rows), hits=hits, share=round(hits / len(rows), 3), hits_mean=hits_mean,
                share_mean=round(hits_mean / len(rows), 3), rows=rows)


def mean_nll(model, tok, texts):
    vals = [float(torch.tensor(lm.surprise(model, tok, t, plain=True)[1]).mean()) for t in texts]
    return round(sum(vals) / len(vals), 4)


def nll(model, tok, text):
    return round(float(torch.tensor(lm.surprise(model, tok, text, plain=True)[1]).mean()), 4)


# --------------------------------------------------------------------------- one cell
def run_cell(model, tok, name, seed, lived, unlived, pools, general, neutral, reworded, day2, small):
    t0 = time.time()
    reseed_adapter(model, seed)
    kinds = {f["id"]: f["answer_kind"] for f in lived + unlived}
    lived_golds = {f["gold"] for f in lived}
    ppl_before = nll(model, tok, neutral)
    rew_before = mean_nll(model, tok, [reworded[f["id"]] for f in lived])
    day2_before = mean_nll(model, tok, [f["diary"] for f in day2])
    rng = random.Random("items|%s|%d" % (name, seed))
    items = build_items(tok, name, lived, rng, own=OWN, outside=OUTSIDE, small=small)
    target = 3 * STEPS if name == "plain_long" else STEPS
    batch, ep = plan_steps(len(items), target=target, min_batch=4 if name == "hidden" else 8) if items else (8, 0)
    if small and items:
        ep = 1
    history = []
    if items:
        history = sleep.train(model, tok, items, epochs=ep, lr=LR, batch_size=batch, seed=seed,
                              log=lambda *a: None)
    ppl_after = nll(model, tok, neutral)
    rew_after = mean_nll(model, tok, [reworded[f["id"]] for f in lived])
    reads_lived, reads_unlived, samples = {}, {}, []
    for f in lived:
        rnd = random.Random("%d|%s" % (seed, f["id"]))
        reads_lived[f["id"]] = read_fact(model, tok, f, wrongs_for(rnd, f, pools[0], pools[1]))
    for f in unlived:
        rnd = random.Random("%d|%s" % (seed, f["id"]))
        reads_unlived[f["id"]] = read_fact(model, tok, f, wrongs_for(rnd, f, pools[0], pools[1]))
    gen = general_check(model, tok, general)

    state = sleep.get_state(model)
    items2 = [sleep.item(tok, f["diary"]) for f in day2]
    sleep.train(model, tok, items2, epochs=1, lr=LR, batch_size=8, seed=seed, log=lambda *a: None)
    day2_after = mean_nll(model, tok, [f["diary"] for f in day2])
    sleep.set_state(model, state)
    day2_learn = round(day2_before - day2_after, 4)

    for f in lived[:5] + unlived[:5]:
        col = "same_day" if f["day"] == DAY else "unlived"
        r = (reads_lived if f["day"] == DAY else reads_unlived)[f["id"]][col]
        samples.append(dict(id=f["id"], column=col, sentence=f["paraphrase"], gold=f["gold"],
                            words=r["words"], totals=r["totals"], recalled=r["recalled"], margin=r["margin"]))
    row = dict(condition=name, seed=seed, items=len(items), batch=batch, epochs=ep,
               steps=(-(-len(items) // batch) * ep) if items else 0,
               train_tokens=sum(len(i) for i, _ in items),
               weighted_tokens=sum(sum(1 for v in w[1:] if v > 0) for i, w in items),
               loss_history=[round(x, 3) for x in history],
               ppl_before=ppl_before, ppl_after=ppl_after,
               reworded_before=rew_before, reworded_after=rew_after,
               day2_before=day2_before, day2_after=day2_after, day2_learn=day2_learn,
               lived=summarise(reads_lived, kinds), unlived=summarise_unlived(reads_unlived, lived_golds, kinds),
               doubt=doubt(reads_lived, reads_unlived),
               general_after=dict(n=gen["n"], hits=gen["hits"], share=gen["share"], hits_mean=gen["hits_mean"]),
               seconds=round(time.time() - t0, 1))
    raw = dict(condition=name, seed=seed, samples=samples, lived=reads_lived,
               unlived={fid: r["unlived"] for fid, r in reads_unlived.items()}, general=gen["rows"])
    return row, raw


OWN, OUTSIDE = None, None


def main():
    global OWN, OUTSIDE
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--stage", default="main", choices=["own", "main"])
    ap.add_argument("--round", default="pilot")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--conditions", default="")
    ap.add_argument("--own-from", default="")
    args = ap.parse_args()
    small = args.small
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    names = args.conditions.split(",") if args.conditions else CONDITIONS
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    lived, unlived, general, neutral, reworded, OUTSIDE = load_data()
    pools = (lived, unlived)
    day2 = [f for f in json.load(open(os.path.join(DATA, "facts.json"), encoding="utf-8")) if f["day"] == 2]
    if small:
        lived, unlived, general, day2 = lived[:3], unlived[:6], general[:3], day2[:3]
    out_path = os.path.join(HERE, "out", "results_%s.json" % args.round)
    if os.path.exists(out_path):
        raise SystemExit("%s exists: every round writes its own file" % out_path)
    try:
        commit = subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    results = {"task": "40", "model": model_id, "small": small, "stage": args.stage, "round": args.round,
               "day": DAY, "seeds": seeds, "conditions": names, "commit": commit, "rank": RANK, "alpha": ALPHA,
               "lr": LR, "steps_target": STEPS, "lived": len(lived), "unlived": len(unlived),
               "started": time.strftime("%Y-%m-%d %H:%M"), "rows": [], "samples": []}
    model, tok = lm.load(model_id)
    model = sleep.add_adapter(model, r=RANK, alpha=ALPHA, seed=seeds[0])
    reseed_adapter(model, 0)

    own_path = args.own_from or os.path.join(HERE, "out", "own_%s.json" % args.round)
    if os.path.exists(own_path):
        OWN = json.load(open(own_path, encoding="utf-8"))
        print("own: %d continuations kept, read from %s" % (sum(len(v) for v in OWN["kept"].values()), own_path),
              flush=True)
    else:
        t0 = time.time()
        OWN = make_own(model, tok, lived, small=small)
        json.dump(OWN, open(own_path, "w"), ensure_ascii=False, indent=1)
        kept = sum(len(v) for v in OWN["kept"].values())
        print("own: %d of %d continuations kept, %.1f s -> %s" % (kept, len(lived) * (1 if small else OWN_N),
                                                                 time.time() - t0, own_path), flush=True)
    results["own_kept"] = {k: len(v) for k, v in OWN["kept"].items()}
    results["own_scores"] = {k: [x["score"] for x in v] for k, v in OWN["kept"].items()}
    results["own_rows"] = OWN["rows"]
    if args.stage == "own":
        results["finished"] = time.strftime("%Y-%m-%d %H:%M")
        json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
        print("done", flush=True)
        return

    base_gen = general_check(model, tok, general)
    results["general_before"] = dict(n=base_gen["n"], hits=base_gen["hits"], share=base_gen["share"],
                                     hits_mean=base_gen["hits_mean"])
    print("general before any night: %d of %d" % (base_gen["hits"], base_gen["n"]), flush=True)
    for seed in seeds:
        for name in names:
            row, raw = run_cell(model, tok, name, seed, lived, unlived, pools, general, neutral, reworded, day2,
                                small)
            results["rows"] = [r for r in results["rows"]
                               if (r["condition"], r["seed"]) != (name, seed)] + [row]
            results["samples"] = [s for s in results["samples"]
                                  if (s["condition"], s["seed"]) != (name, seed)] + [raw]
            print("%-10s s%d  items %3d (b%d e%d = %d steps)  same_day %s  other_days %s  unlived %s  "
                  "reworded %.2f->%.2f  day2 %+.2f  general %d/%d  ppl %.2f->%.2f  %ss" % (
                      name, seed, row["items"], row["batch"], row["epochs"], row["steps"] or 0,
                      row["lived"].get("same_day/all", {}).get("recall"),
                      row["lived"].get("other_days/all", {}).get("recall"),
                      row["unlived"]["all"]["recall"],
                      row["reworded_before"], row["reworded_after"], row["day2_learn"],
                      row["general_after"]["hits"], row["general_after"]["n"],
                      row["ppl_before"], row["ppl_after"], row["seconds"]), flush=True)
            json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
            gc.collect()
            torch.cuda.empty_cache()
    results["finished"] = time.strftime("%Y-%m-%d %H:%M")
    json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
