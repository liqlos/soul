"""Task 43: the night at equal exposure (the second round of task 40).

Task 40 gave every night the same number of optimiser steps, so a night with more items met each lived fact
fewer times. Here every condition meets each of the 30 diary lines of day 1 exactly 24 times, and the batch is
4 in every condition:

  no_night          the model as it is (the floor);
  plain_long        30 items of weight 1, 24 epochs (8 batches x 24 = 192 steps);
  context           every line with a random half of the other 29 lines before it (weight 0), 24 epochs;
  hidden            the same context and 30 per cent of the words of the line's own first half dropped
                    at random, the gold kept, 24 epochs;
  outside           the 30 lines plus their 150 rewordings made by the served model: six wordings per fact,
                    four passes (180 items, 4 epochs = 180 steps);
  context_outside   the same six wordings, each with a random half of the other lines before it, 4 epochs;
  own_masked        plain_long followed by every kept continuation of the first step four times.

The first step (`--stage score`) rescoring the 240 continuations saved by task 40 with the two candidates of the
worker's proposal of Nov 17: (a) masked, the words of the line taken out of the continuation; (b) between, the
continuation placed after the lines that precede the line and before the line itself.

The reading is that of tasks 39 and 40: a `paraphrase` of the fact with the true gold word against nine wrong
ones of the same kind, by total surprise, `same day` (binding) and `other days` (familiarity), false memory on
the facts of days not lived, and both by the total and by the per-token mean. Two controls that task 40 lacked:
the per-token surprise of thirty hand-made rewordings of facts of day 2, never lived (`data/reworded_unlived.json`),
beside the thirty of the lived facts; and no "learning faster" number (it measured the form of a diary line).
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

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
DAY = 1
SEEDS = [0, 1, 2]
RANK, ALPHA, LR = 16, 32, 2e-4
BATCH = 4
EXPOSURES = 24
PASSES_OUTSIDE = 4
CONDITIONS = ["no_night", "plain_long", "context", "hidden", "outside", "context_outside", "own_masked"]
CANDIDATES = ["masked", "between"]


def load_data():
    facts = json.load(open(os.path.join(DATA, "facts.json"), encoding="utf-8"))
    general = json.load(open(os.path.join(DATA, "general.json"), encoding="utf-8"))
    neutral = open(os.path.join(DATA, "neutral.txt"), encoding="utf-8").read()
    reworded = json.load(open(os.path.join(DATA, "reworded.json"), encoding="utf-8"))
    reworded_unlived = json.load(open(os.path.join(DATA, "reworded_unlived.json"), encoding="utf-8"))
    outside = json.load(open(os.path.join(DATA, "outside.json"), encoding="utf-8"))
    lived = [f for f in facts if f["day"] == DAY]
    unlived = [f for f in facts if f["day"] != DAY]
    return lived, unlived, general, neutral, reworded, reworded_unlived, outside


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


# --------------------------------------------------------------------------- the items of the nights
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


def half_of_others(lived, fact, rng):
    others = [g["diary"] for g in lived if g["id"] != fact["id"]]
    half = rng.sample(others, len(others) // 2)
    rng.shuffle(half)
    return "\n".join(half) + "\n"


def build_phases(tok, name, lived, rng, own=None):
    """The training phases of a condition: [(items, epochs), ...]; every lived line is met 24 times."""
    if name == "no_night":
        return []
    plain = [sleep.item(tok, f["diary"]) for f in lived]
    if name == "plain_long":
        return [(plain, EXPOSURES)]
    if name == "context":
        return [([ctx_item(tok, half_of_others(lived, f, rng), f["diary"]) for f in lived], EXPOSURES)]
    if name == "hidden":
        return [([ctx_item(tok, half_of_others(lived, f, rng), drop_words(f["diary"], rng, f["gold"]))
                  for f in lived], EXPOSURES)]
    if name == "outside":
        items = plain + [sleep.item(tok, s) for f in lived for s in OUTSIDE[f["id"]]]
        return [(items, PASSES_OUTSIDE)]
    if name == "context_outside":
        items = []
        for f in lived:
            for s in [f["diary"]] + list(OUTSIDE[f["id"]]):
                items.append(ctx_item(tok, half_of_others(lived, f, rng), s))
        return [(items, PASSES_OUTSIDE)]
    if name == "own_masked":
        cont = [sleep.item(tok, c["text"], weight=c["weight"]) for f in lived for c in own["kept"].get(f["id"], [])]
        phases = [(plain, EXPOSURES)]
        if cont:
            phases.append((cont, 4))
        return phases
    raise ValueError(name)


# --------------------------------------------------------------------------- the first step: the two scores
def mask_line_words(continuation, line):
    """Candidate (a): the continuation with every word that also stands in the line taken out."""
    words = {w.lower() for w in re.findall(r"\w+", line)}
    kept = [t for t in continuation.split() if not any(w.lower() in words for w in re.findall(r"\w+", t))]
    return " ".join(kept)


def score_continuations(model, tok, lived, own, small=False):
    """Score the saved continuations by 4.8 as it stands, by candidate (a) and by candidate (b)."""
    by_id = {f["id"]: f for f in lived}
    order = [f["id"] for f in lived]
    out = {"kept": {}, "dropped": {}, "rows": [], "small": small}
    for fid in order:
        fact = by_id[fid]
        line = fact["diary"]
        i = order.index(fid)
        earlier = "\n".join(by_id[g]["diary"] for g in order[:i])
        base_a = sum(lm.surprise(model, tok, line, plain=True)[1])
        base_b = sum(lm.surprise(model, tok, line, context=earlier, plain=True)[1]) if earlier else base_a
        rows = []
        for c in own["rows"]:
            if c["id"] != fid:
                continue
            masked = mask_line_words(c["text"], line)
            with_a = sum(lm.surprise(model, tok, line, context=masked, plain=True)[1]) if masked else base_a
            ctx = (earlier + "\n" + c["text"]) if earlier else c["text"]
            with_b = sum(lm.surprise(model, tok, line, context=ctx, plain=True)[1])
            rows.append(dict(id=fid, text=c["text"], masked=masked, old_score=c["score"],
                             masked_score=round(base_a - with_a, 4),
                             between_score=round(base_b - with_b, 4),
                             masked_tokens=len(masked.split())))
        out["rows"] += rows
        for name, key in (("masked", "masked_score"), ("between", "between_score")):
            top = max([r[key] for r in rows] + [0.0])
            keep = [r for r in rows if r[key] > 0 and top > 0]
            for r in keep:
                r[name + "_weight"] = round(r[key] / top, 4)
            out["kept"].setdefault(name, {})[fid] = [dict(r) for r in keep]
            out["dropped"].setdefault(name, {})[fid] = [dict(r) for r in rows if r[key] <= 0 or top <= 0]
    for name in CANDIDATES:
        kept = [c for v in out["kept"][name].values() for c in v]
        bad = [c for c in kept if "[Day" in c["text"] or by_id[c["id"]]["gold"] in c["text"]]
        out[name] = dict(kept=len(kept), with_stamp_or_gold=len(bad), rows=len(out["rows"]))
    return out


def choose_candidate(own):
    """The kept set used by `own_masked`: fewer kept continuations with a `[Day` stamp or the gold word."""
    a, b = own["masked"]["with_stamp_or_gold"], own["between"]["with_stamp_or_gold"]
    if a < b:
        return "masked", "%d against %d" % (a, b)
    if b < a:
        return "between", "%d against %d" % (b, a)
    return "between", "equal at %d" % a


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
def run_cell(model, tok, name, seed, lived, unlived, pools, general, neutral, reworded, reworded_unlived,
             small, own):
    t0 = time.time()
    reseed_adapter(model, seed)
    kinds = {f["id"]: f["answer_kind"] for f in lived + unlived}
    lived_golds = {f["gold"] for f in lived}
    neutral_before = nll(model, tok, neutral)
    rew_before = mean_nll(model, tok, [reworded[f["id"]] for f in lived])
    unlived_rw = [f for f in unlived if f["id"] in reworded_unlived]
    rew_unlived_before = mean_nll(model, tok, [reworded_unlived[f["id"]] for f in unlived_rw])
    rng = random.Random("items|%s|%d" % (name, seed))
    phases = build_phases(tok, name, lived, rng, own=own)
    history, steps, tokens, weighted = [], 0, 0, 0
    for items, epochs in phases:
        ep = 1 if small else epochs
        history += sleep.train(model, tok, items, epochs=ep, lr=LR, batch_size=BATCH, seed=seed,
                               log=lambda *a: None)
        steps += -(-len(items) // BATCH) * ep
        tokens += sum(len(i) for i, _ in items)
        weighted += sum(sum(1 for v in w[1:] if v > 0) for i, w in items)
    adapter = os.path.join(HERE, "out", "adapters", "%s_s%d" % (name, seed))
    if phases:
        os.makedirs(adapter, exist_ok=True)
        sleep.save_adapter(model, adapter)
    neutral_after = nll(model, tok, neutral)
    rew_after = mean_nll(model, tok, [reworded[f["id"]] for f in lived])
    rew_unlived_after = mean_nll(model, tok, [reworded_unlived[f["id"]] for f in unlived_rw])
    reads_lived, reads_unlived, samples = {}, {}, []
    for f in lived:
        rnd = random.Random("%d|%s" % (seed, f["id"]))
        reads_lived[f["id"]] = read_fact(model, tok, f, wrongs_for(rnd, f, pools[0], pools[1]))
    for f in unlived:
        rnd = random.Random("%d|%s" % (seed, f["id"]))
        reads_unlived[f["id"]] = read_fact(model, tok, f, wrongs_for(rnd, f, pools[0], pools[1]))
    gen = general_check(model, tok, general)
    for f in lived[:5] + unlived[:5]:
        col = "same_day" if f["day"] == DAY else "unlived"
        r = (reads_lived if f["day"] == DAY else reads_unlived)[f["id"]][col]
        samples.append(dict(id=f["id"], column=col, sentence=f["paraphrase"], gold=f["gold"],
                            words=r["words"], totals=r["totals"], recalled=r["recalled"], margin=r["margin"]))
    row = dict(condition=name, seed=seed, phases=[[len(i), e] for i, e in phases], steps=steps,
               train_tokens=tokens, weighted_tokens=weighted,
               loss_history=[round(x, 3) for x in history],
               neutral_before=neutral_before, neutral_after=neutral_after,
               reworded_before=rew_before, reworded_after=rew_after,
               reworded_unlived_before=rew_unlived_before, reworded_unlived_after=rew_unlived_after,
               lived=summarise(reads_lived, kinds), unlived=summarise_unlived(reads_unlived, lived_golds, kinds),
               doubt=doubt(reads_lived, reads_unlived),
               general_after=dict(n=gen["n"], hits=gen["hits"], share=gen["share"], hits_mean=gen["hits_mean"]),
               adapter=adapter if phases else None, seconds=round(time.time() - t0, 1))
    raw = dict(condition=name, seed=seed, samples=samples, lived=reads_lived,
               unlived={fid: r["unlived"] for fid, r in reads_unlived.items()}, general=gen["rows"])
    return row, raw


OUTSIDE = None


def main():
    global OUTSIDE
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--stage", default="main", choices=["score", "main"])
    ap.add_argument("--round", default="pilot")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--conditions", default="")
    ap.add_argument("--own-from", default="")
    args = ap.parse_args()
    small = args.small
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    names = args.conditions.split(",") if args.conditions else CONDITIONS
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    lived, unlived, general, neutral, reworded, reworded_unlived, OUTSIDE = load_data()
    pools = (lived, unlived)
    if small:
        lived, unlived, general = lived[:3], unlived[:6], general[:3]
    out_path = os.path.join(HERE, "out", "results_%s.json" % args.round)
    if os.path.exists(out_path):
        raise SystemExit("%s exists: every round writes its own file" % out_path)
    try:
        commit = subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    results = {"task": "43", "model": model_id, "small": small, "stage": args.stage, "round": args.round,
               "day": DAY, "seeds": seeds, "conditions": names, "commit": commit, "rank": RANK, "alpha": ALPHA,
               "lr": LR, "batch": BATCH, "exposures": EXPOSURES, "lived": len(lived), "unlived": len(unlived),
               "started": time.strftime("%Y-%m-%d %H:%M"), "rows": [], "samples": []}
    model, tok = lm.load(model_id)
    model = sleep.add_adapter(model, r=RANK, alpha=ALPHA, seed=seeds[0])
    reseed_adapter(model, 0)

    own_path = args.own_from or os.path.join(HERE, "out", "own_rescored_%s.json" % args.round)
    if os.path.exists(own_path):
        OWN = json.load(open(own_path, encoding="utf-8"))
    else:
        t0 = time.time()
        src = os.path.join(DATA, "own_continuations.json")
        raw = json.load(open(src, encoding="utf-8"))
        if small:
            ids = {f["id"] for f in lived}
            raw = dict(raw, rows=[r for r in raw["rows"] if r["id"] in ids])
        OWN = score_continuations(model, tok, lived, raw, small=small)
        json.dump(OWN, open(own_path, "w"), ensure_ascii=False, indent=1)
        print("rescored %d continuations in %.1f s -> %s" % (len(OWN["rows"]), time.time() - t0, own_path),
              flush=True)
    chosen, why = choose_candidate(OWN)
    chosen_kept = {fid: [dict(c, weight=c[chosen + "_weight"]) for c in v]
                   for fid, v in OWN["kept"][chosen].items()}
    results["own"] = {name: dict(OWN[name]) for name in CANDIDATES}
    results["own_chosen"] = chosen
    results["own_chosen_why"] = why
    results["own_rows"] = OWN["rows"]
    results["own_kept"] = {k: len(v) for k, v in OWN["kept"][chosen].items()}
    print("first step: masked %d kept (%d with a stamp or the gold), between %d kept (%d) -> chosen %s (%s)" % (
        OWN["masked"]["kept"], OWN["masked"]["with_stamp_or_gold"],
        OWN["between"]["kept"], OWN["between"]["with_stamp_or_gold"], chosen, why), flush=True)
    if args.stage == "score":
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
            row, raw = run_cell(model, tok, name, seed, lived, unlived, pools, general, neutral, reworded,
                                reworded_unlived, small, {"kept": chosen_kept})
            results["rows"] = [r for r in results["rows"]
                               if (r["condition"], r["seed"]) != (name, seed)] + [row]
            results["samples"] = [s for s in results["samples"]
                                  if (s["condition"], s["seed"]) != (name, seed)] + [raw]
            print("%-16s s%d  steps %3d  binding %s (mean %s)  other %s  unlived %s  false %s  "
                  "rew %+.2f/%+.2f  general %d/%d  neutral %.2f->%.2f  %ss" % (
                      name, seed, row["steps"],
                      row["lived"].get("same_day/all", {}).get("recall"),
                      row["lived"].get("same_day/all", {}).get("recall_mean"),
                      row["lived"].get("other_days/all", {}).get("recall"),
                      row["unlived"]["all"]["recall"], row["unlived"]["all"]["false_memory"],
                      row["reworded_before"] - row["reworded_after"],
                      row["reworded_unlived_before"] - row["reworded_unlived_after"],
                      row["general_after"]["hits"], row["general_after"]["n"],
                      row["neutral_before"], row["neutral_after"], row["seconds"]), flush=True)
            json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
            gc.collect()
            torch.cuda.empty_cache()
    results["finished"] = time.strftime("%Y-%m-%d %H:%M")
    json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
