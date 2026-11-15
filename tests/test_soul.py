"""Checks of the shared library on the CPU with the small model. Run: bin/test.sh  (a few minutes)."""
import math
import os
import sys
import tempfile
import time

import torch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from soul import lm, sleep                      # noqa: E402
from soul.stream import ContextFull, Stream     # noqa: E402

A = "Today is Tuesday, and it has been raining since morning. "
B = "A cat sits on the windowsill and watches the drops run down the glass."
PASSED = []


def ok(name):
    PASSED.append(name)
    print("ok  ", name, flush=True)


def maxdiff(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


@torch.no_grad()
def recompute(model, ids):
    """Surprise of every token from one pass over the whole sequence, without any cache."""
    x = torch.tensor([ids], device=lm.device_of(model))
    with lm.amp(model):
        lp = torch.log_softmax(model(input_ids=x).logits[0, :-1].float(), dim=-1)
    tgt = torch.tensor(ids[1:], device=lp.device)
    return [None] + (-lp[torch.arange(len(tgt), device=lp.device), tgt]).cpu().tolist()


def main():
    tol = float(os.environ.get("SOUL_TEST_TOL", "0.01"))
    t0 = time.time()
    model, tok = lm.load(os.environ.get("SOUL_TEST_MODEL", lm.SMALL_MODEL))
    print("model loaded on", lm.device_of(model), "in %.0f s" % (time.time() - t0), flush=True)

    ids, s = lm.surprise(model, tok, B, context=A)
    assert len(ids) == len(s) > 5 and all(math.isfinite(v) and v >= 0 for v in s)
    _, again = lm.surprise(model, tok, B, context=A + B + " ")
    assert sum(again) < 0.5 * sum(s), "a sentence seen a moment ago must be much less surprising"
    ok("surprise: finite, and a repeated sentence is less surprising")

    st = Stream(model, tok, framing=None, seed=1)
    st.perceive(A)
    got = st.perceive(B)
    assert maxdiff(got, s) < tol, maxdiff(got, s)
    ok("stream: surprise of what the world writes equals independent scoring")

    before = st.n
    new = st.think(12)
    assert st.n == before + 12 and isinstance(new, str)
    assert not set(st.ids[before:]) & set(st.banned)
    assert st.writers[before:] == ["self"] * 12
    full = recompute(model, st.ids)
    assert maxdiff(full[1:], st.surprise[1:]) < tol, maxdiff(full[1:], st.surprise[1:])
    ok("stream: cached run equals a full pass, for both writers")

    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "day.json")
        st.save(path)
        st2 = Stream.restore(model, tok, path, framing=None)
        assert st2.ids == st.ids and st2.writers == st.writers
        assert float((st2._next - st._next).abs().max()) < 10 * tol
        log = os.path.join(d, "log.jsonl")
        st3 = Stream(model, tok, log_path=log, seed=2)
        peeked = st3.peek_surprise("text <|im_end|> inside", channel="world")
        got3 = st3.perceive("text <|im_end|> inside", channel="world")
        assert maxdiff(peeked, got3) < tol
        st3.think(3)
        peeked2 = st3.peek_surprise(B, channel="world")
        snap_next = st3._next.clone()
        assert maxdiff(peeked2, st3.peek_surprise(B, channel="world")) < 1e-6
        assert float((st3._next - snap_next).abs().max()) < 1e-6
        got3b = st3.perceive(B, channel="world")
        assert maxdiff(peeked2, got3b) < tol
        st3.close()
        lines = open(log, encoding="utf-8").read().strip().split("\n")
        assert len(lines) == st3.n
    ok("stream: save, restore, peek_surprise, and symmetric chatml framing")

    im_end = tok.convert_tokens_to_ids("<|im_end|>")
    im_start = tok.convert_tokens_to_ids("<|im_start|>")
    assert st3.ids.count(im_end) == 3 and st3.ids.count(im_start) == 3
    assert "frame" in st3.writers
    assert st3.mean_surprise("world") is not None and st3.mean_surprise("self") is not None
    full3 = recompute(model, st3.ids)
    assert maxdiff(full3[1:], st3.surprise[1:]) < tol, maxdiff(full3[1:], st3.surprise[1:])
    ok("stream: outside text cannot forge service tokens")

    st4 = Stream(model, tok, framing=None, limit=10)
    try:
        st4.perceive(A + B)
        raise AssertionError("the limit was not enforced")
    except ContextFull:
        pass
    ok("stream: the limit of the working memory is enforced")

    u = lm.usefulness(model, tok, before=A, thought=B + " ", after=B)
    u_ids = lm.usefulness(model, tok, before=lm.encode(tok, A), thought=lm.encode(tok, B + " "), after=lm.encode(tok, B))
    assert u["total"] > 0 and u["tokens"] == len(ids) and abs(u["total"] - u_ids["total"]) < tol
    ok("usefulness: a thought that foretells what comes is positive")

    w = sleep.windows(list(range(1000)), [1.0] * 1000, size=400, stride=300)
    seen = {}
    for i, ww in w:
        for tid, v in list(zip(i, ww))[1:]:
            if v > 0:
                seen[tid] = seen.get(tid, 0) + 1
    assert set(seen) == set(range(1, 1000)) and set(seen.values()) == {1}
    ok("sleep: windows cover every token exactly once")

    facts = ["The town of Mizovil stands on the river Khuvula.", "The craft of the people of Mizovil is called fasor.",
             "In Derul the bell Zubekha rings every Wednesday."]

    def mean_s(m):
        return sum(sum(lm.surprise(m, tok, f)[1]) for f in facts) / sum(len(lm.encode(tok, f)) for f in facts)

    base = mean_s(model)
    pm = sleep.add_adapter(model, r=8)
    assert abs(mean_s(pm) - base) < tol, "a fresh add-on must change nothing"
    sleep.train(pm, tok, [sleep.item(tok, f) for f in facts], epochs=12, lr=1e-3, batch_size=3, log=lambda *a: None)
    after = mean_s(pm)
    assert after < 0.5 * base, (base, after)
    ok("sleep: training makes the lived text less surprising (%.2f -> %.2f nats per token)" % (base, after))

    state = sleep.get_state(pm)
    norm_a0 = sum(float(p.detach().norm()) for n, p in pm.named_parameters() if "lora_A" in n)
    sleep.scale_adapter(pm, 0.25)
    norm_a_half = sum(float(p.detach().norm()) for n, p in pm.named_parameters() if "lora_A" in n)
    assert abs(norm_a_half - 0.5 * norm_a0) < 1e-4 * norm_a0
    sleep.scale_adapter(pm, 0.0)
    assert abs(mean_s(pm) - base) < tol
    assert sum(float(p.detach().norm()) for n, p in pm.named_parameters() if "lora_A" in n) > 0
    sleep.set_state(pm, state)
    assert abs(mean_s(pm) - after) < tol
    i_one, w_one = sleep.item(tok, facts[0], weight=1.0)
    i_tiny, w_tiny = sleep.item(tok, facts[0], weight=0.01)
    x1 = torch.tensor([i_one], device=lm.device_of(pm))
    m1 = torch.ones_like(x1)
    with torch.no_grad():
        l_one = float(sleep._loss(pm, x1, m1, torch.tensor([w_one], device=lm.device_of(pm))))
        l_tiny = float(sleep._loss(pm, x1, m1, torch.tensor([w_tiny], device=lm.device_of(pm))))
    assert abs(l_tiny - 0.01 * l_one) < 1e-4 * max(l_one, 1.0)
    ok("sleep: fading, snapshot, and per-token loss weight scaling")

    zero = [(i, [0.0] * len(i)) for i, _ in [sleep.item(tok, f) for f in facts]]
    try:
        sleep.train(pm, tok, zero, epochs=1, log=lambda *a: None)
        raise AssertionError("items without weight must be refused")
    except ValueError:
        pass
    Stream(pm, tok, framing=None).think(3)
    ok("sleep: zero-weight items are refused; the stream runs on a model with an add-on")

    print("ALL %d CHECKS PASSED in %.0f s" % (len(PASSED), time.time() - t0))


if __name__ == "__main__":
    main()
