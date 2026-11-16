"""Prints the tables of task 40 from a results file.

    python3 table.py out/results_seeds3.json
"""
import json
import sys


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 3) if xs else None


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "out/results_pilot.json"
    r = json.load(open(path, encoding="utf-8"))
    rows = r["rows"]
    order = ["no_night", "plain", "plain_long", "shuffled", "hidden", "own", "outside"]
    print("task %s  round %s  model %s  seeds %s  day %d" % (r["task"], r["round"], r["model"], r["seeds"], r["day"]))
    print("general before any night: %s" % r.get("general_before"))

    print("\nTable A. The reading, by condition and seed (binding = `same day`, familiarity = `other days`)\n")
    head = ("condition", "seed", "steps", "binding", "binding/mean", "other", "unlived", "false_mem", "margin",
            "reworded", "general", "ppl")
    print("%-10s %4s %5s %8s %12s %6s %7s %9s %7s %14s %7s %12s" % head)
    for name in order:
        for row in [x for x in rows if x["condition"] == name]:
            sd = row["lived"].get("same_day/all", {})
            print("%-10s %4d %5d %8s %12s %6s %7s %9s %7s %14s %7s %12s" % (
                name, row["seed"], row["steps"], sd.get("recall"), sd.get("recall_mean"),
                row["lived"].get("other_days/all", {}).get("recall"),
                row["unlived"]["all"]["recall"], row["unlived"]["all"]["false_memory"],
                sd.get("margin"),
                "%.2f -> %.2f" % (row["reworded_before"], row["reworded_after"]),
                "%d/%d" % (row["general_after"]["hits"], row["general_after"]["n"]),
                "%.2f -> %.2f" % (row["ppl_before"], row["ppl_after"])))

    print("\nMeans over the seeds, per condition\n")
    print("%-10s %8s %8s %8s %9s %8s %8s %8s %8s %8s" % (
        "condition", "binding", "floor", "other", "unlived", "false_m", "false_fl", "rew_after", "day2", "gen"))
    floor = {row["seed"]: row["lived"].get("same_day/all", {}).get("recall")
             for row in rows if row["condition"] == "no_night"}
    for name in order:
        sel = [x for x in rows if x["condition"] == name]
        if not sel:
            continue
        fl = mean([floor.get(x["seed"]) for x in sel]) if name != "no_night" else None
        print("%-10s %8s %8s %8s %9s %8s %8s %8s %8s %8s" % (
            name,
            mean([x["lived"].get("same_day/all", {}).get("recall") for x in sel]),
            fl,
            mean([x["lived"].get("other_days/all", {}).get("recall") for x in sel]),
            mean([x["unlived"]["all"]["recall"] for x in sel]),
            mean([x["unlived"]["all"]["false_memory"] for x in sel]),
            mean([floor.get(x["seed"]) for x in sel]) if name != "no_night" else None,
            mean([x["reworded_after"] for x in sel]),
            mean([x["day2_learn"] for x in sel]),
            mean([x["general_after"]["hits"] for x in sel])))

    print("\nDoubt (4.4): mean margin where the true word won against where it lost\n")
    print("%-10s %4s %22s %22s" % ("condition", "seed", "lived won/lost", "unlived won/lost"))
    for row in rows:
        d = row["doubt"]
        print("%-10s %4d %22s %22s" % (
            row["condition"], row["seed"],
            "%s (%d) / %s (%d)" % (d["lived"]["margin_right"], d["lived"]["n_right"],
                                   d["lived"]["margin_wrong"], d["lived"]["n_wrong"]),
            "%s (%d) / %s (%d)" % (d["unlived"]["margin_right"], d["unlived"]["n_right"],
                                   d["unlived"]["margin_wrong"], d["unlived"]["n_wrong"])))

    if r.get("own_kept"):
        print("\nThe being's own variations: kept per line (of 8)\n")
        print(", ".join("%s %d" % (k, v) for k, v in r["own_kept"].items()))
        kept = sum(r["own_kept"].values())
        print("kept %d of %d" % (kept, 8 * len(r["own_kept"])))
        own_rows = r.get("own_rows") or []
        good = sorted([x for x in own_rows if x["score"] > 0], key=lambda x: -x["score"])[:10]
        bad = sorted([x for x in own_rows if x["score"] <= 0], key=lambda x: x["score"])[:10]
        for title, sel in (("ten kept", good), ("ten dropped", bad)):
            print("\n%s\n" % title)
            for x in sel:
                print("  %s score %+.3f: %s" % (x["id"], x["score"], x["text"].replace("\n", " ")[:160]))


if __name__ == "__main__":
    main()
