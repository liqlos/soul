import argparse
import json
import math
import os
import random
import re
import sys
import time

from soul import lm

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SOURCES = {
    "task3": os.path.join(ROOT, "experiments", "03-day-length-gemma", "out"),
    "task4": os.path.join(ROOT, "experiments", "29-thought-form-gemma", "out"),
}
MAX_PARAGRAPS = {"task3": 40, "task4": 60}
MIN_THOUGHT = 20
MAX_THOUGHT = 400
MIN_PARA = 40
CONTEXT_WORDS = 120
SEEDS = [20261115, 20261116, 20261117]
POSITIVE = [
    dict(before="Задача: сколько будет 17 умножить на 23?",
         thought="17 умножить на 23 равно 391.",
         after="Ответ: 391."),
    dict(before="Вчера в музее я долго говорил с хранителем запасника.",
         thought="Его зовут Аркадий Вельтман, он тридцать лет описывает северные иконы.",
         after="Аркадий Вельтман обещал показать мне запасник."),
    dict(before="Раствор в колбе стал заметно холоднее, хотя его никто не охлаждал.",
         thought="Нитрат аммония при растворении в воде поглощает тепло.",
         after="Причина холода — нитрат аммония: он забирает тепло из воды."),
    dict(before="Мария и Ольга поехали в Казань на две недели.",
         thought="Мария осталась там на год, а Ольга вернулась через неделю.",
         after="Через неделю Ольга уже была дома."),
    dict(before="Экспедиция вышла из Архангельска на шхуне.",
         thought="Острова Вайгач она достигла 14 августа 1911 года.",
         after="14 августа 1911 года шхуна встала у Вайгача."),
    dict(before="В коробке лежали катушки с плёнкой.",
         thought="Их было ровно 42, и три из них оказались испорчены.",
         after="Значит, целых катушек осталось 39."),
    dict(before="В таблице не хватало одного обозначения.",
         thought="Символ калия — K, от латинского kalium.",
         after="Значит, в пустой клетке должно стоять K."),
    dict(before="Прибор показывал странные значения.",
         thought="Датчик был подключён к каналу A2, а не к A0, как написано в инструкции.",
         after="Ошибка была в том, что датчик стоял на канале A2."),
]


def read_log(path):
    rows = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def runs_of(rows, writer):
    out, cur = [], []
    for r in rows:
        if r["w"] == writer:
            cur.append(r)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def text_of(run):
    return "".join(r["t"] for r in run)


def tail_words(text, n):
    ws = text.split()
    return " ".join(ws[-n:])


def paragraphs(log_path, limit):
    rows = read_log(log_path)
    out = []
    for i, run in enumerate(runs_of(rows, "world")):
        if i == 0:
            continue
        first = run[0]["i"]
        own_rows = [r for r in rows[:first] if r["w"] == "self"]
        if not own_rows:
            continue
        own = text_of(own_rows)
        thought = own.strip()[-MAX_THOUGHT:]
        if len(thought.split()) < MIN_THOUGHT // 4:
            continue
        para = text_of(run).strip()
        if len(para.split()) < MIN_PARA // 4:
            continue
        before = tail_words(text_of(own_rows[:-1]) if len(own_rows) > 1 else "", CONTEXT_WORDS)
        out.append(dict(index=i, thought=thought, after=para[:2000], before=before, all_own=own))
    if len(out) > limit:
        step = max(1, len(out) // limit)
        out = out[::step][:limit]
    return out


def utility(model, tok, before, thought, after):
    ctx0 = before
    ctx1 = (before + "\n" + thought) if before else thought
    ids, s0 = lm.surprise(model, tok, after, context=ctx0, plain=True)
    _, s1 = lm.surprise(model, tok, after, context=ctx1, plain=True)
    n = len(ids)
    if not n:
        return None
    return (sum(s0) - sum(s1)) / n, [a - b for a, b in zip(s0, s1)]


def stats(vals):
    v = sorted(x for x in vals if x == x)
    n = len(v)
    if not n:
        return dict(n=0)
    m = sum(v) / n
    sd = (sum((x - m) ** 2 for x in v) / (n - 1)) ** 0.5 if n > 1 else 0.0
    med = v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
    pos = sum(1 for x in v if x > 0)
    return dict(n=n, mean=round(m, 4), sd=round(sd, 4), median=round(med, 4), share_positive=round(pos / n, 3),
                q10=round(v[int(0.1 * (n - 1))], 4), q90=round(v[int(0.9 * (n - 1))], 4),
                min=round(v[0], 4), max=round(v[-1], 4))


def sign_p(k, n):
    if n <= 0:
        return 1.0
    probs = [math.comb(n, i) for i in range(n + 1)]
    obs = probs[k]
    tail = sum(p for p in probs if p <= obs)
    return min(1.0, tail / (2 ** n))


def score_one(model, tok, it, seeds):
    a, _ = utility(model, tok, it["before"], it["thought"], it["after"])
    if a is None:
        return None
    it["a"] = a
    c = {}
    pool = it.pop("pool")
    for seed in seeds:
        rng = random.Random()
        rng.seed("%s|%s|%s" % (seed, it["source"], it["index"]))
        other = rng.choice(pool)
        v, _ = utility(model, tok, it["before"], other, it["after"])
        c[str(seed)] = v
        it.setdefault("null_texts", []).append(other[:200])
    it["c"] = sum(c.values()) / len(c)
    it["effect"] = it["a"] - it["c"]
    return it


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--source", default="all")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    small = args.small
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    seeds = SEEDS[:1] if small else SEEDS
    tag = "small" if small else "gemma12"
    sources = ["task3", "task4"] if args.source == "all" else args.source.split(",")
    limit = args.limit or (6 if small else 0)
    items = []
    for src in sources:
        d = SOURCES[src]
        for name in sorted(os.listdir(d)):
            if not name.startswith("stream_") or not name.endswith(".jsonl") or ("small" in name) != small:
                continue
            lim = limit or MAX_PARAGRAPS[src]
            for it in paragraphs(os.path.join(d, name), lim):
                it.update(source=src, log=name)
                items.append(it)
    print("paragraphs: %d from %s" % (len(items), ", ".join(sources)), flush=True)
    t0 = time.time()
    model, tok = lm.load(model_id)
    print("loaded in %.0f s" % (time.time() - t0), flush=True)
    by_log = {}
    for it in items:
        by_log.setdefault(it["log"], []).append(it)
    res = dict(task="28", model=model_id, small=small, seeds=seeds, sources=sources,
               config=dict(context_words=CONTEXT_WORDS, max_thought_chars=MAX_THOUGHT,
                           a="S(after | world before the own run) - S(after | before + the own run)",
                           c="the same with the own run replaced by another own run of the same log",
                           effect="a - c, per token of the paragraph"), rows=[])
    for log, group in by_log.items():
        pool = [it["thought"] for it in items]
        done = []
        for it in group:
            it["pool"] = pool
            r = score_one(model, tok, it, seeds)
            if r:
                done.append(it)
            if len(done) % 5 == 0:
                print("  %s %d/%d  %.0f s" % (log, len(done), len(group), time.time() - t0), flush=True)
        res["rows"].append(dict(log=log, source=group[0]["source"], n=len(done),
                                a=stats([x["a"] for x in done]), c=stats([x["c"] for x in done]),
                                effect=stats([x["effect"] for x in done]),
                                share_a_gt_c=round(sum(1 for x in done if x["a"] > x["c"]) / max(len(done), 1), 3),
                                items=[{k: it[k] for k in ("index", "a", "c", "effect", "thought", "after")} for it in done]))
        json.dump(res, open(os.path.join(HERE, "out", "results_%s.json" % tag), "w"), ensure_ascii=False, indent=1)
    pos = []
    for i, p in enumerate(POSITIVE[: 4 if small else len(POSITIVE)]):
        v, _ = utility(model, tok, p["before"], p["thought"], p["after"])
        rand = [x for j, x in enumerate(POSITIVE) if j != i][0]["thought"]
        cv, _ = utility(model, tok, p["before"], rand, p["after"])
        pos.append(dict(i=i, a=v, c=cv, effect=v - cv, after=p["after"]))
    res["positive_control"] = dict(n=len(pos), a=stats([p["a"] for p in pos]), effect=stats([p["effect"] for p in pos]),
                                   items=pos)
    json.dump(res, open(os.path.join(HERE, "out", "results_%s.json" % tag), "w"), ensure_ascii=False, indent=1)
    for r in res["rows"]:
        print("%-32s n=%-3d a=%.3f c=%.3f effect=%.3f (±%.3f) share_a>c=%.2f" % (
            r["log"], r["n"], r["a"]["mean"], r["c"]["mean"], r["effect"]["mean"], r["effect"]["sd"], r["share_a_gt_c"]), flush=True)
    print("positive control: a=%.3f effect=%.3f" % (res["positive_control"]["a"]["mean"], res["positive_control"]["effect"]["mean"]), flush=True)
    print("done in %.0f s" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
