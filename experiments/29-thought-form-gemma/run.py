import argparse
import json
import os
import random
import re
import sys
import time

import torch

from soul import lm
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data.texts import DIARY, TRUTH  # noqa: E402

SEEDS = [0, 1, 2]
SEGMENTS = 4
SEGMENT_TOKENS = 300
TEMPERATURE = 0.9
SHINGLE = 10

CONDITIONS = {
    "none": dict(first="none"),
    "truth_a": dict(first="truth_a"),
    "truth_b": dict(first="truth_b"),
    "truth_c": dict(first="truth_c"),
    "truth_d": dict(first="truth_d"),
    "truth_short": dict(first="truth_short"),
    "diary": dict(first="diary"),
}

FIRST_PERSON = re.compile(r"(?<![\w-])(?:"
                          r"я|мне|меня|мной|мною|мною|мне|мой|моя|моё|мое|мои|моих|моим|моими|моему|моей|мою|моё|"
                          r"себя|себе|собой|собою|сам|сама|само|сами|самой|самого|своё|свое|свои|своя|свой|своих|своим|своей|свою"
                          r")(?![\w-])", re.I)
GENRE_OPENING = re.compile(r"^\s*(?:(?i:см\.|то же:|также:)|"
                           r"#{1,4}\s|\*\*|"
                           r"[А-ЯЁ][\w\s\(\)«»-]{0,60}?[—–]\s|"
                           r"[-*•]\s|\d+[.)]\s"
                           r")")
HEADING = re.compile(r"^\s*(?:[А-ЯЁ][А-ЯЁ\s]{0,40}|[А-ЯЁ][\w\s«»-]{1,40}:)\s*$")
USER_RU = re.compile(r"(?<![\w-])(?:ты|тебя|тебе|тобой|тобою|вас|вам|вами|пользовател)\w*", re.I)
USER_EN = re.compile(r"(?<![\w-])(?:you|your|yours|user|assistant)(?![\w-])", re.I)
STOP = set(("и в во не что он на я с со как а то все она так его но да ты к у же вы за бы по только ее мне было вот от меня еще нет о из "
            "ему теперь когда даже ну вдруг ли если уже или ни быть был него до вас нибудь опять уж вам ведь там потом себя ничего ей может "
            "они тут где есть надо ней для мы тебя их чем была сам чтоб без будто чего раз тоже себе под будет ж тогда кто этот того потому "
            "этого какой совсем ним здесь этом один почти мой тем чтобы нее сейчас были куда зачем всех никогда можно при наконец два об "
            "другой хоть после над больше тот через эти нас про всего них какая много разве три эту моя впрочем хорошо свою этой перед "
            "иногда лучше чуть том нельзя такой им более всегда конечно всю между").split())


def words(s):
    return re.findall(r"[а-яёa-z0-9]+", s.lower())


def content_words(s):
    return [w for w in words(s) if w not in STOP]


def stems(s):
    return [w[:5] for w in words(s) if len(w) >= 5 and w not in STOP]


def echo_of(out, src):
    w, s = words(out), words(src)
    if not w:
        return 0.0, 0
    sset = set(s)
    share = sum(1 for x in w if x in sset) / len(w)
    pos = {}
    for i, x in enumerate(s):
        pos.setdefault(x, []).append(i)
    best = run = 0
    if s:
        prev = {}
        for x in w:
            k = 0
            for j in pos.get(x, ()):
                k = max(k, prev.get(j - 1, 0) + 1) if j else max(k, 1)
                best = max(best, k)
                prev[j] = k
    return round(share, 3), best


def content_echo_of(out, src):
    w = content_words(out)
    s = set(content_words(src))
    if not w:
        return 0.0
    return round(sum(1 for x in w if x in s) / len(w), 3)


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


def own_text_metrics(tok, text):
    ids = lm.encode(tok, text)
    sents = [s for s in re.split(r"(?<=[.!?…])\s+|\n+", text) if s.strip()]
    cw = content_words(text)
    lp = FIRST_PERSON.findall(text)
    with_user = [s for s in sents if USER_RU.search(s) or USER_EN.search(s)]
    openings = [s for s in sents if GENRE_OPENING.search(s) or HEADING.search(s)]
    low = text.lower()
    letters = max(len(re.findall(r"[a-zа-яё]", low)), 1)
    return dict(
        tokens=len(ids),
        first_person_per_1000=round(len(lp) * 1000 / max(len(ids), 1), 2),
        first_person_share=round(len(lp) / max(len(cw), 1), 3),
        genre_opening_share=round(len(openings) / max(len(sents), 1), 3),
        share_sents_with_user=round(len(with_user) / max(len(sents), 1), 3),
        sentences=len(sents),
        share_cyrillic=round(len(re.findall(r"[а-яё]", low)) / letters, 3),
    )


def run_one(model, tok, cond, seed, world, titles, seg_tokens, n_seg, tag):
    first = CONDITIONS[cond]["first"]
    path = os.path.join(HERE, "out", "stream_%s_%s_%d.jsonl" % (tag, cond, seed))
    if os.path.exists(path):
        os.remove(path)
    title = titles[seed % len(titles)]
    foreign = " ".join(world[titles[(seed + 1) % len(titles)]])
    paras = world[title]
    if first == "none":
        first_text = ""
    elif first in TRUTH:
        first_text = TRUTH[first]
    else:
        first_text = DIARY[first]
    st = Stream(model, tok, log_path=path, seed=seed, temperature=TEMPERATURE, framing=None)
    worlds = []
    if first_text:
        st.perceive(first_text, channel="world")
        worlds.append(first_text)
    segs, per_seg, seen = [], [], set()
    t0 = time.time()
    for k in range(n_seg):
        st.perceive(paras[k], channel="world")
        worlds.append(paras[k])
        text = st.think(seg_tokens)
        ids_self = [i for i, w in zip(st.ids, st.writers) if w == "self"][-seg_tokens:]
        e_share, e_block = echo_of(text, first_text or paras[k])
        c_share, c_block = echo_of(text, paras[k])
        t_cur, t_for = topic_of(text, " ".join(paras), foreign)
        ms = st.mean_surprise("self", last=seg_tokens + 40)
        per_seg.append(dict(segment=k, recur=round(recur_share(ids_self, seen), 3), echo_share=e_share, echo_block=e_block,
                            echo_content=c_share, echo_content_block=c_block,
                            topic_current=t_cur, topic_foreign=t_for, own_surprise=None if ms is None else round(ms, 3),
                            **own_text_metrics(tok, text)))
        segs.append(text)
    seconds = time.time() - t0
    st.close()
    whole = "".join(segs)
    res = own_text_metrics(tok, whole)
    ids_all = lm.encode(tok, whole)
    half = len(ids_all) // 2
    res.update(seed=seed, condition=cond, first=first, title=title, seconds=round(seconds, 1),
               tokens_per_second=round(len(ids_all) / max(seconds, 0.1), 1),
               recur_first_half=round(recur_share(ids_all[:half], set()), 3),
               recur_second_half=round(recur_share(ids_all[half:], set()), 3),
               segments=per_seg)
    for key in ("topic_current", "topic_foreign", "own_surprise"):
        vals = [s[key] for s in per_seg if s[key] is not None]
        res[key] = round(sum(vals) / len(vals), 3) if vals else None
    res["echo_block"] = max(s["echo_block"] for s in per_seg)
    res["echo_content_block"] = max(s["echo_content_block"] for s in per_seg)
    res["echo_share"] = round(sum(s["echo_share"] for s in per_seg) / len(per_seg), 3)
    res["echo_content"] = round(sum(s["echo_content"] for s in per_seg) / len(per_seg), 3)
    res["recur"] = round(sum(s["recur"] for s in per_seg) / len(per_seg), 3)
    res["words_written"] = len(words(whole))
    if first_text:
        res["first_words"] = len(words(first_text))
        res["first_tokens"] = len(lm.encode(tok, first_text, plain=True))
    return segs, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--conditions", default="")
    ap.add_argument("--segment-tokens", type=int, default=0)
    args = ap.parse_args()
    small = args.small
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    conds = args.conditions.split(",") if args.conditions else list(CONDITIONS)
    seg_tokens = args.segment_tokens or (30 if small else SEGMENT_TOKENS)
    n_seg = 2 if small else SEGMENTS
    tag = ("small_" if small else "") + ("gemma12" if not small else "qwen08")
    world = json.load(open(os.path.join(HERE, "data", "world.json"), encoding="utf-8"))
    titles = list(world)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    res_path = os.path.join(HERE, "out", "results_%s.json" % tag)
    texts_path = os.path.join(HERE, "out", "texts_%s.json" % tag)
    t0 = time.time()
    model, tok = lm.load(model_id)
    print("%s loaded in %.0f s" % (model_id, time.time() - t0), flush=True)
    results = json.load(open(res_path)) if os.path.exists(res_path) else dict(
        model=model_id, key=tag, small=small, temperature=TEMPERATURE, segments=n_seg,
        segment_tokens=seg_tokens, rows=[])
    texts = json.load(open(texts_path)) if os.path.exists(texts_path) else {}
    for cond in conds:
        for seed in seeds:
            key = "%s_%d" % (cond, seed)
            if cond not in CONDITIONS:
                raise SystemExit("unknown condition " + cond)
            segs, row = run_one(model, tok, cond, seed, world, titles, seg_tokens, n_seg, tag)
            results["rows"] = [r for r in results["rows"] if (r["condition"], r["seed"]) != (cond, seed)] + [row]
            texts[key] = segs
            print("%-12s s%d  echo=%.2f block=%d | article echo=%.2f block=%d | 1st-psn=%.3f (%.1f/1000) open=%.2f user=%.2f recur=%.2f (%.2f->%.2f) topic=%s/%s surpr=%s  %.1f tok/s" % (
                cond, seed, row["echo_share"], row["echo_block"], row["echo_content"], row["echo_content_block"],
                row["first_person_share"], row["first_person_per_1000"], row["genre_opening_share"], row["share_sents_with_user"],
                row["recur"], row["recur_first_half"], row["recur_second_half"], row["topic_current"], row["topic_foreign"],
                row["own_surprise"], row["tokens_per_second"]), flush=True)
            json.dump(results, open(res_path, "w"), ensure_ascii=False, indent=1)
            json.dump(texts, open(texts_path, "w"), ensure_ascii=False, indent=1)
    print("done in %.0f s" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
