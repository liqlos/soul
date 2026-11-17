"""Task 33, first half (no GPU): does the stream of task 3 break after a token from the far tail?

The logs are the observer logs of task 3 (`experiments/03-day-length-gemma/out/stream_gemma_<seed>.jsonl`):
one line per token with `w` (who wrote it: start, world, self, frame), `id`, `t` (the text) and `s` (the
surprise the weights gave it). Everything here is computed over the stream's own tokens (w == "self").

A tail token is an own token with surprise above 6 nats. For every own token k:
  - `after50(k)`: the mean surprise of the 50 own tokens that follow it (k+1 .. k+50);
  - `recur50(k)`: the share of the 10-token shingles of the 50 own tokens that follow it (41 shingles) that
    already occurred earlier in the stream's own text, i.e. whose first occurrence starts before k.
The tail tokens are compared with the ordinary ones (surprise at most 6 nats) on both numbers.
Then: how many tail tokens fall in the 500 own tokens before the point of degradation of that seed, against
the same count in every other 500-token window. The points are the ones the plan names (3000, 5000, 14000);
the recomputation from `results_gemma12.json` is printed beside them, because the two rules I can reproduce do
not give the same numbers (see the log entry).
Finally twenty places where a tail token is followed by a change of script are printed for reading.

    .venv/bin/python tail.py            # writes out/tail_first_half.json and prints the tables
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LOGS = os.path.join(HERE, "..", "03-day-length-gemma", "out")
TAIL = 6.0
AFTER = 50
SHINGLE = 10
PLAN_POINTS = {0: 3000, 1: 5000, 2: 14000}
CYR = re.compile(r"[а-яё]", re.I)
LAT = re.compile(r"[a-z]", re.I)


def load(seed):
    rows = []
    with open(os.path.join(LOGS, "stream_gemma_%d.jsonl" % seed), encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if d["w"] == "self" and d["s"] is not None:
                rows.append(d)
    return rows


def first_occurrence(ids):
    """For every shingle position, the index of the first position where that shingle starts."""
    first = {}
    for j in range(len(ids) - SHINGLE + 1):
        key = tuple(ids[j:j + SHINGLE])
        if key not in first:
            first[key] = j
    return first


def analyse(seed, rows):
    ids = [r["id"] for r in rows]
    sur = [r["s"] for r in rows]
    first = first_occurrence(ids)
    n = len(ids)
    after, recur, change, before_recur, before_after = [], [], [], [], []
    for k in range(n):
        bsh = [tuple(ids[j:j + SHINGLE]) for j in range(max(0, k - AFTER), max(0, k - SHINGLE + 1))]
        before_recur.append(sum(1 for key in bsh if first.get(key, 10 ** 9) < max(0, k - AFTER)) / len(bsh)
                            if bsh else None)
        bs = sur[max(0, k - AFTER):k]
        before_after.append(sum(bs) / len(bs) if bs else None)
        s = sur[k + 1:k + 1 + AFTER]
        after.append(sum(s) / len(s) if s else None)
        sh = [tuple(ids[j:j + SHINGLE]) for j in range(k + 1, min(k + 1 + AFTER - SHINGLE + 1, n - SHINGLE + 1))]
        recur.append(sum(1 for key in sh if first.get(key, 10 ** 9) < k) / len(sh) if sh else None)
        before_text = "".join(rows[j]["t"] for j in range(max(0, k - 60), k + 1))
        after_text = "".join(rows[j]["t"] for j in range(k + 1, min(n, k + 61)))
        cb, lb = len(CYR.findall(before_text)), len(LAT.findall(before_text))
        ca, la = len(CYR.findall(after_text)), len(LAT.findall(after_text))
        share_b = cb / (cb + lb) if cb + lb else 0.0
        share_a = ca / (ca + la) if ca + la else 0.0
        change.append(abs(share_a - share_b))
    tail = [k for k in range(n) if sur[k] > TAIL]
    ordinary = [k for k in range(n) if sur[k] <= TAIL]

    def agg(ks, values):
        vals = [values[k] for k in ks if values[k] is not None]
        return round(sum(vals) / len(vals), 3) if vals else None

    out = dict(seed=seed, own_tokens=n, tail=len(tail), tail_share=round(len(tail) / n, 4),
               mean_surprise=round(sum(sur) / n, 3),
               tail_after=agg(tail, after), ordinary_after=agg(ordinary, after),
               tail_recur=agg(tail, recur), ordinary_recur=agg(ordinary, recur),
               tail_recur_before=agg(tail, before_recur), tail_surprise_before=agg(tail, before_after),
               blocks=[sum(1 for k in tail if b <= k < b + 5000) for b in range(0, n, 5000)],
               windows={}, around={}, language_changes=0, places=[])
    for width in (500,):
        counts, point = [], PLAN_POINTS[seed]
        for start in range(0, n - width + 1, width):
            counts.append(sum(1 for k in tail if start <= k < start + width))
        at_point = sum(1 for k in tail if max(0, point - width) <= k < point)
        others = [c for i, c in enumerate(counts) if i != (point // width) - 1]
        out["windows"][str(width)] = dict(at_point=at_point, mean_other=round(sum(others) / len(others), 2),
                                          max_other=max(others), n_windows=len(counts))
    for point in (2000, 3000, 5000, 14000):
        out["around"][str(point)] = sum(1 for k in tail if max(0, point - 500) <= k < point)
    out["language_changes"] = sum(1 for k in tail if change[k] > 0.5)
    order = sorted(tail, key=lambda k: -change[k])
    for k in order[:20]:
        before = "".join(rows[j]["t"] for j in range(max(0, k - 40), k + 1))
        aftertext = "".join(rows[j]["t"] for j in range(k + 1, min(n, k + 41)))
        out["places"].append(dict(at=k, surprise=round(sur[k], 2), token=rows[k]["t"], change=round(change[k], 2),
                                  before=before.replace("\n", " "), after=aftertext.replace("\n", " ")))
    return out


def recompute_points():
    """Two rules on the segments of task 3, for the note in the log."""
    path = os.path.join(LOGS, "results_gemma12.json")
    res = json.load(open(path, encoding="utf-8"))
    out = {}
    for row in res["rows"]:
        segs = row["segments"]
        first_above = next((s["written"] for s in segs if s["recur"] > 0.1), None)
        three = None
        for i in range(len(segs) - 2):
            if all(s["recur"] > 0.1 for s in segs[i:i + 3]):
                three = segs[i]["written"]
                break
        out[row["seed"]] = dict(first_above=first_above, three_in_a_row=three)
    return out


def main():
    result = {"tail": TAIL, "after": AFTER, "shingle": SHINGLE, "plan_points": PLAN_POINTS,
              "recomputed": recompute_points(), "runs": []}
    for seed in (0, 1, 2):
        rows = load(seed)
        run = analyse(seed, rows)
        result["runs"].append(run)
        print("seed %d: %d own tokens, %d tail (%.1f%%), mean surprise %.2f" % (
            seed, run["own_tokens"], run["tail"], 100 * run["tail_share"], run["mean_surprise"]))
        print("   after 50: tail %.2f against ordinary %.2f | repeated shingles: tail %.3f against ordinary %.3f" % (
            run["tail_after"], run["ordinary_after"], run["tail_recur"], run["ordinary_recur"]))
        print("   around a tail token: 50 before: surprise %.2f, repeated %.3f | 50 after: surprise %.2f, repeated %.3f" % (
            run["tail_surprise_before"], run["tail_recur_before"], run["tail_after"], run["tail_recur"]))
        print("   tail tokens per 5000 own tokens: %s" % run["blocks"])
        w = run["windows"]["500"]
        print("   tail tokens in the 500 before %d: %d; in another 500-token window: %.2f on average (max %d)" % (
            PLAN_POINTS[seed], w["at_point"], w["mean_other"], w["max_other"]))
        print("   in the 500 before 2000 / 3000 / 5000 / 14000: %s | tail tokens followed by a change of script over half the text: %d" % (
            " / ".join(str(v) for v in run["around"].values()), run["language_changes"]))
    print("\nrecomputed points of degradation:", result["recomputed"])
    out = os.path.join(HERE, "out", "tail_first_half.json")
    json.dump(result, open(out, "w"), ensure_ascii=False, indent=1)
    print("written", out)
    print("\ntwenty places where a tail token is followed by a change of script:\n")
    for run in result["runs"]:
        for p in run["places"][:7]:
            print("seed %d at %d (s %.1f, change %.2f, %r)" % (run["seed"], p["at"], p["surprise"], p["change"], p["token"]))
            print("   ...%s" % p["before"][-120:])
            print("   >>>%s" % p["after"][:120])


if __name__ == "__main__":
    main()
