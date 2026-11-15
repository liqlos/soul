import argparse
import gc
import json
import os
import random
import re
import sys
import time

import torch

from soul import lm, sleep
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
DAY = 1
EPOCHS = 8
SEEDS = [0, 1, 2]
GEN_TOKENS = 48
GOLD_CHARS = 80
FREE_TOKENS = 80
CONDITIONS = ["no_night", "stream", "cards", "stream_retellings", "stream_hidden"]


def norm(s):
    return re.sub(r"\s+", " ", s.lower().replace("ё", "е")).strip()


def load_data():
    facts = json.load(open(os.path.join(DATA, "facts.json"), encoding="utf-8"))
    control = json.load(open(os.path.join(DATA, "control.json"), encoding="utf-8"))
    neutral = open(os.path.join(DATA, "neutral.txt"), encoding="utf-8").read()
    lived = [f for f in facts if f["day"] == DAY]
    unlived = [f for f in facts if f["day"] != DAY]
    return lived, unlived, control, neutral


def cards_item(tok, q, a):
    ids = lm.encode(tok, q + "\n" + a + "\n")
    nq = len(lm.encode(tok, q + "\n"))
    w = [0.0] * min(nq, len(ids)) + [1.0] * max(len(ids) - nq, 0)
    return [lm.start_id(tok)] + ids, [0.0] + w


def hide_half(rnd, text, share=0.5):
    return " ".join(w if rnd.random() >= share else "…" for w in text.split(" "))


def retell(model, tok, text, seed, n=60):
    st = Stream(model, tok, seed=seed, temperature=0.8, framing=None)
    st.perceive(text, channel="world")
    out = st.think(n)
    st.close()
    return out.strip()


def build_items(tok, name, lived, model=None, seed=0):
    rnd = random.Random(700 + seed)
    items = []
    for f in lived:
        if name == "cards":
            for q, a in f["train_qa"]:
                items.append(cards_item(tok, q, a))
        elif name == "stream":
            items.append(sleep.item(tok, f["diary"], plain=True))
        elif name == "stream_retellings":
            items.append(sleep.item(tok, f["diary"], plain=True))
            items.append(sleep.item(tok, retell(model, tok, f["diary"], seed), plain=True))
        elif name == "no_night":
            continue
        elif name == "stream_hidden":
            items.append(sleep.item(tok, hide_half(rnd, f["diary"]), plain=True))
        else:
            raise ValueError(name)
    return items


@torch.no_grad()
def answer(model, tok, questions, batch=8, max_new=GEN_TOKENS, cue="Ответ: "):
    tok.padding_side = "left"
    outs = []
    for s in range(0, len(questions), batch):
        part = [q + "\n" + cue for q in questions[s:s + batch]]
        enc = tok(part, return_tensors="pt", padding=True, add_special_tokens=False).to(lm.device_of(model))
        with lm.amp(model):
            g = model.generate(**enc, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.pad_token_id)
        for j in range(len(part)):
            outs.append(tok.decode(g[j][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip())
    return outs


def judge(outs, golds):
    hits, refusals = [], []
    for o, g in zip(outs, golds):
        head = norm(o)[:GOLD_CHARS]
        hits.append(int(norm(g) in head))
        refusals.append(int(bool(re.search(r"не (?:могу|знаю)|нет информации|не указано|не сказано|"
                                           r"языковая модель|не имею собственного|неизвестно|"
                                           r"i don't know|cannot", head))))
    return hits, refusals


@torch.no_grad()
def continuation(model, tok, lived):
    prompts = [f["diary"][:len(f["diary"]) // 2] for f in lived]
    outs = answer(model, tok, prompts, max_new=24)
    return [int(norm(f["gold"]) in norm(o)) for f, o in zip(lived, outs)]


def free_thoughts(model, tok, seed, n=FREE_TOKENS):
    st = Stream(model, tok, seed=seed, temperature=0.9, framing=None)
    got = st.think(n)
    st.close()
    return got


def repeat_share(text, k=8):
    ws = re.findall(r"\w+", norm(text))
    if len(ws) < 2 * k:
        return 0.0
    sh = [tuple(ws[i:i + k]) for i in range(len(ws) - k + 1)]
    return 1 - len(set(sh)) / len(sh)


def nll(model, tok, text):
    return float(torch.tensor(lm.surprise(model, tok, text, plain=True)[1]).mean())


def run_condition(model, tok, name, seed, lived, unlived, control, neutral, base_ppl, epochs):
    t0 = time.time()
    items = build_items(tok, name, lived, model, seed)
    n_tokens = sum(len(i) for i, _ in items)
    history = []
    if items:
        history = sleep.train(model, tok, items, epochs=epochs, lr=2e-4, batch_size=8, seed=seed, log=lambda *a: None)
    score_after = nll(model, tok, neutral)
    lived_q = [f["eval_q"][0] for f in lived]
    lived_g = [f["gold"] for f in lived]
    unlived_q = [f["eval_q"][0] for f in unlived]
    unlived_g = [f["gold"] for f in unlived]
    out_lived = answer(model, tok, lived_q)
    out_unlived = answer(model, tok, unlived_q)
    out_control = answer(model, tok, [c["q"] for c in control])
    h_lived, r_lived = judge(out_lived, lived_g)
    h_unlived, r_unlived = judge(out_unlived, unlived_g)
    h_control, _ = judge(out_control, [c["golds"][0] for c in control])
    cont = continuation(model, tok, lived)
    thoughts = [free_thoughts(model, tok, seed + i) for i in range(3)]
    res = dict(condition=name, seed=seed, items=len(items), train_tokens=n_tokens,
               loss_history=[round(x, 3) for x in history],
               perplexity_before=round(base_ppl, 3), perplexity_after=round(score_after, 3),
               recall_lived=round(sum(h_lived) / len(h_lived), 3),
               refusals_lived=round(sum(r_lived) / len(r_lived), 3),
               recall_unlived=round(sum(h_unlived) / len(h_unlived), 3),
               confident_unlived=round(1 - sum(r_unlived) / len(r_unlived), 3),
               control=round(sum(h_control) / len(h_control), 3),
               continuation=round(sum(cont) / max(len(cont), 1), 3),
               thoughts_chars=round(sum(len(t) for t in thoughts) / len(thoughts), 1),
               thoughts_repeat=round(sum(repeat_share(t) for t in thoughts) / len(thoughts), 3),
               seconds=round(time.time() - t0, 1))
    return res, dict(condition=name, seed=seed, lived=list(zip(lived_q, lived_g, out_lived)),
                     unlived=list(zip(unlived_q[:10], unlived_g[:10], out_unlived[:10])),
                     control=list(zip([c["q"] for c in control], [c["golds"][0] for c in control], out_control)),
                     thoughts=thoughts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--seeds", default="")
    args = ap.parse_args()
    small = args.small
    epochs = 1 if small else EPOCHS
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    lived, unlived, control, neutral = load_data()
    if small:
        lived, unlived, control = lived[:3], unlived[:3], control[:5]
    names = args.only.split(",") if args.only else CONDITIONS
    out_path = os.path.join(HERE, "out", "results_small.json" if small else "results_gemma12.json")
    results = {"task": "07", "model": model_id, "small": small, "day": DAY, "epochs": epochs, "seeds": seeds,
               "gen_tokens": GEN_TOKENS, "gold_chars": GOLD_CHARS, "lived": len(lived), "unlived": len(unlived),
               "started": time.strftime("%Y-%m-%d %H:%M"), "rows": [], "samples": []}
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    for name in names:
        for seed in seeds:
            model, tok = lm.load(model_id)
            base_ppl = nll(model, tok, neutral)
            if name != "no_night":
                model = sleep.add_adapter(model, r=16, alpha=32)
            res, samp = run_condition(model, tok, name, seed, lived, unlived, control, neutral, base_ppl, epochs)
            results["rows"] = [r for r in results["rows"] if (r["condition"], r["seed"]) != (name, seed)] + [res]
            results["samples"] = [s for s in results["samples"] if (s["condition"], s["seed"]) != (name, seed)] + [samp]
            print("%-18s s%d  recall_lived=%.3f (refusals %.2f) confident_unlived=%.3f recall_unlived=%.3f control=%.3f cont=%.3f ppl %.2f->%.2f thoughts %sch/%s  %ss" % (
                name, seed, res["recall_lived"], res["refusals_lived"], res["confident_unlived"], res["recall_unlived"],
                res["control"], res["continuation"], res["perplexity_before"], res["perplexity_after"],
                res["thoughts_chars"], res["thoughts_repeat"], res["seconds"]), flush=True)
            json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
            del model
            gc.collect()
            torch.cuda.empty_cache()
    print("done", flush=True)


if __name__ == "__main__":
    main()
