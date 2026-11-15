import gc
import json
import os
import sys
import time

import torch

from soul import lm
from soul.stream import Stream
import run as R

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = "google/gemma-4-12B"


def context_curve(bits, targets):
    model, tok = R.load_model(MODEL, bits)
    world = json.load(open(os.path.join(HERE, "data", "world.json"), encoding="utf-8"))
    text = " ".join(p for ps in world.values() for p in ps)
    out = []
    st = Stream(model, tok, seed=0, framing=None)
    torch.cuda.reset_peak_memory_stats()
    t0 = time.time()
    for target in targets:
        try:
            while st.n < target:
                st.perceive(text, channel="world")
            out.append(dict(bits=bits, tokens=st.n, peak_gib=round(torch.cuda.max_memory_allocated() / 2**30, 2),
                            reserved_gib=round(torch.cuda.memory_reserved() / 2**30, 2), seconds=round(time.time() - t0, 1)))
        except Exception as e:
            out.append(dict(bits=bits, tokens=target, error=(type(e).__name__ + ": " + str(e))[:160]))
            break
        print(json.dumps(out[-1]), flush=True)
    del st, model
    gc.collect()
    torch.cuda.empty_cache()
    return out


def logprobs(bits, ids_list):
    model, tok = R.load_model(MODEL, bits)
    res = []
    for ids in ids_list:
        x = torch.tensor([[lm.start_id(tok)] + ids], device=lm.device_of(model))
        with torch.no_grad(), lm.amp(model):
            lg = model(input_ids=x).logits[0, :-1].float()
        res.append(torch.log_softmax(lg, dim=-1).half().cpu())
    del model
    gc.collect()
    torch.cuda.empty_cache()
    return res


def quant_gap():
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(MODEL)
    world = json.load(open(os.path.join(HERE, "data", "world.json"), encoding="utf-8"))
    texts = [" ".join(ps) for ps in world.values()][:4]
    ids_list = [lm.encode(tok, t, plain=True)[:600] for t in texts]
    lp8 = logprobs(8, ids_list)
    lp4 = logprobs(4, ids_list)
    rows = []
    for ids, a, b in zip(ids_list, lp8, lp4):
        tgt = torch.tensor(ids)
        a, b = a.float(), b.float()
        idx = torch.arange(len(ids))
        nll8 = float(-a[idx, tgt].mean())
        nll4 = float(-b[idx, tgt].mean())
        kl = float((a.exp() * (a - b)).sum(-1).mean())
        agree = float((a.argmax(-1) == b.argmax(-1)).float().mean())
        rows.append(dict(tokens=len(ids), nll_8bit=round(nll8, 4), nll_4bit=round(nll4, 4), kl_8bit_to_4bit=round(kl, 4), top1_agree=round(agree, 3)))
        print(json.dumps(rows[-1]), flush=True)
    return rows


def main():
    mode = sys.argv[1]
    res = {}
    if mode in ("all", "quant"):
        res["quant_gap"] = quant_gap()
    if mode in ("all", "context"):
        res["context_4bit"] = context_curve(4, [16384, 65536, 131072, 262144])
        res["context_8bit"] = context_curve(8, [65536, 131072, 262144])
    json.dump(res, open(os.path.join(HERE, "out", "ctxquant_%s.json" % mode), "w"), indent=1)


if __name__ == "__main__":
    main()
