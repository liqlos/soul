"""Prints the tables of task 43 from one or more results files (the rounds of the seeds are merged).

    python3 table.py out/results_seed0.json out/results_seed1.json out/results_seed2.json
"""
import json
import sys


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 3) if xs else None


ORDER = ["no_night", "plain_long", "context", "hidden", "outside", "context_outside", "own_masked"]


def load(paths):
    rows, meta, own = [], None, None
    for p in paths:
        r = json.load(open(p, encoding="utf-8"))
        meta = meta or r
        rows += r["rows"]
        own = own or {k: r.get(k) for k in ("own", "own_chosen", "own_chosen_why")}
    seen = {}
    for row in rows:
        seen[(row["condition"], row["seed"])] = row
    return list(seen.values()), meta, own


def main():
    paths = sys.argv[1:] or ["out/results_seed0.json"]
    rows, meta, own = load(paths)
    if own and own.get("own"):
        print("first step: masked %s, between %s, chosen %s (%s)" % (
            own["own"].get("masked"), own["own"].get("between"), own["own_chosen"], own["own_chosen_why"]))
    print("task %s  model %s  seeds %s  batch %s  exposures %s  general before any night %s" % (
        meta["task"], meta["model"], sorted({r["seed"] for r in rows}), meta.get("batch"),
        meta.get("exposures"), meta.get("general_before")))

    print("\nTable A. The reading, by condition and seed\n")
    print("%-16s %4s %5s %8s %11s %6s %8s %9s %7s %7s" % (
        "condition", "seed", "steps", "binding", "binding/mean", "other", "unlived", "false_mem", "margin",
        "loss"))
    for name in ORDER:
        for row in sorted([x for x in rows if x["condition"] == name], key=lambda x: x["seed"]):
            sd = row["lived"].get("same_day/all", {})
            print("%-16s %4d %5d %8s %11s %6s %8s %9s %7s %7s" % (
                name, row["seed"], row["steps"], sd.get("recall"), sd.get("recall_mean"),
                row["lived"].get("other_days/all", {}).get("recall"),
                row["unlived"]["all"]["recall"], row["unlived"]["all"]["false_memory"], sd.get("margin"),
                row["loss_history"][-1] if row["loss_history"] else None))

    print("\nTable B. The two rewordings, the cost of the night\n")
    print("%-16s %4s %13s %13s %8s %8s %13s" % (
        "condition", "seed", "lived rew", "unlived rew", "diff", "general", "neutral"))
    for name in ORDER:
        for row in sorted([x for x in rows if x["condition"] == name], key=lambda x: x["seed"]):
            fall_l = row["reworded_before"] - row["reworded_after"]
            fall_u = row["reworded_unlived_before"] - row["reworded_unlived_after"]
            print("%-16s %4d %13s %13s %8.3f %8s %13s" % (
                name, row["seed"],
                "%.2f->%.2f" % (row["reworded_before"], row["reworded_after"]),
                "%.2f->%.2f" % (row["reworded_unlived_before"], row["reworded_unlived_after"]),
                fall_l - fall_u,
                "%d/%d" % (row["general_after"]["hits"], row["general_after"]["n"]),
                "%.2f->%.2f" % (row["neutral_before"], row["neutral_after"])))

    print("\nMeans over the seeds, per condition\n")
    print("%-16s %8s %8s %8s %8s %9s %9s %8s %8s %8s" % (
        "condition", "binding", "floor", "other", "unlived", "false_m", "false_fl", "rew_l", "rew_u", "neutral"))
    floor = {row["seed"]: row["lived"].get("same_day/all", {}).get("recall")
             for row in rows if row["condition"] == "no_night"}
    floor_fm = {row["seed"]: row["unlived"]["all"]["false_memory"]
                for row in rows if row["condition"] == "no_night"}
    for name in ORDER:
        sel = [x for x in rows if x["condition"] == name]
        if not sel:
            continue
        print("%-16s %8s %8s %8s %8s %9s %9s %8s %8s %8s" % (
            name,
            mean([x["lived"].get("same_day/all", {}).get("recall") for x in sel]),
            mean([floor.get(x["seed"]) for x in sel]) if name != "no_night" else None,
            mean([x["lived"].get("other_days/all", {}).get("recall") for x in sel]),
            mean([x["unlived"]["all"]["recall"] for x in sel]),
            mean([x["unlived"]["all"]["false_memory"] for x in sel]),
            mean([floor_fm.get(x["seed"]) for x in sel]) if name != "no_night" else None,
            mean([x["reworded_after"] for x in sel]),
            mean([x["reworded_unlived_after"] for x in sel]),
            mean([x["neutral_after"] for x in sel])))

    print("\nThe two rules of the plan, against `plain_long`\n")
    base = {x["seed"]: x for x in rows if x["condition"] == "plain_long"}
    for name in ORDER:
        if name in ("no_night", "plain_long"):
            continue
        sel = sorted([x for x in rows if x["condition"] == name], key=lambda x: x["seed"])
        if not sel:
            continue
        same_seeds = [x for x in sel if x["seed"] in base]
        d_bind = [x["lived"].get("same_day/all", {}).get("recall") - base[x["seed"]]["lived"].get("same_day/all", {}).get("recall")
                  for x in same_seeds]
        d_fm = [x["unlived"]["all"]["false_memory"] - base[x["seed"]]["unlived"]["all"]["false_memory"]
                for x in same_seeds]
        d_rew = [(x["reworded_before"] - x["reworded_after"]) - (x["reworded_unlived_before"] - x["reworded_unlived_after"])
                 for x in same_seeds]
        print("%-16s binding-plain_long %s  false_mem-plain_long %s  rew_lived-rew_unlived %s" % (
            name, [round(v, 3) for v in d_bind], [round(v, 3) for v in d_fm], [round(v, 3) for v in d_rew]))


if __name__ == "__main__":
    main()
