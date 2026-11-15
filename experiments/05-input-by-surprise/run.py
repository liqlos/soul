"""Task 05: input by surprise — does the deviation from what is usual for a channel beat raw surprise.

The plan: docs/05-plan.md, task 5; section 4.5. The world says one short message every GAP of the mind's own tokens.
The channel starts with one symbol and, at the halfway mark, switches to another (quiet channel) or its noise changes kind
(noisy channel). The mind is not told; the gate decides what enters, and an admitted message is written by the world and stays
in the context. All gates see the same live context. Four gates: `always` (the control), `raw`, `habit` (4.5 as written,
the channel's statistics over admitted messages) and `habit_all` (the same over every message the channel said).
See the log entry "Task 5".
"""
import json
import math
import os
import random
import sys
import time

import torch

from soul import lm
from soul.stream import Stream

HERE = os.path.dirname(os.path.abspath(__file__))
SEEDS = [0, 1, 2]
N_MSG = 120
GAP = 6
SIGMA_MIN = 0.1
THETA = 1.0
THETA_RAW = 3.0
SHARE_B = 0.3

QUIET_B = "[датчик t=34]"
NOISE_WORDS_A = ("зимбабве", "кварк", "топаз", "фляга", "контур", "блица", "шпала", "тюбик", "валун", "керн")
NOISE_WORDS_B = ("лапоть", "мундштук", "ножик", "опока", "пурга", "рында", "слюда", "трель", "утес", "фреска")
SIGNAL = "[датчик t=21]"


def noise(rnd, w_a, w_b, share_b=0.0):
    """White noise: six words from one vocabulary, or from another after the switch."""
    return "[шум] " + " ".join(rnd.choice(w_b if rnd.random() < share_b else w_a) for _ in range(6))


def message(name, i, n_msg, rnd):
    """One candidate message from the channel. The switch happens at the halfway mark by itself; nothing reacts to the gate."""
    after = i >= n_msg // 2
    if name == "quiet":
        return QUIET_B if after else SIGNAL
    if name == "noisy":
        return noise(rnd, NOISE_WORDS_A, NOISE_WORDS_B, 0.0 if not after else 1.0)
    if name == "noisy_meaningful":
        return "[почта] Алексей просит завтра посмотреть, почему сервер памяти не запускается после перезагрузки." if after \
            else noise(rnd, NOISE_WORDS_A, NOISE_WORDS_B)
    if name == "always_new":
        return "[новость] правительство объявило о переносе срока реформы на весну (№%d)" % i if not after else \
            "[погода] к вечеру ожидается дождь и сильный ветер с моря (№%d)" % i
    if name == "varied":
        return noise(rnd, NOISE_WORDS_A, NOISE_WORDS_B, SHARE_B)
    raise ValueError(name)


def run_channel(model, tok, name, seed, n_msg, gate, theta=0.5):
    path = os.path.join(HERE, "out", "stream_%s_%s_%d.jsonl" % (name, gate, seed))
    if os.path.exists(path):
        os.remove(path)
    st = Stream(model, tok, log_path=path, seed=seed, temperature=0.9, framing="chatml", self_channel="self")
    rnd = random.Random(2000 + seed)
    t_mean, t_var, t_n = 0.0, 1.0, 0
    admitted, priors, probs, mets = [], [], [], []
    for i in range(n_msg):
        st.think(GAP)
        msg = message(name, i, n_msg, rnd)
        prior = st.peek_surprise(msg, channel="world")
        s = None if not prior else sum(prior) / len(prior)
        if gate == "always":
            p, ok = 1.0, True
        elif gate == "raw":
            p, ok = 1.0, (s is not None and s > THETA_RAW)
        elif t_n < 3:
            p, ok = 1.0, True
        else:
            sd = max(math.sqrt(t_var), SIGMA_MIN)
            z = abs(s - t_mean) / sd if s is not None else 0.0
            p = 1.0 / (1.0 + math.exp(-(z - THETA)))
            ok = p > theta
        met = None
        if ok:
            got = st.perceive(msg, channel="world")
            met = None if not got else sum(got) / len(got)
        if gate == "habit_all" or (gate == "habit" and ok):
            d = s - t_mean
            t_mean += 0.2 * d
            t_var = 0.8 * (t_var + 0.2 * d * d)
            t_n += 1
        admitted.append(ok)
        priors.append(s)
        probs.append(p)
        mets.append(met)
    st.close()
    return dict(admitted=admitted, priors=priors, probs=probs, mets=mets)


def summarize(ev, n_msg):
    adm = ev["admitted"]
    half = n_msg // 2
    before = adm[:half]
    after = adm[half:]
    first_after = next((i for i, a in enumerate(after) if a), None)
    pri = [x for x in ev["priors"] if x is not None]
    met = [x for x in ev["mets"] if x is not None]
    return dict(share=round(sum(adm) / max(len(adm), 1), 3),
                share_before=round(sum(before) / max(len(before), 1), 3),
                share_after=round(sum(after) / max(len(after), 1), 3),
                first_admitted_after_switch=first_after,
                admitted_after=sum(after),
                prior_before=None if not pri[:half] else round(sum(pri[:half]) / len(pri[:half]), 3),
                prior_after=None if not ev["priors"][half:] else round(
                    sum(x for x in ev["priors"][half:] if x is not None) /
                    max(sum(1 for x in ev["priors"][half:] if x is not None), 1), 3),
                met_mean=None if not met else round(sum(met) / len(met), 3))


def main():
    small = "--small" in sys.argv
    seeds = [0] if small else SEEDS
    n_msg = 20 if small else N_MSG
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    names = ("quiet", "noisy", "noisy_meaningful", "always_new", "varied")
    gates = ("always", "raw", "habit", "habit_all")
    model, tok = lm.load(model_id)
    results = {"task": "05", "model": model_id, "small": small, "seeds": seeds, "n_msg": n_msg, "gap": GAP,
               "theta": THETA, "theta_raw": THETA_RAW, "sigma_min": SIGMA_MIN,
               "messages": dict(SIGNAL=SIGNAL, QUIET_B=QUIET_B),
               "started": time.strftime("%Y-%m-%d %H:%M"), "rows": []}
    for seed in seeds:
        for name in names:
            entry = dict(name=name, seed=seed, gates={})
            for gate in gates:
                ev = run_channel(model, tok, name, seed, n_msg, gate)
                entry["gates"][gate] = summarize(ev, n_msg)
                entry["gates"][gate]["prior_series"] = ev["priors"]
            results["rows"].append(entry)
            print("%-17s s%d  " % (name, seed) + "  ".join(
                "%s: %.0f%%->%.0f%% (%d)" % (g, 100 * entry["gates"][g]["share_before"],
                                             100 * entry["gates"][g]["share_after"],
                                             entry["gates"][g]["admitted_after"]) for g in gates), flush=True)
    with open("results.json" if not small else "out/results_small.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    print("written", flush=True)


if __name__ == "__main__":
    main()
