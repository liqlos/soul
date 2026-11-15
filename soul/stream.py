"""The stream: one endless sequence of tokens with two writers (docs/03, sections 4.3-4.5).

The mind writes a token (a thought or an action) or the world writes it (a perception). The context is
only ever appended to and the attention cache lives for the whole run: nothing is re-read or rebuilt.
For every token the observer's log keeps who wrote it and how surprising it was to the weights.
"""
import copy
import json

import torch

from . import lm

CHUNK = 256


class ContextFull(Exception):
    """The working memory has reached its limit: time to sleep."""


class Stream:
    def __init__(self, model, tok, log_path=None, seed=0, temperature=1.0, limit=None, framing="chatml", self_channel="self"):
        """limit: maximum number of tokens (None: no limit). framing="chatml": each writer's turn is wrapped
        in service tokens, "<|im_start|>CHANNEL\n ... <|im_end|>\n" (temporary scaffolding, section 4.3);
        framing=None: bare text. The mind can never write the service tokens itself (lm.marker_ids)."""
        self.model, self.tok = model, tok
        self.temperature, self.limit, self.framing, self.self_channel = temperature, limit, framing, self_channel
        self.banned = lm.marker_ids(tok)
        dev = lm.device_of(model)
        self.gen = torch.Generator(device=dev if dev.type == "cuda" else "cpu").manual_seed(seed)
        self.ids, self.writers, self.surprise = [], [], []
        self.past, self._next, self._open = None, None, False
        self._log = open(log_path, "a", encoding="utf-8") if log_path else None
        self._write([lm.start_id(tok)], ["start"])

    # ------------------------------------------------------------------ state
    @property
    def n(self):
        return len(self.ids)

    def text(self, last=None):
        return self.tok.decode(self.ids if last is None else self.ids[-last:])

    def mean_surprise(self, writer=None, last=None):
        """Mean surprise over the last tokens ("self": own tokens; a channel name; None: all)."""
        rows = list(zip(self.writers, self.surprise))
        if last is not None:
            rows = rows[-last:]
        vals = [s for w, s in rows if s is not None and (writer is None or w == writer)]
        return sum(vals) / len(vals) if vals else None

    def close(self):
        if self._log:
            self._log.close()
            self._log = None

    # ------------------------------------------------------------------ the two writers
    def _perceive_parts(self, text, channel):
        body = lm.encode(self.tok, text, plain=True)
        if self.framing == "chatml":
            lead = "<|im_end|>\n" if self._open else ("\n" if self.n == 1 else "")
            pre = lm.encode(self.tok, lead + "<|im_start|>" + channel + "\n")
            post = lm.encode(self.tok, "<|im_end|>\n")
            return pre, body, post
        return [], body, []

    def perceive(self, text, channel="world"):
        """The world writes: the tokens enter exactly as they came. Returns their surprise, token by token."""
        pre, body, post = self._perceive_parts(text, channel)
        ids = pre + body + post
        writers = ["frame"] * len(pre) + [channel] * len(body) + ["frame"] * len(post)
        got = self._write(ids, writers)
        if self.framing == "chatml":
            self._open = False
        return got[len(pre):len(pre) + len(body)]

    @torch.no_grad()
    def peek_surprise(self, text, channel="world"):
        """Surprise that perceive(text, channel) would return right now, without modifying the stream."""
        pre, body, _ = self._perceive_parts(text, channel)
        if not body:
            return []
        ids = pre + body
        saved_layers = [(i, True, lyr.get_seq_length()) if getattr(lyr, "is_croppable", False)
                        else (i, False, copy.deepcopy(lyr))
                        for i, lyr in enumerate(self.past.layers)] if self.past is not None else []
        saved_next = None if self._next is None else self._next.clone()
        try:
            got = self._score_forward(ids)
            return got[len(pre):]
        finally:
            for i, croppable, val in saved_layers:
                cur = self.past.layers[i]
                if croppable and cur.get_seq_length() > val:
                    cur.crop(val - cur.get_seq_length())
                elif not croppable:
                    self.past.layers[i] = val
            self._next = saved_next

    @torch.no_grad()
    def think(self, n, temperature=None):
        """The mind writes n tokens. Returns the new text.

        The logged surprise of an own token is measured against the untouched prediction of the weights
        (temperature 1, nothing banned), so it is comparable with the surprise of what the world writes."""
        if n <= 0:
            return ""
        T = self.temperature if temperature is None else temperature
        hdr = []
        if self.framing == "chatml" and not self._open:
            lead = "\n" if self.n == 1 else ""
            hdr = lm.encode(self.tok, lead + "<|im_start|>" + self.self_channel + "\n")
        self._room(len(hdr) + n)
        if hdr:
            self._write(hdr, ["frame"] * len(hdr))
            self._open = True
        first = self.n
        for _ in range(n):
            logits = self._next
            lp = torch.log_softmax(logits, dim=-1)
            z = logits.clone()
            z[self.banned] = float("-inf")
            if T > 0:
                probs = torch.softmax(z / T, dim=-1)
                if self.gen.device.type != probs.device.type:
                    probs = probs.to(self.gen.device)
                tid = int(torch.multinomial(probs, 1, generator=self.gen))
            else:
                tid = int(torch.argmax(z))
            s = float(-lp[tid])
            self._next = self._feed([tid])[-1]
            self._record([tid], ["self"], [s])
        return self.tok.decode(self.ids[first:])

    # ------------------------------------------------------------------ saving a day
    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"ids": self.ids, "writers": self.writers, "surprise": self.surprise, "open": self._open}, f)

    @classmethod
    def restore(cls, model, tok, path, **kw):
        """Rebuild a stream from a saved file by feeding the same tokens again (nothing is logged twice)."""
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        log_path = kw.pop("log_path", None)
        s = cls(model, tok, log_path=None, **kw)
        if d["ids"][0] != s.ids[0]:
            raise ValueError("the saved stream starts with a different token")
        rest = d["ids"][1:]
        for i in range(0, len(rest), CHUNK):
            s._next = s._feed(rest[i:i + CHUNK])[-1]
        s.ids, s.writers, s.surprise = list(d["ids"]), list(d["writers"]), list(d["surprise"])
        s._open = bool(d.get("open", s.framing == "chatml" and bool(s.writers) and s.writers[-1] == "self"))
        s._log = open(log_path, "a", encoding="utf-8") if log_path else None
        return s

    # ------------------------------------------------------------------ internals
    def _room(self, k):
        if self.limit is not None and self.n + k > self.limit:
            raise ContextFull("%d + %d tokens exceed the limit of %d" % (self.n, k, self.limit))

    @torch.no_grad()
    def _feed(self, ids):
        x = torch.tensor([ids], device=lm.device_of(self.model))
        with lm.amp(self.model):
            out = self.model(input_ids=x, past_key_values=self.past, use_cache=True)
        self.past = out.past_key_values
        return out.logits[0].float()

    @torch.no_grad()
    def _score_forward(self, ids):
        values = []
        for i in range(0, len(ids), CHUNK):
            part = ids[i:i + CHUNK]
            prev = self._next
            logits = self._feed(part)
            pred = logits[:-1] if prev is None else torch.cat([prev[None], logits[:-1]])
            if pred.shape[0]:
                lp = torch.log_softmax(pred, dim=-1)
                tgt = torch.tensor(part[-pred.shape[0]:], device=lp.device)
                got = (-lp[torch.arange(len(tgt), device=lp.device), tgt]).cpu().tolist()
            else:
                got = []
            got = [None] * (len(part) - len(got)) + got
            self._next = logits[-1]
            values += got
        return values

    @torch.no_grad()
    def _write(self, ids, writers):
        if not ids:
            return []
        self._room(len(ids))
        if isinstance(writers, str):
            writers = [writers] * len(ids)
        values = []
        for i in range(0, len(ids), CHUNK):
            part = ids[i:i + CHUNK]
            wpart = writers[i:i + CHUNK]
            prev = self._next
            logits = self._feed(part)
            pred = logits[:-1] if prev is None else torch.cat([prev[None], logits[:-1]])
            if pred.shape[0]:
                lp = torch.log_softmax(pred, dim=-1)
                tgt = torch.tensor(part[-pred.shape[0]:], device=lp.device)
                got = (-lp[torch.arange(len(tgt), device=lp.device), tgt]).cpu().tolist()
            else:
                got = []
            got = [None] * (len(part) - len(got)) + got        # the very first token has no prediction
            self._next = logits[-1]
            self._record(part, wpart, got)
            values += got
        return values

    def _record(self, ids, writers, values):
        for tid, w, s in zip(ids, writers, values):
            if self._log:
                self._log.write(json.dumps({"i": len(self.ids), "w": w, "id": tid,
                                            "t": self.tok.decode([tid]), "s": None if s is None else round(s, 4)},
                                           ensure_ascii=False) + "\n")
            self.ids.append(tid)
            self.writers.append(w)
            self.surprise.append(s)
        if self._log:
            self._log.flush()
