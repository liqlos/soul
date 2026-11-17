"""Checks of the three sets of rewordings of task 43, with no model and no GPU.

`data/reworded.json` and `data/outside.json` — copied from task 40: one second rewording of each lived fact
written by hand, and five rewordings per lived fact made by the served model (an upper bound, not a mechanism).
`data/reworded_unlived.json` — one rewording of each fact of day 2, written by hand, never lived; the control
of the form for the rewording column of this task.
For every sentence: the gold stands in it, its digits are unchanged, and it shares no content word with the
diary line except the gold. A content word is a word of four or more letters that is not a stop word
(`words.STOP`); the units of a measurement (minutes, seconds, hours, percent) are left out of the check, because
a rewording of "2159 revolutions per minute" cannot avoid naming the unit.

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


def check_set(facts, path, per_fact, label):
    rows = json.load(open(os.path.join(HERE, "data", path), encoding="utf-8"))
    bad = 0
    for f in facts:
        got = rows.get(f["id"])
        if per_fact == 1:
            got = [got]
        if got is None or len(got) != per_fact:
            print("%s %s: %s rows" % (label, f["id"], "no" if got is None else len(got)))
            bad += 1
            continue
        for i, s in enumerate(got):
            p = check(s, f, label)
            if p:
                bad += 1
                print("%s %s #%d: %s | %s" % (label, f["id"], i + 1, "; ".join(p), s))
    print("%s: %d sentences, %d with a problem" % (label, per_fact * len(facts), bad))
    return bad


def main():
    facts = json.load(open(os.path.join(HERE, "data", "facts.json"), encoding="utf-8"))
    lived = [f for f in facts if f["day"] == 1]
    unlived = [f for f in facts if f["day"] == 2]
    bad = 0
    bad += check_set(lived, "reworded.json", 1, "reworded")
    bad += check_set(unlived, "reworded_unlived.json", 1, "reworded_unlived")
    if os.path.exists(os.path.join(HERE, "data", "outside.json")):
        bad += check_set(lived, "outside.json", 5, "outside")
    else:
        print("outside: not made yet")
    print("total problems: %d" % bad)


if __name__ == "__main__":
    main()
