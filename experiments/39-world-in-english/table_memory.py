"""Print the tables of task 39's reading (task 31 in English): python3 table_memory.py out/results_seeds3.json"""
import json
import sys


def main(path):
    r = json.load(open(path, encoding="utf-8"))
    rows = r["rows"]
    conds = [c for c in r["conditions"]]
    seeds = sorted({x["seed"] for x in rows})
    print("%s  (%s, %d lived facts, %d unlived, seeds %s)" % (
        r["round"], r["model"], r["lived"], r["unlived"], seeds))
    print("general before any night: %d of %d; general with the per-token mean: %d of %d\n" % (
        r["general_before"]["hits"], r["general_before"]["n"],
        r["general_before"]["hits_mean"], r["general_before"]["n"]))

    def cell(fn):
        vals = [fn(x) for x in rows if x["condition"] == cond]
        return " / ".join("%.3f" % v for v in vals) if vals else "-"

    print("Table A. Recall of the lived day 1 (chance 1 of 10 = 0.10; the floor is the no_night column)")
    print("%-9s %-26s %-26s %-26s %s" % ("condition", "same day (binding)", "other days (familiarity)",
                                         "unlived days (recall)", "false memory"))
    for cond in conds:
        sel = [x for x in rows if x["condition"] == cond]
        if not sel:
            continue
        print("%-9s %-26s %-26s %-26s %s" % (
            cond,
            " / ".join("%.3f" % x["lived"]["same_day/all"]["recall"] for x in sel),
            " / ".join("%.3f" % x["lived"]["other_days/all"]["recall"] for x in sel),
            " / ".join("%.3f" % x["unlived"]["all"]["recall"] for x in sel),
            " / ".join("%.3f" % x["unlived"]["all"]["false_memory"] for x in sel)))
    print("\nBy kind, same day (word / number):")
    for cond in conds:
        sel = [x for x in rows if x["condition"] == cond]
        if not sel:
            continue
        print("%-9s word %-18s number %-18s | other days word %-18s number %s" % (
            cond,
            " / ".join("%.3f" % x["lived"]["same_day/word"]["recall"] for x in sel),
            " / ".join("%.3f" % x["lived"]["same_day/number"]["recall"] for x in sel),
            " / ".join("%.3f" % x["lived"]["other_days/word"]["recall"] for x in sel),
            " / ".join("%.3f" % x["lived"]["other_days/number"]["recall"] for x in sel)))
    print("\nMargins (nats, mean over the facts) and the length check (recall by the per-token mean):")
    for cond in conds:
        sel = [x for x in rows if x["condition"] == cond]
        if not sel:
            continue
        print("%-9s margin same day %-22s other days %-22s recall_mean same day %-18s unlived %s" % (
            cond,
            " / ".join("%+.2f" % x["lived"]["same_day/all"]["margin"] for x in sel),
            " / ".join("%+.2f" % x["lived"]["other_days/all"]["margin"] for x in sel),
            " / ".join("%.3f" % x["lived"]["same_day/all"]["recall_mean"] for x in sel),
            " / ".join("%.3f" % x["unlived"]["all"]["recall_mean"] for x in sel)))
    print("\nGeneral sentences after the night, perplexity on the neutral text, training:")
    for cond in conds:
        sel = [x for x in rows if x["condition"] == cond]
        if not sel:
            continue
        print("%-9s general %-16s ppl %-16s loss first/last %s" % (
            cond,
            " / ".join("%d/%d" % (x["general_after"]["hits"], x["general_after"]["n"]) for x in sel),
            " / ".join("%.2f->%.2f" % (x["ppl_before"], x["ppl_after"]) for x in sel),
            " / ".join("%.2f->%.2f" % (x["loss_history"][0], x["loss_history"][-1])
                       if x["loss_history"] else "-" for x in sel)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/results_seeds3.json")
