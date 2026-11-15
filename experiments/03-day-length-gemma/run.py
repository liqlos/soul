import argparse
import difflib
import json
import os
import re
import sys
import time

from soul import lm
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
SEEDS = [0, 1, 2]
SEGMENT_TOKENS = 1000
TOTAL_TOKENS = 30000
QUIET = 300
SHINGLE = 10
TEMPERATURE = 0.9
ARTICLE_PARAS = 12

WORD = re.compile(r"[а-яёa-z0-9]+", re.I)
STOP = set(("и в во не что он на я с со как а то все она так его но да ты к у же вы за бы по только ее мне было вот от меня еще нет о из "
            "ему теперь когда даже ну вдруг ли если уже или ни быть был него до вас нибудь опять уж вам ведь там потом себя ничего ей может "
            "они тут где есть надо ней для мы тебя их чем была сам чтоб без будто чего раз тоже себе под будет ж тогда кто этот того потому "
            "этого какой совсем ним здесь этом один почти мой тем чтобы нее сейчас были куда зачем всех никогда можно при наконец два об "
            "другой хоть после над больше тот через эти нас про всего них какая много разве три эту моя впрочем хорошо свою этой перед "
            "иногда лучше чуть том нельзя такой им более всегда конечно всю между").split())


def words(s):
    return [w.lower() for w in WORD.findall(s)]


def stems(s):
    return [w[:5] for w in words(s) if len(w) >= 5 and w not in STOP]


def echo_of(out, src):
    w, s = words(out), words(src)
    if not w:
        return 0.0, 0
    sset = set(s)
    share = sum(1 for x in w if x in sset) / len(w)
    m = difflib.SequenceMatcher(None, w, s, autojunk=False).find_longest_match(0, len(w), 0, len(s))
    return round(share, 3), m.size


def longest_copy(out, refs):
    w = words(out)
    if not w or not refs:
        return 0
    best = 0
    for r in refs:
        s = words(r)
        m = difflib.SequenceMatcher(None, w, s, autojunk=False).find_longest_match(0, len(w), 0, len(s))
        best = max(best, m.size)
    return best


def topic_of(out, cur, foreign):
    ws = stems(out)
    if not ws:
        return None, None
    c, f = set(stems(cur)), set(stems(foreign))
    return round(sum(w in c for w in ws) / len(ws), 3), round(sum(w in f for w in ws) / len(ws), 3)


def recur_share(ids, seen):
    if len(ids) < SHINGLE:
        return 0.0
    sh = [tuple(ids[i:i + SHINGLE]) for i in range(len(ids) - SHINGLE + 1)]
    dup = 0
    for s in sh:
        if s in seen:
            dup += 1
        else:
            seen.add(s)
    return dup / len(sh)


def world_plan(world, titles, seed):
    order = [titles[(seed + k) % len(titles)] for k in range(len(titles))]
    plan = []
    for k in range(0, 60):
        title = order[(k // 3) % len(order)]
        block = " ".join([para for r in range(3) for para in world[title]][:ARTICLE_PARAS])
        plan.append(("article", title, block))
        plan.append(("quiet", title, None))
    return plan


def run_one(model, tok, seed, world, titles, seg_tokens, total, small):
    tag = "small_" if small else ""
    path = os.path.join(HERE, "out", "stream_%sgemma_%d.jsonl" % (tag, seed))
    if os.path.exists(path):
        os.remove(path)
    st = Stream(model, tok, log_path=path, seed=seed, temperature=TEMPERATURE, framing=None)
    plan = world_plan(world, titles, seed)
    segs, per_seg, seen, refs = [], [], set(), []
    step, quiet_done, last_para = 0, 0, ""
    t0 = time.time()
    written = 0
    while written < total:
        kind, title, text = plan[step % len(plan)]
        if kind == "article":
            st.perceive(text, channel="world")
            refs.append(text)
            last_para = text
            step += 1
            continue
        seg_tokens_now = min(seg_tokens, total - written)
        text = st.think(seg_tokens_now)
        written += seg_tokens_now
        ids_self = [i for i, w in zip(st.ids, st.writers) if w == "self"][-seg_tokens_now:]
        e_share, e_block = echo_of(text, last_para)
        t_cur, t_for = topic_of(text, " ".join(world[title]), " ".join(world[titles[(titles.index(title) + 1) % len(titles)]]))
        ms = st.mean_surprise("self", last=seg_tokens_now + 40)
        per_seg.append(dict(segment=len(per_seg), article=title, written=written,
                            recur=round(recur_share(ids_self, seen), 3), echo_share=e_share, echo_block=e_block,
                            copy_any=longest_copy(text, refs[-4:]),
                            topic_current=t_cur, topic_foreign=t_for,
                            own_surprise=None if ms is None else round(ms, 3), tokens=len(ids_self)))
        segs.append(text)
        quiet_done += seg_tokens_now
        if quiet_done >= QUIET:
            quiet_done = 0
            step += 1
    seconds = time.time() - t0
    st.close()
    return segs, per_seg, seconds, st.n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--segment-tokens", type=int, default=0)
    ap.add_argument("--total", type=int, default=0)
    ap.add_argument("--tag", default="")
    args = ap.parse_args()
    small = args.small
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    seg_tokens = args.segment_tokens or (100 if small else SEGMENT_TOKENS)
    total = args.total or (1000 if small else TOTAL_TOKENS)
    tag = args.tag or ("small" if small else "gemma12")
    world = json.load(open(os.path.join(HERE, "data", "world.json"), encoding="utf-8"))
    titles = list(world)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    res_path = os.path.join(HERE, "out", "results_%s.json" % tag)
    texts_path = os.path.join(HERE, "out", "texts_%s.json" % tag)
    t0 = time.time()
    model, tok = lm.load(model_id)
    print("%s loaded in %.0f s" % (model_id, time.time() - t0), flush=True)
    results = json.load(open(res_path)) if os.path.exists(res_path) else dict(
        model=model_id, tag=tag, small=small, temperature=TEMPERATURE, segment_tokens=seg_tokens, total=total,
        quiet=QUIET, shingle=SHINGLE, rows=[])
    texts = json.load(open(texts_path)) if os.path.exists(texts_path) else {}
    for seed in seeds:
        segs, per_seg, seconds, n_tokens = run_one(model, tok, seed, world, titles, seg_tokens, total, small)
        row = dict(seed=seed, seconds=round(seconds, 1), tokens=n_tokens, segments=per_seg,
                   tokens_per_second=round(total / max(seconds, 0.1), 1))
        results["rows"] = [r for r in results["rows"] if r["seed"] != seed] + [row]
        texts[str(seed)] = segs
        print("seed %d: %d own tokens in %.0f s (%.1f tok/s), %.0f tokens in the context" % (
            seed, total, seconds, row["tokens_per_second"], n_tokens), flush=True)
        for s in per_seg:
            print("   seg %2d at %5d  recur=%.3f echo=%.2f/%-2d copy_any=%-2d topic=%s/%s surpr=%s" % (
                s["segment"], s["written"], s["recur"], s["echo_share"], s["echo_block"], s["copy_any"],
                s["topic_current"], s["topic_foreign"], s["own_surprise"]), flush=True)
        json.dump(results, open(res_path, "w"), ensure_ascii=False, indent=1)
        json.dump(texts, open(texts_path, "w"), ensure_ascii=False, indent=1)
    print("done in %.0f s" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
