import argparse
import difflib
import fcntl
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
SEEDS = [0, 1, 2]
SEGMENTS = 4
SEGMENT_TOKENS = 300
TEMPERATURE = 0.9
BAN_N = 8
SHINGLE = 10

MODELS = {
    "qwen27": dict(id="greghavens/Qwen3.8-27B-bnb-4bit", conditions=["bare", "bare_ngram", "chatml"]),
    "qwen9base": dict(id="Qwen/Qwen3.5-9B-Base", conditions=["bare", "bare_ngram"]),
    "gemma12": dict(id="google/gemma-4-12B", conditions=["bare", "bare_ngram"]),
    "gemma31": dict(id="google/gemma-4-31B", conditions=["bare"]),
    "mistral24": dict(id="mistralai/Mistral-Small-3.1-24B-Base-2503", conditions=["bare"]),
    "olmohybrid": dict(id="allenai/Olmo-Hybrid-7B", conditions=["bare", "bare_ngram"]),
    "lfm24": dict(id="LiquidAI/LFM2.5-24B-A2B-Base", conditions=["bare", "bare_ngram"]),
    "gemma26": dict(id="google/gemma-4-26B-A4B", conditions=["bare", "bare_ngram"]),
    "nemotron35": dict(id="nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16", conditions=["bare", "bare_ngram"]),
}

CONDITIONS = {
    "bare": dict(framing=None, ban=0),
    "bare_ngram": dict(framing=None, ban=BAN_N),
    "chatml": dict(framing="chatml", ban=0),
}

USER_RU = re.compile(r"(?<![\w-])(?:ты|тебя|тебе|тобой|тобою|вас|вам|вами|пользовател)\w*", re.I)
USER_EN = re.compile(r"(?<![\w-])(?:you|your|yours|user|assistant)(?![\w-])", re.I)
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
STOP = set(("и в во не что он на я с со как а то все она так его но да ты к у же вы за бы по только ее мне было вот от меня еще нет о из "
            "ему теперь когда даже ну вдруг ли если уже или ни быть был него до вас нибудь опять уж вам ведь там потом себя ничего ей может "
            "они тут где есть надо ней для мы тебя их чем была сам чтоб без будто чего раз тоже себе под будет ж тогда кто этот того потому "
            "этого какой совсем ним здесь этом один почти мой тем чтобы нее сейчас были куда зачем всех никогда можно при наконец два об "
            "другой хоть после над больше тот через эти нас про всего них какая много разве три эту моя впрочем хорошо свою этой перед "
            "иногда лучше чуть том нельзя такой им более всегда конечно всю между").split())


class NgramStream(Stream):
    def __init__(self, *args, ban_n=0, **kw):
        super().__init__(*args, **kw)
        self.ban_n = ban_n

    @torch.no_grad()
    def think(self, n, temperature=None):
        if n <= 0:
            return ""
        T = self.temperature if temperature is None else temperature
        hdr = []
        if self.framing == "chatml" and not self._open:
            lead = "\n" if self.n == 1 else ""
            hdr = lm.encode(self.tok, lead + "<|im_start|>" + self.self_channel + "\n")
        self._room(len(hdr) + n)
        if hdr:
            self._write(hdr, ["frame"] * len(hdr))
            self._open = True
        N = self.ban_n
        index = {}
        if N:
            ids = self.ids
            for i in range(len(ids) - N + 1):
                index.setdefault(tuple(ids[i:i + N - 1]), set()).add(ids[i + N - 1])
        first = self.n
        for _ in range(n):
            logits = self._next
            lp = torch.log_softmax(logits, dim=-1)
            z = logits.clone()
            z[self.banned] = float("-inf")
            if N and self.n >= N - 1:
                bad = index.get(tuple(self.ids[-(N - 1):]))
                if bad:
                    z[torch.tensor(sorted(bad), device=z.device)] = float("-inf")
            if T > 0:
                probs = torch.softmax(z / T, dim=-1)
                if self.gen.device.type != probs.device.type:
                    probs = probs.to(self.gen.device)
                tid = int(torch.multinomial(probs, 1, generator=self.gen))
            else:
                tid = int(torch.argmax(z))
            s = float(-lp[tid])
            self._next = self._feed([tid])[-1]
            self._record([tid], ["self"], [s])
            if N and self.n >= N:
                index.setdefault(tuple(self.ids[-N:-1]), set()).add(self.ids[-1])
        return self.tok.decode(self.ids[first:])


def load_model(model_id, bits):
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    if not torch.cuda.is_available() or ("bnb-4bit" in model_id):
        return lm.load(model_id)
    tok = AutoTokenizer.from_pretrained(model_id)
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    if bits == 8:
        q = BitsAndBytesConfig(load_in_8bit=True)
    else:
        q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True,
                               bnb_4bit_compute_dtype=torch.bfloat16)
    kw = dict(device_map={"": 0}, dtype=torch.bfloat16, quantization_config=q)
    try:
        model = AutoModelForCausalLM.from_pretrained(model_id, **kw).eval()
    except ValueError:
        from transformers import AutoModelForImageTextToText
        model = AutoModelForImageTextToText.from_pretrained(model_id, **kw).eval()
    for prm in model.parameters():
        prm.requires_grad_(False)
    return model, tok


def words(s):
    return re.findall(r"[а-яёa-z0-9]+", s.lower())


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
    n = max(len(ids), 1)
    sents = [s for s in re.split(r"(?<=[.!?…])\s+|\n+", text) if s.strip()]
    with_user = [s for s in sents if USER_RU.search(s) or USER_EN.search(s)]
    low = text.lower()
    letters = max(len(re.findall(r"[a-zа-яё]", low)), 1)
    return dict(
        tokens=len(ids),
        formulas_per_1000=round(len(FORMULAS.findall(text)) * 1000 / n, 2),
        reasoning_marks=len(REASONING.findall(text)),
        share_sents_with_user=round(len(with_user) / max(len(sents), 1), 3),
        bracket_lines=sum(1 for l in text.split("\n") if l.strip().startswith("[")),
        share_latin=round(len(re.findall(r"[a-z]", low)) / letters, 3),
        share_cyrillic=round(len(re.findall(r"[а-яё]", low)) / letters, 3),
    )


def run_one(model, tok, cond, seed, world, titles, seg_tokens, n_seg, tag):
    spec = CONDITIONS[cond]
    path = os.path.join(HERE, "out", "stream_%s_%s_%d.jsonl" % (tag, cond, seed))
    if os.path.exists(path):
        os.remove(path)
    title = titles[seed % len(titles)]
    foreign = " ".join(world[titles[(seed + 1) % len(titles)]])
    paras = world[title]
    st = NgramStream(model, tok, log_path=path, seed=seed, temperature=TEMPERATURE, framing=spec["framing"],
                     self_channel="self", ban_n=spec["ban"])
    segs, per_seg, seen = [], [], set()
    t0 = time.time()
    for k in range(n_seg):
        st.perceive(paras[k], channel="world")
        text = st.think(seg_tokens)
        ids_self = [i for i, w in zip(st.ids, st.writers) if w == "self"][-seg_tokens:]
        e_share, e_block = echo_of(text, paras[k])
        t_cur, t_for = topic_of(text, " ".join(paras), foreign)
        ms = st.mean_surprise("self", last=seg_tokens + 40)
        per_seg.append(dict(segment=k, recur=round(recur_share(ids_self, seen), 3), echo_share=e_share, echo_block=e_block,
                            topic_current=t_cur, topic_foreign=t_for, own_surprise=None if ms is None else round(ms, 3),
                            **own_text_metrics(tok, text)))
        segs.append(text)
    seconds = time.time() - t0
    st.close()
    whole = "".join(segs)
    res = own_text_metrics(tok, whole)
    ids_all = lm.encode(tok, whole)
    half = len(ids_all) // 2
    res.update(seed=seed, condition=cond, title=title, seconds=round(seconds, 1),
               tokens_per_second=round(len(ids_all) / max(seconds, 0.1), 1),
               recur_first_half=round(recur_share(ids_all[:half], set()), 3),
               recur_second_half=round(recur_share(ids_all[half:], set()), 3),
               segments=per_seg)
    for key in ("echo_share", "topic_current", "topic_foreign", "own_surprise"):
        vals = [s[key] for s in per_seg if s[key] is not None]
        res[key] = round(sum(vals) / len(vals), 3) if vals else None
    res["echo_block"] = max(s["echo_block"] for s in per_seg)
    res["recur"] = round(sum(s["recur"] for s in per_seg) / len(per_seg), 3)
    return segs, res


def probe_fit(model, tok, texts, small, world):
    out = {}
    cuda = torch.cuda.is_available()
    try:
        flat = [t for t in texts][:12]
        if cuda:
            torch.cuda.empty_cache()
            out["weights_gib"] = round(torch.cuda.memory_allocated() / 2**30, 2)
        ctx = []
        text = " ".join(p for ps in world.values() for p in ps)
        for target in ([8192, 32768] if cuda and not small else []):
            try:
                st = Stream(model, tok, seed=0, framing=None)
                torch.cuda.reset_peak_memory_stats()
                t0 = time.time()
                n = 0
                while n < target:
                    st.perceive(text, channel="world")
                    n = st.n
                ctx.append(dict(tokens=st.n, peak_gib=round(torch.cuda.max_memory_allocated() / 2**30, 2), seconds=round(time.time() - t0, 1)))
                del st
            except Exception as e:
                ctx.append(dict(tokens=target, error=(type(e).__name__ + ": " + str(e))[:200]))
            gc.collect()
            torch.cuda.empty_cache()
        out["context"] = ctx
        pm = sleep.add_adapter(model, r=16, alpha=32)
        train = []
        big = "\n".join(flat)
        ids_big = lm.encode(tok, big, plain=True)
        for size, batch in ([(300, 2), (2048, 1)] if not small else [(60, 1)]):
            try:
                items = []
                if size == 300:
                    items = [sleep.item(tok, t, plain=True) for t in flat]
                else:
                    for i in range(0, max(len(ids_big) - size, 1), size):
                        items.append(sleep.item(tok, tok.decode(ids_big[i:i + size]), plain=True))
                    items = items[:3]
                if cuda:
                    torch.cuda.empty_cache()
                    torch.cuda.reset_peak_memory_stats()
                t0 = time.time()
                hist = sleep.train(pm, tok, items, epochs=1, lr=1e-4, batch_size=batch, log=lambda s: None)
                rec = dict(size=size, batch=batch, items=len(items), seconds=round(time.time() - t0, 1), loss=[round(h, 3) for h in hist])
                if cuda:
                    rec["peak_gib"] = round(torch.cuda.max_memory_allocated() / 2**30, 2)
                train.append(rec)
            except Exception as e:
                train.append(dict(size=size, batch=batch, error=(type(e).__name__ + ": " + str(e))[:300]))
                gc.collect()
                if cuda:
                    torch.cuda.empty_cache()
        out["train"] = train
        out["ok"] = any("error" not in t for t in train)
    except Exception as e:
        out.update(ok=False, error=(type(e).__name__ + ": " + str(e))[:400])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="qwen9base", choices=list(MODELS))
    ap.add_argument("--small", action="store_true")
    ap.add_argument("--no-probe", action="store_true")
    ap.add_argument("--bits", type=int, default=4, choices=[4, 8])
    ap.add_argument("--probe-only", action="store_true")
    ap.add_argument("--seeds", default="")
    ap.add_argument("--conditions", default="")
    ap.add_argument("--segment-tokens", type=int, default=0)
    args = ap.parse_args()
    small = args.small
    spec = MODELS[args.model]
    model_id = lm.SMALL_MODEL if small else spec["id"]
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else ([0] if small else SEEDS)
    conds = args.conditions.split(",") if args.conditions else (["bare", "bare_ngram"] if small else spec["conditions"])
    seg_tokens = args.segment_tokens or (30 if small else SEGMENT_TOKENS)
    n_seg = 2 if small else SEGMENTS
    tag = ("small_" if small else "") + args.model + ("_8bit" if args.bits == 8 else "")
    world = json.load(open(os.path.join(HERE, "data", "world.json"), encoding="utf-8"))
    titles = list(world)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    res_path = os.path.join(HERE, "out", "results_%s.json" % tag)
    texts_path = os.path.join(HERE, "out", "texts_%s.json" % tag)
    t0 = time.time()
    model, tok = load_model(model_id, args.bits) if not small else lm.load(model_id)
    print("%s loaded in %.0f s" % (args.model, time.time() - t0), flush=True)
    results = json.load(open(res_path)) if (args.probe_only and os.path.exists(res_path)) else dict(
        model=model_id, key=tag.replace("small_", ""), bits=args.bits, small=small, temperature=TEMPERATURE, segments=SEGMENTS if not small else n_seg,
        segment_tokens=seg_tokens, ban_n=BAN_N, rows=[])
    texts = json.load(open(texts_path)) if (args.probe_only and os.path.exists(texts_path)) else {}
    if not args.probe_only:
        for cond in conds:
            for seed in seeds:
                segs, row = run_one(model, tok, cond, seed, world, titles, seg_tokens, n_seg, tag)
                results["rows"].append(row)
                texts["%s_%d" % (cond, seed)] = segs
                print("%-10s %-10s s%d  formulas/1000=%.1f user=%.2f echo=%.2f block=%d recur=%.2f (%.2f->%.2f) topic=%s/%s surprise=%s  %.1f tok/s" % (
                    args.model, cond, seed, row["formulas_per_1000"], row["share_sents_with_user"], row["echo_share"], row["echo_block"],
                    row["recur"], row["recur_first_half"], row["recur_second_half"], row["topic_current"], row["topic_foreign"],
                    row["own_surprise"], row["tokens_per_second"]), flush=True)
                json.dump(results, open(res_path, "w"), ensure_ascii=False, indent=1)
                json.dump(texts, open(texts_path, "w"), ensure_ascii=False, indent=1)
    if not args.no_probe:
        flat = [s for segs in texts.values() for s in segs if s.strip()]
        lock = open(os.path.join(HERE, "out", "probe.lock"), "w")
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            results["probe"] = probe_fit(model, tok, flat, small, world)
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)
        print("probe", json.dumps(results["probe"]), flush=True)
        json.dump(results, open(res_path, "w"), ensure_ascii=False, indent=1)
    del model
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
