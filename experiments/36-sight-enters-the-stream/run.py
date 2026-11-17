"""Task 36: does sight enter the stream (a measurement on the model: no training, no lived day).

Part A: for each of the 30 pictures, the two sentences of its article are scored after its own picture, after
another article's picture (chosen by the seed) and with no picture at all; the surprise of the text tokens only,
in nats per token. Answer: in how many of 30 the own picture gives a lower surprise than the wrong one, and the
mean difference, on three seeds of the wrong pairing. Sight enters the stream if it is at least 24 of 30 on
every seed.

Part B (only if part A passed): the shift an addition causes in the next-token distribution, as the KL divergence
in nats between the distribution after the context plus the addition and after the context alone, for four
additions: a new picture; the same picture when it is already in the context once (the reference is then the
context with one copy); a plain grey picture of the same size; the picture's text.

The picture goes in through `AutoProcessor.from_pretrained(lm.DEFAULT_MODEL)`: `text="<|image|>" + text`,
`images=[image]`, and `max_soft_tokens=70` (the smallest budget the plan asks for).
"""
import argparse
import json
import os
import random
import subprocess
import time

import torch
from PIL import Image
from transformers import AutoProcessor

from soul import lm

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
SEEDS = [0, 1, 2]
MAX_SOFT = 70
DECISION = 24


def text_ids(tok, text):
    return tok(text, add_special_tokens=False, split_special_tokens=True)["input_ids"]


@torch.no_grad()
def text_surprise(model, proc, tok, text, image=None):
    """Nats per token of the text, given the picture (or none). Returns (mean, per-token list, tokens)."""
    if image is None:
        enc = proc(text=text, return_tensors="pt")
    else:
        enc = proc(text="<|image|>" + text, images=[image], return_tensors="pt", max_soft_tokens=MAX_SOFT)
    ids = enc["input_ids"].to(lm.device_of(model))
    want = len(text_ids(tok, text))
    with lm.amp(model):
        out = model(**{k: v.to(lm.device_of(model)) for k, v in enc.items()})
    logits = out.logits[0, -want - 1:-1].float()
    lp = torch.log_softmax(logits, dim=-1)
    tgt = ids[0, -want:]
    nll = -lp[torch.arange(len(tgt), device=lp.device), tgt]
    return float(nll.mean()), nll.cpu().tolist(), int(len(tgt))


def kl_pair(model, proc, tok, text_with, image_with, text_ref, image_ref):
    def logp(text, image):
        if image is None:
            enc = proc(text=text, return_tensors="pt")
        else:
            enc = proc(text=text, images=[image], return_tensors="pt", max_soft_tokens=MAX_SOFT)
        with lm.amp(model):
            out = model(**{k: v.to(lm.device_of(model)) for k, v in enc.items()})
        return torch.log_softmax(out.logits[0, -1].float(), dim=-1)

    a = logp(text_with, image_with)
    b = logp(text_ref, image_ref)
    return float((a.exp() * (a - b)).sum())


def grey_like(image):
    w, h = image.size
    return Image.new("RGB", (w, h), (128, 128, 128))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--round", default="pilot")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--part", default="a", choices=["step0", "a", "b", "both"])
    args = ap.parse_args()
    small = args.small
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    pictures = json.load(open(os.path.join(DATA, "pictures.json"), encoding="utf-8"))
    titles = sorted(pictures)
    if small:
        titles = titles[:2]
    out_path = os.path.join(HERE, "out", "results_%s.json" % args.round)
    if os.path.exists(out_path):
        raise SystemExit("%s exists: every round writes its own file" % out_path)
    try:
        commit = subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    results = dict(task="36", model=model_id, small=small, round=args.round, part=args.part, seeds=seeds,
                   max_soft_tokens=MAX_SOFT, decision=DECISION, pictures=len(titles), commit=commit,
                   started=time.strftime("%Y-%m-%d %H:%M"), rows=[], part_b=[])
    model, tok = lm.load(model_id)
    proc = AutoProcessor.from_pretrained(model_id)
    images = {}
    for t in titles:
        img = Image.open(os.path.join(DATA, "pictures", pictures[t]["file"])).convert("RGB")
        if max(img.size) > 768:
            img.thumbnail((768, 768))
        images[t] = img

    step = None
    try:
        t0 = titles[0]
        enc = proc(text="<|image|>" + pictures[t0]["text"], images=[images[t0]], return_tensors="pt",
                   max_soft_tokens=MAX_SOFT)
        ids = enc["input_ids"][0].tolist()
        step = dict(title=t0, input_tokens=len(ids), text_tokens=len(text_ids(tok, pictures[t0]["text"])),
                    image_positions=len(ids) - len(text_ids(tok, pictures[t0]["text"])),
                    first_ids=ids[:8], runs=True)
        m, per, n = text_surprise(model, proc, tok, pictures[t0]["text"], images[t0])
        step["text_surprise"] = round(m, 4)
        print("step 0: %d tokens in, %d of them the text, the picture takes %d | surprise %.3f over %d tokens" % (
            step["input_tokens"], step["text_tokens"], step["image_positions"], m, n), flush=True)
    except Exception as e:
        step = dict(error="%s: %s" % (type(e).__name__, e), runs=False)
        print("step 0 FAILED: %s" % step["error"], flush=True)
    results["step0"] = step
    json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
    if not step.get("runs"):
        print("the model refuses a picture: the task is failed", flush=True)
        return
    if args.part == "step0":
        results["finished"] = time.strftime("%Y-%m-%d %H:%M")
        json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
        print("done", flush=True)
        return

    if args.part in ("a", "both"):
        for seed in seeds:
            rnd = random.Random(seed)
            rows = []
            t0 = time.time()
            for t in titles:
                others = [x for x in titles if x != t]
                wrong = rnd.choice(others)
                own_m, own_s, n = text_surprise(model, proc, tok, pictures[t]["text"], images[t])
                wrong_m, wrong_s, _ = text_surprise(model, proc, tok, pictures[t]["text"], images[wrong])
                none_m, none_s, _ = text_surprise(model, proc, tok, pictures[t]["text"], None)
                rows.append(dict(title=t, wrong=wrong, own=round(own_m, 4), wrong_surprise=round(wrong_m, 4),
                                 none=round(none_m, 4), own_wins=int(own_m < wrong_m),
                                 difference=round(wrong_m - own_m, 4), tokens=n))
            wins = sum(r["own_wins"] for r in rows)
            diffs = [r["difference"] for r in rows]
            row = dict(part="a", seed=seed, n=len(rows), own_lower=wins,
                       share=round(wins / len(rows), 3),
                       mean_difference=round(sum(diffs) / len(diffs), 4),
                       own_mean=round(sum(r["own"] for r in rows) / len(rows), 4),
                       wrong_mean=round(sum(r["wrong_surprise"] for r in rows) / len(rows), 4),
                       none_mean=round(sum(r["none"] for r in rows) / len(rows), 4),
                       rows=rows, seconds=round(time.time() - t0, 1))
            results["rows"].append(row)
            print("A seed %d: own picture lower in %d of %d (share %.3f), mean difference %+.4f | own %.3f, "
                  "wrong %.3f, none %.3f | %ss" % (seed, wins, len(rows), row["share"], row["mean_difference"],
                                                   row["own_mean"], row["wrong_mean"], row["none_mean"],
                                                   row["seconds"]), flush=True)
            json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
            torch.cuda.empty_cache()

    if args.part in ("b", "both") and results["rows"] and all(r["own_lower"] >= DECISION for r in results["rows"]):
        context = ("The market square of the town is paved with cobbles and has a fountain in the middle, "
                   "which the children use as a place to play on warm evenings.")
        for t in titles:
            grey = grey_like(images[t])
            new = kl_pair(model, proc, tok, context + "<|image|>", images[t], context, None)
            again = kl_pair(model, proc, tok, context + "<|image|><|image|>", [images[t], images[t]],
                            context + "<|image|>", images[t])
            grey_kl = kl_pair(model, proc, tok, context + "<|image|>", grey, context, None)
            text_kl = kl_pair(model, proc, tok, context + pictures[t]["text"], None, context, None)
            results["part_b"].append(dict(title=t, new=round(new, 4), repeated=round(again, 4),
                                          grey=round(grey_kl, 4), text=round(text_kl, 4)))
            print("B %-16s new %.3f, repeated %.3f, grey %.3f, text %.3f" % (
                t, new, again, grey_kl, text_kl), flush=True)
            json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
            torch.cuda.empty_cache()
        n = len(results["part_b"])
        results["part_b_mean"] = {k: round(sum(r[k] for r in results["part_b"]) / n, 4)
                                  for k in ("new", "repeated", "grey", "text")}
        print("B means:", results["part_b_mean"], flush=True)

    results["finished"] = time.strftime("%Y-%m-%d %H:%M")
    json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
