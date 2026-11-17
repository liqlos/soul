"""Task 36: fetch the pictures once, with pauses, into data/ (pictures as files of at most 768 pixels).

    python3 fetch_pictures.py

One request to the API gives both the lead picture and the two sentences of the article:
`action=query&prop=pageimages|extracts&piprop=thumbnail|name&pithumbsize=768&exintro=1&explaintext=1&exsentences=2`.
Titles that return no `thumbnail.source` are skipped (the plan names this case). The candidates are the 40
articles of task 39, which are on unrelated subjects; the first 30 that have a lead picture are kept.
"""
import json
import os
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
API = "https://en.wikipedia.org/w/api.php"
UA = {"User-Agent": "soul-research/0.1 (homelab experiment; contact liqlos)"}
PAUSE = 2
N = 30
MAX_PX = 768

TITLES = [
    "Volcano", "Silk", "Coffee", "Bee", "Glacier", "Coral reef", "Printing press", "Sailing",
    "Compass", "Cotton", "Tea", "Rice", "Bamboo", "Penguin", "Octopus", "Tornado", "Earthquake",
    "Desert", "Rainforest", "Wine", "Honey", "Bridge", "Canal", "Windmill", "Pottery", "Glass",
    "Paper", "Ink", "Rope", "Sail", "Anchor", "Map", "Clock", "Telescope", "Microscope", "Cheese",
    "Chocolate", "Salt", "Sugar", "Rubber",
]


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


def slug(title):
    return "".join(c if c.isalnum() else "_" for c in title).strip("_").lower()


def main():
    path = os.path.join(DATA, "pictures.json")
    out = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    for title in TITLES:
        if len(out) >= N:
            break
        if title in out:
            continue
        try:
            data = get({"action": "query", "prop": "pageimages|extracts", "piprop": "thumbnail|name",
                        "pithumbsize": MAX_PX, "exintro": 1, "explaintext": 1, "exsentences": 2,
                        "titles": title})
            page = next(iter(data["query"]["pages"].values()))
        except Exception as e:
            print("%-16s FAILED %s" % (title, e), flush=True)
            time.sleep(PAUSE)
            continue
        thumb = (page.get("thumbnail") or {}).get("source")
        text = " ".join((page.get("extract") or "").split())
        if not thumb or not text:
            print("%-16s skip: picture %s, text %d chars" % (title, bool(thumb), len(text)), flush=True)
            time.sleep(PAUSE)
            continue
        name = slug(title) + ".jpg"
        try:
            req = urllib.request.Request(thumb, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                blob = r.read()
            with open(os.path.join(DATA, "pictures", name), "wb") as f:
                f.write(blob)
        except Exception as e:
            print("%-16s FAILED picture %s" % (title, e), flush=True)
            time.sleep(PAUSE)
            continue
        out[title] = {"file": name, "text": text, "source": thumb}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print("%-16s %5d bytes, %3d chars | %s" % (title, len(blob), len(text), text[:70]), flush=True)
        time.sleep(PAUSE)
    print("kept", len(out), "pictures")


if __name__ == "__main__":
    os.makedirs(os.path.join(DATA, "pictures"), exist_ok=True)
    main()
