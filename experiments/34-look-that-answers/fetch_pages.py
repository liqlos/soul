"""Task 34: fetch the pages the answering layer looks up, once, with pauses, into data/.

    python3 fetch_pages.py links   # the titles linked from the 40 articles of task 39 (one request each)
    python3 fetch_pages.py pages   # the text of 300 of those titles, the first 1500 characters each

The 40 articles themselves are already in `data/articles.json` (copied from task 39); the layer answers a look
from that file first and only then from `data/pages.json`, so that the titles linked from the lived articles
are among the pages it can find. Every request is repeated on HTTP 429 with a growing pause.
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
PAUSE = 2
N_PAGES = 300
MAX_CHARS = 1500


def get(params, timeout=40, tries=6):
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


def links():
    articles = json.load(open(os.path.join(DATA, "articles.json"), encoding="utf-8"))
    path = os.path.join(DATA, "links.json")
    out = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for t in articles:
        if t in out:
            continue
        try:
            data = get({"action": "query", "prop": "links", "plnamespace": 0, "pllimit": "max", "titles": t})
            page = next(iter(data["query"]["pages"].values()))
            out[t] = sorted({x["title"] for x in page.get("links", [])})
        except Exception as e:
            print("%-16s FAILED %s" % (t, e), flush=True)
            out[t] = []
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print("%-16s %3d links" % (t, len(out[t])), flush=True)
        time.sleep(PAUSE)


def lived_titles(articles):
    """The five lived articles per seed, exactly as the day of task 39 picks them."""
    import random
    titles = list(articles)
    return {seed: random.Random(seed).sample(titles, 10)[:5] for seed in (0, 1, 2)}


def pages():
    articles = json.load(open(os.path.join(DATA, "articles.json"), encoding="utf-8"))
    linked = json.load(open(os.path.join(DATA, "links.json"), encoding="utf-8"))
    lived = lived_titles(articles)
    path = os.path.join(DATA, "pages.json")
    out = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    order = []
    for seed, titles in lived.items():
        for t in titles:
            for x in linked.get(t, []):
                if x not in articles and x not in order:
                    order.append(x)
    for t in articles:
        for x in linked.get(t, []):
            if x not in articles and x not in order:
                order.append(x)
    print("%d candidate titles, %d already fetched" % (len(order), len(out)), flush=True)
    for t in order:
        if len(out) >= N_PAGES:
            break
        if t in out:
            continue
        try:
            data = get({"action": "query", "prop": "extracts", "explaintext": 1, "exintro": 1,
                        "exsentences": 12, "titles": t})
            page = next(iter(data["query"]["pages"].values()))
            text = re.sub(r"\s+", " ", page.get("extract", "")).strip()
        except Exception as e:
            print("%-30s FAILED %s" % (t, e), flush=True)
            time.sleep(PAUSE)
            continue
        if len(text) < 200:
            print("%-30s skip: %d chars" % (t, len(text)), flush=True)
        else:
            out[t] = text[:MAX_CHARS]
            with open(path, "w", encoding="utf-8") as f:
                json.dump(out, f, ensure_ascii=False, indent=1)
            print("%-30s %5d chars" % (t, len(out[t])), flush=True)
        time.sleep(PAUSE)
    print("kept", len(out), "pages")


if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    {"links": links, "pages": pages}[sys.argv[1]]()
