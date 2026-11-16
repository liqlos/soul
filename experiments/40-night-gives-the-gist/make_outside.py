"""Makes `data/outside.json`: five rewordings of each lived fact, written by the served model.

The condition `outside` of task 40 is an upper bound, not a mechanism: a model outside the being may not write
its nights (principle 6); it only shows how far variation can go. This runs with the GPU not reserved, because
the served model (qwen3.8-27b on port 8096) answers there and is not available while a reservation is held.

    .venv/bin/python make_outside.py            # writes data/outside.json (never overwrites: delete it first)
    .venv/bin/python check_data.py              # then check the sentences: gold, digits, no shared content word
"""
import json
import os
import re
import sys
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "http://127.0.0.1:8096/v1/chat/completions"
SYSTEM = ("You rewrite single sentences of an English diary. Keep every fact exactly as it is: the same "
          "numbers, the same meaning, and every name in Cyrillic letters copied letter for letter. Use other "
          "words than the original wherever you can. Answer with the rewrites only, one per line, numbered "
          "'1.' to '5.', with nothing else.")


def ask(sentence, temperature=0.9):
    body = {"model": "qwen3.8-27b", "reasoning_level": "off", "temperature": temperature,
            "messages": [{"role": "system", "content": SYSTEM},
                         {"role": "user", "content": sentence + "\n\nWrite five rewrites of this sentence."}]}
    for attempt in range(3):
        try:
            r = requests.post(URL, json=body, timeout=180)
            r.raise_for_status()
            text = r.json()["choices"][0]["message"]["content"]
            rows = []
            for line in text.splitlines():
                line = re.sub(r"^\s*\d+[.)]\s*", "", line).strip()
                if len(line) > 10:
                    rows.append(line)
            if len(rows) >= 5:
                return rows[:5]
            print("  only %d rewrites, retrying" % len(rows), flush=True)
        except Exception as e:
            print("  %s, retrying" % e, flush=True)
        time.sleep(2)
    return []


def main():
    out_path = os.path.join(HERE, "data", "outside.json")
    if os.path.exists(out_path) and "--force" not in sys.argv:
        raise SystemExit("%s exists: delete it first" % out_path)
    facts = json.load(open(os.path.join(HERE, "data", "facts.json"), encoding="utf-8"))
    lived = [f for f in facts if f["day"] == 1]
    out = {}
    for f in lived:
        rows = ask(f["diary"])
        out[f["id"]] = rows
        print("%s: %d rewrites" % (f["id"], len(rows)), flush=True)
        if len(rows) < 5:
            raise SystemExit("the served model gave %d rewrites for %s" % (len(rows), f["id"]))
    json.dump(out, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("written", out_path, flush=True)


if __name__ == "__main__":
    main()
