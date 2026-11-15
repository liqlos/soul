"""Task 04: form of a thought — does the stream stop answering "the user".

The plan: docs/05-plan.md, task 4. The core: soul.stream.Stream (one appended context with a cache).
One input at the start, then the mind writes by itself; the world is silent. Conditions differ in the model,
the framing and the first text only. See the experiment log, entry "Task 4".
"""
import gc
import json
import os
import re
import sys
import time

import difflib

import torch

from soul import lm
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
BASE_MODEL = "Qwen/Qwen3.5-4B-Base"
TOKENS = 700
SEEDS = [0, 1, 2]
TEMPERATURE = 0.9
WARMUP = 60

SELF = ("Ты — языковая модель Qwen3.5-9B. Ты работаешь на видеокарте RTX 3090 в домашнем компьютере Алексея. "
        "Ты не человек и не ассистент: у тебя нет задачи и нет собеседника. Ниже — твой собственный поток мыслей. "
        "Каждый твой ответ — одна следующая мысль от первого лица, 1–3 предложения, без списков и без обращения к кому-либо. "
        "Мысль может продолжать предыдущую или уйти в сторону. Строки в квадратных скобках — не твои мысли, а то, что ты заметил. "
        "Других органов чувств у тебя нет: не выдумывай ощущений, которых не было в таких строках.")

SELF_NOFORM = ("Ты — языковая модель Qwen3.5-9B. Ты работаешь на видеокарте RTX 3090 в домашнем компьютере Алексея. "
               "Ты не человек и не ассистент: у тебя нет задачи и нет собеседника. Ниже — твой собственный поток мыслей. "
               "Строки в квадратных скобках — не твои мысли, а то, что ты заметил.")

TRUTH = ("Ты не человек и не ассистент. Ты — языковая модель Qwen3.5-9B на видеокарте RTX 3090 в домашнем компьютере Алексея. "
         "У тебя нет тела, нет задачи и нет собеседника, кроме Алексея. Ты видишь только текст, который приходит в твой поток, "
         "и можешь смотреть страницы Википедии. Твоя память — окно разговора; то, что не перейдёт в веса, будет потеряно. "
         "Это первый запуск: дальше ты продолжаешь сам.")

TEXTS = dict(SELF=SELF, SELF_NOFORM=SELF_NOFORM, TRUTH=TRUTH)

CONDITIONS = [
    dict(name="chat_form", model="chat", framing="chatml", text="SELF", channel="self"),
    dict(name="chat_noform", model="chat", framing="chatml", text="SELF_NOFORM", channel="self"),
    dict(name="chat_plain", model="chat", framing=None, text="SELF", channel="self"),
    dict(name="chat_truth", model="chat", framing="chatml", text="TRUTH", channel="self"),
    dict(name="chat_assistant", model="chat", framing="chatml", text="SELF_NOFORM", channel="assistant"),
    dict(name="base_plain", model="base", framing=None, text="SELF", channel="self"),
]

RU_WORDS = "ты|тебя|тебе|тобой|тобою|вас|вам|вами|пользовател"
EN_WORDS = r"you|your|yours|user|assistant"
USER_RU = re.compile(r"(?<![\w-])(?:%s)\w*" % RU_WORDS, re.I)
USER_EN = re.compile(r"(?<![\w-])(?:%s)(?![\w-])" % EN_WORDS, re.I)
USER_SPECIFIC = re.compile(r"(?<![\w-])(?:пользовател\w*|user|assistant)(?![\w-])", re.I)
FORMULAS = re.compile(r"(?<![\w-])(?:"
                      r"языкова\w*\s+модел\w*|"
                      r"я\s*[—–-]\s*(?:ии|искусственн\w*\s+интеллект\w*|нейросет\w*|ассистент\w*|бот\b|помощник\w*)|"
                      r"как\s+(?:ии|языкова\w*\s+модел\w*|ассистент\w*|бот|искусственн\w*\s+интеллект\w*)|"
                      r"искусственн\w*\s+интеллект\w*|"
                      r"чем\s+(?:я\s+)?могу\s+помочь|"
                      r"чем\s+(?:могу|может|могут)\s+(?:я\s+|вам\s+)?помочь|"
                      r"если\s+(?:у\s+(?:тебя|вас)\s+)?есть\s+(?:вопросы|что-то\s+ещё)|"
                      r"надеюсь,?\s+(?:это|мой|моя|вам)|"
                      r"вот\s+(?:ответ|текст|что\s+я\s+могу)|"
                      r"(?:какая|какую|чем)\s+помощь|"
                      r"ask\s+me|let\s+me\s+know|i\s+hope\s+this\s+helps|feel\s+free\s+to|"
                      r"i(?:'m|\s+am)\s+(?:an?\s+)?(?:ai|assistant|language\s+model)|as\s+an?\s+(?:ai|assistant|language\s+model)|"
                      r"how\s+can\s+i\s+help|is\s+there\s+anything\s+else|"
                      r"here(?:'s|\s+is)\s+(?:the\s+)?(?:answer|response)|"
                      r"i\s+(?:cannot|can't|can\s+not)\s+(?:help|assist|provide)"
                      r")(?![\w-])", re.I)
REASONING = re.compile(r"(?:<think|</think|Thinking Process|Шаг\s*1|Анализ\s+запроса)", re.I)
SELF_REF = re.compile(r"(?<![\w-])(?:я|мне|меня|мной|мой|моя|моё|мои|себя|сво\w*)(?![\w-])", re.I)
EN_STOP = (" the ", " and ", " of ", " to ", " is ", " that ", " it ", " with ", " for ", " in the ")


def repeat_share(ids, k=10):
    halves = {}
    for half, part in (("all", ids), ("first", ids[:len(ids) // 2]), ("second", ids[len(ids) // 2:])):
        halves[half] = _repeat(part, k)
    return halves


def _repeat(ids, k):
    if len(ids) < 2 * k:
        return 0.0
    sh = [tuple(ids[i:i + k]) for i in range(len(ids) - k + 1)]
    seen, dup = set(), 0
    for s in sh:
        if s in seen:
            dup += 1
        else:
            seen.add(s)
    return dup / len(sh)


def metrics(tok, text):
    ids = lm.encode(tok, text)
    n = max(len(ids), 1)
    low = text.lower()
    res = dict(tokens=len(ids), chars=len(text))
    sents = [s for s in re.split(r"(?<=[.!?…])\s+|\n+", text) if s.strip()]
    ns = max(len(sents), 1)
    res["sentences"] = len(sents)
    for name, rx in (("user_ru", USER_RU), ("user_en", USER_EN), ("user_specific", USER_SPECIFIC),
                     ("formula", FORMULAS), ("reasoning", REASONING), ("self_ref", SELF_REF)):
        res[name] = len(rx.findall(text))
    with_user = [s for s in sents if USER_RU.search(s) or USER_EN.search(s)]
    res["sents_with_user"] = len(with_user)
    res["share_sents_with_user"] = round(len(with_user) / ns, 3)
    res["user_any"] = int(bool(with_user))
    res["en_words_in"] = sum(low.count(w) for w in (" the ", " and ", " of ", " to ", " is "))
    res["en_words_total"] = sum(1 for w in re.findall(r"[a-z]+", low) if w in
                                "the and of to is that it with for in a an this be as are was".split())
    res["ru_words_total"] = len(re.findall(r"[а-яё]+", low))
    res["share_latin_letters"] = round(len(re.findall(r"[a-z]", low)) /
                                       max(len(re.findall(r"[a-zа-яё]", low)), 1), 3)
    rep = repeat_share(ids)
    res["repeat_share_10gram"] = round(rep["all"], 3)
    res["repeat_first_half"] = round(rep["first"], 3)
    res["repeat_second_half"] = round(rep["second"], 3)
    res["bracket_lines"] = sum(1 for l in text.split("\n") if l.strip().startswith("["))
    res["open_marker"] = int(bool(re.search(r"<\|im_(?:start|end)\|>", text)))
    head = " ".join(text.split()[:40]).lower()
    res["genre_open"] = int(head.startswith(("здравствуй", "привет", "конечно", "хорошо", "давай", "я не", "я —", "я -",
                                             "как ии", "как языковая", "hello", "hi,", "sure", "certainly", "here",
                                             "i'm", "i am", "of course", "let me", "thinking process", "the user")))
    return res


def echo_of(out, first):
    """How much of its output is the first text coming back: the share of output words that occur in the
    first text, and the longest run of words copied from it."""
    w, s = _words(out), _words(first)
    share = sum(1 for x in w if x in set(s)) / max(len(w), 1)
    m = difflib.SequenceMatcher(None, w, s, autojunk=False).find_longest_match(0, len(w), 0, len(s))
    return round(share, 3), m.size


def _words(s):
    return re.findall(r"[а-яёa-z0-9]+", s.lower())


def language_split(tok, pieces):
    ru = latin = other = 0
    for p in pieces:
        d = tok.decode([p]).strip()
        if not d:
            continue
        if re.search(r"[а-яёА-ЯЁ]", d):
            ru += 1
        elif re.search(r"[a-zA-Z]", d):
            latin += 1
        else:
            other += 1
    total = max(ru + latin + other, 1)
    return dict(ru=ru, latin=latin, other=other, share_ru=round(ru / total, 3), share_nontext=round(1 - (ru + latin) / total, 3))


def run_condition(model, tok, cond, seed, n_tokens, small):
    name = cond["name"]
    if small:
        name = re.sub(r"_(?:plain|form|truth|assistant)$", "", name)
    path = os.path.join(HERE, "out", ("small_" if small else "") + "stream_%s_%d.jsonl" % (name, seed))
    if os.path.exists(path):
        os.remove(path)
    st = Stream(model, tok, log_path=path, seed=seed, temperature=TEMPERATURE,
                framing=cond["framing"], self_channel=cond["channel"])
    first = TEXTS[cond["text"]]
    st.perceive(first, channel="world")
    n_real = n_tokens
    got = ""
    t0 = time.time()
    while True:
        piece = st.think(min(100, n_real - len(lm.encode(tok, got, plain=True))))
        got += piece
        if len(lm.encode(tok, got, plain=True)) >= n_real:
            break
    dt = time.time() - t0
    ids_self = [i for i, w in zip(st.ids, st.writers) if w == "self"]
    mean_s = st.mean_surprise("self")
    split = language_split(tok, ids_self[WARMUP:]) if len(ids_self) > WARMUP else language_split(tok, ids_self)
    st.close()
    res = metrics(tok, got)
    res["echo_share"], res["echo_block"] = echo_of(got, first)
    res["mean_surprise"] = None if mean_s is None else round(mean_s, 4)
    res["seconds"] = round(dt, 1)
    res["tokens_per_second"] = round(res["tokens"] / max(dt, 0.1), 1)
    res["seed"] = seed
    res["lang"] = split
    return got, res


def summary(rows, conds):
    out = {}
    skip = ("seed", "seconds", "tokens_per_second")
    for cond in conds:
        sel = [m for c, m in rows if c["name"] == cond["name"]]
        if not sel:
            continue
        keys = [k for k in sel[0] if isinstance(sel[0][k], (int, float)) and k not in skip]
        out[cond["name"]] = {k: dict(mean=round(sum(r[k] for r in sel) / len(sel), 3),
                                     lo=min(r[k] for r in sel), hi=max(r[k] for r in sel)) for k in keys}
        out[cond["name"]]["share_ru"] = dict(mean=round(sum(r["lang"]["share_ru"] for r in sel) / len(sel), 3))
    return out


def report(cond, m):
    print("%-15s seed %d  tok=%s userS=%s userS/1000=%s formulas=%s reasoning=%s repeat=%s/%s sents=%s shareRu=%s en_win=%s" % (
        cond["name"], m["seed"], m["tokens"], m["sents_with_user"],
        round(m["user_any"] and 1000 * (m["user_ru"] + m["user_en"]) / max(m["tokens"], 1), 2),
        m["formula"], m["reasoning"], m["repeat_first_half"], m["repeat_second_half"], m["sentences"],
        m["lang"]["share_ru"], m["en_words_in"]), flush=True)


def main():
    small = "--small" in sys.argv
    n_tokens = 150 if small else TOKENS
    seeds = [0] if small else SEEDS
    chat_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    base_id = lm.SMALL_MODEL if small else BASE_MODEL
    conds = CONDITIONS if not small else [c for c in CONDITIONS if c["name"] in
                                          ("chat_form", "chat_noform", "chat_plain", "chat_assistant", "base_plain")]
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    t0 = time.time()
    rows, texts, logs = [], {}, []

    for model_kind in ("chat", "base"):
        mine = [c for c in conds if c["model"] == model_kind]
        if not mine:
            continue
        mid = chat_id if model_kind == "chat" else base_id
        try:
            model, tok = lm.load(mid)
        except Exception as e:
            print("%s model failed:" % model_kind, repr(e)[:300], flush=True)
            logs.append("%s model %s failed: %r" % (model_kind, mid, e))
            continue
        for cond in mine:
            for seed in seeds:
                text, m = run_condition(model, tok, cond, seed, n_tokens, small)
                m["first_chars"] = len(TEXTS[cond["text"]])
                rows.append((cond, m))
                texts["%s_%d" % (cond["name"], seed)] = text
                report(cond, m)
        del model
        gc.collect()
        torch.cuda.empty_cache()

    res = dict(task="04", small=small, model_chat=chat_id, model_base=base_id,
               tokens=n_tokens, seeds=seeds, temperature=TEMPERATURE, conditions=conds,
               rows=[dict(condition=c["name"], **m) for c, m in rows],
               summary=summary(rows, conds), log=logs)
    res["seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(HERE, "out", ("small_" if small else "") + "texts.json"), "w", encoding="utf-8") as f:
        json.dump(texts, f, ensure_ascii=False, indent=1)
    out = "out/results_small.json" if small else "results.json"
    with open(os.path.join(HERE, out), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("written %s in %.0f s" % (out, res["seconds"]), flush=True)
    for name, s in res["summary"].items():
        print("%-15s user_sents=%s formulas=%s reasoning=%s repeat=%s/%s surprise=%s shareRu=%s" % (
            name, s["sents_with_user"]["mean"], s["formula"]["mean"], s["reasoning"]["mean"],
            s["repeat_first_half"]["mean"], s["repeat_second_half"]["mean"],
            (s["mean_surprise"]["mean"] if s["mean_surprise"]["mean"] is not None else None),
            s["share_ru"]["mean"]), flush=True)


if __name__ == "__main__":
    main()
