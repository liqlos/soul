"""Task 39: fetch the English material once, with pauses, into data/.

    python3 fetch_data.py articles   # 40 en.wikipedia articles, 8-12 paragraphs each
    python3 fetch_data.py neutral    # the article "Bread" (the Russian neutral text is "Хлеб")
    python3 fetch_data.py sources    # the intros of the 30 pages of data/general.json, for the check

Every request is repeated on HTTP 429 with a growing pause (the network limits frequent requests).
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
API = "https://en.wikipedia.org/w/api.php"
UA = {"User-Agent": "soul-research/0.1 (homelab experiment; contact liqlos)"}

TITLES = [
    "Volcano", "Silk", "Coffee", "Bee", "Glacier", "Coral reef", "Printing press", "Sailing",
    "Compass", "Cotton", "Tea", "Rice", "Bamboo", "Penguin", "Octopus", "Tornado", "Earthquake",
    "Desert", "Rainforest", "Wine", "Honey", "Bridge", "Canal", "Windmill", "Pottery", "Glass",
    "Paper", "Ink", "Rope", "Sail", "Anchor", "Map", "Clock", "Telescope", "Microscope", "Cheese",
    "Chocolate", "Salt", "Sugar", "Rubber", "Wool", "Leather", "Soap", "Candle", "Kite", "Umbrella",
    "Wheel", "Guitar", "Piano", "Painting", "Photography", "Telegraph", "Radio", "Bicycle", "Rocket",
    "Balloon", "Submarine", "Helicopter",
]
N_ARTICLES = 40
MIN_PARAS = 8
MAX_PARAS = 12
MIN_CHARS = 200
MAX_CHARS = 1200
PAUSE = 6


def get(params, timeout=40, tries=5):
    q = urllib.parse.urlencode(dict(params, format="json", redirects=1))
    req = urllib.request.Request(API + "?" + q, headers=UA)
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1:
                raise
            wait = 30 * (i + 1)
            print("  429, waiting %d s" % wait, flush=True)
            time.sleep(wait)


def extract(title, intro=False):
    params = {"action": "query", "prop": "extracts", "explaintext": 1,
              "exsectionformat": "plain", "titles": title}
    if intro:
        params["exintro"] = 1
        params["exsentences"] = 5
    data = get(params)
    page = next(iter(data["query"]["pages"].values()))
    return page.get("extract", "")


def cut(p):
    p = re.sub(r"\s+", " ", p).strip()
    if len(p) <= MAX_CHARS:
        return p
    head = p[:MAX_CHARS]
    k = max(head.rfind(". "), head.rfind("! "), head.rfind("? "))
    return head[:k + 1] if k > MIN_CHARS else head


def articles():
    path = os.path.join(DATA, "articles.json")
    out = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for t in TITLES:
        if len(out) >= N_ARTICLES:
            break
        if t in out:
            continue
        try:
            text = extract(t)
        except Exception as e:
            print("%-18s FAILED %s" % (t, e), flush=True)
            time.sleep(PAUSE)
            continue
        paras = [cut(p) for p in text.split("\n") if len(p.strip()) >= MIN_CHARS]
        if len(paras) < MIN_PARAS:
            print("%-18s skip: %d paragraphs" % (t, len(paras)), flush=True)
        else:
            out[t] = paras[:MAX_PARAS]
            print("%-18s %2d paragraphs, %6d chars" % (t, len(out[t]), sum(len(p) for p in out[t])), flush=True)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(out, f, ensure_ascii=False, indent=1)
        time.sleep(PAUSE)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("kept", len(out), "articles,", sum(sum(len(p) for p in v) for v in out.values()), "characters")


def neutral():
    text = extract("Bread")
    paras = [re.sub(r"\s+", " ", p).strip() for p in text.split("\n")]
    body = " ".join(p for p in paras if len(p) >= MIN_CHARS)
    body = body[:11000]
    k = max(body.rfind(". "), body.rfind("! "), body.rfind("? "))
    body = body[:k + 1]
    with open(os.path.join(DATA, "neutral.txt"), "w", encoding="utf-8") as f:
        f.write(body + "\n")
    print("neutral: %d characters" % len(body))


def sources():
    general = json.load(open(os.path.join(DATA, "general.json"), encoding="utf-8"))
    out = {}
    for g in general:
        try:
            text = re.sub(r"\s+", " ", extract(g["source"]))
        except Exception as e:
            print("%-24s FAILED %s" % (g["source"], e), flush=True)
            time.sleep(PAUSE)
            continue
        needle = g["gold"].lower().replace(",", "")
        flat = text.lower().replace(",", "")
        k = flat.find(needle)
        window = text[max(0, k - 200):k + 400] if k >= 0 else text[:600]
        out[g["id"]] = {"source": g["source"], "gold": g["gold"], "found": k >= 0, "window": window}
        print("%-4s %-24s gold on the page: %s | %s" % (g["id"], g["source"], k >= 0, window[:110]), flush=True)
        time.sleep(PAUSE)
    with open(os.path.join(DATA, "general_sources.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("saved", len(out), "intros")


if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    {"articles": articles, "neutral": neutral, "sources": sources}[sys.argv[1]]()
