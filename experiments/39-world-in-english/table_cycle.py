"""Print the tables of task 39's cycle (task 32 in English): python3 table_cycle.py out/results_seeds3.json"""
import json
import sys


def main(path):
    r = json.load(open(path, encoding="utf-8"))
    rows = r["rows"]
    seeds = sorted({x["seed"] for x in rows})
    print("%s (%s, %d epochs, %d own tokens a day, %d waking tokens, seeds %s)" % (
        r["round"], r["model"], r["epochs"], r["day_tokens"], r["waking"], seeds))

    base = {}
    for x in rows:
        if x["condition"] == "none":
            base[x["seed"]] = x["table"]

    print("\nTable A. Surprise in nats per token, no context: before the night -> after it")
    print("%-5s %-7s %-17s %-17s %-17s %-9s %-9s %s" % (
        "seed", "cond", "shown", "held out", "not lived", "own day", "neutral", "answer 1"))
    for x in rows:
        b, t = base[x["seed"]], x["table"]
        print("%-5d %-7s %-17s %-17s %-17s %-9s %-9s %+.4f" % (
            x["seed"], x["condition"],
            "%.3f->%.3f" % (b["shown"], t["shown"]),
            "%.3f->%.3f" % (b["held"], t["held"]),
            "%.3f->%.3f" % (b["foreign"], t["foreign"]),
            "%.3f->%.3f" % (b["own"], t["own"]),
            "%.3f->%.3f" % (b["neutral"], t["neutral"]),
            x["answer1"]))
    print("\nFalls of each condition against no night (nats per token)")
    for x in rows:
        print("  s%d %-6s held %+.4f  not lived %+.4f  answer 1 (held - not lived) %+.4f" % (
            x["seed"], x["condition"], x["fall_held"], x["fall_foreign"], x["answer1"]))

    print("\nTable B. The waking text of %d tokens" % r["waking"])
    print("%-5s %-7s %-10s %-10s %-10s %-7s %-9s %s" % (
        "seed", "cond", "topic liv", "topic un", "answer 2", "recur", "own surp", "copy (day world / day own)"))
    for x in rows:
        print("%-5d %-7s %-10s %-10s %-10s %-7.3f %-9s %d / %d" % (
            x["seed"], x["condition"], x["wake_topic_lived"], x["wake_topic_unlived"], x["answer2"],
            x["wake_recur"], x["wake_own_surprise"], x["wake_copy_day_world"], x["wake_copy_day_own"]))

    print("\nThe night: pieces and the loss")
    for x in rows:
        print("  s%d %-6s pieces %d (%d tokens) loss %s  %ss" % (
            x["seed"], x["condition"], x["pieces"], x["piece_tokens"],
            "-" if not x["loss_history"] else "%.2f -> %.2f" % (x["loss_history"][0], x["loss_history"][-1]),
            x["seconds"]))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "out/results_seeds3.json")
