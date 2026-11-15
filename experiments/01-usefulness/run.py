"""Task 01: usefulness of a thought — does a thought make the input that followed it less surprising.

The plan: docs/05-plan.md, task 1. The formula: docs/03-architecture.md, 4.8.
Three numbers per input from the world (all per token of the input, each from a pair of full passes over the same tokens):

  A  usefulness as in 4.8: S(after | the two thoughts before the last) - S(after | those two thoughts + the last thought)
  B  the literal reading of the plan: S(after | nothing) - S(after | the last three thoughts)
  C  the null for A: the same, but the last thought is replaced by a random thought of the same tape at least 20 steps away

A - C is the part of A that belongs to the content of the thought: C keeps the length and the style of the context.
Positive control: handwritten sets of three where "after" cannot be predicted without the thought (a number, a name, a cause,
a pronoun). Second control: Wikipedia lines of three sentences, before/thought/after are its sentences, true against foreign.
"""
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
TAPE_DIR = os.path.join(ROOT, "sketches", "stream", "out")
TAPES = ["senses", "senses_only", "agency", "homeo_senses"]
CHANNELS = [("мир", "[ощущение: мир]"), ("тело", "[ощущение: тело]"),
            ("время", "[ощущение: время]"), ("внутри", "[ощущение: внутри]")]
CONTENT_MARKER = {"мир": "»: ", "тело": "Видеокарта: "}
SEEDS = [20261115, 20261116, 20261117]
MIN_GAP = 20
MEANINGFUL = 0.05


def join(before, thought):
    return (before + "\n" + thought) if before else thought


def load_tape(name):
    path = os.path.join(TAPE_DIR, "stream_%s.jsonl" % name)
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    rows.sort(key=lambda r: r.get("step", 0))
    return rows


def content_span(tok, channel, text):
    """Token range of the line without its boilerplate; the whole line when there is no marker."""
    ids = lm.encode(tok, text)
    marker = CONTENT_MARKER.get(channel)
    if not marker:
        return 0, len(ids)
    i = text.find(marker)
    if i < 0:
        return 0, len(ids)
    pre = lm.encode(tok, text[:i + len(marker)])
    if ids[:len(pre)] == pre:
        return len(pre), len(ids)
    return 0, len(ids)


def collect(small):
    items = []
    for name in TAPES:
        rows = load_tape(name)
        thoughts = [(r.get("thought") or "").strip() for r in rows]
        steps = [r.get("step", i + 1) for i, r in enumerate(rows)]
        for k, r in enumerate(rows):
            if k < 1 or not thoughts[k - 1]:
                continue
            pool = [thoughts[j] for j in range(len(rows))
                    if abs(steps[j] - steps[k]) >= MIN_GAP and j != k - 1 and thoughts[j]]
            if not pool:
                continue
            for note in (r.get("notes") or []):
                for channel, prefix in CHANNELS:
                    if not note.startswith(prefix):
                        continue
                    items.append(dict(
                        file=name, channel=channel, step=steps[k], after=note.strip(),
                        before_a="\n".join(t for t in thoughts[max(0, k - 3):k - 1] if t),
                        thought_a=thoughts[k - 1],
                        before_b="",
                        thought_b="\n".join(t for t in thoughts[max(0, k - 3):k] if t),
                        foreign_pool=pool))
    if small:
        keep, seen = [], {}
        for it in items:
            c = seen.get(it["channel"], 0)
            if c < (6 if it["channel"] == "мир" else 2):
                keep.append(it)
                seen[it["channel"]] = c + 1
        items = keep
    return items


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
    dict(before="Он сказал что-то на незнакомом языке и выжидательно посмотрел на меня.",
         thought="Это был ирландский: он произнёс «go raibh maith agat», что значит «спасибо».",
         after="«Go raibh maith agat», — повторил я."),
    dict(before="Экспедиция вышла из Архангельска на шхуне.",
         thought="Острова Вайгач она достигла 14 августа 1911 года.",
         after="14 августа 1911 года шхуна встала у Вайгача."),
    dict(before="В коробке лежали катушки с плёнкой.",
         thought="Их было ровно 42, и три из них оказались испорчены.",
         after="Значит, целых катушек осталось 39."),
    dict(before="На фотографии было крупное насекомое с жёлтыми кольцами на брюшке.",
         thought="Это булавобрюх Болтона, или кордулегастер кольчатый, — вид стрекоз семейства Cordulegastridae.",
         after="Кордулегастер кольчатый — так определил его энтомолог."),
    dict(before="В таблице не хватало одного обозначения.",
         thought="Символ калия — K, от латинского kalium.",
         after="Значит, в пустой клетке должно стоять K."),
    dict(before="Мы стояли на площади и выбирали, куда идти.",
         thought="Собор был за спиной, а река — в двух кварталах прямо.",
         after="Мы пошли прямо, к реке, оставив собор за спиной."),
    dict(before="Все стихи в сборнике написаны после 1920 года.",
         thought="Самое раннее стихотворение датировано 1923 годом.",
         after="Значит, стихов до 1920 года в сборнике нет."),
    dict(before="Прибор показывал странные значения.",
         thought="Датчик был подключён к каналу A2, а не к A0, как написано в инструкции.",
         after="Ошибка была в том, что датчик стоял на канале A2."),
]


def sentences(text):
    body = re.sub(r"^\[[^\]]*\]\s*", "", text)
    body = re.sub(r"^Случайная страница Википедии — «[^»]*»:\s*", "", body)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", body) if s.strip()]


def natural_control(limit):
    out = []
    for name in TAPES:
        for r in load_tape(name):
            for note in (r.get("notes") or []):
                if not note.startswith("[ощущение: мир]"):
                    continue
                s = sentences(note)
                if len(s) < 3 or min(len(x.split()) for x in s[:3]) < 5:
                    continue
                out.append(dict(file=name, step=r.get("step"), before=s[0], thought=s[1], after=s[2]))
    return out[:limit]


def pair(model, tok, before, thought, after):
    ids, s_without = lm.surprise(model, tok, after, context=before)
    _, s_with = lm.surprise(model, tok, after, context=join(before, thought))
    return ids, s_without, s_with


def utility(model, tok, ctx_without, ctx_with, after):
    """(sum of surprise without the middle part - sum with it) per token of `after`, contexts given whole."""
    ids, s0 = lm.surprise(model, tok, after, context=ctx_without)
    _, s1 = lm.surprise(model, tok, after, context=ctx_with)
    n = len(ids)
    if not n:
        return None
    return (sum(s0) - sum(s1)) / n


def action_variant(model, tok):
    """4.8 with the action kept in both contexts: S(after|before,a) - S(after|before,thought,a), against the same without a.

    In the `agency` tape the action ("смотрю") was cut out of the thought and kept in the `action` field; the world's answer
    (a random page) arrives at the next step. So the two computations can be compared on the looks that were answered.
    """
    rows = load_tape("agency")
    thoughts = [(r.get("thought") or "").strip() for r in rows]
    items = []
    for k, r in enumerate(rows):
        if k < 2 or not thoughts[k - 1]:
            continue
        prev = rows[k - 1]
        action = (prev.get("action") or "").strip()
        if not action or prev.get("step", 0) + 1 != r.get("step", 0):
            continue
        before = "\n".join(t for t in thoughts[max(0, k - 3):k - 1] if t)
        m = thoughts[k - 1]
        for note in (r.get("notes") or []):
            if not note.startswith("[ощущение: мир]"):
                continue
            after = note.strip()
            without_action = utility(model, tok, before, join(before, m), after)
            with_action = utility(model, tok, join(before, action), join(join(before, m), action), after)
            items.append(dict(step=r.get("step"), action=action, without_action=without_action,
                              with_action=with_action, m=m[:300], after=after[:300]))
    if not items:
        return dict(n=0)
    diff = [it["with_action"] - it["without_action"] for it in items]
    return dict(n=len(items),
                without_action=stats([it["without_action"] for it in items]),
                with_action=stats([it["with_action"] for it in items]),
                difference=stats(diff), items=items)


def score(model, tok, it, seeds, channel=None):
    ch = channel or it["channel"]
    ids, s_without, s_with = pair(model, tok, it["before_a"], it["thought_a"], it["after"])
    if not ids:
        return None
    n = len(ids)
    diff = [a - b for a, b in zip(s_without, s_with)]
    it["a_full"] = sum(diff) / n
    it["s_without"] = sum(s_without) / n
    it["s_with"] = sum(s_with) / n
    c0, c1 = content_span(tok, ch, it["after"])
    it["n_tokens"] = n
    it["n_content"] = max(c1 - c0, 1)
    it["a_content"] = sum(diff[c0:c1]) / it["n_content"] if c1 > c0 else it["a_full"]

    _, b_without, b_with = pair(model, tok, it["before_b"], it["thought_b"], it["after"])
    it["b_full"] = (sum(b_without) - sum(b_with)) / n
    bdiff = [a - b for a, b in zip(b_without, b_with)]
    it["b_content"] = sum(bdiff[c0:c1]) / it["n_content"] if c1 > c0 else it["b_full"]

    rng = random.Random()
    it["c_full"], it["c_content"], it["foreign"] = {}, {}, {}
    for seed in seeds:
        rng.seed("%s|%s|%s|%s" % (seed, it["file"], it["step"], it["after"][:40]))
        foreign = rng.choice(it["foreign_pool"])
        _, f_without, f_with = pair(model, tok, it["before_a"], foreign, it["after"])
        fdiff = [a - b for a, b in zip(f_without, f_with)]
        it["c_full"][str(seed)] = sum(fdiff) / n
        it["c_content"][str(seed)] = sum(fdiff[c0:c1]) / it["n_content"] if c1 > c0 else it["c_full"][str(seed)]
        it["foreign"][str(seed)] = foreign[:200]
    it["c_mean"] = sum(it["c_full"].values()) / len(seeds)
    it["c_content_mean"] = sum(it["c_content"].values()) / len(seeds)
    it["effect_full"] = it["a_full"] - it["c_mean"]
    it["effect_content"] = it["a_content"] - it["c_content_mean"]
    return it


def sign_p(k, n):
    if n <= 0:
        return 1.0
    probs = [math.comb(n, i) for i in range(n + 1)]
    obs = probs[k]
    tail = sum(p for p in probs if p <= obs)
    return min(1.0, tail / (2 ** n))


def stats(vals):
    v = sorted(x for x in vals if x == x)
    n = len(v)
    if n == 0:
        return dict(n=0)
    m = sum(v) / n
    sd = (sum((x - m) ** 2 for x in v) / (n - 1)) ** 0.5 if n > 1 else 0.0
    med = v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
    pos = sum(1 for x in v if x > 0)
    return dict(n=n, mean=round(m, 4), sd=round(sd, 4), median=round(med, 4),
                share_positive=round(pos / n, 3), sign_test_p=round(sign_p(pos, n), 4),
                share_abs_ge_005=round(sum(1 for x in v if abs(x) >= MEANINGFUL) / n, 3),
                q10=round(v[int(0.1 * (n - 1))], 4), q90=round(v[int(0.9 * (n - 1))], 4),
                min=round(v[0], 4), max=round(v[-1], 4))


def example(it, key="effect_content"):
    return dict(file=it["file"], channel=it["channel"], step=it["step"],
                a_full=round(it["a_full"], 4), a_content=round(it["a_content"], 4),
                c_mean=round(it["c_mean"], 4), c_content_mean=round(it["c_content_mean"], 4),
                effect_full=round(it["effect_full"], 4), effect_content=round(it["effect_content"], 4),
                s_without=round(it["s_without"], 3), s_with=round(it.get("s_with", 0.0), 3),
                before=it["before_a"][-400:], thought=it["thought_a"][:400], after=it["after"][:400],
                foreign=it["foreign"][str(sorted(it["foreign"])[0])])


def main():
    small = "--small" in sys.argv
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    seeds = SEEDS[:1] if small else SEEDS
    model, tok = lm.load(model_id)
    t0 = time.time()
    res = dict(task="01", model=model_id, small=small, seeds=seeds,
               started=time.strftime("%Y-%m-%d %H:%M"), config=dict(
                   tapes=TAPES, channels=[c for c, _ in CHANNELS], min_gap_steps=MIN_GAP,
                   a="A: S(after|two thoughts before the last) - S(after|those + the last thought)",
                   b="B: S(after|nothing) - S(after|last three thoughts)",
                   c="C: A with the last thought replaced by a random thought of the same tape, >=%d steps away" % MIN_GAP,
                   score="nats per token of the input as plain text, the context is not scored",
                   caveat="the streams were written by Qwen3.8-27B, the scorer is %s" % model_id))

    items = collect(small)
    print("items: %d" % len(items), flush=True)
    for i, it in enumerate(items):
        score(model, tok, it, seeds)
        if (i + 1) % 25 == 0:
            el = time.time() - t0
            print("%d/%d in %.0f s, %.1f s per item, ETA %.0f s"
                  % (i + 1, len(items), el, el / (i + 1), el / (i + 1) * (len(items) - i - 1)), flush=True)

    by_channel = {}
    for ch, _ in CHANNELS:
        sel = [it for it in items if it["channel"] == ch]
        if sel:
            by_channel[ch] = dict(
                n=len(sel),
                a_full=stats([it["a_full"] for it in sel]),
                a_content=stats([it["a_content"] for it in sel]),
                b_full=stats([it["b_full"] for it in sel]),
                c_full=stats([it["c_mean"] for it in sel]),
                effect_full=stats([it["effect_full"] for it in sel]),
                effect_content=stats([it["effect_content"] for it in sel]),
                paired_share_a_gt_c=round(sum(1 for it in sel if it["a_full"] > it["c_mean"]) / len(sel), 3),
                paired_share_a_gt_c_content=round(sum(1 for it in sel if it["a_content"] > it["c_content_mean"]) / len(sel), 3))
    res["primary"] = by_channel
    res["primary_all"] = dict(
        n=len(items),
        a_full=stats([it["a_full"] for it in items]),
        a_content=stats([it["a_content"] for it in items]),
        b_full=stats([it["b_full"] for it in items]),
        effect_full=stats([it["effect_full"] for it in items]),
        effect_content=stats([it["effect_content"] for it in items]),
        paired_share_a_gt_c=round(sum(1 for it in items if it["a_full"] > it["c_mean"]) / len(items), 3),
        paired_share_a_gt_c_content=round(sum(1 for it in items if it["a_content"] > it["c_content_mean"]) / len(items), 3))

    pos = [dict(x) for x in POSITIVE]
    if small:
        pos = pos[:4]
    for i, it in enumerate(pos):
        it["file"] = "positive"
        it["step"] = i
        it["before_a"], it["thought_a"] = it["before"], it["thought"]
        it["before_b"], it["thought_b"] = "", it["thought"]
        it["foreign_pool"] = [POSITIVE[j]["thought"] for j in range(len(POSITIVE)) if j != i]
        score(model, tok, it, seeds, channel="positive")
    res["positive_control"] = dict(
        n=len(pos), items=[dict(step=it["step"], a_full=round(it["a_full"], 4),
                                c_mean=round(it["c_mean"], 4), effect_full=round(it["effect_full"], 4),
                                before=it["before_a"], thought=it["thought_a"], after=it["after"]) for it in pos],
        a_full=stats([it["a_full"] for it in pos]), c_full=stats([it["c_mean"] for it in pos]),
        effect_full=stats([it["effect_full"] for it in pos]),
        share_a_gt_c=round(sum(1 for it in pos if it["a_full"] > it["c_mean"]) / len(pos), 3))

    nat = natural_control(4 if small else 30)
    for i, it in enumerate(nat):
        it["channel"] = "natural"
        it["before_a"], it["thought_a"] = it["before"], it["thought"]
        it["before_b"], it["thought_b"] = "", it["thought"]
        it["foreign_pool"] = [nat[j]["thought"] for j in range(len(nat)) if j != i]
        score(model, tok, it, seeds, channel="natural")
    res["natural_control"] = dict(
        n=len(nat), items=[dict(step=it["step"], a_full=round(it["a_full"], 4), c_mean=round(it["c_mean"], 4),
                                effect_full=round(it["effect_full"], 4), before=it["before_a"],
                                thought=it["thought_a"], after=it["after"]) for it in nat],
        a_full=stats([it["a_full"] for it in nat]), effect_full=stats([it["effect_full"] for it in nat]),
        share_a_gt_c=round(sum(1 for it in nat if it["a_full"] > it["c_mean"]) / max(len(nat), 1), 3))

    res["action_variant"] = action_variant(model, tok) if not small else dict(n=0, note="not run in --small")

    ranked = sorted(items, key=lambda it: it["effect_content"])
    res["bottom20_by_effect_content"] = [example(it) for it in ranked[:20]]
    res["top20_by_effect_content"] = [example(it) for it in ranked[-20:][::-1]]
    ranked_full = sorted(items, key=lambda it: it["effect_full"])
    res["bottom20_by_effect_full"] = [example(it) for it in ranked_full[:20]]
    res["top20_by_effect_full"] = [example(it) for it in ranked_full[-20:][::-1]]
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    with open(os.path.join(HERE, "out", "items.json"), "w", encoding="utf-8") as f:
        json.dump([example(it) for it in items], f, ensure_ascii=False, indent=1)
    res["seconds"] = round(time.time() - t0, 1)

    out = "out/results_small.json" if small else "results.json"
    with open(os.path.join(HERE, out), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("written %s in %.0f s" % (out, res["seconds"]), flush=True)
    print(json.dumps({k: res[k] for k in ("primary_all", "positive_control", "natural_control", "action_variant")},
                     ensure_ascii=False, indent=1)[:4000], flush=True)


if __name__ == "__main__":
    main()
