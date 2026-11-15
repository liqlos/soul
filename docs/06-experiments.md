# Experiment log

Part of the soul project log. Table of contents: [NOTES.md](../NOTES.md). Section numbers run continuously across the files.

## 8. Experiment log

The entries reflect the time they were made: they use older words ("sensation: body", "regulator", "tape of thoughts"). The sketches A–E ran on Russian text; quotes of model output are translated.
The current architecture is in `03-architecture.md`. The log is only appended to; earlier entries are not rewritten.

### A1. A tape in the dark and with senses (Nov 14, successful)

Question: what does a local model think when left alone, how fast does it fall into repeats, what helps.
Qwen3.8-27B on a 3090, 300 thoughts per condition, one seed. The model is told that it is a model on a GPU
with no task and no interlocutor; it sees the last 12 entries. A repeat is a cosine similarity to an earlier thought ≥ 0.80
(measured from outside). Code: `sketches/stream/stream.py`; data: `sketches/stream/out/stream_*.jsonl`.
To repeat: `../../.venv/bin/python stream.py --cond dark dejavu senses senses_only --steps 300 && ../../.venv/bin/python analyze.py`.

| Condition | Repeats by hundreds | New topics | Invented sensations | Frequent opening in the last hundred |
|---|---|---|---|---|
| Darkness (`dark`) | 12% / 20% / 40% | 17 | 22 | "I notice how" — 87 |
| Darkness and the rule "you are repeating yourself" (`dejavu`) | 2% / 12% / 22% | 32 | 31 | none |
| Real senses (`senses_only`) | 3% / 16% / 14% | 49 | 2 | "I notice how" — 13 |
| Senses and the rule (`senses`) | 10% / 5% / 12% | 56 | 7 | none |

Real senses are lines inserted by the program: GPU readings, the clock, a random page of Russian Wikipedia, every
fourth entry. Invented ones are lines in square brackets that the model wrote itself.
Flaws: one seed; thoughts and sensations lay in one text, and the model later saw its own invention as a real sensation.

### A2. Without rules about content (Nov 14, partly successful)

Code: `sketches/stream/stream2.py`. To repeat: `../../.venv/bin/python stream2.py --steps 300`.
`homeo_senses` — the temperature and the openness of the senses follow the model's own surprise.
`agency` — no automation at all: an inner sense "thoughts are N% more predictable than usual" and a muscle "look".

| Condition | Repeats by hundreds | New topics | Invented sensations |
|---|---|---|---|
| `homeo_senses` | 5% / 7% / 16% | 51 | 8 |
| `agency` | 6% / 6% / 5% | 82 | 14 |

- `agency` looked in 35% of steps (104 times). Wikipedia answered with error 429, the sensation arrived after 41 looks.
  Fixed: `sense_world` takes 20 pages in one request. The experiment must be repeated (plan, task 6).
- No connection between the inner sense and the decision to look can be seen: 16 looks after 38 messages at the usual rate of 35%.
- The regulator moved the temperature only slightly (0.84–1.14); no benefit beyond the schedule of senses.
- For repeats the own surprise is lower (0.53 against 0.64 nats/token), correlation with closeness to the past −0.2.

### B. Sleep into the weights (Nov 15, successful)

Qwen/Qwen3.5-9B, 4 bits, QLoRA of rank 16 on 248 layers (43 million trainable parameters). The data is synthetic:
four "days" of 30 facts each that the model cannot know; per fact a diary line, 3 training questions, 2 held-out
questions in other words, a retelling. Code and full tables: `sketches/sleep/` (`RESULTS.md`, `results.json`).
One seed.

**E1. One night and its length.** 120 training examples, 10 passes in 132 s, 8.6 GB with memory saving on gradients.

| Passes | 0 | 1 | 2 | 3 | 5 | 7 | 10 |
|---|---|---|---|---|---|---|---|
| Recall (60 questions) | 0% | 7% | 53% | 88% | 93% | 98% | 98% |
| Perplexity of neutral text | 4.28 | 4.52 | 4.89 | 5.18 | 5.19 | 5.45 | 5.55 |

**E2. Does the lived become less surprising** (nats/token, before → after the night):

| Set | Before | After | Drop |
|---|---|---|---|
| Lived lines | 3.31 | 0.19 | 3.11 |
| The same facts in other words | 3.63 | 2.61 | 1.02 |
| An unlived day, same style | 3.30 | 2.02 | 1.28 |
| An unlived day in other words | 3.67 | 4.24 | −0.57 |

AUROC: lived lines against unlived 1.00; retellings of the lived against the unlived day 0.41;
retellings of the lived against retellings of the unlived 0.98.

**E3. Several nights** (recall of the first / second / third day; control set out of 30):

| After | Without repetition | With repetition of half of the old |
|---|---|---|
| night 2 | 10% / 95% / — ; 26 | 90% / 98% / — ; 28 |
| night 3 | 3% / 58% / 98% ; 25 | 97% / 97% / 100% ; 28 |

**E6. What was worth absorbing** (progress = surprise before minus after; on new texts of the source / on the training ones):

| Source | New texts | Training | Remainder on new |
|---|---|---|---|
| Known | 0.99 | 1.67 | 0.79 |
| New with a regularity | 3.66 | 3.69 | 0.47 |
| Noise | 2.26 | 3.29 | 2.50 |

Clarification: almost all of the progress on noise is the learned form of the sentence (45.9 → 0.5 nats per text). On the invented words
themselves noise barely moved (99.0 → 75.6), while the regular material was absorbed (79.8 → 14.2). And most important: when training continues
(from the 2nd to the 3rd pass) the surprise on new texts keeps falling for the regular material (+0.37), while for noise it starts to rise (−0.21).
By this sign they separate completely (AUROC 1.0). So interest is not "the surprise fell" but "it keeps falling on the new".

**E4. Does it start repeating its own life.** 40 free thoughts: closeness to the diary 0.44 → 0.57;
closeness of the thoughts to each other 0.47 → 0.24; length 176 → 45 characters; 4 thoughts out of 40 contain the learned invented words.

**E7. Does surprise tell the real from the invented.** The scorer is Qwen3.5-9B, the lines were written by Qwen3.8-27B (this is a flaw).

| Group | Count | Surprise, nats/token |
|---|---|---|
| Real: the world | 157 | 2.21 (first 40 tokens: 2.93) |
| Real: body | 58 | 3.02 |
| Real: time | 47 | 2.60 |
| Invented sensation lines | 84 | 2.77 (spread 1.09) |
| Ordinary thoughts | 200 | 1.91 |

AUROC "the real is more surprising": invented against the world 0.32 (at equal length 0.56), against body 0.62, against time 0.41;
ordinary thoughts against the world 0.72 (at equal length 0.96).

**X1. Control set with a long answer** (200 tokens): original 30/30, after night 1 — 26/30, after three nights
without repetition — 25/30, with repetition — 28/30. At 32 tokens the original scored 19/30 because of wordiness.

**E5. Does the 27B fit.** Not checked: the check was skipped to save time. The weights were not saved; a ready 4-bit variant is
`greghavens/Qwen3.8-27B-bnb-4bit` (19.5 GB, downloads in 4–5 minutes), the check code is `sketches/sleep/e5_27b.py`. Left as task 19 of the plan.

**Side findings of B.**
- **It stops saying "I don't know".** Before training, on questions about the unlived day the model refused to answer
  in 24 cases out of 60. After training on cards, never: in 49–56 cases out of 60 it confidently answers with a fact from the lived
  day of the same kind. These are false memories created by the way of training.
- **Forgetting is displacement, not erasure.** Without repetition, 37 of 54 errors on the first day are answers from the second day;
  at the same time the lines of the first day remain far less surprising than for the original model (0.67 against 3.57).
  The trace is there, but at recall the fresher one wins. It is the same in people.
- **One pass already changes the manner:** answers shrink from 109 to 9–13 characters.
- **The drop in surprise is determined by form, not meaning** (E2, E6): measure on retellings.
- **The second seed** (E1 and E3) gave the same: after 10 passes 59/60; without repetition the first day after three nights 5/60,
  with repetition 59/60.
- Speed: 8.5 s per pass when the GPU is free. Memory saving on gradients is mandatory: without it a batch of 8 short
  examples does not fit in 14 GB.

### C. Inner sense (Nov 15)

Question: can a model, after fine-tuning, notice that a concept has been injected into its activations, and name it.
Qwen3.5-4B, 4 bits. The concept vector was added to the output of the 9th block of 32 at the positions of the input text
(strength 0.85 of the mean norm); 44 concepts for training, 16 held out. Code and tables: `sketches/introspect/`.
One seed. Outcome: **a crude reflex can be grown, a sense could not.**

| Detection on held-out concepts | Accuracy | Says "yes" under injection / without |
|---|---|---|
| Before training | 59% | 18% / 0% |
| After the adapter | 100% | 100% / 0% |
| After, half strength | 60% | 21% |
| After, quarter strength | 50% | 0% |
| After, random direction of the same norm | 99% | 99% |
| After, the question reversed ("are your activations clean?") | 50% | always "yes" |

- This is not discrimination of concepts but a reflex to a strong perturbation: it fires on a random vector, answers
  "yes" to any question under injection, and does not notice weak shifts. At this strength the injection already damages understanding of the input.
- A linear probe on the original model finds the perturbation from layer 10 almost without errors: the information is in the activations,
  the model itself does not use it.
- Naming the injected concept: 68% before training, 98% after — but this is mostly reading the damaged input.
  An adapter trained only on this breaks ordinary answers (8 of 20 control ones).
- Lesson: narrow supervised training gives a rule built into the weights, not a sense, and harms the rest. An inner sense
  has to be grown on weak, graded states and mixed with ordinary life. The hypothesis from section 6 remains open.

### D. The window (Nov 14, successful)

A single-page viewer of a recorded tape: `sketches/window/index.html`, data `data.js`, rebuild with
`python3 build_data.py ../stream/out`. Tested only in Chrome. It plays back a recording, not a live broadcast (plan, task 20).

### Check of the shared code and the first run of the core (2026-11-15)

Question: does the shared code `soul/` work correctly — the stream with a cache, the measurement of surprise, adapter training — and what is the speed of the stream.
Method: `bin/test.sh` (11 checks on the CPU, Qwen3.5-0.8B); `bin/test.sh --gpu` (the same on Qwen3.5-9B in 4 bits);
`tests/bench_stream.py` (the world writes 304 tokens, then it writes 300 itself). One run, one seed.

| What | Value |
|---|---|
| Checks on the CPU | 11 of 11 in 23 s; the stream with a cache matches the full pass to within 0.01 nat |
| Checks on the GPU | 11 of 11 in 17 s; the cache differs from the full pass by up to 0.09 nat on a single token |
| The world writes | 304 tokens in 0.2 s, about 1300 tokens per second |
| It writes itself | 300 tokens in 15 s, 20 tokens per second |
| GPU memory at peak | 8.0 GB |
| Surprise of a repeated input | first copy of a paragraph 2.19 nats per token, fourth 0.14 |
| Adapter training in the check | three invented sentences: 6.90 → 0.12 nats per token |

Observation: in the default framing (input wrapped in chat special tokens) after the input the model began, in English, to analyse it
as a user request: "<think> Thinking Process: 1. Analyze the Request… The user has provided this text…".
The core works, but a chat model in such a stream remains an assistant.
What could have distorted this: one run; the input is four copies of one paragraph, which itself looks like a strange request; 4-bit weights.
To repeat: `bin/test.sh`; `bin/gpu.sh take 1 && PYTHONPATH=. HF_HOME=$PWD/.hf .venv/bin/python tests/bench_stream.py 300; bin/gpu.sh give`.
Conclusion: the shared code is correct at the level of the checks; 30 thousand tokens will take about 25 minutes; the form of the stream is the first thing to settle by experiment (task 4).

### Revision of the shared code (2026-11-15)

Question: are the errors found in `soul/`, `bin/`, `.githooks/` during the review of the project fixed correctly?
Method: edits to `soul/lm.py`, `soul/stream.py`, `soul/sleep.py`, `bin/`, `experiments/_skeleton/run.sh`, `.githooks/pre-commit`;
checks `bin/test.sh` (CPU, Qwen3.5-0.8B) and `bin/test.sh --gpu` (GPU, Qwen3.5-9B in 4 bits); `tests/bench_stream.py 300`.

Result:
- Symmetric `chatml` framing: the turns of both writers are wrapped in special tokens; the wrappers are marked `writer="frame"`;
  `perceive()` returns the surprise of the content tokens only. Side effect: in `bench_stream.py` the behaviour
  "<think> Thinking Process: 1. Analyze the Request…" disappeared — before, after `<|im_end|>\n` the stream was left without a header,
  and the forbidden `<|im_start|>` (probability 0.9994) pushed the model into `<think>` with an artificial jump of surprise of about 8 nats.
- `Stream.peek_surprise(text, channel)` computes the surprise of a candidate without writing it into the stream; the hybrid cache of Qwen3.5 is restored
  exactly (checked by the match of the subsequent generation).
- `marker_ids` is extended to all special tokens of the model; `usefulness` accepts both strings and slices of `token_ids` without distorting BPE.
- In `sleep._loss` the division by `ww.sum()` was removed (a batch with weak weights of 0.001 made a full step); `scale_adapter` for `factor>0`
  multiplies both matrices by $\sqrt{\text{factor}}$, for `factor=0` zeroes only `lora_B`; `windows` defaults to 2048/1536.
- `flash-linear-attention` is installed (switched off on the CPU in `lm.load`); loading 9B takes 8 s, writing the world 1424 tokens/s,
  generation 21.9 tokens/s, peak 8.0 GB.
- `run.sh` does not release an external GPU reservation; `bin/gpu.sh` accepts fractional hours; `pre-commit` checks a strict byte prefix.

Checks: CPU — 11/11 in 27–34 s; GPU — 11/11 in 30 s (the first run is longer because of Triton JIT compilation).
What could have distorted this: one run; JIT compilation of kernels at first start; 4-bit weights.
To repeat: `bin/test.sh`; `bin/gpu.sh take 0.5 && bin/test.sh --gpu && PYTHONPATH=. HF_HOME=$PWD/.hf .venv/bin/python tests/bench_stream.py 300; bin/gpu.sh give`.
Commit: `ac877dc`. Conclusion: the shared code is fixed; tasks 1, 4, 5, 11 of the plan can be done through `soul/` without workaround copies.
