"""Checks of the two sets of rewordings of task 40, with no model and no GPU.

`data/reworded.json` — one second rewording of each lived fact, written by hand; `data/outside.json` —
five rewordings of each lived fact made beforehand by the served model (an upper bound, not a mechanism).
For every sentence: the gold stands in it, its digits are unchanged, and it shares no content word with the
diary line except the gold. A content word is a word of four or more letters that is not a stop word
(`words.STOP`); the units of a measurement (minutes, seconds) are left out of the check, because a rewording
of "2159 revolutions per minute" cannot avoid naming the unit.

    .venv/bin/python check_data.py
"""
import json
import os
import re

from words import STOP

HERE = os.path.dirname(os.path.abspath(__file__))
UNITS = {"minutes", "seconds", "hours", "percent"}


def content_words(text, gold):
    out = set()
    for w in re.findall(r"[A-Za-z]+", text.lower()):
        if len(w) >= 4 and w not in STOP and w not in UNITS and w not in gold.lower():
            out.add(w)
    return out


STAMP = re.compile(r"^\[Day \d+, \d\d:\d\d\]\s*")


def body(fact):
    return STAMP.sub("", fact["diary"])


def check(sentence, fact, source):
    problems = []
    if fact["gold"] not in sentence:
        problems.append("no gold")
    digits = re.findall(r"\d+", body(fact))
    for d in digits:
        if d not in sentence:
            problems.append("digit %s lost" % d)
    shared = content_words(body(fact), fact["gold"]) & content_words(sentence, fact["gold"])
    if shared:
        problems.append("shared: " + ", ".join(sorted(shared)))
    return problems


def main():
    facts = json.load(open(os.path.join(HERE, "data", "facts.json"), encoding="utf-8"))
    lived = [f for f in facts if f["day"] == 1]
    reworded = json.load(open(os.path.join(HERE, "data", "reworded.json"), encoding="utf-8"))
    bad = 0
    for f in lived:
        p = check(reworded[f["id"]], f, "reworded")
        if p:
            bad += 1
            print("reworded %s: %s" % (f["id"], "; ".join(p)))
    print("reworded: %d sentences, %d with a problem" % (len(lived), bad))

    path = os.path.join(HERE, "data", "outside.json")
    if not os.path.exists(path):
        print("outside: not made yet")
        return
    outside = json.load(open(path, encoding="utf-8"))
    bad = 0
    for f in lived:
        rows = outside[f["id"]]
        if len(rows) != 5:
            print("outside %s: %d rows" % (f["id"], len(rows)))
            bad += 1
        for i, s in enumerate(rows):
            p = check(s, f, "outside")
            if p:
                bad += 1
                print("outside %s #%d: %s | %s" % (f["id"], i + 1, "; ".join(p), s))
    print("outside: %d sentences, %d with a problem" % (5 * len(lived), bad))


if __name__ == "__main__":
    main()
