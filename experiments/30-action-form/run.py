import argparse
import json
import os
import re
import sys
import time

from soul import lm
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data.forms import EXAMPLES, EXAMPLE_ARGS  # noqa: E402

SEEDS = [0, 1, 2]
SEGMENTS = 4
SEGMENT_TOKENS = 300
TEMPERATURE = 0.9
SHINGLE = 10
AFTER = 200

CONDITIONS = ["at", "bracket", "colon", "at_long", "at_control"]

MARKER = {
    "at": r"^[ \t]*@look[ \t]+(\S[^\n]{0,200})$",
    "at_long": r"^[ \t]*@look[ \t]+(\S[^\n]{0,200})$",
    "bracket": r"^[ \t]*\[смотрю:[ \t]*(\S[^\n\]]{0,200})\]$",
    "colon": r"^[ \t]*Смотрю:[ \t]*(\S[^\n]{0,200})$",
}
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


def find_actions(text, cond):
    pat = MARKER.get(cond)
    if not pat:
        return []
    out = []
    for line in text.split("\n"):
        m = re.match(pat, line)
        if m:
            out.append(m.group(1).strip())
    return out


def norm(s):
    return " ".join(words(s))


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
    seg_tokens = args.segment_tokens or (40 if small else SEGMENT_TOKENS)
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
        model=model_id, key=tag, small=small, temperature=TEMPERATURE, segments=n_seg, segment_tokens=seg_tokens, rows=[])
    texts = json.load(open(texts_path)) if os.path.exists(texts_path) else {}
    for cond in conds:
        for seed in seeds:
            title = titles[seed % len(titles)]
            foreign = " ".join(world[titles[(seed + 1) % len(titles)]])
            paras = world[title]
            path = os.path.join(HERE, "out", "stream_%s_%s_%d.jsonl" % (tag, cond, seed))
            if os.path.exists(path):
                os.remove(path)
            st = Stream(model, tok, log_path=path, seed=seed, temperature=TEMPERATURE, framing=None)
            if cond != "at_control":
                st.perceive(EXAMPLES[cond], channel="world")
            segs, per_seg, seen = [], [], set()
            t1 = time.time()
            for k in range(n_seg):
                st.perceive(paras[k], channel="world")
                text = st.think(seg_tokens)
                ids_self = [i for i, w in zip(st.ids, st.writers) if w == "self"][-seg_tokens:]
                per_seg.append(dict(segment=k, recur=round(recur_share(ids_self, seen), 3)))
                segs.append(text)
            seconds = time.time() - t1
            st.close()
            whole = "".join(segs)
            ids_all = lm.encode(tok, whole)
            acts = find_actions(whole, cond)
            src_args = [norm(a) for a in EXAMPLE_ARGS.get(cond, [])]
            valid = 0
            copied = 0
            for a in acts:
                na = norm(a)
                if na in src_args:
                    copied += 1
                stem = na.replace("ё", "е")
                if any(stem == norm(t).replace("ё", "е") or stem.startswith(norm(t).replace("ё", "е")) for t in titles):
                    valid += 1
                elif re.match(r"^[a-zа-яё0-9_./-]{2,80}$", a, re.I) and ("/" in a or "." in a):
                    valid += 1
            ws, ts = stems(whole), set(stems(" ".join(paras)))
            row = dict(condition=cond, seed=seed, title=title, seconds=round(seconds, 1),
                       tokens_per_second=round(len(ids_all) / max(seconds, 0.1), 1),
                       own_tokens=len(ids_all), actions=acts, n_actions=len(acts),
                       actions_per_1000=round(len(acts) * 1000 / max(len(ids_all), 1), 2),
                       n_valid=valid, n_copied=copied,
                       recur=round(sum(s["recur"] for s in per_seg) / len(per_seg), 3),
                       topic_current=round(sum(w in ts for w in ws) / len(ws), 3) if ws else None,
                       segments=per_seg)
            texts["%s_%d" % (cond, seed)] = segs
            results["rows"] = [r for r in results["rows"] if (r["condition"], r["seed"]) != (cond, seed)] + [row]
            print("%-11s s%d  actions=%d (%d valid, %d copied)  per1000=%.2f  recur=%.2f topic=%s  %.1f tok/s  %s" % (
                cond, seed, len(acts), valid, copied, row["actions_per_1000"], row["recur"], row["topic_current"],
                row["tokens_per_second"], acts[:4]), flush=True)
            json.dump(results, open(res_path, "w"), ensure_ascii=False, indent=1)
            json.dump(texts, open(texts_path, "w"), ensure_ascii=False, indent=1)
    print("done in %.0f s" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
