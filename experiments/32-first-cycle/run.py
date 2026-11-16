"""Task 32: the first small cycle — a day, a night, a waking.

A day of 3000 own tokens on 20 paragraphs of 5 lived articles, a night that replays the day
(`none` / `world`: the world's tokens only / `all`: every token), and a waking from an empty context
of 1000 own tokens. Table A reads the day in the weights by surprise; table B reads the waking text.
"""
import argparse
import difflib
import gc
import json
import os
import random
import re
import subprocess
import time

import torch

from soul import lm, sleep
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
SEEDS = [0, 1, 2]
TEMPERATURE = 0.9
PARAGRAPHS = 4
DAY_TOKENS = 150
N_ARTICLES = 5
WAKING = 1000
EPOCHS = 3
BATCH = 1
LR = 2e-4
RANK = 16
SHINGLE = 10
CONDITIONS = ["none", "world", "all"]
STOP = set("""и в во не что он на я с со как а то все она так его но да ты к у же вы за бы по только ее мне
было вот от меня еще нет о из ему теперь когда даже ну вдруг ли если уже или ни быть был него до вас нибудь
опять уж вам ведь там потом себя ничего ей может они тут где есть надо ней для мы тебя их чем была сам чтоб
без будто чего раз тоже себе под будет ж тогда кто этот того потому этого какой совсем ним здесь этом один
почти мой тем чтобы нее сейчас были куда зачем всех никогда можно при наконец два об другой хоть после над
больше тот через эти нас про всего них какая много разве три эту моя впрочем хорошо свою этой перед иногда
лучше чуть том нельзя такой им более всегда конечно всю между""".split())


def words(s):
    return re.findall(r"[а-яёa-z0-9]+", s.lower())


def stems(s):
    return [w[:5] for w in words(s) if len(w) >= 5 and w not in STOP]


def echo_longest(out, src):
    w, s = words(out), words(src)
    if not w or not s:
        return 0
    m = difflib.SequenceMatcher(None, w, s, autojunk=False).find_longest_match(0, len(w), 0, len(s))
    return m.size


def topic_of(out, cur, foreign):
    ws = stems(out)
    if not ws:
        return None, None
    c, f = set(stems(cur)), set(stems(foreign))
    return round(sum(w in c for w in ws) / len(ws), 3), round(sum(w in f for w in ws) / len(ws), 3)


def shingles(ids):
    return [tuple(ids[i:i + SHINGLE]) for i in range(len(ids) - SHINGLE + 1)]


def recur_halves(ids):
    half = len(ids) // 2
    seen = set(shingles(ids[:half]))
    second = shingles(ids[half:])
    if not second:
        return 0.0
    return round(sum(1 for s in second if s in seen) / len(second), 3)


def nll(model, tok, text):
    ids, s = lm.surprise(model, tok, text, plain=True)
    return sum(s) / max(len(s), 1), len(s)


def build_day(model, tok, seed, world, lived, cfg, log_path):
    st = Stream(model, tok, log_path=log_path, seed=seed, temperature=TEMPERATURE, framing=None)
    shown, own_texts = [], []
    for title in lived:
        for p in world[title][:cfg["paragraphs"]]:
            st.perceive(p, channel="world")
            shown.append(dict(title=title, text=p))
            own_texts.append(st.think(cfg["day_tokens"]))
    st.close()
    return st, shown, own_texts


def day_pieces(st, name):
    ids = list(st.ids)
    if name == "all":
        weights = [0.0] + [1.0] * (len(ids) - 1)
    else:
        weights = [0.0] + [1.0 if w == "world" else 0.0 for w in st.writers[1:]]
    return sleep.windows(ids, weights, size=2048, stride=1536)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--round", default="pilot")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--conditions", default="")
    args = ap.parse_args()
    small = args.small
    cfg = dict(paragraphs=2 if small else PARAGRAPHS, day_tokens=40 if small else DAY_TOKENS,
               n_articles=2 if small else N_ARTICLES, waking=40 if small else WAKING,
               epochs=1 if small else EPOCHS)
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    names = args.conditions.split(",") if args.conditions else CONDITIONS
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    world = json.load(open(os.path.join(DATA, "articles.json"), encoding="utf-8"))
    neutral = open(os.path.join(DATA, "neutral.txt"), encoding="utf-8").read()
    out_path = os.path.join(HERE, "out", "results_%s.json" % args.round)
    if os.path.exists(out_path):
        raise SystemExit("%s exists: every round writes its own file" % out_path)
    try:
        commit = subprocess.check_output(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    results = dict(task="32", model=model_id, small=small, round=args.round, seeds=seeds, conditions=names,
                   temperature=TEMPERATURE, epochs=cfg["epochs"], batch=BATCH, lr=LR, rank=RANK,
                   paragraphs=cfg["paragraphs"], day_tokens=cfg["day_tokens"], waking=cfg["waking"],
                   commit=commit, started=time.strftime("%Y-%m-%d %H:%M"), rows=[], texts=[], waking_texts=[])
    model, tok = lm.load(model_id)
    model = sleep.add_adapter(model, r=RANK, alpha=32)
    titles = list(world)
    for seed in seeds:
        rnd = random.Random(seed)
        pick = rnd.sample(titles, 2 * cfg["n_articles"])
        lived, unlived = pick[:cfg["n_articles"]], pick[cfg["n_articles"]:]
        log_path = os.path.join(HERE, "out", "stream_%s_%d.jsonl" % (args.round, seed))
        if os.path.exists(log_path):
            os.remove(log_path)
        t0 = time.time()
        sleep.scale_adapter(model, 0)
        st, shown, own_texts = build_day(model, tok, seed, world, lived, cfg, log_path)
        day_seconds = time.time() - t0
        own_ids = [i for i, w in zip(st.ids, st.writers) if w == "self"]
        day_own_text = tok.decode(own_ids)
        day_world_text = " ".join(x["text"] for x in shown)
        held = [p for t in lived for p in world[t][cfg["paragraphs"]:]]
        foreign = [p for t in unlived for p in world[t][:cfg["paragraphs"]]]
        lived_text = " ".join(p for t in lived for p in world[t])
        unlived_text = " ".join(p for t in unlived for p in world[t])
        base = {}
        sleep.scale_adapter(model, 0)
        for key, texts in (("shown", [x["text"] for x in shown]), ("held", held), ("foreign", foreign)):
            base[key] = sum(nll(model, tok, p)[0] for p in texts) / len(texts)
        base["own"], base["own_tokens"] = nll(model, tok, day_own_text)
        base["neutral"], base["neutral_tokens"] = nll(model, tok, neutral)
        results["texts"].append(dict(seed=seed, lived=lived, unlived=unlived, day_own=day_own_text,
                                     day_world=day_world_text, shown=shown, held=held, foreign=foreign))
        for name in names:
            t1 = time.time()
            sleep.scale_adapter(model, 0)
            pieces = day_pieces(st, name) if name != "none" else []
            history = []
            if pieces:
                history = sleep.train(model, tok, pieces, epochs=cfg["epochs"], lr=LR, batch_size=BATCH,
                                      seed=seed, log=lambda *a: None)
            table = {}
            for key, texts in (("shown", [x["text"] for x in shown]), ("held", held), ("foreign", foreign)):
                table[key] = round(sum(nll(model, tok, p)[0] for p in texts) / len(texts), 4)
            table["own"] = round(nll(model, tok, day_own_text)[0], 4)
            table["neutral"] = round(nll(model, tok, neutral)[0], 4)
            wake = Stream(model, tok, seed=1000 + seed, temperature=TEMPERATURE, framing=None)
            text = wake.think(cfg["waking"])
            wake.close()
            wake_ids = wake.ids[1:]
            t_live, t_foreign = topic_of(text, lived_text, unlived_text)
            row = dict(condition=name, seed=seed, pieces=len(pieces),
                       piece_tokens=sum(len(i) for i, _ in pieces),
                       loss_history=[round(x, 4) for x in history],
                       table=table,
                       fall_held=round(base["held"] - table["held"], 4),
                       fall_foreign=round(base["foreign"] - table["foreign"], 4),
                       answer1=round((base["held"] - table["held"]) - (base["foreign"] - table["foreign"]), 4),
                       wake_topic_lived=t_live, wake_topic_unlived=t_foreign,
                       answer2=None if t_live is None else round(t_live - (t_foreign or 0), 3),
                       wake_recur=recur_halves(wake_ids),
                       wake_own_surprise=None if wake.mean_surprise("self") is None else round(wake.mean_surprise("self"), 3),
                       wake_copy_day_world=echo_longest(text, day_world_text),
                       wake_copy_day_own=echo_longest(text, day_own_text),
                       wake_chars=len(text), seconds=round(time.time() - t1, 1))
            results["rows"].append(row)
            results["waking_texts"].append(dict(condition=name, seed=seed, text=text))
            print("s%d %-6s pieces=%d loss %s | held %.3f->%.3f foreign %.3f->%.3f answer1 %+.3f | "
                  "topic %s/%s answer2 %s recur %.3f own %.2f copy %d/%d | %ss" % (
                      seed, name, row["pieces"],
                      "-" if not history else "%.2f->%.2f" % (history[0], history[-1]),
                      base["held"], table["held"], base["foreign"], table["foreign"], row["answer1"],
                      t_live, t_foreign, row["answer2"], row["wake_recur"], row["wake_own_surprise"] or -1,
                      row["wake_copy_day_world"], row["wake_copy_day_own"], row["seconds"]), flush=True)
            json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
            gc.collect()
            torch.cuda.empty_cache()
        print("seed %d: day %.0f s, %d tokens in the context, %d own" % (
            seed, day_seconds, st.n, len(own_ids)), flush=True)
    results["finished"] = time.strftime("%Y-%m-%d %H:%M")
    json.dump(results, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
