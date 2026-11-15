import glob
import json
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
COLS = [("formulas_per_1000", "assist/1000"), ("share_sents_with_user", "user"), ("echo_share", "echo"), ("echo_block", "block"),
        ("recur", "recur"), ("recur_first_half", "r1"), ("recur_second_half", "r2"), ("topic_current", "topic"), ("topic_foreign", "foreign"),
        ("share_cyrillic", "cyr"), ("own_surprise", "surpr"), ("bracket_lines", "[lines"), ("tokens_per_second", "tok/s")]


def mean(rows, k):
    v = [r[k] for r in rows if r.get(k) is not None]
    return "-" if not v else "%.2f" % st.mean(v)


def main():
    print("%-10s %-11s %s" % ("model", "condition", " ".join("%11s" % c[1] for c in COLS)))
    for path in sorted(glob.glob(os.path.join(HERE, "out", "results_*.json"))):
        if "small" in path:
            continue
        d = json.load(open(path))
        for cond in sorted({r["condition"] for r in d["rows"]}):
            rows = [r for r in d["rows"] if r["condition"] == cond]
            print("%-10s %-11s %s   (n=%d)" % (d["key"], cond, " ".join("%11s" % mean(rows, c[0]) for c in COLS), len(rows)))
        if d.get("probe"):
            print("   probe", json.dumps(d["probe"], ensure_ascii=False))


if __name__ == "__main__":
    main()
