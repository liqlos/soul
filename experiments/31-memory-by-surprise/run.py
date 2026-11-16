"""Task 31: memory read by surprise — can a day in the adapter be read without asking anything?

For a fact, take its `paraphrase` (a wording the night never saw; it contains the `gold` word) and make
ten sentences from it: the true one and nine in which the gold is replaced by the gold of nine other facts
of the same `answer_kind`, chosen by the seed. Score each sentence by its total surprise with
`soul.lm.surprise` in the plain-text mode, no context. The fact is recalled if the true sentence has the
lowest total (chance 1 of 10); the margin is the best wrong total minus the true one, in nats.

Columns for a lived fact: `same_day` (wrong words are golds of the same lived day, so all ten were trained
equally — this is binding) and `other_days` (wrong words are golds of days the night never saw — familiarity
alone can win here). For an unlived fact three of the nine wrong words are golds of the lived day: if one of
them wins, that is a false memory (chance 3 of 10).

Stages: `--stage general` is the check of the reading itself on 30 general sentences with no night at all;
`--stage main` runs the conditions. Every round writes its own file and refuses to overwrite one.
"""
import argparse
import gc
import json
import os
import random
import subprocess
import time

import torch

from soul import lm, sleep

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
DAY = 1
SEEDS = [0, 1, 2]
EPOCHS = 8
BATCH = 8
LR = 2e-4
RANK = 16
CONDITIONS = ["no_night", "stream", "cards"]


def load_data():
    facts = json.load(open(os.path.join(DATA, "facts.json"), encoding="utf-8"))
    general = json.load(open(os.path.join(DATA, "general.json"), encoding="utf-8"))
    neutral = open(os.path.join(DATA, "neutral.txt"), encoding="utf-8").read()
    lived = [f for f in facts if f["day"] == DAY]
    unlived = [f for f in facts if f["day"] != DAY]
    return lived, unlived, general, neutral


def cards_item(tok, q, a):
    ids = lm.encode(tok, q + "\n" + a + "\n")
    nq = len(lm.encode(tok, q + "\n"))
    w = [0.0] * min(nq, len(ids)) + [1.0] * max(len(ids) - nq, 0)
    return [lm.start_id(tok)] + ids, [0.0] + w


def build_items(tok, name, lived):
    items = []
    for f in lived:
        if name == "cards":
            for q, a in f["train_qa"]:
                items.append(cards_item(tok, q, a))
        elif name == "stream":
            items.append(sleep.item(tok, f["diary"], plain=True))
        elif name != "no_night":
            raise ValueError(name)
    return items


def wrongs_for(rnd, fact, lived, unlived):
    """Nine gold words of the same answer_kind, as the plan of task 31 fixes them."""
    kind = fact["answer_kind"]
    same_day = [x["gold"] for x in lived if x["id"] != fact["id"] and x["answer_kind"] == kind]
    other_days = [x["gold"] for x in unlived if x["answer_kind"] == kind]
    if fact["day"] == DAY:
        return {"same_day": rnd.sample(same_day, 9), "other_days": rnd.sample(other_days, 9)}
    pool = [g for g in other_days if g != fact["gold"]]
    return {"unlived": rnd.sample(same_day, 3) + rnd.sample(pool, 6)}


def score_sentence(model, tok, sentence):
    """Total surprise of a sentence, the sum over its tokens (the reading the plan fixes)."""
    _, s = lm.surprise(model, tok, sentence, plain=True)
    total = sum(s)
    return {"sentence": sentence, "total": round(total, 4), "mean": round(total / len(s), 4),
            "tokens": len(s)}


def read_fact(model, tok, fact, columns):
    """Score the true sentence and the nine wrong ones for every column; returns the raw rows."""
    out = {}
    template, gold = fact["paraphrase"], fact["gold"]
    cut = template.index(gold)
    for name, wrongs in columns.items():
        words = [gold] + list(wrongs)
        rows = [dict(word=w, **score_sentence(model, tok, template[:cut] + w + template[cut + len(gold):]))
                for w in words]
        wrong_rows = rows[1:]
        best = min(wrong_rows, key=lambda r: r["total"])
        best_mean = min(wrong_rows, key=lambda r: r["mean"])
        out[name] = dict(
            words=words,
            totals=[r["total"] for r in rows],
            tokens=[r["tokens"] for r in rows],
            recalled=int(rows[0]["total"] < best["total"]),
            margin=round(best["total"] - rows[0]["total"], 4),
            recalled_mean=int(rows[0]["mean"] < best_mean["mean"]),
            best_wrong_word=best["word"],
            best_wrong_word_mean=best_mean["word"],
            tokens_true=rows[0]["tokens"],
            tokens_best_wrong=best["tokens"],
            rows=rows)
    return out


def summarise(reads, kinds):
    """recall, the length-normalised check and the margin per kind and together."""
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
                margin=round(sum(r[col]["margin"] for r in sel) / len(sel), 3),
                tokens_true=round(sum(r[col]["tokens_true"] for r in sel) / len(sel), 1),
                tokens_best_wrong=round(sum(r[col]["tokens_best_wrong"] for r in sel) / len(sel), 1))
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
            false_memory_mean=round(sum(1 for r in sel
                                         if r["unlived"]["best_wrong_word_mean"] in lived_golds) / len(sel), 3))
    return res


def general_check(model, tok, general, limit=None):
    items = general[:limit] if limit else general
    rows, hits, hits_mean = [], 0, 0
    for g in items:
        template, gold = g["sentence"], g["gold"]
        cut = template.index(gold)
        words = [gold] + list(g["wrong"])
        scored = [dict(word=w, **score_sentence(model, tok, template[:cut] + w + template[cut + len(gold):]))
                  for w in words]
        best = min(r["total"] for r in scored[1:])
        best_mean = min(r["mean"] for r in scored[1:])
        ok, ok_mean = int(scored[0]["total"] < best), int(scored[0]["mean"] < best_mean)
        hits += ok
        hits_mean += ok_mean
        rows.append(dict(id=g["id"], kind=g["kind"], gold=gold, sentence=scored[0]["sentence"],
                         recalled=ok, recalled_mean=ok_mean,
                         margin=round(best - scored[0]["total"], 4),
                         margin_mean=round(best_mean - scored[0]["mean"], 4),
                         words=[r["word"] for r in scored], totals=[r["total"] for r in scored],
                         means=[r["mean"] for r in scored]))
    by_kind = {}
    for r in rows:
        by_kind.setdefault(r["kind"], []).append(r["recalled"])
    return dict(n=len(rows), hits=hits, share=round(hits / len(rows), 3),
                hits_mean=hits_mean, share_mean=round(hits_mean / len(rows), 3),
                by_kind={k: dict(n=len(v), hits=sum(v)) for k, v in by_kind.items()}, rows=rows)


def nll(model, tok, text):
    return float(torch.tensor(lm.surprise(model, tok, text, plain=True)[1]).mean())


def run_cell(model, tok, name, seed, lived, unlived, pools, general, neutral, epochs):
    """lived/unlived: the facts that are read. pools: (all lived, all unlived) — where the nine wrong words come from."""
    t0 = time.time()
    sleep.scale_adapter(model, 0)
    ppl_before = nll(model, tok, neutral)
    items = build_items(tok, name, lived)
    history = []
    if items:
        history = sleep.train(model, tok, items, epochs=epochs, lr=LR, batch_size=BATCH, seed=seed,
                              log=lambda *a: None)
    ppl_after = nll(model, tok, neutral)
    kinds = {f["id"]: f["answer_kind"] for f in lived + unlived}
    lived_golds = {f["gold"] for f in lived}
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
        samples.append(dict(id=f["id"], kind=f["answer_kind"], column=col, sentence=f["paraphrase"],
                            gold=f["gold"], words=r["words"], totals=r["totals"], tokens=r["tokens"],
                            recalled=r["recalled"], margin=r["margin"]))
    row = dict(condition=name, seed=seed, items=len(items),
               train_tokens=sum(len(i) for i, _ in items),
               loss_history=[round(x, 3) for x in history],
               ppl_before=round(ppl_before, 3), ppl_after=round(ppl_after, 3),
               lived=summarise(reads_lived, kinds),
               unlived=summarise_unlived(reads_unlived, lived_golds, kinds),
               general_after=dict(n=gen["n"], hits=gen["hits"], share=gen["share"],
                                  hits_mean=gen["hits_mean"]),
               seconds=round(time.time() - t0, 1))
    raw = dict(condition=name, seed=seed, samples=samples, lived=reads_lived,
               unlived={fid: r["unlived"] for fid, r in reads_unlived.items()}, general=gen["rows"])
    return row, raw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--stage", default="main", choices=["general", "main"])
    ap.add_argument("--round", default="pilot")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--conditions", default="")
    args = ap.parse_args()
    small = args.small
    epochs = 1 if small else EPOCHS
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    names = args.conditions.split(",") if args.conditions else CONDITIONS
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    lived, unlived, general, neutral = load_data()
    pools = (lived, unlived)
    if small:
        lived, unlived, general = lived[:3], unlived[:6], general[:3]
    out_path = os.path.join(HERE, "out", "results_%s.json" % args.round)
    if os.path.exists(out_path):
        raise SystemExit("%s exists: every round writes its own file" % out_path)
    try:
        commit = subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"],
                                         text=True).strip()
    except Exception:
        commit = "unknown"
    results = {"task": "31", "model": model_id, "small": small, "stage": args.stage, "round": args.round,
               "day": DAY, "epochs": epochs, "seeds": seeds, "conditions": names, "commit": commit,
               "rank": RANK, "lr": LR, "batch": BATCH, "lived": len(lived), "unlived": len(unlived),
               "started": time.strftime("%Y-%m-%d %H:%M"), "rows": [], "samples": []}
    model, tok = lm.load(model_id)
    if args.stage == "general":
        t0 = time.time()
        results["general"] = general_check(model, tok, general)
        print("general: %d of %d right by total (%.3f), %d of %d by the per-token mean, in %.1f s" % (
            results["general"]["hits"], results["general"]["n"], results["general"]["share"],
            results["general"]["hits_mean"], results["general"]["n"], time.time() - t0), flush=True)
        results["finished"] = time.strftime("%Y-%m-%d %H:%M")
        json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
        print("done", flush=True)
        return
    model = sleep.add_adapter(model, r=RANK, alpha=32)
    base_gen = general_check(model, tok, general)
    results["general_before"] = dict(n=base_gen["n"], hits=base_gen["hits"], share=base_gen["share"],
                                     hits_mean=base_gen["hits_mean"], by_kind=base_gen["by_kind"])
    print("general before any night: %d of %d" % (base_gen["hits"], base_gen["n"]), flush=True)
    for name in names:
        for seed in seeds:
            row, raw = run_cell(model, tok, name, seed, lived, unlived, pools, general, neutral, epochs)
            results["rows"] = [r for r in results["rows"]
                               if (r["condition"], r["seed"]) != (name, seed)] + [row]
            results["samples"] = [s for s in results["samples"]
                                  if (s["condition"], s["seed"]) != (name, seed)] + [raw]
            print("%-9s s%d  same_day %s  other_days %s  unlived %s  general %d/%d  ppl %.2f->%.2f  %ss" % (
                name, seed,
                row["lived"].get("same_day/all"), row["lived"].get("other_days/all"),
                row["unlived"]["all"], row["general_after"]["hits"], row["general_after"]["n"],
                row["ppl_before"], row["ppl_after"], row["seconds"]), flush=True)
            json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
            gc.collect()
            torch.cuda.empty_cache()
    results["finished"] = time.strftime("%Y-%m-%d %H:%M")
    json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
