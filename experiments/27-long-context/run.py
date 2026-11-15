import argparse
import gc
import json
import os
import time

import torch

from soul import lm, sleep
from soul.stream import Stream

import chunked

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = "google/gemma-4-12B"
CTX_TARGETS = [32768, 65536, 131072, 262144]
PIECES = [2048, 4096, 8192]
BATCH = 1
RANK = 16


def gib():
    return round(torch.cuda.max_memory_allocated() / 2**30, 2)


def load(bits):
    return lm.load(MODEL, device="cuda", four_bit=(bits == 4)) if bits == 4 else _load8()


def _load8():
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    tok = AutoTokenizer.from_pretrained(MODEL)
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(
        MODEL, device_map={"": 0}, dtype=torch.bfloat16,
        quantization_config=BitsAndBytesConfig(load_in_8bit=True)).eval()
    for p in model.parameters():
        p.requires_grad_(False)
    return model, tok


def world_text():
    w = json.load(open(os.path.join(HERE, "data", "world.json"), encoding="utf-8"))
    return " ".join(p for ps in w.values() for p in ps)


def context_curve(model, tok, targets, tag):
    text = world_text()
    out = []
    for target in targets:
        gc.collect()
        torch.cuda.empty_cache()
        try:
            st = Stream(model, tok, seed=0, framing=None)
            torch.cuda.reset_peak_memory_stats()
            t0 = time.time()
            while st.n < target:
                st.perceive(text, channel="world")
            out.append(dict(tag=tag, tokens=st.n, peak_gib=gib(), seconds=round(time.time() - t0, 1)))
            del st
        except Exception as e:
            out.append(dict(tag=tag, tokens=target, error=(type(e).__name__ + ": " + str(e))[:160]))
            gc.collect()
            torch.cuda.empty_cache()
            break
        print(json.dumps(out[-1]), flush=True)
        gc.collect()
        torch.cuda.empty_cache()
    return out


def pieces_of(tok, text, size, n=1):
    ids = lm.encode(tok, text, plain=True)
    reps = (size * n) // max(len(ids), 1) + 2
    ids = ids * reps
    return [sleep.item(tok, tok.decode(ids[i * size:(i + 1) * size]), plain=True) for i in range(n)]


def train_cell(bits, size, mode, text, n_items=1, prefix_tokens=0):
    gc.collect()
    torch.cuda.empty_cache()
    row = dict(bits=bits, piece=size, mode=mode, items=n_items, prefix_tokens=prefix_tokens)
    try:
        model, tok = load(bits)
    except Exception as e:
        row["error"] = ("load: " + type(e).__name__ + ": " + str(e))[:200]
        return row
    try:
        if prefix_tokens:
            st = Stream(model, tok, seed=0, framing=None)
            while st.n < prefix_tokens:
                st.perceive(text, channel="world")
            ids = st.ids[-size * n_items:]
            items = [sleep.item(tok, tok.decode(ids[i * size:(i + 1) * size]), plain=True) for i in range(n_items)]
            row["context_peak_gib"] = gib()
            del st
            gc.collect()
            torch.cuda.empty_cache()
        else:
            items = pieces_of(tok, text, size, n_items)
        pm = sleep.add_adapter(model, r=RANK, alpha=32)
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
        t0 = time.time()
        if mode == "shared":
            hist = sleep.train(pm, tok, items, epochs=1, lr=2e-4, batch_size=BATCH, log=lambda s: None)
        else:
            hist = chunked.train_chunked(pm, tok, items, epochs=1, lr=2e-4, batch_size=BATCH, log=lambda s: None)
        row.update(peak_gib=gib(), seconds=round(time.time() - t0, 1), loss=round(hist[-1], 4), ok=True)
        del pm
    except Exception as e:
        row["error"] = (type(e).__name__ + ": " + str(e))[:200]
    del model
    gc.collect()
    torch.cuda.empty_cache()
    print(json.dumps(row), flush=True)
    return row


def check_loss(cpu=True):
    model_id = lm.SMALL_MODEL if cpu else MODEL
    model, tok = lm.load(model_id, device="cpu" if cpu else "cuda")
    pm = sleep.add_adapter(model, r=4, alpha=8)
    text = world_text()[:400]
    ids = [lm.start_id(tok)] + lm.encode(tok, text, plain=True)[:120]
    got = chunked.equivalence(pm, tok, ids)
    got["model"] = model_id
    got["same_loss"] = abs(got["shared"]["loss"] - got["chunked"]["loss"]) < 1e-4
    got["rel_grad_diff"] = round(abs(got["shared"]["grad_norm"] - got["chunked"]["grad_norm"]) / max(got["shared"]["grad_norm"], 1e-9), 6)
    print(json.dumps(got), flush=True)
    return got


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--bits", type=int, default=0)
    ap.add_argument("--context", action="store_true")
    ap.add_argument("--train", action="store_true")
    ap.add_argument("--day", action="store_true")
    ap.add_argument("--pieces", default="")
    ap.add_argument("--modes", default="shared,chunked")
    args = ap.parse_args()
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    res_path = os.path.join(HERE, "out", "results.json")
    res = json.load(open(res_path)) if os.path.exists(res_path) else {}
    if args.small:
        res["check_cpu"] = check_loss(cpu=True)
        json.dump(res, open(res_path, "w"), indent=1)
        return
    if not torch.cuda.is_available():
        raise SystemExit("no GPU")
    res["check_gpu"] = check_loss(cpu=False)
    bits_list = [args.bits] if args.bits else [4, 8]
    text = world_text()
    pieces = [int(x) for x in args.pieces.split(",")] if args.pieces else PIECES
    modes = args.modes.split(",")
    if args.context:
        for bits in bits_list:
            model, tok = load(bits)
            res.setdefault("context", [])
            res["context"] += context_curve(model, tok, CTX_TARGETS, "%dbit" % bits)
            del model
            gc.collect()
            torch.cuda.empty_cache()
    if args.train:
        res.setdefault("train", [])
        for bits in bits_list:
            for size in pieces:
                for mode in modes:
                    res["train"].append(train_cell(bits, size, mode, text))
                    json.dump(res, open(res_path, "w"), indent=1)
    if args.day:
        res.setdefault("day", [])
        for bits in bits_list:
            for mode in modes:
                res["day"].append(train_cell(bits, 2048, mode, text, n_items=4, prefix_tokens=32768))
                json.dump(res, open(res_path, "w"), indent=1)
    json.dump(res, open(res_path, "w"), indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
