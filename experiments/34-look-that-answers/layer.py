"""The answering layer of task 34 (in the experiment folder, not in `soul/`).

The mind writes its own tokens; when a line it has just finished is exactly `@look <title>`, the layer answers
for the world: the title is looked up among the articles of `data/articles.json` and the pages of
`data/pages.json`, and if it is not there, one GET to `https://en.wikipedia.org/wiki/<title>` with a two-second
timeout is made; if that fails, the fixed line `no such page`. The answer is the first 1500 characters of the
page, written into the stream as the world's text. Nothing else is read out of the stream and no other site is
fetched.
"""
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

LINE = re.compile(r"^[ \t]*@look[ \t]+(\S[^\n]{0,200})$")
REFUSAL = "no such page"
UA = {"User-Agent": "soul-research/0.1 (homelab experiment; contact liqlos)"}
MAX_CHARS = 1500


def find_line(text):
    """The title of a finished line of the mind, or None if that line is not a well-formed look."""
    m = LINE.match(text.rstrip("\r"))
    return m.group(1).strip() if m else None


class Layer:
    def __init__(self, data_dir, network=True, timeout=2):
        self.pages = {}
        for name in ("articles.json", "pages.json"):
            path = os.path.join(data_dir, name)
            if not os.path.exists(path):
                continue
            for title, body in json.load(open(path, encoding="utf-8")).items():
                text = body if isinstance(body, str) else " ".join(body)
                self.pages.setdefault(title.lower(), text)
        self.network, self.timeout = network, timeout
        self.log = []

    def answer(self, title):
        """(text, source) for a title: 'data', 'net' or 'refusal'."""
        key = title.strip().lower()
        if key in self.pages:
            self.log.append(dict(title=title, source="data"))
            return self.pages[key][:MAX_CHARS], "data"
        if self.network:
            text = self._fetch(title)
            if text:
                self.pages[key] = text
                self.log.append(dict(title=title, source="net"))
                return text[:MAX_CHARS], "net"
        self.log.append(dict(title=title, source="refusal"))
        return REFUSAL, "refusal"

    def _fetch(self, title):
        url = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"))
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                html = r.read().decode("utf-8", "replace")
        except (urllib.error.URLError, OSError, ValueError):
            return ""
        body = html
        k = body.find('id="mw-content-text"')
        if k > 0:
            end = body.find(">", k)
            body = body[end + 1:] if end > 0 else body[k:]
        for marker in ('id="catlinks"', 'class="printfooter"', 'id="mw-navigation"', "<footer"):
            j = body.find(marker)
            if j > 0:
                body = body[:j]
        text = re.sub(r"(?is)<(script|style|sup|table|figure)[^>]*>.*?</\1>", " ", body)
        text = re.sub(r"(?s)<[^>]+>", " ", text)
        text = re.sub(r"&#\d+;|&[a-z]+;", " ", text)
        return re.sub(r"\s+", " ", text).strip()
