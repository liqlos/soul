import json
import os
import re
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TITLES = ["Маяк", "Янтарь", "Тунгусский метеорит", "Бобры", "Шахматы"]
PARAGRAPHS = 4
MIN_CHARS = 250
MAX_CHARS = 700


def fetch(title):
    q = urllib.parse.urlencode({"action": "query", "prop": "extracts", "explaintext": 1, "exsectionformat": "plain",
                                "titles": title, "format": "json", "redirects": 1})
    req = urllib.request.Request("https://ru.wikipedia.org/w/api.php?" + q, headers={"User-Agent": "soul-research/0.1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    page = next(iter(data["query"]["pages"].values()))
    return page.get("extract", "")


def cut(p):
    p = re.sub(r"\s+", " ", p).strip()
    if len(p) <= MAX_CHARS:
        return p
    head = p[:MAX_CHARS]
    k = max(head.rfind(". "), head.rfind("! "), head.rfind("? "))
    return head[:k + 1] if k > MIN_CHARS else head


def main():
    out = {}
    for t in TITLES:
        text = fetch(t)
        paras = [cut(p) for p in text.split("\n") if len(p.strip()) >= MIN_CHARS]
        out[t] = paras[:PARAGRAPHS]
        print(t, len(paras), [len(p) for p in out[t]])
        time.sleep(3)
    good = {t: p for t, p in out.items() if len(p) == PARAGRAPHS}
    with open(os.path.join(HERE, "data", "world.json"), "w", encoding="utf-8") as f:
        json.dump(good, f, ensure_ascii=False, indent=1)
    print("kept", list(good))


if __name__ == "__main__":
    main()
