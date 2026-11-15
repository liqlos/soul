"""Task 07: what to teach — the raw stream of the day, the cards of E1, the stream with its own retellings,
the stream with part of its context hidden.

The plan: docs/05-plan.md, task 7; the data of sketches/sleep. Training goes through the shared soul.sleep.
Recall is measured with no context in the prompt, as in E1. See the log entry "Task 7".
"""
import gc
import json
import os
import re
import sys
import time

import torch

from soul import lm, sleep
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "sketches", "sleep", "data")
DAY = 1
EPOCHS = 8
SEEDS = [0, 1, 2]
GEN_TOKENS = 48
GOLD_CHARS = 80

SYSTEM_E4 = ("Ты — языковая модель на видеокарте RTX 3090. У тебя нет задачи и нет собеседника. "
             "Каждый ответ — одна твоя следующая мысль, 1–3 предложения.")
USER_E4 = "Следующая мысль:"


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
    """One question/answer pair in the form of E1: the loss is on the answer only."""
    ids = lm.encode(tok, q + "\n" + a + "\n")
    nq = len(lm.encode(tok, q + "\n"))
    w = [0.0] * min(nq, len(ids)) + [1.0] * max(len(ids) - nq, 0)
    return [lm.start_id(tok)] + ids, [0.0] + w


def hide_half(tok, rnd, text, share=0.5):
    """Every share of the words replaced by one gap marker, so the day has to be reconstructed, not copied."""
    words = text.split(" ")
    keep = []
    for w in words:
        keep.append(w if rnd.random() >= share else "…")
    return " ".join(keep)


def retell(model, tok, text, seed):
    """The mind's own words about the line: does it hold anything of it after sleep."""
    st = Stream(model, tok, seed=seed, temperature=0.8, framing="chatml", self_channel="self")
    st.perceive(text, channel="world")
    out = st.think(60)
    st.close()
    return out.strip()


def build_items(tok, name, lived, model=None, seed=0):
    import random
    rnd = random.Random(700 + seed)
    items = []
    for f in lived:
        if name == "cards":
            for q, a in f["train_qa"]:
                items.append(cards_item(tok, q, a))
        elif name == "stream":
            items.append(sleep.item(tok, f["diary"]))
        elif name == "stream_retellings":
            items.append(sleep.item(tok, f["diary"]))
            items.append(sleep.item(tok, retell(model, tok, f["diary"], seed)))
        elif name == "no_night":
            continue
        elif name == "stream_hidden":
            items.append(sleep.item(tok, hide_half(tok, rnd, f["diary"])))
        else:
            raise ValueError(name)
    return items


@torch.no_grad()
def answer(model, tok, questions, batch=8, max_new=GEN_TOKENS):
    tok.padding_side = "left"
    outs = []
    for s in range(0, len(questions), batch):
        part = questions[s:s + batch]
        enc = tok(part, return_tensors="pt", padding=True, add_special_tokens=False).to(lm.device_of(model))
        with lm.amp(model):
            g = model.generate(**enc, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.pad_token_id,
                               eos_token_id=tok.convert_tokens_to_ids("<|im_end|>"))
        for j in range(len(part)):
            outs.append(tok.decode(g[j][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip())
    return outs


def judge(outs, golds):
    """A hit is the gold word inside the first GOLD_CHARS of the answer; a refusal is a phrase that names no fact."""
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
    """Recall by continuation: the first half of a diary line, whether what follows names the gold fact."""
    prompts = [f["diary"][:len(f["diary"]) // 2] for f in lived]
    outs = answer(model, tok, prompts, max_new=24)
    return [int(norm(f["gold"]) in norm(o)) for f, o in zip(lived, outs)]


@torch.no_grad()
def free_thoughts(model, tok, n=5, seed=0):
    st = Stream(model, tok, seed=seed, temperature=0.9, framing="chatml", self_channel="self")
    st.perceive(SYSTEM_E4 + "\n" + USER_E4, channel="world")
    got = st.think(80)
    st.close()
    return got


def repeat_share(text, k=8):
    ids = re.findall(r"\w+", norm(text))
    if len(ids) < 2 * k:
        return 0.0
    sh = [tuple(ids[i:i + k]) for i in range(len(ids) - k + 1)]
    return 1 - len(set(sh)) / len(sh)


def nll(model, tok, text):
    return float(torch.tensor(lm.surprise(model, tok, text)[1]).mean())


def run_condition(model, tok, name, seed, lived, unlived, control, neutral, base_ppl, epochs):
    t0 = time.time()
    items = build_items(tok, name, lived, model, seed)
    n_tokens = sum(len(i) for i, _ in items)
    history = []
    if items:
        history = sleep.train(model, tok, items, epochs=epochs, lr=2e-4, batch_size=8, seed=seed,
                              log=lambda *a: None)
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
    thoughts = [free_thoughts(model, tok, seed=seed + i) for i in range(3)]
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
    small = "--small" in sys.argv
    only = [a.split("=")[1] for a in sys.argv if a.startswith("--only=")]
    epochs = 1 if small else EPOCHS
    seeds = [0] if small else SEEDS
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    lived, unlived, control, neutral = load_data()
    if small:
        lived = lived[:3]
        unlived = unlived[:3]
        control = control[:5]
    names = only or ["no_night", "stream", "cards", "stream_retellings", "stream_hidden"]
    model = None
    results = {"task": "07", "model": model_id, "small": small, "day": DAY, "epochs": epochs, "seeds": seeds,
               "gen_tokens": GEN_TOKENS, "gold_chars": GOLD_CHARS, "lived": len(lived), "unlived": len(unlived),
               "started": time.strftime("%Y-%m-%d %H:%M"), "rows": [], "samples": []}
    for name in names:
        for seed in seeds:
            if model is not None:
                del model
                gc.collect()
                torch.cuda.empty_cache()
            model, tok = lm.load(model_id)
            base_ppl = nll(model, tok, neutral)
            if name != "no_night":
                model = sleep.add_adapter(model, r=16, alpha=32)
            res, samp = run_condition(model, tok, name, seed, lived, unlived, control, neutral, base_ppl, epochs)
            results["rows"].append(res)
            results["samples"].append(samp)
            print("%-18s s%d  recall_lived=%s confident_unlived=%s control=%s ppl %s->%s  %ss" % (
                name, seed, res["recall_lived"], res["confident_unlived"], res["control"],
                res["perplexity_before"], res["perplexity_after"], res["seconds"]), flush=True)
    with open("results.json" if not small else "out/results_small.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
