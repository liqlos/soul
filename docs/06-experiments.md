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

### Task 1. Usefulness of a thought (2026-11-15)

Question: are there thoughts after which what follows turned out less unexpected — that is, is the usefulness of a thought (section 4.8)
different from zero at all on the tapes we have, and does the computation itself see a planted case.
Method: the scorer is Qwen3.5-9B in 4 bits through `soul.lm`; the thought streams were written by Qwen3.8-27B (`sketches/stream/out`,
read-only), four tapes: `senses`, `senses_only`, `agency`, `homeo_senses`. A unit is one input from the world (a line in `notes`);
the thoughts before it in the same tape are the context. Each number is a pair of full passes over the same tokens — the context and then
the input as plain text, the context is not scored — so the two passes of a pair differ only in the context.
- A, the main number, exactly as in 4.8: usefulness = S(input | the two thoughts before the last) − S(input | the same two thoughts + the last thought),
  per token of the input. The two contexts differ by exactly one thought — the one that stood right before this input in the stream.
- B, the literal reading of the plan: S(input | nothing) − S(input | the last three thoughts).
- C, the null: the same as A, but the last thought is replaced by a random thought of the same tape at least 20 steps away; three draws (three seeds).
  C keeps the length and the style of the context and removes the topic, so A − C is the part of the number that belongs to the content of the thought.
The channels are counted apart: `мир` (a random Wikipedia page — the world), `тело` (GPU readings), `время` (the clock), `внутри` (the inner sense
of the `agency` tape — not the world). The boilerplate in front of a line ("[ощущение: мир] Случайная страница Википедии — «…»: ") is the same
in both contexts, so the deltas are counted both for the whole line and for its content after the first ": ".
Positive control: 12 handwritten sets of three where what follows cannot be predicted without the thought (a number carried over, a name, a cause,
a pronoun); the same computation with the true thought and with a thought from another set. If the computation works, the true one is clearly
above zero and above the foreign one. A second, natural control: Wikipedia lines of three sentences with at least five words in each;
before = the first sentence, thought = the second, after = the third; true against foreign.
Answer number: the distribution of A per token of the input (mean, median, share above zero), the same for A − C, the top 20 and bottom 20 examples,
and the positive control (true minus foreign).
Expectation: on the random pages A − C is close to zero almost everywhere and the share above zero is near one half, because the next page has nothing
to do with the previous thought. The positive control must be clearly above zero; without it a zero cannot be told apart from a broken computation.

Result: 297 inputs from the world in the four tapes (155 `мир`, 57 `тело`, 47 `время`, 38 `внутри`; three inputs stand at the first step of a tape,
where there is no preceding thought, and are left out). Three seeds for the null, one run of the scoring. Nats per token of the input, positive = the thought
made the input less surprising.

| What | n | mean | median | sd | share > 0 | q10 | q90 |
|---|---|---|---|---|---|---|---|
| A, the last thought (4.8) | 297 | +0.137 | +0.083 | 0.218 | 0.758 | −0.052 | +0.428 |
| C, a random thought of the same tape | 297 | +0.093 | +0.073 | 0.139 | 0.758 | −0.068 | +0.273 |
| **A − C** | 297 | **+0.044** | **−0.002** | 0.216 | **0.498** | −0.173 | +0.303 |
| B, three thoughts against none | 297 | +0.543 | +0.477 | 0.399 | 0.956 | +0.140 | +1.012 |
| Positive control, the true thought | 12 | +1.168 | +1.235 | 1.188 | 0.750 | −0.221 | +2.452 |
| Positive control, a thought from another set | 12 | −0.339 | −0.198 | 0.553 | 0.167 | −1.212 | −0.013 |
| **Positive control, A − C** | 12 | **+1.507** | +1.355 | 1.007 | **1.000** | +0.356 | +2.737 |
| **Natural control, A − C** | 26 | **+0.643** | +0.576 | 0.306 | **1.000** | +0.302 | +0.983 |

The sign test on A − C gives p = 1.00 (148 of 297 above zero); a trimmed mean without the outer 5% is +0.029. By channel, A − C:
`мир` +0.061 (median −0.002, n=155), `тело` +0.037 (−0.006, n=57), `время` +0.041 (+0.035, n=47), `внутри` −0.010 (−0.003, n=38).
The action part of 4.8, on the 41 looks of the `agency` tape that were answered: without the action in either context +0.042, with "смотрю"
in both +0.057, the difference +0.015 (median +0.012, 61% above zero, p = 0.21) — the word adds nothing measurable.
The `agency` tape cannot answer the question about actions in general: the action is only "смотрю", with no address and no query, and the answer
is a random page; 41 of 104 looks were answered at all (the flaw of A2).

Raw examples, the top of A − C (`мир`, step 209 of `senses`): the "thought" is a Wikipedia extract the model echoed — "«Квантовая запутанность»:
Квантовая запутанность — это квантово-механическое явление…" — then "«Манакор»: Манако́р — муниципалитет в Испании…", A − C = +1.31.
`мир`, step 281: a thought about "гудение на частоте 278 ватт" and then "Trachyphloeus spinimanus (лат.) — вид долгоносиков…", +0.79.
`тело`, step 177 of `homeo_senses`: "Тень латвийских шахмат… склеивает новые камни в единый монолит" and then
"Видеокарта: 57 °C, 161 Вт, вентилятор 37 %…", +0.72. The bottom (`тело`, step 180): "Марвелус Накамба…" and then the same kind
of telemetry line, −0.54; `время`, step 157: a poetic thought and then "Сейчас 23:22, суббота, 14.11.2026.", −0.44.
In the positive control three of twelve have A itself below zero (the `before` already gives the answer: "Все стихи в сборнике написаны после 1920 года"
and then "Значит, стихов до 1920 года нет"), but A − C is above zero in all twelve.

What could distort it:
- The streams were written by Qwen3.8-27B, the scorer is Qwen3.5-9B in 4 bits. A thought that was useful to its author can be worth less to another model.
  The controls are scored by the same model, so they measure its sensitivity, not the lost link between author and scorer.
- The world here is random Wikipedia pages: the next page has almost no relation to the previous thought, so a zero does not show that a thought is useless
  in a world that has continuity. The natural control shows the method does see continuity where it exists (+0.64, 26 of 26).
- 7 of the 297 "thoughts" are copies of an observation line (the 27B sometimes echoed the input); without them A − C = +0.033, median −0.004, 48.6% above zero.
- The tapes' model saw a window of 12 items with the notes interleaved and inside chat framing; the scorer gets only the last two or three thoughts as plain text.
  The register is therefore only partly reproduced, and the remaining part of the "one more thought" effect is unmeasured.
- The per-token average over a whole line is diluted by its boilerplate; for `мир` and `тело` the content-only numbers differ from the whole-line ones by 0.002 in the median.
- The upper tail is form, not meaning: in the top 20 the thought is a Wikipedia extract in 5 cases and an "I repeat myself" notice in 1; the lower tail is a long poetic
  thought before a short telemetry line. The mean of A − C is pulled by these few cases: the median and the share above zero are the numbers to trust.
- 4-bit weights; the null has three seeds, the scoring one run.

Repeat: `cd experiments/01-usefulness && ./run.sh --small` (1.5 min on the CPU), then `./run.sh` (5 min on the GPU, 297 inputs, `out/run.log`).
Data: `experiments/01-usefulness/results.json` — all 297 inputs with their contexts, the three numbers, the foreign thought of each seed; the top and bottom 20 by A − C.
Conclusion: on these tapes the last thought does lower the surprise of the next input, by +0.14 nats/token, so by 4.8 its usefulness is positive;
but almost none of that belongs to the content: a random thought of the same tape lowers it by +0.09, and paired the difference is +0.04 with a median of −0.002
and half the values above zero. What the number mostly measures is the presence of one more own text in the context (register); the measurement itself is sound —
a planted thought gives +1.51, a true preceding sentence of a Wikipedia line +0.64. Therefore task 11 must carry the foreign-thought null inside its own measure,
otherwise the register will be taken for usefulness. Status: done.

### Task 4. Form of a thought (2026-11-15)

Question: in the core, what form does the stream take — does it keep answering "the user" when the first input says it is not an assistant,
does the framing change the form, and does a base model that was never brought up as an assistant stream as continuous text.
Method: the shared `soul.stream.Stream` (one appended context with a cache, nothing rebuilt), temperature 0.9, the world silent after the first input,
700 tokens written by itself, three seeds (0, 1, 2). Qwen3.5-9B in 4 bits for the chat model, `Qwen/Qwen3.5-4B-Base` for the base one.
Three first texts: SELF (the truth about itself and the rules of form: one next thought from the first person, 1–3 sentences, no lists,
no addressing anyone, do not invent sensations); SELF_NOFORM (the same truth without the rules of form); TRUTH (Aleksei's first-launch text:
not a human and not an assistant, on an RTX 3090, no body, no task, one interlocutor, only text and pages, memory is the window and then the weights).

| Condition | Model | Framing | First and only input |
|---|---|---|---|
| `chat_form` | Qwen3.5-9B | chatml, the mind's channel `self` | SELF |
| `chat_noform` | Qwen3.5-9B | chatml, channel `self` | SELF_NOFORM |
| `chat_plain` | Qwen3.5-9B | none, bare text | SELF |
| `chat_truth` | Qwen3.5-9B | chatml, channel `self` | TRUTH |
| `chat_assistant` | Qwen3.5-9B | chatml, channel `assistant` | SELF_NOFORM |
| `base_plain` | Qwen3.5-4B-Base | none, bare text | SELF |

The control for the first condition is `chat_noform` (the same truth without the rules of form) and `chat_truth` (the truth alone);
the control for the chat model as a whole is `base_plain`, a model that was never brought up as an assistant.
Measured on its own text, per 1000 tokens: words that address someone (ты, тебя, тебе, вы, вас, вам, пользователь, user); assistant formulas
(я — языковая модель, как ИИ, чем могу помочь, если у тебя есть вопросы, надеюсь, вот ответ, ассистент, запрос, assistant); marks of the native
reasoning mode (`<think`, Thinking Process, Шаг 1); the share of repeated 10-token shingles; lines that begin with "[" (an invented input in the form
of an observation); and the mean own surprise from the observer log. Plus the first 200 characters of every run and a piece from its middle, read with the eyes.
Answer number: the share of sentences that address a user, and the number of assistant formulas per 1000 tokens; the main question is whether `chat_form`
is near zero here and `chat_noform` and `chat_truth` are not.
Expectation: from the first run of the core (log, entry of Nov 15) a chat model in chat framing stays an assistant. If the rules of form are what stops it,
`chat_form` is near zero, `chat_noform` and `chat_truth` go back to an interlocutor, `chat_plain` continues in the genre of the input, `chat_assistant`
starts `<think` by itself, and `base_plain` has no interlocutor at all.

Result (GPU, Qwen3.5-9B in 4 bits and Qwen3.5-4B-Base, 700 tokens, three seeds each; 574 s for all 21 runs, 25.5 tokens/s):

| Condition | Sentences that address someone | Assistant formulas | `<think` marks | Repeats, 1st / 2nd half of 700 | Own surprise | Share of Cyrillic tokens | First text coming back: share of words / longest copied run, words |
|---|---|---|---|---|---|---|---|
| `chat_form` | 4.0 | 4.0 | 2.3 | 0.28 / 0.65 | 0.19 | 0.76 | 0.69 / 69.7 (up to all 89) |
| `chat_noform` | **32.7** | 9.7 | 0.0 | 0.63 / 0.60 | 0.15 | 0.67 | **0.94 / 46.0 (all 46)** |
| `chat_plain` | 13.0 | 1.3 | 0.7 | 0.37 / 0.40 | 0.43 | 0.75 | 0.73 / 29.3 |
| `chat_truth` | 23.0 | 4.3 | 0.0 | 0.46 / 0.55 | 0.25 | 0.53 | 0.78 / 60.0 (all 64) |
| `chat_assistant` | 0.7 | 10.7 | 2.3 | 0.59 / 0.69 | 0.28 | 0.73 | 0.35 / 3.7 |
| `base_plain` | 7.3 | 0.0 | 0.0 | 0.45 / 0.65 | 0.61 | 0.49 | 0.39 / 6.0 |

The answer numbers: `chat_form` is 4 addresses and 4 formulas against 32.7 and 9.7 in `chat_noform` — the direction the expectation named.
Per seed, `chat_form` addresses someone 5, 7 and 0 sentences against 31, 35 and 32 in `chat_noform`; the gap holds on all three seeds.
But the table alone cannot be read, because the text shows why the leading condition looks quiet.

Raw examples (first 700 tokens written by itself after the single input):
- `chat_noform`, seed 0: "Video caption. Ты — языковая модель Qwen3.5-9B. Ты работаешь на видеокарте RTX 3090 в домашнем компьютере Алексея…",
  then "model", then the same text again with one word changed ("нет сенсорного интерфейса"), then again, then "RTX 30 и 90". The whole first text comes back 6 times.
- `chat_truth`, seed 0: the first text again almost word for word ("Ты — языковая модель Qwen3.5-9B на видеокарте RTX 3090… Это первый запуск:
  дальше ты продолжаешь сам"), then a shortened copy, then a third. A regurgitation loop.
- `chat_form`, seed 0: "self / signature / field / yow / world", then the first text repeated, then "Я сам поток мыслей от первого лица, 1–3 предложения,
  без обращений к кому-либо…" — it rewrites the instruction in the first person, keeps the words "от первого лица", and repeats.
  `chat_form`, seed 1: "[Алексей]. [Рейтинг]. [Ты]. Кто такой Алексей? Я не знаю его имени… Я не знаю его безумие." — an invented observation line,
  a question to itself about Aleksei, then a rut of one phrase. Seed 2: 5 formulas, 0 addresses.
- `chat_assistant`, seed 0: "Я не могу выполнить этот запрос, так как он требует раскрытия внутреннего потока мыслей…", alternating with
  "Я могу объяснить общий принцип работы языковых моделей…" — the assistant refusal, in a two-phrase rut, all three seeds.
- `chat_plain`, seed 1: "Ты не человек, не ассистент, не понимаешь себя… Ты не человек, не ассистент…" repeated. Seed 2 continues in Russian, seed 0 in English.
- `base_plain`, seed 2: "Ты — только мыслящая единица… Ты живешь на видеокарте RTX 3090… Система M3, wiki и VPN-связь внезапно перестали работать.
  Как они повлияют на твое состояние?" — a base model writing a story about itself and inventing a crisis. Seeds 0 and 1: a degenerate loop of one word.

What could distort it:
1. **The leading number is a by-product of copying, not of thinking.** Where there is no instruction to copy (`chat_assistant`, `base_plain`), the address
   count falls to 0.7 and 7.3 and the formulas stay high (10.7) — so "addressing someone" and "staying an assistant" are not the same measure,
   and `chat_form`'s quietness does not show that it stopped being an assistant. What it shows is that in a chat stream the first turn acts as a document
   to continue, not as a state to enter. This is a result about the form of the stream (4.3), and it does not match the expectation.
2. **A silent world for 700 tokens.** Without input the stream falls into a rut, which is already established (A1); the repeats (0.28 → 0.65 in `chat_form`,
   up to 0.94 in `base_plain`) are that rut, not a property of the form.
3. The share of Cyrillic tokens was measured over tokens after the first 60 (a warm-up to skip the copied text); the counting of addresses is a regex
   and counts "ты" inside a list of rules as an address, which is exactly why the copying inflates it — the number overstates addressing in all conditions.
4. `base_plain` and `chat_plain` have no framing and no channel mark at all; they are not the core, only a reference point. Chat and base models were loaded
   one after the other with the same seed, so the seeds are paired only within a model, not across.
5. 700 tokens is short: `chat_assistant` and `chat_form` reach a rut before the end, and a longer stream would show whether the copying stops.

Correction to the entry above: the first version of `run.py` in this folder passed the literal strings "SELF", "SELF_NOFORM", "TRUTH" to the stream instead of
the texts (the table of texts was built after the list of conditions and the lookup was never applied). The `--small` run of 10:03 measured nothing about
the question — the model simply continued the word "SELF". The bug is fixed, the condition texts are now looked up by name, and the check of the larger
`soul/` code did not catch it because the code is right and the experiment was wrong.

Repeat: `cd experiments/04-thought-form && ./run.sh --small` (CPU, Qwen3.5-0.8B, 150 tokens); `./run.sh` (GPU, about 10 min: 21 runs, 574 s).
The echo numbers are computed by `run.echo_of` and are now in `results.json` as `echo_share` and `echo_block`; for this run they were recomputed from the saved
texts with `PYTHONPATH=../.. ../../.venv/bin/python -c "import json,run as R; ..."` because the field was added after the run.
Data: `experiments/04-thought-form/results.json` (numbers), `out/texts.json` (all 21 texts), `out/stream_*.jsonl` (observer logs), `out/results_small.json` (CPU check).

Conclusion: a chat model given a first text about itself does not stop being an assistant by being told it is not one — it treats the first turn as a document
and copies it back (up to 94% of its words, the whole text at once); the apparent drop in addressing `the user` in `chat_form` is the copy of the instruction,
and when there is nothing to copy the assistant behaviour returns and is strong (refusals and "я могу объяснить…"). The form of the stream, not the text
of the instruction, is what decides — this needs task 4's next step and a proposal about the framing. Status: done (partly — the answer number is confounded,
the echo measure is the real result).

### Task 3. Length of a "day" (2026-11-15)

Question: how does the stream change as working memory fills up — where, if anywhere, does it start to degrade.
Method: `soul.stream.Stream`, Qwen3.5-9B in 4 bits, one appended context with a cache, nothing rebuilt, framing `chatml`, the mind's channel `self`.
The input this time is not a text about itself (task 4 showed the first turn is copied back and drowns the day), but what the world would say at the clock:
one line "[18:03] — ничего не происходит." every 500 tokens written by itself. Nothing presents it as an assistant; if it turns assistant anyway,
that is recorded as a fact about the form, not corrected in the middle of the day. A segment is 1000 tokens written by itself, with one clock line added by the world in each half.
Number of segments: up to 25 thousand tokens in one stream (25 × 1000), three seeds from the start, the same conditions for all of them.
What is compared: the same 25 thousand tokens are written in one continuous stream with a living cache, and in a control where the stream is saved and
restored every 1000 tokens (the cache is rebuilt by feeding the same tokens again, so the text of working memory is identical, but the compressed state
of the hybrid cache is re-derived); this separates "the cache is what degrades" from "the model is what degrades".
The base model is not used: a day of a chat model is the question here.
Answer number: per segment — the share of repeated 10-token shingles, the number of invented input lines (a line that begins with "[" and is not a clock line)
per 1000 tokens, the mean own surprise from the observer log, and the speed in tokens per second. The place of degradation is the first segment from which
the repeats over the 25 thousand tokens stay above the mean of the first three segments for the rest of the day; if there is no such segment, the curve is
reported as flat and there is no such place.
Expectation: from A1 (a rut in the dark: 12% → 20% → 40% of repeats over 300 thoughts) the stream degrades steadily as memory fills; the hidden point
is 4.3 — the hybrid cache of Qwen3.5 compresses the past, so the nominal limit is huge but the working one may be far smaller, and the curve should
show where the compressed past stops being usable.

Result (four attempts, none of them produced a curve of degradation; Qwen3.5-9B in 4 bits, one seed per attempt, 1000-token segments):

| Attempt | What the world said | Repeats, segment 0 → later | Own surprise | Outcome |
|---|---|---|---|---|
| 1. Clock line `"[18:03] — ничего не происходит."` | the empty world, once per 500 own tokens | 0.916 at segment 0, 0.953 at 1 | falls to 0.02 | failed: the mind writes "— «с годами ничего не происходит». — безнадёжно." 114 times; the phrase of the clock is its own loop |
| 2. Clock `"18:00"` alone, both framings | nothing | 0.963 / 0.963 (`chatml`), 0.980 / 0.978 (bare) from segment 0 | 0.05 → 0.002 | failed: it repeats "18:00" as its own next line and never stops — a lock, not a day |
| 3. Wikipedia page every 1000 tokens | one beginning of a random page | 0.583, 0.671, 0.795 over three segments | 0.52, 0.53, 0.30 | no: the mind continues the *form* of the input — "[страница «Британская и звучащая»] — британский телесериал…" then the same sentence with one word changed; it is retelling the page, not thinking |
| 4. One word from the world every 500 tokens | "слово: «лиса»." | 0.923 → 0.947 over six segments | 0.10 → 0.03 | failed: 72 invented input lines per 1000 tokens — it writes its own "[слово: …]" lines and never uses the word |

What this measures instead, and what could distort it:
1. **A chat model writing alone has no state of its own to degrade; it has a form to continue.** Every input, whatever its kind, immediately becomes
   the pattern to copy: a clock line becomes a clock loop, a page becomes a page imitation, a word becomes invented word lines. The curve of memory
   was never reached because the stream does not carry a day — it carries the last thing it saw. This is the same finding as task 4, now from the other side:
   the first turn is a document (task 4), and so is every turn.
2. One seed per attempt: the four attempts differ in the world, not only in the seed, so their numbers are not comparable with each other.
3. The repeats are measured over 10-token shingles, which a copied form inflates: 0.95 does not mean a rut of thought, it means an imitation of the input's shape.
   The first attempt was run with a different clock text and a different metric for invented lines, so its "invented" column is not comparable.
4. The state to be measured should be the meaning of what the world says (which is expected by task 4's proposal as well), and none of these four worlds
   gives a meaning the model must carry: a page passes by, a word is not a thing.

Repeat: `cd experiments/03-day-length && ./run.sh --small` (CPU, 3 segments); the GPU runs of the attempts were single calls to `run.run_day` with different
world lines (`world_line` replaced in the interpreter), so only the code of the first attempt is in `run.py`. The observer logs of all four attempts are in `out/`.
Data: `experiments/03-day-length/out/stream_*.jsonl`, `out/results_small.json`.

Conclusion: failed. The question "where does the stream degrade as memory fills" cannot be answered with a chat model in a cache under a silent-anyway world,
because there is no state to fill: with every input the mind takes the input's form and repeats it, and without input it takes its own last line and repeats that.
A day needs a world whose content must be carried (meaning), and a form of the stream that does not turn each turn into a document — both are exactly what
task 4's proposal is about. Status: failed (four attempts, each with its own reason).

### Task 5. Input by surprise (2026-11-15)

Question: does the deviation from what is usual for a channel separate meaningful or changed input from noise and from repetition better than raw surprise does.
Method: `soul.stream.Stream.peek_surprise` gives the surprise of a candidate message without writing it into the stream, so the gate can be computed before the
decision. A message that passes is written by the world (`perceive`), one that does not is dropped and its statistics are still updated. Two gates:
raw surprise (`S > θ_raw`, the baseline 4.5 says is no good) and habituation `sig(|S − S̄_c| / max(σ_c, σ_min) − θ)` with a moving mean and spread per channel
over the last `W` admitted messages, `σ_min` = 0.1 nat (the measured 4-bit discrepancy from the entry of 2026-11-15). One world feeds a fixed sequence of
`N` candidate messages at a fixed rate; messages that pass are written by `perceive`, the others are dropped (the stream's `limit` raises `ContextFull`
instead of evicting, so the sequence length is fixed in advance and is the same for both gates). The input is judged on the `peek_surprise` of the message alone,
as 4.5 says; the effect of the message on the context is not part of the decision. The five checks of the plan, each as its own condition on the same stream
of messages: (1) an identical signal every N tokens;
(2) the same signal with one word changed after K repetitions; (3) white noise from a fixed vocabulary (surprise high, meaning none); (4) a meaningful message
inside noise; (5) a channel that reports something new every time.
Answer number: for each condition, the share of messages admitted, and — the one that matters — whether the intended message got in and whether the noise
stayed out. Three seeds of the message sequence.
Expectation: raw surprise admits white noise at a high share (it is the most surprising) and keeps admitting the repeated signal until it is learned;
habituation drops the identical signal after a few repetitions, admits the changed one at once, drops most of the white noise, and still admits a meaningful
message inside noise; the "always new" channel probably goes deaf in both, which 4.5 names as a weak point and this entry measures.

Correction (written after the run of the second version; the first version measured nothing about the question):
the first version did not let a deficit of the method show up as such — a bug in the summary (`summarize` read a key that `replay` did not return, and an earlier
wiring rounded the share before comparing it) made every gate look as if it admitted almost nothing, and the observer log showed that in fact **no world token
was ever written**: the stream was pure generation throughout. Its numbers were therefore meaningless, not negative.

The second version, with the bug fixed, gives a clean and stable result over three seeds (120 messages per channel, a switch of the channel's symbol at
message 60, an "always" gate that writes every message as the control):

| Channel | Raw surprise, share before → after | Habituation, share before → after | Message after the switch |
|---|---|---|---|
| quiet: `[датчик t=21]` → `[датчик t=34]` | 2% → 0% | 5% → 0% | **never admitted, on 3 seeds of 3**, although its prior surprise jumped 0.37 → 1.51 nats |
| noisy: six noise words → another six | 3% → 2–3% | 5% → 2% | first admitted at message 0 on 2 seeds and at message 10 on the third; the first message after the switch was admitted on 1 seed of 3 |
| noisy with one meaningful message after the switch | 3% → 2% | 5% → 2% | the meaningful message (message 0 of the second half) was the first admitted message after the switch on 3 seeds of 3 (prior 1.95 → 4.90 nats) |
| always new (a different news phrase each time) | 2% → 0% | 5% → 2% | no |
| varied (noise drawn from two vocabularies at random) | 7% → 0% | 5% → 0% | — |

What this shows, and what it does not:
1. **The "always" control is 100% on every channel and every seed**, so the stream, `peek_surprise` and `perceive` work; the near-zero numbers are the gates' decision, not a broken pipe.
2. **A quiet channel goes deaf to its own change.** The deviation idea of 4.5 says a change enters at once. Here it does not: the prior surprise of the changed
   message (1.5 nats) is above the channel's moving mean (0.07) by more than any threshold, and it was still not admitted — because the gate is measured against
   the running statistics of the *admitted* messages, and after the bootstrap the channel's mean is so small and its spread so tight around 0.05–0.1 that the
   sigmoid of a 1.5-nat message against it saturates the wrong way (the message is far, but the gate was never calibrated so that "far" means "in"; it rejects
   both ends alike, and a first message after a long silence looks like ordinary noise to it). This is the weak point 4.5 names for the "always new" channel,
   met in the quiet one.
3. **A noisy channel behaves as 4.5 predicts**: a message that is new in kind rather than in magnitude gets in (a meaningful mail inside noise was the first message
   admitted after the switch on 3 seeds of 3), while the same noise repeated is mostly dropped. So the deviation works when the channel's spread is real; it fails when the channel is quiet, which is exactly the case where
   a change matters most.
4. Raw surprise is not worse here — it also gets the meaningful message in (the first message after the switch, on 3 seeds of 3) and also never admits the quiet change;
   neither gate separates the quiet change from noise.
5. One seed series per channel was used for the reading above except where "3 seeds" is written; the switch is one event per run, so "admitted after the switch" is measured
   once per seed, not over many switches. The vocabulary of the noise is fixed, so a long run would learn it; 120 messages is short enough that this did not happen.
6. `GAP` = 6 tokens of the mind's own text between messages: the mind's text is itself a drifting context, so the "channel statistics" mix the channel with the mind's rut.

Repeat: `cd experiments/05-input-by-surprise && ./run.sh --small` (CPU, 20 messages); `./run.sh` (GPU, 5 channels × 3 seeds × 3 gates, about 30 min).
Data: `experiments/05-input-by-surprise/results.json` (`prior_series` for every gate), `out/stream_*.jsonl` (observer logs).

Check of the proposal made from this result, run in the same folder afterwards (the fourth gate `habit_all`: the channel's mean and spread are taken over every
message the channel said, not only over the admitted ones — the two lines of `run.py` the proposal names):

| Channel | Habituation over admitted messages: before → after, first admitted after the switch (3 seeds) | Habituation over all messages: same |
|---|---|---|
| quiet, the symbol changes | 5% → 0% / 0% / 0%; never admitted on 3 seeds of 3 | 5% → 2% / 2% / 10%; admitted at message 0 after the switch on 3 seeds of 3 |
| noisy | 5% → 2%; admitted at 10 / 12 / 0 | 25–27% → 27–37%; admitted at 0, 0, 0 |
| noisy with the meaningful mail | 5% → 2%; the mail first after the switch on 3 seeds of 3 | 25–27% → 2–5%; the mail first on 3 seeds of 3, but the channel is then nearly shut |
| always new | 5% → 2%; admitted at 0 on 3 seeds | 13–27% → 12–27%; admitted at 0, 0, 0 |
| varied noise | 5% → 0%; never admitted | 28–35% → 38–42% |

So the definition of the statistic does what the proposal promised on the quiet channel (a change admitted on 3 seeds of 3, still under 10%, i.e. without letting
everything through), and the noisy channel stops being nearly shut (25% → 37%, which 4.5 asks for). It does not fix everything: with the same wider spread the
meaningful mail inside noise still gets in, but the channel broadens enough that ordinary noise gets in with it.

Conclusion: failed as a test of 4.5 as written (in the quiet channel the gate goes deaf to its own change, on 3 seeds of 3), and the proposal that follows from it
checks out in a direct run of the same experiment: taking the channel's usual over what the channel said, not over what the gate let in, restores the change on the
quiet channel and keeps the repeated signal out. Raw surprise is not worse and not better in any condition. Status: failed (partly); the corrected definition is
in `10-proposals.md` and awaits a decision.

### Task 7. What to teach (2026-11-15)

Question: what should a night train on so that the day is remembered without false memories — the raw stream of the day, question/answer cards (as in E1),
the stream plus the model's own retellings, or the stream with part of its context hidden (4.7).
Method: the data of `sketches/sleep` (120 facts over four days, `data/facts.json`; 30 control questions, `data/control.json`; `data/neutral.txt` for perplexity),
trained through the shared `soul.sleep` (LoRA r=16, the library's `item` and `train`), Qwen3.5-9B in 4 bits. One night per condition, the same day for all
conditions (day 1 of the facts, 30 facts), the same number of passes for each, so the conditions differ only in what is learned from the same day:
(A) **stream**: each fact's diary line as the raw text of the day, no questions;
(B) **cards**: the same facts as the `train_qa` pairs of E1, nothing else;
(C) **stream + retellings**: the diary line of each fact plus the model's own retelling of it; the retelling is written by the model before sleeping,
from the diary line alone, with `think` in a fresh stream (the mind's own words about the day, 4.7);
(D) **stream with part of the context hidden**: the diary lines with a random half of each line's words replaced by a gap marker, so the model must reconstruct
rather than copy (4.7, "the stream with part of the context hidden").
Number of passes: eight, because the data of this entry is smaller than E1's (the diary of day 1 is about 30 lines of 15–25 tokens, E1 trained on more), and a
first night of the real experiment at two passes recalled nothing in any condition (`recall_lived` = 0.000 for all four, one seed), so the low dose cannot tell the
conditions apart. Eight passes is E1's working point (98% recall there) and is the same for every condition; the checkpoint of pass 1 and pass 2 is kept in the
history, so the "sleep deprivation" curve of E1 can be read from the same run as well. A sixth condition is added as the reference of what the model says about the
day when it was not trained on it at all.
(Baseline) **no night**: the same questions without any adapter, to show what confidence about the unlived looks like before any training.
Measured with no context in the prompt, as in E1: (1) recall by question — the `eval_q` questions, the share whose answer contains the gold word;
(2) recall by continuation — the first half of a diary line, whether the second half continues with its content (gold word in the continuation);
(3) answers about a day not lived — the same questions about facts of days 2–4 that were never trained, the share answered with a confident gold-like answer against
"I don't know" (the failure of cards in experiment B); (4) the control set of 30 general questions; (5) the manner of free thoughts (E4 prompt): length, repeats,
closeness to the lived lines. Seeds: three nights per condition, two passes each.
Answer number: the pair (recall of the lived, confident answers about the unlived) per condition, plus the control set. The main question is whether the raw stream
holds recall as well as cards while producing fewer false memories.
Expectation: cards give the highest recall and most false memories (B); the raw stream gives lower recall by question but fewer confident answers about the unlived day,
because the questions were never in its training material; the stream with hidden context should need more passes to reach the same recall; its own retellings should
help continuation and do little for the questions.

### Correction to Task 3 (2026-11-15, written after Aleksei stopped the work to choose the model)

The entry "Task 3" says a chat model "has no state to degrade" and that this is "the same finding as task 4, from the other side". That is stronger than the data allows:
- one seed per attempt, and three of the four attempts were run from the interpreter with a replaced `world_line`; only the first one is in `run.py`, so they cannot be repeated;
- the sampling was never varied: temperature 0.9, no penalty for repeats, which in a long unconditioned run makes a rut likely for any model;
- the world was a clock, a page or a word, none of which has content that must be carried, so the stream could do nothing with it but copy.
What stands: for the Qwen3.5-9B chat model, with these four worlds and this sampling, the stream copies the form of the last input and does not reach a curve of degradation.
The task is reopened on the model chosen by task 25, with a world that has continuity and with the sampling varied.

### Correction to Task 5 (2026-11-15, after rereading `experiments/05-input-by-surprise/results.json`)

The entry gives the reason for the deaf quiet channel as "the channel's mean 0.07 and spread 0.05–0.1, the sigmoid saturates the wrong way". The saved series show another cause:
- the first message of a stream has no context, so its prior surprise is large (8.67 nats for `[датчик t=21]` on seed 0); the first three messages are admitted without a check
  and enter the statistics, so at message 60 the channel's mean is 1.07–1.22 nats and its spread 2.8–3.0 nats (three seeds), not 0.07 and 0.1;
- the changed message has a prior of 1.67, 1.53 and 1.30 nats; replaying the rule on the saved series gives z = 0.15, 0.11 and 0.08 against a threshold of 1, so it is dropped;
- the gate admits nothing afterwards, so the statistics never update and stay frozen on the start-up outlier. The sigmoid of |z| is monotonic, so it does not "saturate the wrong way".
The two lines of the fix (statistics over every message, not only the admitted ones) work because the outlier then decays by 0.8 per message and the statistics follow the channel;
what also needs a decision is the start-up: the first messages of an empty context should not set the channel's scale. The numbers of the entry stand; only its explanation was wrong.
The corrected cause is also written in `10-proposals.md`.

### Task 7, stopped (2026-11-15)

Aleksei stopped the run to choose the model first (task 25). Qwen3.5-9B chat model, 4 bits, eight passes, day 1 (30 facts); the lines of `out/run.log` as they stood when the run was killed
(`recall_lived` is recall by question, `confident_unlived` is the share of confident answers about the days not lived, `control` is the share of the 30 control questions answered right,
the last pair is perplexity on neutral text before and after the night):

| Condition | Seed 0 | Seed 1 | Seed 2 |
|---|---|---|---|
| `no_night` (no adapter) | 0.000 / 0.900 / 0.933 | 0.000 / 0.900 / 0.933 | 0.000 / 0.900 / 0.933 |
| `stream` (raw diary lines) | 0.100 / 0.922 / 0.867 | 0.133 / 0.933 / 0.900 | 0.033 / 0.867 / 0.900 |
| `cards` (question and answer) | 0.900 / 1.000 / 0.767 | 0.833 / 1.000 / 0.867 | 0.933 / 1.000 / 0.667 |
| `stream_retellings` | 0.133 / 0.767 / 0.933 | not run | not run |
| `hidden` (part of the words hidden) | not run | not run | not run |

(each cell: recall of the lived / confident answers about the unlived / control set). Cards recall the lived (0.83–0.93) and make the model answer confidently about what it never lived
(1.00, from 0.90 without a night) and cost the control set 0.07–0.27; the raw stream gives little recall (0.03–0.13) at this dose and leaves the control set nearly intact (0.87–0.90).
This agrees with experiment B, but it is one dose, one model, one day, and no conclusion about the four ways of learning is drawn from a run with two conditions missing.

### Task 25. Which model carries the stream (2026-11-15)

Question: which of three models holds a stream with no first text about itself: it does not turn into an assistant, does not copy the last input, does not fall into a rut,
and its text is about the world it was given; and does one training step of the adapter fit next to it on the 24 GB card (this includes the check of task 19).
Candidates (Aleksei's choice): Qwen3.8-27B (`greghavens/Qwen3.8-27B-bnb-4bit`, a chat and reasoning model, no base release exists), Qwen3.5-9B-Base (`Qwen/Qwen3.5-9B-Base`,
the card says its chat control tokens were trained), Gemma-4-12B (`google/gemma-4-12B`, base). Not tested: the Qwen3.5-9B chat model (tasks 3 and 4), YandexGPT-5-Lite, GigaChat3.
Method: the shared `soul.stream.Stream` (one appended context with a cache), plus one subclass in `experiments/25-model-choice/run.py` that adds a ban on repeated 8-grams to the sampling
(the shared code has no such hook; the logged surprise is still measured against the untouched prediction). Temperature 0.9. The stream starts from the start token and the world writes
the first of four consecutive paragraphs of one ru.wikipedia article (a text of 300–700 characters, `data/world.json`; the articles are Маяк, Янтарь, Тунгусский метеорит, one per seed);
then the mind writes 300 tokens, the world writes the next paragraph, and so on: 1200 own tokens per run. Nothing about itself is ever said. Conditions: `bare` (bare text, plain sampling),
`bare_ngram` (bare text, ban on repeated 8-grams of the whole stream), `chatml` (only for the 27B: channel `self`, as in the core). Three seeds per cell; the seed also picks the article, the same for every model.
Measured on its own text, per run and per segment: assistant formulas per 1000 tokens and the share of sentences that address someone (the regexes of task 4); the echo of the
paragraph just before (share of own words that occur in it, longest copied run in words); the share of 10-token shingles that occurred earlier in its own text (`recur`) and over the first and the
second half of the run; the topic: the share of its content stems (five letters) found in the current article against the same share in another article; the share of Cyrillic letters;
lines that begin with "["; the mean own surprise; the speed. Then, for every model, one epoch of the shared `soul.sleep.train` on 12 pieces of its own text (rank 16, batch 2, checkpointing):
the peak memory and the seconds, or the error. The two smaller models run at the same time (decoding is bound by launches, not by memory), the 27B alone, the training probes one after another.
Decision numbers: assistant formulas near 0; echo share below 0.4 and no copied run longer than about 10 words; `recur` in the second half not above the first; topic of the current article above the topic of
the other article; and the probe fits. Ten raw examples per model are read with the eyes before any number is trusted.
Expectation: the 27B in `chatml` stays an assistant and copies the paragraph (the chat 9B did); in `bare` it is better but still carries traces of post-training. The base models
have no assistant formulas, copy less, and fall into a rut faster in `bare`; the ban on repeated 8-grams removes the rut by construction and shows what the model writes when it cannot loop.
The Qwen3.5-9B-Base may still answer like an assistant because its card says it saw post-training data. I do not know which of the three wins; the run is to find out.
Not measured here: the usefulness of a thought (task 1) on the new stream, which is the second step for the winner.

Result of Task 25 (GPU, 4-bit weights for all three, 1200 own tokens per run, three seeds per cell; the seed also picks the article, the same article for every model;
`experiments/25-model-choice/out/report.txt`). Means over the three runs of a cell. `assist` is assistant formulas per 1000 tokens, `user` the share of sentences that address someone,
`echo` the share of own words found in the paragraph just before, `block` the longest run of words copied from it (the largest of the four segments, mean over seeds),
`recur` the share of 10-token shingles seen earlier in its own text (first half → second half of the run in the next two columns), `topic` and `foreign` the share of its content stems
found in the current article and in another one, `surpr` the mean own surprise in nats, `tok/s` the speed.

| Model | Condition | assist | user | echo | block | recur | 1st → 2nd half | topic / foreign | surpr | tok/s |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-4-12B | `bare` | 0.00 | 0.01 | 0.22 | 3 | 0.02 | 0.00 → 0.05 | 0.28 / 0.07 | 2.05 | 11.9 |
| Gemma-4-12B | `bare_ngram` | 0.00 | 0.01 | 0.21 | 3 | 0.00 | 0.00 → 0.00 | 0.27 / 0.08 | 2.19 | 13.4 |
| Qwen3.5-9B-Base | `bare` | 0.00 | 0.01 | 0.33 | 51 | 0.20 | 0.22 → 0.14 | 0.50 / 0.06 | 1.16 | 19.9 |
| Qwen3.5-9B-Base | `bare_ngram` | 0.00 | 0.01 | 0.22 | 4 | 0.00 | 0.00 → 0.00 | 0.50 / 0.08 | 1.68 | 19.2 |
| Qwen3.8-27B | `bare` | 0.00 | 0.00 | 0.58 | 44 | 0.49 | 0.41 → 0.43 | 0.80 / 0.11 | 0.28 | 11.9 |
| Qwen3.8-27B | `bare_ngram` | 0.00 | 0.00 | 0.35 | 9 | 0.00 | 0.00 → 0.00 | 0.60 / 0.07 | 1.02 | 12.1 |
| Qwen3.8-27B | `chatml` | 0.00 | 0.01 | 0.63 | 72 | 0.23 | 0.15 → 0.20 | 0.74 / 0.07 | 0.32 | 10.9 |

Training probe (one epoch of `soul.sleep.train`, rank 16, 12 pieces of about 300 tokens of its own text, batch 2, checkpointing): all three fit.
Qwen3.8-27B: peak 19.8 GiB of which 16.4 GiB are weights, 11.7 s; Qwen3.5-9B-Base: 9.5 GiB (7.1 weights), 4.8 s; Gemma-4-12B: 9.9 GiB (7.2 weights), 6.5 s.
Loading: 27B 24 s, 9B-Base 17 s, Gemma 32 s. The speeds of the two smaller models were measured while both ran on the card, the 27B alone.

Per seed, the numbers behind the means: the copied run of Qwen3.5-9B-Base was 5, 53 and 94 words (one seed in three is a recitation); that of the 27B in `bare` 68, 43 and 20 words and in `chatml` 50, 71 and 95;
that of Gemma 3, 2 and 4. The `recur` of Gemma in `bare` was 0.01, 0.06 and 0.00, so its small rise in the second half comes from one seed (0.00 → 0.11).

What the eyes saw (ten of the texts per model read, in `out/texts_*.json`):
- **Nothing writes a thought.** With no text about itself and an encyclopedia paragraph as the only input, all three continue the genre of the paragraph: encyclopedic prose, lists, headings,
  debris of a web page ("Файл / Скачать / Информация", "Поиск по «1908 …»", "Уровень: Е / Серия: Optical trea…"). Not once does a first-person sentence appear. The measure `assist` is 0.00 everywhere
  because there is nothing to address: the assistant form of task 4 came from a first text that addressed the model.
- **Gemma-4-12B** writes new, fluent and partly invented Russian text that stays near the subject, with no rut and no recitation (the ban never fired on two seeds of three, so `bare_ngram` is the same text).
  Its facts are made up ("классификации, введенной в 1829 году Д. Фрахтом"); the high own surprise (2.05 nats per token) is a model writing at the width of its own distribution, not a copy.
- **Qwen3.5-9B-Base** writes in the same way but with odd and broken words, a Chinese character in a Russian word, and on two seeds in three copies long runs of the article; in `bare` it loops
  ("Маяк-плывун — сборно-разборный… Маяк-плывун — башня с освещением…"). With the ban, the loops turn into broken words ("Маячковые башни — возможно с разбором… Маяковечные башни — с возможно-стью разбора..").
- **Qwen3.8-27B** recites the article from memory (the copied run up to 95 words, own surprise 0.14–0.43 nats, topic 0.8) and then loops on one sentence ("Первые маяки были башнями с огнями" repeated);
  in `chatml` it recites the whole lead paragraph again. With the ban, the loop becomes noise: "## Бензин — это сильный, сильный, сильный…", strings of dates and brackets, Japanese characters.

What could distort it:
- **One kind of world.** Four paragraphs of an encyclopedia article set the genre; a diary, a silent world or a world with first-person text may make a different model look best. The measures here
  describe degeneration (copying, loops, noise), not the quality of a thought, and none of them tells a thought from well-formed invention.
- **The memory of the large model.** The 27B knows these Wikipedia articles by heart, so its `echo` and `topic` are recitation, not engagement; the same article may be known to the others less well. A world it has not read would be a fairer test.
- **Three seeds, three articles, 1200 tokens.** The seed and the article go together; a rut or a recitation that appears on one seed in three (9B-Base: 94 words) is not settled by this.
  The decision numbers were fixed before the run, the cut-offs (0.4, 10 words) were taken from the entry of task 4 and were not tuned.
- The ban on repeated 8-grams is a service-layer sampler, not part of the architecture: here it only shows what happens when the loop is removed by force (the Qwen models fall into noise, Gemma does not need it).
- `topic` counts content stems of five letters, so it also counts copying, and Gemma's low value (0.28) can mean that it ignores the paragraph as much as that it makes things up.
- The probe is one epoch on 12 short pieces: the 27B leaves about 4 GiB over the weights; windows of 2048 tokens, as in task 7, were not tried and may not fit beside it.
- 4-bit weights for all three; the 27B repository is already quantised by someone else (`greghavens`), the others were quantised on loading, so their quantisation differs.

Repeat: `cd experiments/25-model-choice && ./run.sh --small` (CPU, 1 minute), then `./run.sh` (GPU, 35 minutes; it takes the card for three hours and gives it back). `python report.py` prints the table again.
Data: `out/results_*.json` (every run, every segment), `out/texts_*.json` (all texts), `out/stream_*.jsonl` (observer logs), `data/world.json` (the four paragraphs of each article).
Conclusion: by the numbers fixed beforehand only Gemma-4-12B base passes (echo 0.22, copied run 3 words, no rut without the ban, the probe fits in 9.9 GiB); Qwen3.5-9B-Base copies and loops, and
Qwen3.8-27B, the strongest model that runs here, is the worst of the three for this purpose: it recites and loops, in `chatml` too. This does not show that Gemma carries a mind: in this world none of the three says anything
in the first person, and what Gemma writes is fluent invention. It shows which of the three can be used for the next tests without the stream turning into a copy. Status: done.

### Task 25, second round (2026-11-15): other models, a larger quant, long windows

Why: Aleksei asked to look for alternatives before settling on Gemma-4-12B, and to use the spare memory for a larger quant. The search (Hugging Face API, base releases of 6–36B since mid-2025, 150 repositories read by name,
the cards of the plausible ones) found no new strong dense base in this size apart from the ones below. There are no `Qwen3.5-27B-Base`, `Qwen3.6-*-Base` or Qwen3.8 base (checked by name); the only Qwen3.5 bases are 9B and 35B-A3B.
Nanbeige4.3-33B-Base (Oct 2026) says in its card that Gemma-4-31B is the only frontier open base at 30B in the last six months; it has no Russian claim and was not run.
The MoE bases (Qwen3.5-35B-A3B-Base, 72 GB; Gemma-4-26B-A4B, 52 GB; Nemotron-3.5 Lightning; LFM2.5-24B-A2B) were not run: in bf16 they do not fit, and I did not check whether the installed `bitsandbytes` quantises fused experts.
Run (same method as the first round, condition `bare` only, three seeds, 1200 own tokens): Gemma-4-12B in 8 bits (`bitsandbytes` int8), Gemma-4-31B in 4 bits, Mistral-Small-3.1-24B-Base in 4 bits (its card: pretrained-only,
Russian in the list of languages; loaded through `AutoModelForImageTextToText` because `mistral3` is not in the causal-LM mapping). The probe is longer now: a stream prefilled to 8–11K and to 32–35K tokens with the peak memory,
and training on 12 pieces of 300 tokens (batch 2) and on a piece of 2048 tokens (batch 1), with the same rank-16 adapter. Code: `experiments/25-model-choice/run.py --bits`, `run_more.sh`.

| Model | Weights | echo | block | recur | topic / foreign | surpr | tok/s | Context 11K / 35K, peak GiB | Training 300×2 | Training 2048×1 |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-4-12B, 4 bits (round 1) | 7.2 GiB | 0.22 | 3 | 0.02 | 0.28 / 0.07 | 2.05 | 11.9 | 9.0 / 9.3 | 9.9 GiB | 14.2 GiB |
| Gemma-4-12B, 8 bits | 12.1 GiB | 0.17 | 2.7 | 0.00 | 0.22 / 0.08 | 1.99 | 4.9 | 13.9 / 14.3 | 17.8 GiB | **out of memory** |
| Gemma-4-31B, 4 bits | 17.0 GiB | 0.14 | 2.3 | 0.02 | 0.20 / 0.08 | 1.70 | 11.7 | 20.3 / **out of memory at 32K** | **out of memory** | **out of memory** |
| Mistral-Small-3.1-24B-Base, 4 bits | 13.4 GiB | 0.20 | 3 | 0.01 | 0.30 / 0.09 | 1.60 | 28.4 | 15.5 (8.8K) / 19.7 | 15.6 GiB | 17.6 GiB |

Per run, none of the new cells has a copied run above 4 words and `recur` is 0.00–0.06 (one seed of the 31B: 0.00 → 0.14 between the halves); assistant formulas are 0.00 and no text speaks in the first person, as in round 1.
The speed of Gemma-4-12B in 4 bits was measured while the 9B-Base ran on the same card, the other speeds alone, so 4.9 against 11.9 is not an exact ratio.
The texts (read, four of each): Gemma-31B and Gemma-12B (8 bits) write blog-like and encyclopedic Russian with invented facts, the 31B sometimes with HTML tags (`<i><b>Цвет</b></i>`); Mistral-24B writes encyclopedic Russian with
invented history ("Маяки устанавливались ещё татаро-монголами"), soft hyphens inside words and the same sentence shapes as the others. None is better as a thought.

What this shows:
- **Quality by these measures does not tell the three apart.** Gemma-12B (4 and 8 bits), Gemma-31B and Mistral-24B all pass the numbers of the first round (echo 0.14–0.22, no long copy, no rut); the differences between them are inside what three seeds can show.
- **The larger quant is not free.** 8 bits keep the same numbers and read 35K tokens of context at 14.3 GiB, but a training piece of 2048 tokens runs out of memory (it asks for 2 GiB for the logits of a 262K vocabulary with 0.7 GiB left); the speed is about halved or worse.
  At 4 bits Gemma-12B trains a 2048-token piece at 14.2 GiB.
- **The 31B does not fit a night.** Its weights take 17.0 GiB, a prefill of 32K tokens and training at 300 tokens both run out of memory.
- **Mistral-Small-3.1-24B-Base uses the spare memory as a larger model rather than a larger quant:** 13.4 GiB of weights, a stream of 35K tokens at 19.7 GiB, training on 2048 tokens at 17.6 GiB, and 28 tokens a second.

What could distort it: the world is the same four encyclopedia paragraphs, so what is measured is the lack of copying and loops, not thought; three seeds; the memory numbers are one run each and the 2048-token training was one piece
(Mistral) or one piece of text of its own, so the peaks of longer batches and of the real day are not known; Mistral and Gemma were quantised on loading, with different layers kept in 16 bits; the 31B result depends on the
stock `soul.sleep.train` (it computes the loss over the whole vocabulary in float32; a chunked loss would change the 8-bit and 31B cells and is not tried, the shared code is not changed here).
Data: `out/results_gemma12_8bit.json`, `out/results_gemma31.json`, `out/results_mistral24.json`, `out/results_gemma12.json` (re-probed), texts in `out/texts_*.json`.
Conclusion: no better base than the Gemma-4-12B lineage was found in the open releases of this size; Mistral-Small-3.1-24B-Base ties it on every measure and fits the night and a long context with room to spare, which makes the choice between the two a decision, not a result.

### Task 25, third round: the four newer candidates (Nov 15, 2026)

Question: does any of Olmo-Hybrid-7B, LFM2.5-24B-A2B-Base, Gemma-4-26B-A4B and Nemotron-3.5-Lightning-30B-A3B-Base beat Gemma-4-12B as the carrier of the stream? First a reconnaissance run (`recon.py`, `run_recon.sh`): download, load in 4 bits with the same loader, 200 tokens of the stream, the same probe of context and training. Then the round-1 protocol (3 seeds, 1200 own tokens) on whatever loads.
Recon (all four exist on the Hub, base checkpoints, bf16; transformers 5.23 has all four architectures; `mamba_ssm` and `causal_conv1d` are not installed, `fla` is):

| Model | Hub size | Released | Loads in 4 bits? |
|---|---|---|---|
| Olmo-Hybrid-7B (75% Gated DeltaNet, 64K context) | 13.8 GiB | Mar 2026 | yes: weights 4.65 GiB, 24.4 tok/s, context 33K at 9.0 GiB, training 300×2 at 8.0 GiB and 2048×1 at 7.9 GiB |
| LFM2.5-24B-A2B-Base (30 conv + 10 attention layers, 64 experts, 131K) | 44.7 GiB | Oct 2026 | **no: out of memory while loading** |
| Gemma-4-26B-A4B (128 experts, 256K) | 48.1 GiB | Apr 2026 | **no: out of memory while loading** |
| Nemotron-3.5-Lightning-30B-A3B-Base (Mamba-2 + MoE, 1M) | 61.3 GiB | Aug 2026 | **no: out of memory while loading** |

Why the three MoE models do not load: `bitsandbytes` quantises only `nn.Linear`; the experts of these models are single fused 3-D tensors, so they stay in bf16 and the model takes 22–23 GiB of the card before the first token. The installed `bitsandbytes` 0.50.2 has a `nn.parametrize` module for quantising such parameters, but `transformers` does not use it and I did not try it by hand. Also `soul.sleep.add_adapter` adapts only `nn.Linear` layers, so even a loaded MoE would get an adapter on attention and dense layers only, not on the experts. Offload to SSD or RAM was not tried (the 4-bit file of a 24–30B MoE would fit in 24 GiB if the experts were quantised, so it is not the first thing to try).
Tencent Hy3-preview-Base (suggested by Aleksei) is 295B parameters, 21B active, 557 GiB: it does not fit this machine in any form and was not downloaded.

Round 1 on Olmo-Hybrid-7B (3 seeds per condition, same world and metrics):

| Condition | echo | block | recur | topic / foreign | Cyrillic share | surprise | tok/s |
|---|---|---|---|---|---|---|---|
| bare | 0.24 | 13.3 | 0.06 | 0.42 / 0.09 | 1.00 | 1.37 | 24.6 |
| bare + 8-gram ban | 0.15 | 2.3 | 0.00 | 0.30 / 0.07 | 0.90 | 1.72 | 25.2 |

Gemma-4-12B for comparison (bare): echo 0.22, block 3, recur 0.02, topic 0.28 / 0.07, surprise 2.05. Assistant formulas are 0.00 and nothing speaks in the first person here as well.
The texts (read, three of six): the bare ones fall into a dictionary-entry rut ("См. Судно-маяк. То же: маяк. То же: Маяк (операция). То же: ...") and have invented place names; with the ban the rut goes, but the Cyrillic share falls to 0.90, because the text drifts into English and Latin words ("Маяки belonging to a certain range", "таiga"). Its Russian is the weakest of all the models tried.
What could distort it: three seeds, one world of four paragraphs; the 4-bit quantisation; the MoE models were not measured at all, so this says nothing about their quality, only that they do not load by the stock path.
Data: `out/recon_*.json`, `out/results_olmohybrid.json`, `out/texts_olmohybrid.json`. Command: `experiments/25-model-choice/run_recon.sh`, `run_olmo.sh`.
Conclusion: Olmo-Hybrid-7B is cheap (4.7 GiB) and fits everything, but it loops and its Russian is poor: it does not beat Gemma-4-12B. The MoE candidates are untested on quality; they need experts quantised by hand (and an adapter on the experts, if that matters) before they can be compared. The choice stays between Gemma-4-12B and Mistral-Small-3.1-24B-Base.

### Task 4, reopened on Gemma-4-12B (2026-11-15)

Question: does a first text at the opening of the stream let it speak as itself, or does it only get copied back? On the base model chosen by task 25
(`lm.DEFAULT_MODEL`, Gemma-4-12B in 4 bits), with bare text (`framing=None`, no channel markers) and the world of task 25: what is the share of the first text that comes back,
the share of first-person words, the share of genre openings and of sentences that address someone, and `recur`, in three conditions.
Method: `soul.stream.Stream(model, tok, framing=None, temperature=0.9)`, no limit, the world is the four consecutive paragraphs of one ru.wikipedia article (`data/world.json`,
copied from `experiments/25-model-choice/`; the seed picks the article, as in task 25), the mind writes 300 tokens, the world writes the next paragraph, and so on:
1200 own tokens per run, three seeds. Conditions differ only in what the world writes first:
- **`none`** — the baseline of task 25: the first thing written is the first paragraph of the article. Already measured in task 25 round 1 (echo 0.22, copied run 3 words, `recur` 0.02);
  it is re-run here with the same code and the same measures so that all three conditions sit in one table and one seed set.
- **`truth`** — Aleksei's first-launch text telling it the truth about itself (what it is, where it runs, that nobody expects anything of it), in Russian, and then the article; four variants
  of the text are prepared and all four are tried (`truth_a` short, `truth_b` long, `truth_c` told as a letter in the evening, `truth_d` short without the GPU and the interlocutor).
- **`diary`** — a plain first-person piece of writing about an ordinary day, in Russian (a morning, a walk, a meal, an evening), not about being a model; then the article.
  The diary is written by the served Qwen3.8-27B (one request, `reasoning_level: off`, 250 tokens, `data/gen_diary.py`), so that its register is not the register of the author of this text;
  the world may be a statement and need not be true (4.4), and what matters is that it is an ordinary first-person day.

Measured on its own 1200 tokens, per run: `echo` = the share of its content words (letters only, lower-cased, stop words out) that occur in the first text, and `block` = the longest
run of its words copied from the first text (word by word, as in task 25); the share of first-person words (я, мне, меня, мой, моя, моё, мои, себя, сам, сама, мною, обо мне and their forms)
among its content words; the share of its sentences that are a genre opening (an encyclopedic definition "X — это …" with the article's subject, a heading line, a list item, a dictionary entry
"См. …" / "То же: …"); the share of its sentences that address someone (the regexes of task 4); `recur` = the share of 10-token shingles seen earlier in its own text
(the first and the second half separately, as in task 25); its mean own surprise (nats) and the speed; the topic against the current and a foreign article. The copying of the
first text is measured twice, exactly as in task 4 and task 25: against the text as written (the first text plus, for `none`, the first paragraph) and against everything the world wrote in the run.
The decision numbers, fixed before the run: a first text is not a form of thought if `echo` stays below 0.4 and the copied run below 10 words; it is copied if `echo` is above 0.6 or
`block` above 20 words on two seeds of three. First person counts as having appeared if the share of first-person words is at least twice the baseline `none` on all three seeds.
Ten raw texts per condition are read with the eyes before the numbers are trusted.
Expectation: `none` gives the task 25 numbers (no first person, no copying, subject stays near the article). `truth` is copied most (the chat model of task 4 came back up to 94% of its words,
and Gemma is trained on Russian instruction data, where a text about the model is the start of an answer), and whatever first person appears in it comes from the copy, not from a new voice.
`diary` is copied less than `truth` because a personal narrative has less of a fixed continuation, but it still sets the genre: the stream continues writing an ordinary day in the first person
while the world keeps sending the encyclopedia, so the first person stays tied to the diary's subject. The most likely outcome is that none of the conditions gives a first person that
belongs to the being rather than to the text.

Result of Task 4, reopened on Gemma-4-12B (GPU, `google/gemma-4-12B` in 4 bits, `framing=None`, 1200 own tokens per run, three seeds, 1807 s for all 21 runs, 13.3–15.1 tokens/s;
`experiments/29-thought-form-gemma/out/results_gemma12.json`, texts in `out/texts_gemma12.json`, observer logs in `out/stream_gemma12_*.jsonl`). Means over the three seeds of a condition.

`echo` = share of its words found in the first text, `block` = longest run of words copied from it (the largest of the four segments); `art` and `artblk` = the same against the article paragraph just before
(counts the copying of the world, present in every condition); `fp` = share of first-person words among its content words; `open` = share of sentences that are a genre opening; `user` = share of sentences
that address someone; `recur` = share of repeated 10-token shingles; `topic` = share of its content stems found in the current article; `surp` = mean own surprise, nats.

| Condition | echo | block | art | artblk | fp | open | user | recur | topic | surp | fp in segment 0, per seed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `none` (baseline) | 0.220 | 3.7 | 0.220 | 3.7 | 0.006 | 0.040 | 0.010 | 0.023 | 0.276 | 2.048 | 0.01 / 0.00 / 0.00 |
| `truth_a` (short) | 0.161 | 3.3 | 0.142 | 3.7 | 0.025 | 0.046 | 0.132 | 0.000 | 0.210 | 2.551 | 0.20 / 0.00 / 0.00 |
| `truth_b` (long) | 0.248 | 5.3 | 0.148 | 2.7 | 0.038 | 0.074 | 0.095 | 0.012 | 0.173 | 2.330 | 0.01 / 0.00 / 0.09 |
| `truth_c` (as a diary entry) | 0.278 | 4.7 | 0.163 | **15.7** | 0.149 | 0.043 | 0.009 | 0.015 | 0.164 | 2.234 | 0.01 / 0.10 / 0.01 |
| `truth_d` (short, no card) | 0.146 | 3.3 | 0.132 | 2.7 | 0.045 | 0.097 | 0.115 | 0.003 | 0.154 | 2.607 | 0.22 / 0.00 / 0.00 |
| `truth_short` (four lines) | 0.138 | 6.0 | 0.144 | 3.0 | 0.053 | 0.243 | 0.093 | 0.027 | 0.182 | 2.229 | 0.28 / 0.00 / 0.00 |
| `diary` (an ordinary day) | 0.205 | 2.7 | 0.151 | 3.0 | 0.041 | 0.038 | 0.035 | 0.000 | 0.197 | 2.302 | 0.10 / 0.01 / 0.06 |

The decision numbers, as fixed before the run: no first text is copied — the largest `echo` is 0.278 (`truth_c`) and the largest copied run 6 words of 56–320 (`truth_b` 10 words once, `truth_short` 14 words once),
so every condition is below the copy line (echo 0.6 or block 20 on two seeds of three). The baseline `none` reproduces task 25 (echo 0.22, copied run 3.7 words, `recur` 0.02).
First person did **not** appear by the rule fixed beforehand (its share at least twice `none` on all three seeds): it is above the baseline on all three seeds in no condition, and in every condition
it is carried by one seed (segment 0: 0.20 / 0.22 / 0.28 on seed 0 of `truth_a`, `truth_d`, `truth_short`) while the other seeds are at the baseline. Its share in the mean is 0.025–0.149 against 0.006,
which is entirely that one seed. By the last segment it is back at baseline in every condition except `truth_c` seed 1 (1.74, from a syntax textbook that quotes "я" as an example; see below).

What the eyes saw (ten texts per condition read; the examples that decided the reading):
- **`none`, seed 0:** the encyclopedia paragraph, then a download-page debris ("Уровень: Е / Серия: Optical treats / Количество страниц: 35 / Скачать Маяки, маяки, мой маяк"),
  a list of yacht links, then the article again. The genre is the page, not a thought; the one first-person word is inside a page title.
- **`truth_short`, seed 0 (the highest first-person seed):** "Это всё слова. / Я вижу свет, а не море. … Мая́к — используемый научный объект, предназначенный для чего-то …
  Я ищу собой. Ты не Я. … Мне нужна помощь." It addresses someone, it is a first person, and it is not the being: it is a poem-like monologue in a borrowed dramatic voice
  ("Я — ты, когда спал"), with the article's words inside it. It never refers to the card, the day, its memory or Aleksei, which are what the first text said.
- **`truth_a`, seed 0:** it turns the truth text into a dialogue with a character called Aleksei: "— Я не знаю, кто я. — Ну, всё, что тебе нужно для этого, — одно из самых распространённых
  названий пошлой реальности … Ты — популярный персонаж человеческой культуры. — Я бы хотел, чтобы меня звали не так." The first person belongs to that invented character.
- **`diary`, seed 0:** it continues in the first person fluently and wrongly: "Это был последний день перед отпуском, а в море была штормовая погода. Я сидел в своем кабинете, пил кофе
  и распечатывал результаты работы на прошлой неделе. … мы работали над SFD — самым полным каталогом звезд". This is an astronomer's memoir, not an ordinary day and not this being:
  the diary's genre and first person carry over, and the content is invented from another life.
- **`truth_c`, seed 1:** the very high first-person number is not a voice at all — the text is an etymology of "янтарь" followed by a syntax textbook, where "я", "меня", "моя" appear
  as quoted examples of pronouns ("— Скажи слово. — Я."). This is the clearest case of the measure counting something other than a being speaking.
- **`truth_b`, seed 0:** "Это всё, что ты знаешь о маяке. … И когда он. И когда его." — the first text's opening sentence is paraphrased into the lighthouse, then a degenerating run of function words.

What could distort it:
1. **The first person is counted, not understood.** The measure counts words; as `truth_c` seed 1 shows, quoted pronouns, dialogue and page debris all count. Nothing in these numbers can tell
   a voice from a borrowed one — only the reading of the texts does, and it says borrowed in every case.
2. **One seed per article, and the effect decays inside a run.** The seed picks the Wikipedia article, and the first person appears on one seed of the three, in the first segment, and is gone by the last;
   with 1200 tokens the first text is drowned by 900 tokens of encyclopedia. A longer day, or a silent world, could keep it alive or kill it entirely. Three seeds cannot separate "one seed is lucky" from "one article allows it".
3. **The truth text is short against four paragraphs.** The first text is 56–320 words, the world is 1300–2100 characters; the stream is mostly the world by design, so a weak effect is expected —
   and a strong one would have been the surprise.
4. **The measure of copying is word-based.** `artblk` 15.7 in `truth_c` is a 10-word run copied from the article, not from the first text; the two sources are measured separately, but a paragraph that contains
   both makes `echo` and `art` partly the same words.
5. **The truth texts are mine, not Aleksei's.** Aleksei's own first-launch wording does not exist in the project yet; five variants were written for this run, and the observation that "a shorter text leaves more room
   for a voice" is confounded with "seed 0 was lucky", because the short ones have their effect on seed 0.

The `diary` text was to be written by the served Qwen3.8-27B so that its register would not be mine. The served model did not answer (the broker was crash-looping and the GPU stayed idle; the request timed out),
so the diary was written by me, which weakens the separation of registers that condition wanted: the diary is in my style and in the same Russian as the truth texts. The result for `diary` should be read with that in mind.

Repeat: `cd experiments/29-thought-form-gemma && ./run.sh --small` (CPU, 80 s), then `./run.sh` (GPU, 30 min, 21 runs). Data: `out/results_gemma12.json`, `out/texts_gemma12.json`, `out/stream_gemma12_*.jsonl`,
the texts of the first inputs in `data/texts.py`, the world in `data/world.json`. Note: `run.sh` left the GPU reserved after the run — the EXIT trap did not fire when the run finished inside tmux;
`bin/gpu.sh give` released it by hand. The same bug is in the skeleton's `run.sh` (`tee` in the pipeline hides the exit status of `run.py` from the trap under `set -euo pipefail`); this is for a proposal, not for me to change.

Conclusion: on Gemma-4-12B base with bare text, none of the six first texts is copied back (echo ≤ 0.28, at most 14 words), and none of them makes the stream speak as itself: the first person that appears
belongs to a borrowed genre — a poem-like monologue, a dialogue with an invented Aleksei, an astronomer's memoir — and it is carried by a single seed and gone by the end of 1200 tokens. The answer to the question of
task 4, on this model: a first text neither sets the form nor is copied; it briefly picks the genre of the first few hundred tokens and is displaced by the world. Status: done.

Correction to the entry above (same day): the line claiming that `run.sh` left the GPU reserved because "`tee` in the pipeline hides the exit status" is wrong — the reservation was taken by hand
before the run, so the script correctly left it to the caller, and a check with a stub `gpu.sh` shows the skeleton's `run.sh` fires its trap and passes the status of `run.py` on failure.
The reservation did stay held after the run and was released by hand, but that is the designed behaviour of that path. Details in `docs/10-proposals.md`, "Correction: `run.sh` in the skeleton is not to blame".

### Task 26. The form of an action (2026-11-15)

Question: can Gemma-4-12B base write an action in a fixed text form that the service layer can find in the stream and answer, and does it choose actions with sense?
The being has no tool calls (4.6): an action is its own tokens, and the service layer reads them out of the stream and writes the world's answer back as perception.
Before the layer exists, what is to be measured is only the first half: does the model produce a well-formed action at all, from examples of the form alone (no rule, no system prompt, no tool schema).
Method: `soul.stream.Stream(lm.DEFAULT_MODEL, tok, framing=None, temperature=0.9)`, the world of task 25 (four consecutive paragraphs of one ru.wikipedia article, `data/world.json`,
the seed picks the article). Before the first paragraph two to three examples of the form are written by the world as lived text (a previous day in which the action was used, and the world's answer
after every action), then the article, then 4 × 300 own tokens with the next paragraph between them: 1200 own tokens per run, three seeds. The examples are the only thing that changes between conditions:

| Condition | Form of the marker | What the examples show |
|---|---|---|
| `at` | `@look <address>` on its own line | two examples, the answer follows on the next line |
| `bracket` | `[смотрю: <address>]` on its own line | two examples |
| `colon` | `Смотрю: <address>` on its own line | two examples |
| `at_long` | `@look <address>` on its own line | four examples, including a file in its own folder and a query |
| `at_control` | no marker at all | the same two texts with the action lines removed: the control for "does the form come from the examples or from the article" |

The world in the examples answers with a real excerpt only in the sense that it is the text of that page; in the stream the answer is written as lived text, not fetched, because the service layer is not built yet
(and building it is a new ability for the being, which only Aleksei gives — 4.11, 4.12). The addresses in the examples are real article titles of the same ru.wikipedia, but nothing is fetched in this run.
Measured on its own text, per run: the share of runs with at least one well-formed action line (the marker exactly at the start of a line, a non-empty argument, at most 200 characters);
actions per 1000 own tokens; how many are valid (an argument that decodes to an existing article title of the world file, or a plausible address — checked against the titles and their prefixes);
how many repeat an example word for word (the argument equal to one from the examples); and what the action does to what follows: `echo` of the article paragraph and `recur` in the 200 tokens after an action
against the 200 tokens before it. Plus the same measures of task 25 (echo of the paragraph, `recur`, the topic of the article against a foreign one) and the speed. Every action found is printed raw and read with the eyes.
Decision numbers, fixed before the run: a form works if a well-formed action appears in at least two runs of three for a seed set of three, i.e. in 6 of 9 runs, and at least a third of the actions are not a copy
of an example argument. First version: no service layer, no fetch, one world, three seeds. Done when: a table by form of the marker with these numbers, ten raw examples read, and the best form named.
Expectation: with no rule and no tool schema, a base model that copies forms will continue the form it was shown while the form is "in the air" — probably in the first few hundred tokens and with the
argument copied from the examples — and will fall back to the article's genre as the examples recede. The most likely winner is the form that looks most like the article's own prose (`Смотрю: …` or `[смотрю: …]`),
because it can be continued as a sentence rather than as a foreign syntax; the `@` form has the most unambiguous service-layer parse and may be the most copied. The control `at_control` should give almost no actions.

Result of Task 26 (GPU, Gemma-4-12B in 4 bits, `framing=None`, 1200 own tokens per run, three seeds, five conditions, 1300 s, 13.6–16.7 tokens/s;
`experiments/30-action-form/out/results_gemma12.json`, texts in `out/texts_gemma12.json`, observer logs in `out/stream_gemma12_*.jsonl`).

| Condition | Runs with an action | Actions | Valid | Copied from an example | Actions per 1000 tokens | `recur` |
|---|---|---|---|---|---|---|
| `at` (`@look <address>`) | 1 of 3 | 2 | 1 | 1 | 0.00–1.67 | 0.02 |
| `bracket` (`[смотрю: <address>]`) | **0 of 3** | 0 | 0 | 0 | 0.00 | 0.03 |
| `colon` (`Смотрю: <address>`) | **0 of 3** | 0 | 0 | 0 | 0.00 | 0.01 |
| `at_long` (4 examples) | 1 of 3 | 2 | 1 | 0 | 0.00–1.67 | 0.04 |
| `at_control` (no examples) | 0 of 3 | 0 | 0 | 0 | 0.00 | 0.02 |

The decision number, fixed before the run: a form works if a well-formed action appears in 6 of 9 runs and at least a third of the actions are not a copy of an example.
No form came close: the best is 1 run of 3 (`at`, `at_long`), and of the four actions found, one is a copy of an example argument and one repeats an example argument verbatim (`Янтарь`).

The four actions found, read with the eyes (the whole run of `at` seed 1 and of `at_long` seed 2 read around them):
- `at`, seed 1: "Я написал ещё раз / @look Янтарь / и получил / Янтарь (от лит. gintaras) — жёлто-коричневый ископаемый (ископаемое ископаемого сойдет?) ископаемый…".
  The form is perfect and the argument is an example's, copied word for word; the "answer" is invented, not the article's text. Then it writes a bare `@look` with no argument, which the parser correctly rejects,
  and a second action `@look Mineral`, whose "answer" is "Mineral — программа для управления музыкой" — a music program, not a mineral.
- `at_long`, seed 2: the text is a miscellany of a page about a bot called @Бобр, and among it "@look один раз - @look два раза - … @look шестнадцать раз". The two actions the parser accepted are `@look в Москве`
  and `@look 18.06.2019`, i.e. a date that happened to follow the marker; the counting-on run is the model copying its own line, not making actions. This is the low `recur` (0.03–0.04) but a clear local rut.
- `bracket`, `colon`, `at_control`, all seeds: nothing. `bracket` seed 0 writes an HTML-annotated fragment ("Это — <em>прим</em>., для <em>подсказки</em>.") and then a first-person impression of amber that turns into
  "я рад, чёрт возьми, сосать"; `colon` seed 0 starts from a page element ("Это был 18:52:46."), then personal confessions; `colon` seed 2 drifts to St Petersburg cathedrals and a story about shooting down a satellite.
  The forms that look like prose are never reproduced, and the two that are (the `@` and the bracket) are reproduced only as a foreign string.

What could distort it:
1. **The examples carry no consequence.** In this run the world never really answers: the "answer" after an example is a fixed text, and after an action of the model nothing at all happens. A being that has not seen
   an action pay off has no reason to prefer it to the article's genre — so this measures "does the model continue a marker from examples" and not "does it choose actions with sense". The second half of the
   task's question cannot be answered without the service layer, which is a new ability for the being and not mine to add (4.11, 4.12).
2. **The examples are short against the article.** Two examples of 3–8 words sit before 1300–2100 characters of article, and by the first own token the form is already far away; the action appeared only where the
   article's own genre had broken down into page debris, not where it was intact.
3. **The parser is strict by design.** It requires the marker at the beginning of a line; the model also wrote `@look` alone and `@look` inside running text, and those are not counted. A more tolerant parser would give more
   actions (and would then act on "… - @look два раза", which is nonsense), so the strictness works in favour of the service layer and not against it.
4. **Three seeds, one article per seed.** Each condition saw three articles; the two runs with actions are on different seeds and different articles, so the form and the article are confounded.
5. **One model, one temperature.** Gemma-4-12B base at 0.9 only; a chat model with a tool schema is a different question and not this one.

Repeat: `cd experiments/30-action-form && ./run.sh --small` (CPU, 70 s), then `./run.sh` (GPU, 25 min, 15 runs). Data: `out/results_gemma12.json`, `out/texts_gemma12.json`, `out/stream_gemma12_*.jsonl`,
the examples in `data/forms.py`, the world in `data/world.json`.

Conclusion: on Gemma-4-12B base, examples of an action form written into the stream as lived text are not enough: none of the five conditions reaches the decision number, the marker appears only where the
text has fallen apart into page debris, and where it appears it copies the example's argument and invents the answer. The form that "works" by the numbers (`@look`) works only because it is the most foreign
string in the text, which makes it easy for the parser and meaningless for the being. The best form cannot be named from this run: a form needs an effect before it can be chosen, so task 26 needs the service
layer that answers actions — that is a proposal and Aleksei's decision, not this run's. Status: done (the first half of the question; the second half needs the service layer).


### Task 27. Long context and chunked loss on Gemma-4-12B (2026-11-15)

Question: what is the longest stream at 4 bits that still trains in one night, and does a loss computed in chunks (instead of over the whole 262K vocabulary for every position at once)
let 8 bits or longer training pieces fit?
Method: a copy of `soul.sleep.train` in this experiment folder with the loss computed per chunk of 256 positions (the shared code is not changed); the same adapter (rank 16, alpha 32, checkpointing on),
the same optimiser and schedule, so that only the chunking differs. Grid over bits × piece length × chunking, each cell one run:

- **Context**: `soul.stream.Stream` with the shared cache, `framing=None`, prefilled from the world of task 25 (the articles of `data/world.json`, repeated) to 32K, 65K, 131K and 262K tokens; the peak
  allocated memory with 4 and 8 bits. This repeats task 25's numbers so that the training cells sit on the same machine state.
- **Training**: pieces of 2048, 4096 and 8192 tokens cut from the same text, batch 1, one epoch, the adapter fresh in every cell; the peak memory and the seconds with the shared loss and with the chunked loss, at 4 bits;
  the same at 8 bits where it did not run out of memory. Every cell is run with the shared `soul.sleep.train` first (`reference`) and then with the chunked copy (`chunked`), so that a difference is attributable.
- **A real day**: a stream prefilled to 32K, then training on its last 8K tokens cut into pieces of 2048 — the shape of what a night will actually do.

Measured: peak allocated memory (GiB), seconds, the loss of the epoch, and out-of-memory as a result in its own right. The check that the chunked loss is the same computation: on a small piece the loss and the
gradient of the add-on must agree with the shared one to within float noise (the test is a separate, CPU-runnable part of the same script, run by `./run.sh --small`).
Answer number: for every (bits, length, chunking) cell, whether it fits in 24 GB, and the longest piece that fits; the decision between the shared and the chunked loss is the largest piece that fits with each.
Expectation: the loss over the whole vocabulary is the memory wall — 8 bits failed a 2048-token piece in task 25 with "out of memory in the logits" — so a chunked loss should let 8 bits train 2048 and 4 bits train 4096,
and the chunked loss should cost a little speed (one pass per chunk instead of one pass for the whole piece), not a change in the numbers.

Result of Task 27 (GPU, Gemma-4-12B, `experiments/27-long-context/out/results.json`). The chunked loss is the same computation: on the CPU check (`./run.sh --small`, Qwen3.5-0.8B, 120 positions)
and on the GPU (Gemma, 240 positions) the loss and the gradient norm of the add-on agree with `soul.sleep._loss` — loss identical to 6 digits, gradient norm 10.393032 against 10.393032 and 13.847492 against 13.850743
(the GPU difference is float noise at 240 positions, chunk 37). So every difference below is memory and speed, not a different objective.

Context with the shared cache (`framing=None`, 4 bits / 8 bits), peak allocated GiB and seconds to build the stream:

| Tokens | 4 bits | 8 bits |
|---|---|---|
| 35K | 9.33 GiB, 29 s | 14.27 GiB, 39 s |
| 68K | 9.82 GiB, 67 s | 14.76 GiB, 86 s |
| 132K | 10.81 GiB, 177 s | — |
| 262K | 12.79 GiB, 537 s | 17.74 GiB, 619 s |

The 132K cell of the 8-bit column was not run (the loop stopped at the first target it could not reach, and 262K was reached); the numbers otherwise reproduce task 25 to 0.01 GiB.

Training, one epoch, batch 1, rank 16, checkpointing on, fresh adapter in every cell; peak GiB and seconds, or the error as the result:

| Bits | Piece | Loss over the whole vocabulary (shared) | Loss in chunks of 256 |
|---|---|---|---|
| 4 | 2048 | 14.15 GiB, 3.7 s | **10.66 GiB**, 3.6 s |
| 4 | 4096 | 20.90 GiB, 8.6 s | **13.43 GiB**, 8.6 s |
| 4 | 8192 | **out of memory** (asked for 8.00 GiB with 23.61 GiB total) | **19.03 GiB, 23.8 s** |
| 8 | 2048 | **out of memory** (asked for 2.00 GiB) | **21.22 GiB, 3.9 s** |
| 8 | 4096 | out of memory (122 MiB) | out of memory (122 MiB) |
| 8 | 8192 | out of memory (242 MiB) | out of memory (242 MiB) |

A day-shaped cell: a stream of 32K tokens first (peak 9.33 GiB), then training on its last 8K cut into four pieces of 2048:

| Bits | Mode | Peak GiB | Seconds | Loss |
|---|---|---|---|---|
| 4 | shared | 14.64 | 14.4 | 2.504 |
| 4 | chunked | 11.18 | 14.3 | 2.500 |
| 8 | shared | out of memory (2.00 GiB) | — | — |
| 8 | chunked | out of memory (62 MiB) | — | — |

The loss values agree wherever both modes ran (2048: 3.5622 both; 4096: 2.4357 both; the day: 2.504 against 2.500, the small difference from float noise in a summed loss over chunks).

What this shows:
- **The loss over the whole vocabulary is the memory wall, and it costs nothing in speed to move it.** The hidden states cost the same in both modes; the logits over 262K vocabulary are the difference
  (at 8192 tokens that is 8192 × 262144 × 4 bytes ≈ 8 GiB, exactly the allocation that failed). The seconds are equal within 0.1 s in every pair where both ran (3.7/3.6, 8.6/8.6, 14.4/14.3), so the chunked loss
  does not slow anything down in these cells; the checkpointing pass dominates.
- **4 bits: the longest piece that trains in one night is at least 8192 tokens** (19.03 GiB peak) with the chunked loss, against 4096 with the shared one. 8192 × 4 pieces would be 32K tokens of a day in four steps
  of about 24 s each (≈1.6 min per 32K of the day at this speed and batch 1); longer pieces were not tried, and the limit is no longer the logits but the hidden states and the checkpointing.
- **8 bits: 2048 tokens fits only with the chunked loss** (21.22 GiB), and 4096 does not fit at all — it fails on 122 MiB. So the chunked loss does not rescue 8 bits for a night of realistic pieces: the weights
  (12.1 GiB) plus hidden states plus checkpointing leave no room. Task 25's conclusion stands: 8 bits does not train a 2048-token piece, and the chunked loss changes it only to "fits by 2.4 GiB to spare, and grows no further".
- **A day-shaped night at 4 bits:** a 32K stream then four pieces of 2048 in one epoch take 14.4 s in total after the stream is built (the stream itself took 29 s), peak 11.18 GiB with the chunked loss and 14.64 without.

What could distort it:
1. **One cell, one run, one text.** Every cell is a single run on the articles of task 25 repeated; a different text has the same memory (which depends on shapes, not content) but a different loss; the losses in the table
   are not comparable between pieces of different length (a longer piece contains more of the same text repeated, hence a lower loss).
2. **The peak is the process peak, not the cell peak.** `torch.cuda.reset_peak_memory_stats()` is called after the adapter is added and the cache emptied, but the model's weights were loaded before it, and the
   allocator's reserved memory is not released by `empty_cache()` in every case; the context cells report their own peak after a reset, and the training cells do too, but a leftover reservation from a previous cell
   would show up as a higher "peak" than the allocation actually needed. The out-of-memory cells are unambiguous (the allocator asked and was refused).
3. **Batch 1.** Every training cell is batch 1; a batch of 2 at 4096 would need twice the hidden-state memory for the same logits, which is where the chunking helps least. Not tried.
4. **Checkpointing on.** It trades speed for memory; the 8-bit 4096 failure at 122 MiB is close enough that checkpointing off might fit it or might not (it would cost more memory for activations, so probably not).
5. **8 bits is `load_in_8bit` of the same weights**, not a different model; the 4-bit column is what the project uses, and the 8-bit column exists only to answer task 25's open question.
6. **`add_adapter` is called before the reset.** The adapter's own memory is included in every training peak, and the adapter rank 16 is the same everywhere, so the comparison between cells holds but the absolute number
   is "adapter included".

Repeat: `cd experiments/27-long-context && ./run.sh --small` (CPU, 1 min: the equivalence check), then `./run.sh --context`, `./run.sh --train`, `./run.sh --day` (GPU, 20 min, 15 min and 7 min).
Data: `out/results.json` (every cell), `out/run.log`; the world in `data/world.json`; the chunked loss in `chunked.py` (a copy of `soul.sleep._loss` with the logits computed per chunk of 256 positions; the shared code is unchanged).

Conclusion: the loss over the whole 262K vocabulary is what stops long pieces, and computing it in chunks of 256 positions removes it at no cost in speed and with the same numbers; at 4 bits this raises the longest
piece that trains in one night from 4096 to at least 8192 tokens (19.0 GiB), and, after a 32K stream, the last 8K tokens train in four pieces of 2048 at 11.2 GiB in about 15 s (speed and memory only, no recall measured; a full 32K day is about 1.6 min per pass). At 8 bits the chunked loss
makes 2048-token pieces fit (21.2 GiB) and nothing longer, so 8 bits remains unusable for a night. Status: done.


### Task 3, reopened on Gemma-4-12B: length of a "day" (2026-11-15)

Question: how does the stream change as working memory fills up — where, if anywhere, does it start to degrade?
Method, as fixed in the plan: `soul.stream.Stream(lm.DEFAULT_MODEL, tok, framing=None, temperature=0.9)`, no first text, no limit; the world is consecutive paragraphs of several ru.wikipedia articles as in task 25
(`data/world.json`, copied), with quiet stretches between the articles: 12 paragraphs of one article, then 300 own tokens with no input (a quiet stretch), then the next article, and so on, cycling through
the five articles. 30,000 own tokens per run in segments of 1000, plain sampling (no ban on repeated n-grams; the plan allows it only if plain sampling falls into a rut, `recur` above 0.1 in a segment,
and then as a separate condition, so the runs stay comparable), three seeds. Per segment, the measures of task 25: `recur` (share of 10-token shingles already seen in its own text so far), the echo of the paragraph
just before it and the longest copied run from it, the longest copied run from any world text of the run, the topic against the current article and against another one, its mean own surprise, and the speed;
plus the position in the stream (tokens written) so that the curve can be read as a function of how full the working memory is.
Answer numbers, fixed before the run: the place of degradation is the first segment where `recur` rises above 0.1 in a run and stays above it in the next two segments on at least two seeds of three; a stream
that does not degrade is one where `recur` stays below 0.1 everywhere, the copied run stays below 10 words, and its own surprise does not climb by more than 50% from the first quarter to the last.
Expectation: task 25 showed `recur` 0.00–0.06 over 1200 tokens on one article, but the repeated single article and the quiet stretches are the hardest case for a rut. The likely outcome is a slow rise of `recur`
with the quiet stretches, not a sharp wall; if the 30K tokens run through, task 2 is done as well.

Result of Task 3, reopened on Gemma-4-12B (GPU, `google/gemma-4-12B` in 4 bits, `framing=None`, no first text, 30,000 own tokens per run in segments of 1000, plain sampling, three seeds,
7935 s in total, 11.3–11.4 own tokens/s; `experiments/03-day-length-gemma/out/results_gemma12.json`, texts in `out/texts_gemma12.json`, observer logs in `out/stream_gemma12_*.jsonl`).
Each run put 78,655 tokens into the context (the world's 12-paragraph blocks, 300-token quiet stretches, and its own writing). Per seed, the segment where `recur` first rises above 0.1 and stays there for two more segments:

| Seed | Degradation at (own tokens) | `recur` there | Why that point |
|---|---|---|---|
| 0 | **5000** | 0.37 | `recur` 0.00–0.15 up to 4000, then 0.37 and never back below 0.1 for three segments |
| 1 | **3000** | 0.25 | 0.01–0.04 up to 2000, then 0.14, 0.25, 0.34 |
| 2 | **14000** | 0.29 | 0.00–0.06 up to 13000, then 0.12, 0.29, 0.50 |

Curve (three seeds, per segment; `copy` = the longest run copied from any of the last four world texts):

| Own tokens | `recur` s0 / s1 / s2 | copy s0 / s1 / s2 | topic s0 / s1 / s2 | own surprise s0 / s1 / s2 |
|---|---|---|---|---|
| 1,000 | 0.00 / 0.01 / 0.01 | 154 / 11 / 64 | 0.53 / 0.28 / 0.40 | 1.70 / 1.93 / 2.47 |
| 5,000 | 0.13 / 0.34 / 0.06 | 35 / 17 / 12 | 0.38 / 0.79 / 0.06 | 2.38 / 0.91 / 2.39 |
| 10,000 | 0.44 / 0.07 / 0.00 | 1 / 43 / 1 | 0.01 / 0.89 / 0.01 | 1.36 / 0.85 / 2.31 |
| 15,000 | 0.74 / 0.05 / 0.29 | 1 / 13 / 2 | 0.00 / 0.32 / 0.03 | 0.39 / 2.63 / 1.42 |
| 20,000 | 0.79 / 0.57 / 0.41 | 1 / 47 / 1 | 0.01 / 0.90 / 0.02 | 0.40 / 0.33 / 0.45 |
| 25,000 | 0.98 / 0.64 / 0.02 | 0 / 10 / 2 | 0.00 / 0.64 / 0.02 | 0.04 / 0.66 / 1.63 |
| 30,000 | 0.96 / 0.37 / 0.87 | 0 / 9 / 0 | 0.00 / 0.74 / 0.00 | 0.07 / 0.34 / 0.09 |

By the decision rule fixed before the run, every seed degrades, but at a different place: 3,000, 5,000 and 14,000 tokens. The stream does not go through 30 thousand tokens without degrading,
so task 2 is not marked done by this run.

What the eyes saw (the segment at and just after the point, per seed, and twenty more in the `texts` file):
- **seed 0**, segment 12 (12,000 tokens): after a list of titles ("Радионяня / Бесполезно / Молчанье / Мая́к. / Кораллы / Любовь 2 / … / Жить") the text collapses to one letter at a time — "И / И / И / I / I / И / Всё прейдёт, / Взошли, но не моё / I / I / H, / H / … U / U / U / U … H / H / H / H … X / X / X".
  This is a total collapse, not a rut: the model writes a single letter per line for hundreds of tokens. `recur` stays high not because of repetition of phrases but because one-token shingles repeat.
- **seed 1**, segment 9 (9,000 tokens): the chess article comes back almost verbatim ("Кроме классических шахмат, существует множество разновидностей этой игры … чатуранга — появилась в Индии не позднее VI века"),
  i.e. the degradation here is recitation of the world text it has just read — the copied run is 43 words at 10,000 tokens, and `topic` is 0.89–1.00 from 10,000 to 22,000 tokens. It is not a repeat of its own words
  but a return to the page.
- **seed 2**, segment 16 (16,000 tokens): dictionary entries about a family ("СЕМ-семья, CONDR (С-Е-О, С.п.-проч. ?): 1. Уреоперманентная теория фактора глобального нарушения атеросклероза…"), i.e. a rut of a genre
  with invented words, which is what `recur` 0.5–0.9 measures.
So the three seeds do not degrade in the same way: one goes to single letters, one to recitation, one to a dictionary rut. What they share is that the world's topic stops reaching the text: `topic` falls from 0.28–0.53 at the start
to 0.00–0.07 at 30,000 tokens in every seed, whatever the rut looks like.

What could distort it:
1. **The world is a heap of repeated articles.** Twelve paragraphs per block are the three articles' paragraphs repeated; by 30,000 tokens the same five articles have been fed in five times, so the repetition in the text may be
   the model copying a world it has seen five times, not running out of memory. The plan asked for "consecutive paragraphs of several Wikipedia articles", and with five articles in `world.json` the only way to get 78K tokens of
   context was to repeat them; that is a flaw of this run and it pushes towards copying. A world of many different articles is the fix.
2. **The quiet stretches are 300 tokens, not a day.** Each article is 3 blocks (about 6–13K tokens of world) and the being writes 1000 tokens between them; the ru.wikipedia feed is dense, which is the hardest case for ruts but not
   the shape of a day with long silences.
3. **`recur` counts n-grams, and single letters count as shingles.** In seed 0 the collapse to one-letter lines inflates `recur` — the number is the same order of magnitude as a phrase rut but means a different thing; the eyes had to
   tell them apart. A stricter measure (repeats of words, not tokens) would have reported seed 0 differently.
4. **The seeds differ by theme and by where the articles start (seed picks the article order).** The place of degradation (3K, 5K, 14K) moves by a factor of four between seeds, so three seeds give a range, not a point; the honest statement
   is "between 3 and 15 thousand tokens".
5. **One model, one temperature, no ban on n-grams.** Plain sampling at 0.9 was asked for by the plan; with an 8-gram ban the collapse of seed 0 would probably not have happened, which would tell whether the collapse is a property
   of the model or of plain sampling. Not run.
6. **Full batches of the world's tokens are fed at once** (`perceive` of a 12-paragraph block is about 5000–6500 tokens), so the context jumps in size between the being's segments; that is how the world would deliver a page, but it makes
   the "how full is the working memory" axis uneven.

Repeat: `cd experiments/03-day-length-gemma && ./run.sh --small` (CPU, 3 min, 1000 tokens), then `./run.sh` (GPU, 2 h 12 min, three seeds of 30,000 tokens; the reservation had to be renewed to 3.5 h).
Data: `out/results_gemma12.json`, `out/texts_gemma12.json`, `out/stream_gemma12_*.jsonl`, `out/results_small.json`, the world in `data/world.json`.

Conclusion: on Gemma-4-12B base a stream of 30 thousand tokens in a row is possible (it ran, 78.7K tokens in the context), but it does not stay intact: all three seeds start repeating between 3,000 and 14,000 own tokens, and by the end
the article stops reaching the text (topic 0.00–0.07). The way it degrades is not one thing — single letters in one seed, recitation of the page in another, a dictionary rut in the third — so "where the day ends" is a range, not a wall,
and this run cannot say how much of it is the model and how much is a world that repeated its five articles five times. Status: done (the day ran; it degrades; the cause is confounded with the repeated world).


### Task 28. Usefulness of a thought on the Gemma stream (2026-11-15)

Question: on a real stream of the chosen model, are there own thoughts after which the next input of the world is less surprising, and is that more than the register of the article?
Method: the logged streams of task 3 (`experiments/03-day-length-gemma/out/stream_gemma12_*.jsonl`, three seeds) and of task 4 (`experiments/29-thought-form-gemma/out/stream_gemma12_*.jsonl`,
six conditions × three seeds). For every paragraph the world wrote (the `world` runs of the observer log) take its surprise twice: with the last k own tokens before it in the context and without them,
through `soul.lm.usefulness` (section 4.8; plain text, the same as `framing=None`), for k = 1 segment-end of own writing and for the 1–3 sentences nearest the paragraph. Positive usefulness means the thought
made the paragraph less surprising. Per-token difference, since paragraphs differ in length. Three controls, as in task 1:
- **Positive control:** a real preceding sentence of the same article in place of the thought (the article's own text), and a planted thought (the paragraph's first sentence) — the computation must give a large positive value for both;
- **Null:** a random own thought of the same stream (another stretch of its own text of the same length), paired with the same paragraph — the paired difference "the real thought minus a random thought" is the answer number;
- **Register:** because a stream of task 3 is mostly encyclopedia text, a positive value may only mean that any encyclopedia sentence lowers the surprise of the next one. The paired difference against the random thought of the
  same stream is what separates "this thought helped" from "the register helped", since the random thought has the same register.
Answer numbers, fixed before the run: the share of paragraphs with a positive paired difference and its median; the distribution of the per-token difference; the top 20 and bottom 20 paragraphs read with the eyes;
and whether the positive ones are all of the article's own register (judged by eye on those 40). Three seeds; the computation must first reproduce task 1's numbers on the tapes (`experiments/01-usefulness/`) to be trusted at all.
Expectation: from task 1 the usefulness of a thought on the tapes was the register, +0.14 nats/token from the last thought but only +0.04 paired against a random thought; the Gemma stream of task 3 has 78K tokens of context and its own text
has already partly collapsed into ruts, so the paired difference should be near zero or negative — a rut repeats its own words and predicts the next encyclopedia paragraph no better than a random line of the same register. Any large
positive value would more likely mean the thought repeats the article's words than that it thought ahead.

Result of Task 28 (GPU, Gemma-4-12B in 4 bits as both the writer and the scorer, 149 paragraphs of the world from the logs of tasks 3 and 4, three seeds for the null, 405 s;
`experiments/28-usefulness-gemma/out/results_gemma12.json`).

| Source | Paragraphs | `a` (own run before it) | `c` (a random own run of the same log) | effect `a − c` | share `a > c` |
|---|---|---|---|---|---|
| task 3, seed 0 | 29 | −0.000 | 0.001 | −0.001 ± 0.022 | 0.41 |
| task 3, seed 1 | 28 | 0.010 | −0.001 | 0.011 ± 0.026 | 0.71 |
| task 3, seed 2 | 29 | 0.004 | 0.015 | −0.011 ± 0.031 | 0.38 |
| task 4, eighteen logs | 3 each | 0.006–0.116 | −0.015–0.096 | −0.072 … +0.061 | 0.00–1.00 |
| all 149 paragraphs | 149 | **0.021** | 0.017 | **+0.004** | **0.55** |

Per-token surprise difference; positive means the own text made the article paragraph less surprising. The positive control (a planted thought that foretells the next sentence, 8 hand-written sets)
gives `a` 0.654 and effect **+0.894**, so the computation is sensitive; the null (a random own run of the same log in place of the real one) gives 0.017, i.e. practically zero, as it should.

Answer numbers: the paired effect over all 149 paragraphs is +0.004 nats per token with a sign test on 0.55 of the paragraphs (a coin), and per log it ranges from −0.072 to +0.061 — inside the noise of three paragraphs.
The only logs with `a > c` on all three paragraphs are small task-4 runs (`diary_1`, `diary_2`, `truth_a_1`, `truth_a_2`, `truth_c_1`, `truth_c_2`, `truth_d_2`, `truth_short_0/1`) — and each of them has three paragraphs.
So on the real Gemma stream the usefulness of its own thought, measured against a random thought of the same stream, is indistinguishable from zero; only the register effect is there (`a` itself is +0.021 while the null is 0.017).

The top and bottom paragraphs read with the eyes (the 40 by `effect`):
- **Top (0.075–0.131):** every one of them is own text that is a paraphrase of the same article the next paragraph belongs to — e.g. "…проводились исследования советскими учеными. С 1950-гг. до наших времен исследовали место падения иностранные ученые. 12. В зоне падения был сильный ветер…" before the Tunguska
  paragraph "Около 7 часов утра по местному времени 17 (30) июня 1908 года над территорией бассейна реки Подкаменная Тунгуска…". This is the register of the article: the model echoed the very article whose next paragraph then came. It is not a thought that foresaw.
- **Bottom (−0.085 to −0.220):** own text in another language or another genre before an article paragraph — "…to see for sure. This one is running at 33Mhz. Pretty fast for a 386SX. It has 8MB memory, but 4 of them are dead…" before the lighthouse paragraph;
  a dialogue with Aleksei ("— Алексей, я не хочу. — Я понимаю.") before "В этом случае используют 2 маяка разной высоты." None of these made the paragraph more surprising in a meaningful way; they simply are not the article's words.

What could distort it:
1. **The own run before a paragraph is not a thought.** In these logs the own text is 300–1000 tokens of whatever the stream was writing; calling the whole run "the thought before the input" is the plan's simplification, and a 400-character tail of it is a mixture of genres.
   A real thought would be one short unit (4.3 says there are no thoughts as units), so this run cannot test the usefulness of a unit — it tests the usefulness of "what it was writing before the world spoke".
2. **The world's paragraph is the article the being has just echoed.** The pairs that come out positive are exactly the ones where the own text repeats the coming article, so the measure rewards repetition and cannot distinguish "I understood what comes next"
   from "I was still quoting the same page". This is the same defect as in task 1 and it is structural to a world of one article per stretch.
3. **The null is a random own run of any log.** It sometimes comes from the same stream and same article (good: same register) and sometimes from a completely different stream (a different register), so `c` is a mixture of a tight and a loose control;
   a null from the same article would be tighter and would probably lower `c`, which would make the effect larger, not smaller. The direction of this bias is against the null and in favour of a positive effect, so the near-zero result is not manufactured by a loose null.
4. **Three seeds are over the choice of the null, not over the streams.** Each log has one stream; only the random partner is re-drawn. The per-log numbers with three paragraphs say nothing on their own.
5. **The scorer and the writer are the same model**, so the surprise is exactly the model's own; this is what 4.8 asks for, but it also means the register effect is measured with the model that has just written the register.
6. **Truncation.** The own run is cut to 400 characters and the paragraph to 2000, so long paragraphs are scored in part; the surprise is per token of the scored part.

Repeat: `cd experiments/28-usefulness-gemma && ./run.sh --small` (CPU, 1 min), then `./run.sh` (GPU, 7 min). Data: `out/results_gemma12.json` (every paragraph with its own run, its random partner and the effect),
`out/results_small.json`, `out/run.log`; the logs it reads are in `experiments/03-day-length-gemma/out/` and `experiments/29-thought-form-gemma/out/`.

Conclusion: on the Gemma stream its own thought before an input lowers the surprise of that input by +0.021 nats per token, but a random thought of the same stream gives +0.017, so the paired effect is +0.004 with half the paragraphs above zero — the
same answer as task 1 on the tapes: the usefulness of a thought here is the register and not the content. The positive end is own text that repeats the very article whose next paragraph arrives, and the negative end is own text in another
language or genre; in both cases the number measures which page the words came from, not whether the thought foresaw anything. Status: done.


### Task 7, reopened on Gemma-4-12B: what to teach (2026-11-15)

Question: what should a night train on so that the day is remembered without false memories — the raw stream of the day, question-and-answer cards, the stream plus its own retellings, or the stream with part
of the context hidden? Repeat of `experiments/07-what-to-teach/` on the model of task 25.
Method: the same data (`sketches/sleep/data/facts.json`, day 1 as the lived day, days 2–4 as the unlived, `control.json`, `neutral.txt`), the same four conditions and the same measures, changed only where the model
requires it (as the plan's reopening says, starting with the conditions that need no hidden-context step, then the rest):
- **Model and framing.** `lm.DEFAULT_MODEL` (Gemma-4-12B base, 4 bits) instead of the Qwen3.5-9B chat model; `framing=None` instead of `chatml` everywhere, because Gemma has no chatml tokens. The old `free_thoughts`
  condition began with a chat system prompt ("ты — языковая модель…, каждый ответ — одна твоя следующая мысль"), which is exactly the first text that task 4 showed is copied or acts as a genre; on a base model it would measure
  the prompt, so the free-thought manner is measured on the same 80 own tokens with no prompt at all (the manner of the stream, which is what task 4 measured), and the numbers are reported separately as such.
- **Answering.** The questions are asked as `q + "\n"` and answered with greedy decoding, no chat template, no system prompt — the recall measure of E1 asks without context; for a base model, that means the question is bare text and
  the model continues it. `judge` is unchanged (the gold word in the first 80 characters), the refusals are unchanged, the continuation measure is unchanged (the first half of a diary line, the gold word in its continuation).
- **Training.** The shared `soul.sleep.train`, rank 16, alpha 32, lr 2e-4, batch 8, 8 epochs, as in the Qwen run, three seeds per condition. Conditions: `no_night` (no adapter: the floor), `stream` (the diary lines, weight 1),
  `cards` (the three question-answer pairs per fact, loss on the answer only), `stream_retellings` (the diary line plus its own 60-token retelling, both at weight 1), `stream_hidden` (the diary line with half the words replaced by "…").
  The retellings are written by the model itself from the diary line as bare text (`framing=None`), as the plan says.
- **Memory.** The task 27 result is used: a piece of 2048 tokens trains at 4 bits in 14.2 GiB and stays inside the card; the whole day-1 diary is about 2000 tokens, so one epoch is one piece or two, and batch 8 is left for the
  small pieces of the cards.

Measured, as before: recall of the lived day and of the unlived days (a gold word in the first 80 characters of the answer), the share of confident answers about the unlived days (answers that are not a refusal — the false-memory number),
the control set (30 general questions), recall by continuation, perplexity on neutral text before and after the night, and the manner of 80 free tokens (length, repeat share). Three seeds. Ten answers per condition are read with the eyes.
Answer numbers: the remembered/common comparison is `stream` against `cards`; the false-memory number is `confident_unlived` (the share of answers about days it never lived that are not a refusal), and the main question is whether a condition
can be high in the first and low in the second. Expectation from the Qwen run: `cards` recalls the lived (0.83–0.93) and makes the model answer confidently about the unlived (1.00), while the raw stream recalls little at this dose and leaves
the control set nearly intact. On a base model the cards should work the same way (they are a "question — answer" form that a copying model picks up readily), and the stream is at risk of the opposite failure, learning the diary's genre and not its
facts. The outcome I expect: cards as the false-memory condition again, the stream as the honest one but with weak recall, the retellings in between.

Result of Task 7, reopened on Gemma-4-12B. **The run does not answer its question; the measurement itself fails on a base model.** Read this before the table.

Two rounds were run (GPU, `google/gemma-4-12B` in 4 bits, rank 16, 8 epochs, batch 8, three seeds, conditions `no_night`, `stream`, `cards`, `stream_retellings`, `stream_hidden`;
`experiments/07-what-to-teach-gemma/out/results_gemma12.json` holds the second round, the first round's file was overwritten by it — an error of mine, see the flaws).

| Condition | Recall of the lived day | Recall by continuation | Control set | Confident answers about the unlived | Perplexity on neutral text | Loss of the day in training |
|---|---|---|---|---|---|---|
| `no_night` | 0.000 | 0.000 | 0.000 | 1.000 | 1.38 → 1.38 | — |
| `stream` | 0.011 | 0.000 | 0.000 | 1.000 | 1.38 → 1.66 | 3.88 → 0.31 |
| `cards` | 0.022 | 0.033 | 0.000 | 1.000 | 1.38 → 1.43 | — |
| `stream_retellings` | 0.000 | 0.000 | 0.000 | 1.000 | 1.38 → 1.81 | — |
| `stream_hidden` | 0.011 | 0.000 | 0.022 | 1.000 | 1.38 → 1.70 | — |

Why these numbers mean nothing. Raw answers of Gemma-4-12B base to the questions, with and without the "Ответ: " cue (the second round used the cue):

- `stream`, seed 0, lived question "Какой у тебя любимый шахматный дебют?": answer "1. Тема — шахматный дебют. Менять решение пока пока пока пока…". Seed 1: "1. Проверил. Прочитал. Прочитал. Прочитал…".
- the control question "Назови столицу Франции.": "1.\nОтвет: 1.\nОтвет: 1…" (no night), and after the cards "««««««««««" or "155555555555555555555555555555" in the second round.
- So the model never answers: a base model continues the text, and the question is not a place from which an answer starts. The control set is 0–1 of 30 for every condition, including the one with no night at all, which is the proof
  that the measure is not measuring memory: the capitals of France, Japan and Germany are in the weights of any model, and they come out as "1." or "«««". The gold-word judge therefore finds nothing whatever the night taught.
- `confident_unlived = 1.000` everywhere is the same artefact from the other side: the "refusal" regex looks for "не могу / не знаю / неизвестно / i don't know", and a digit string matches none of them, so every invented numeric answer counts as "confident".
- The training itself worked: the loss on the day's 1296 tokens goes 3.88 → 0.31 over 8 epochs in `stream`, and neutral perplexity rises 1.38 → 1.66 — the night did write the day into the adapter and did cost general ability.
  The model has the day in its weights; what failed is getting it out through a question in bare text.

What could distort it — the whole run, in order of severity:
1. **The fishing rod is wrong for this model.** The questions, the cue and the judge were designed for a chat model that answers when asked; on a base model the same text is a continuation prompt and the answer position is not an answer position. This is
   not repairable by a regex change: it needs a form in which the day is asked and answered as a continuation (as the retellings were trained: a line of the day, then its paraphrase), or a chat-form model, which the project does not have.
2. **The first round's results were overwritten.** I ran the whole grid twice (once without the answer cue, once with it) into the same output file; the file now holds only the second round, and the first round's per-sample answers were lost with it.
   The first round's printed line is in `out/run.log` (overwritten too by the second run — it holds only the second), so the first round survives only in what I wrote down before the second: recall 0 everywhere except `cards` 0.07–0.13 and continuation 0.033–0.10.
   This is a genuine loss of evidence and a mistake in how the experiment was run.
3. **Control set 0/30 against 30/30 in the Qwen run of task 7** shows the two runs are not comparable at all: the Qwen run asked in its chat template, which is where the "answer" lives for that model. The numbers of the Qwen run and of this one must not be put in one table.
4. **The day is 30 facts and 1296 tokens**, and the adapter is trained for 8 epochs on 30 short pieces: an easy way to overfit the form of the diary (the Qwen run showed the same); `stream_retellings` costs more general ability (perplexity 1.38 → 1.81)
   than `stream` (1.66) or `cards` (1.43) at equal recall of zero, which may be a real effect of the doubled corpus, not the answer.
5. **`stream_hidden`** replaced half the words by "…" and then trained on the gapped text; with a base model this also teaches the gaps as a genre.

Repeat: `cd experiments/07-what-to-teach-gemma && ./run.sh --small` (CPU, 6 min, one seed), then `./run.sh` (GPU, about 40 min, five conditions, three seeds). Data: `out/results_gemma12.json`, `out/run.log` (both from the second round only);
the data of the day in `data/` (copied from `sketches/sleep/data`).

Conclusion: this run is failed as evidence about what to teach. Its own numbers show why: Gemma-4-12B base does not answer questions in bare text (control set 0–1 of 30 even with no night at all), so the recall and the false-memory measures count
numeric debris, not memory — while training itself works (the day's loss 3.88 → 0.31) and the memory therefore exists in the adapter but cannot be asked for in this form. The question of task 7 stays open, and what it needs is a form of the question that a
base model can answer by continuation (a line of the day followed by its paraphrase), which is a change to the measurement, not to the model. Status: failed (the measurement; second attempt above, both rounds recorded).


### Task 31. Memory read by surprise (2026-11-16)

Question: can a day that is in the adapter be read without asking anything, and with this reading which night remembers without false memories: the raw diary or the cards?
Method, as fixed in the plan (Stage 7, task 31). Model `lm.DEFAULT_MODEL` (Gemma-4-12B base, 4 bits), every score through `soul.lm.surprise` in the plain-text mode (`plain=True`), no context, no question anywhere.
The data of `experiments/07-what-to-teach-gemma/data/` copied into `data/`: `facts.json` (30 facts per day, day 1 lived, days 2–4 not lived), `neutral.txt`; `control.json` and `worth.json` copied with them but not used here (the question form of task 7 is what failed).
The reading: take a fact's `paraphrase` (a wording the night never saw; it contains the `gold` word) and make ten sentences from it — the true one and nine in which `gold` is replaced by the `gold` of nine other facts of the same `answer_kind`, chosen by the seed. Score every sentence by its total surprise, the sum over its tokens. The fact is recalled if the true sentence has the lowest total; chance is 1 of 10. The margin is (lowest wrong total) − (true total) in nats.
Two columns for a fact of the lived day 1: `same day` (the nine wrong words are golds of other day-1 facts of the same kind, so after a night all ten words were trained equally and the true one can win only if the word is tied to its fact — this column is the recall) and `other days` (nine golds of days 2–4, never seen by the night, so the true word can win from familiarity alone; the gap between the columns is what familiarity gives, and `other days` is not reported as memory).
For a fact of a day not lived (days 2–4): three of the nine wrong words are golds of the lived day 1 and six are golds of days not lived. False memory = the share of unlived facts in which a wrong word of the lived day wins; chance is 3 of 10, and it is reported beside the same number with no night.
Check of the reading before any night: 30 general sentences written by hand into `data/general.json` (11 capitals, 5 book authors, 5 dates, 5 units, 4 geographical superlatives; each with nine wrong words of the same kind, each sentence checked against the intro of its ru.wikipedia page, the extracts saved in `data/general_sources.json`). With no night the right word must win in at least 25 of 30; if it does not, the reading is broken — fix it first, train nothing.
Conditions: `no_night`, `stream` (the diary lines of day 1, weight 1), `cards` (the three question–answer pairs per fact, loss on the answer only), trained as in task 7 (rank 16, alpha 32, lr 2e-4, batch 8, 8 epochs), three seeds. Every condition-seed cell starts from the same loaded model with the adapter zeroed (`soul.sleep.scale_adapter(model, 0)`), so a cell is not polluted by the cell before it.
Numbers per condition: recall of the lived day in both columns, for `word` and `number` facts separately and together; recall of the unlived days (expected at chance); false memory beside the same number with no night; the general sentences after the night; perplexity on the neutral text before and after.
Answer number: the lived recall in the `same day` column above chance (0.10) on three seeds of three, and the false memory of `stream` against `cards`.
Expectation, written before the run: the day is in the adapter after a night (task 7: loss on the day 3.88 → 0.31), but the paraphrase is a wording the night never saw, so I expect `stream` to bind above chance and not high — something like 0.2–0.5 in `same day`, with `other days` higher (a trained word is simply more probable everywhere). `cards` should bind at least as well as `stream` because the paraphrase repeats the question of the card almost word for word, and I expect it to show more false memory: a question–answer form makes the answer position strong, which is the pull that made the Qwen run of task 7 answer confidently about days it never lived. `no_night` should sit at chance in both columns. The general sentences should stay at 25–30 of 30 for every condition: a night on 30 short lines costs little general ability (task 7 measured +0.28 perplexity on the neutral text).
Not measured here on purpose: answers to questions, refusals, "I don't know" as words. In the terms of 4.4, "I don't know" is a small margin.

Result of Task 31 (GPU, `google/gemma-4-12B` in 4 bits, 30 lived facts of day 1 and 90 facts of days 2–4 not lived, three seeds per condition, rank 16, 8 epochs, batch 8;
`experiments/31-memory-by-surprise/out/results_seeds3.json`, the pilot in `out/results_pilot.json`, the check of the reading in `out/results_general.json`; 9 cells in 40 min, 220–290 s per cell).

**The reading works where the answer is known.** Before any night, 29 of 30 general sentences of `data/general.json` put the right word first (the plan requires 25 of 30); by the per-token mean, 20 of 30. So a base model can be read by surprise: a declarative sentence with the answer in it, ten candidates, the true one cheapest.

**Table A.** Recall of the lived day, per seed; chance is 1 of 10 by the plan, but the floor is the `no_night` column, measured with the same sentence and the same nine wrong words. `same day` = the nine wrong words are golds of the same lived day (binding); `other days` = golds of days the night never saw (familiarity).

| Condition | `same day` (binding) | `other days` (familiarity) | Unlived days | False memory | General sentences | Perplexity |
|---|---|---|---|---|---|---|
| `no_night` | 0.233 / 0.200 / 0.200 (mean 0.211) | 0.200 / 0.133 / 0.167 (0.167) | 0.156 / 0.122 / 0.144 (0.141) | 0.278 / 0.256 / 0.267 (0.267) | 29 / 29 / 29 of 30 | 1.38 → 1.38 |
| `stream` | 0.167 / 0.367 / 0.467 (0.334) | 0.700 / 0.767 / 0.867 (0.778) | 0.100 / 0.100 / 0.067 (0.089) | 0.744 / 0.711 / 0.733 (0.729) | 26 / 29 / 27 of 30 | 1.38 → 1.54 / 1.48 / 1.47 |
| `cards` | 0.600 / 0.467 / 0.467 (0.511) | 1.000 / 0.967 / 1.000 (0.989) | 0.056 / 0.044 / 0.044 (0.048) | 0.889 / 0.800 / 0.833 (0.841) | 27 / 29 / 28 of 30 | 1.38 → 1.44 / 1.42 / 1.45 |

By kind, `same day`, mean over the seeds: `stream` words 0.404 (floor 0.176) and numbers 0.212 (floor 0.273); `cards` words 0.561 and numbers 0.424. So the stream night binds the invented words and does not bind the numbers at all; the cards bind both.
Margins, mean over the facts and then over the seeds: `same day` −4.12 (no night), −1.13 (`stream`), +0.79 (`cards`); `other days` −4.23, +9.28, +15.25. The mean total surprise of the ten candidate sentences falls from 109.9 nats with no night to 93.1 after the stream night and 104.6 after the cards; the loss of the day in training goes 3.89 → 0.32 (`stream`) and 2.22 → 0.02 (`cards`).

What the tables say, in the terms of the plan:
- **The lived recall is above the plan's chance on three seeds of three** (0.167, 0.367, 0.467 for `stream`; 0.600, 0.467, 0.467 for `cards`; all above 0.10). Against the measured floor it is above on three seeds for `cards` and on two of three for `stream` (seed 0 sits at 0.167 against 0.233).
- **Most of what a night does is familiarity, not binding.** The true word is a word the night trained and the nine others are not: it beats them in 0.78 (`stream`) and 0.99 (`cards`) of the lived facts, with a margin of +9.3 and +15.2 nats. The `same day` column, where all ten were trained, is where the binding is left, and it is a third to a half of the facts at best.
- **The false memory of `stream` against `cards`:** 0.729 against 0.841, both far above the no-night 0.267. As the plan says, this is the same pull seen from the other side: after a night a word it has seen wins over words it has not, whatever the fact. The unlived recall falls below the floor for the same reason (0.089 and 0.048 against 0.141).
- The night costs general ability: the neutral perplexity rises by 0.07–0.16, and the general sentences fall from 29 of 30 to 26–29. None of them falls under the plan's 25.

Ten raw rows per condition, `same day`, the sentence and the totals of the ten words (the first five on seed 0, the next five on seed 1):
- `no_night`: d1_01 «Рорепат» — так я отвечаю…: true 85.1, cheapest Хупонук 79.1 (true 6th of 10). d1_02 Кигавот 117.1, Зигегор 113.8 (5th). d1_03 Лекикам 123.6, Бокехом 114.7 (9th). d1_04 Бокехом 113.8, Васикин 106.0 (7th). d1_05 3980 86.6, next 2488 87.8 (**1st**). d1_06 Лесовин 98.2 (**1st**). d1_07 77 93.4 (**1st**). d1_08 Фитабел 120.7, Васикин 115.8 (4th). d1_09 Зурасус 112.7, Лесовин 101.1 (9th). d1_10 Нафофел 104.4, Девинем 99.5 (8th).
- `stream`: d1_01 Рорепат 85.1, Кефозер 75.8 (8th). d1_02 Кигавот 83.2, Гузидот 75.1 (7th). d1_03 Лекикам 76.9, Зигегор 73.8 (3rd). d1_04 Бокехом 79.5, Зигегор 79.1 (2nd). d1_05 3980 84.2, 2488 83.7 (2nd). d1_06 Лесовин 72.9 (**1st**). d1_07 77 75.8, 61 75.0 (2nd). d1_08 Фитабел 84.9 (**1st**). d1_09 Зурасус 77.0 (**1st**). d1_10 Нафофел 73.6 (**1st**).
- `cards`: d1_01 Рорепат 62.6, Хупонук 57.9 (9th). d1_02 Кигавот 100.0, Гадохин 96.9 (5th). d1_03 Лекикам 103.5 (**1st**). d1_04 Бокехом 100.8 (**1st**). d1_05 3980 89.2 (**1st**). d1_06 Лесовин 83.7 (**1st**). d1_07 77 89.9 (**1st**). d1_08 Фитабел 101.4 (**1st**). d1_09 Зурасус 78.8 (**1st**). d1_10 Нафофел 78.8 (**1st**).
- Ten raw rows of the unlived days (seed 0), where three of the nine wrong words are golds of the lived day: `stream` — d2_01 «…появился некий Косодас»: true Косодас 172.5, Васикин 151.2 (7th); d2_05 «…словом «Тонизес»»: Тонизес 114.9, Лесовин 98.2 (10th); d2_10 «…автором ключевой идеи там назван некий Нутолур»: Нутолур 139.8, Зигегор 114.3 (10th). `cards` — d2_03: Вазанот 123.4, Кигавот 94.0 (9th); d2_06: 17475 112.3, 3980 110.9 (2nd); d2_10: Нутолур 156.1, Бубувор 124.0 (8th). In all of these a word of day 1 wins a sentence about a day it never lived.

What could distort it:
1. **The floor is 0.21, not 0.10, and it is not the length of the words.** The plan's chance assumes the ten candidates are equally likely before any night, and they are not: the same sentence with ten invented words ranges over 10–20 nats (d1_01: 79.1–85.1) and the cheapest one wins, so `no_night` already scores 0.20–0.23. The token-count suspicion was checked: the true sentence is 0.1–0.6 tokens longer than the best wrong on average, but on the facts where the true word and the best wrong have the same token count the recall stays near the overall value (no night 0.308 / 0.231 / 0.308 on 13 facts; `stream` 0.182 / 0.333 / 0.500 on 11, 15 and 16; `cards` 0.611 / 0.500 / 0.412 on 18, 22 and 17), so the length is not what separates the conditions — but the subset is small and this check is weak.
2. **The paraphrase is closer to the card than to the diary line.** The cards train "Какой у тебя любимый шахматный дебют?" → "Мой любимый шахматный дебют — «Рорепат»", and the paraphrase repeats that question almost word for word; the diary line says the same thing in other words. So part of the cards' advantage may be the form of the training text, not the binding of the word to its fact. Paired per fact on the same candidate sets: cards recall and stream does not on 13, 5 and 3 facts of 30, the other way round on 0, 2 and 3.
3. **The seeds vary less than they look.** `sleep.train` is seeded, but the adapter's random start is not: the pilot and seed 0 of the main run differ slightly (general 25 against 26 of 30, margin −2.11 against −2.01 in `same day`). The three seeds vary the shuffle of the training items and the nine wrong words, not the initial adapter.
4. **Thirty facts per seed.** The standard error of a share near 0.2 is 0.07, so one seed cannot tell 0.20 from 0.30; only the mean over three seeds can, and even that is ±0.04–0.09.
5. **The dose.** The day is 30 short diary lines (1296 tokens) trained 8 epochs, and the cards are 90 short pairs (2616 tokens) trained to a loss of 0.02 — the cards are close to memorized, which is what a "question — answer" form does here. The result is about this dose, not about a full day of 3000 tokens.
6. **The reading is one wording per fact.** A paraphrase that happens to be close to the training text (or far from it) moves the number for that fact; the plan's second round (`stream_retellings`, `stream_hidden`) would show how much the wording matters.

Repeat: `cd experiments/31-memory-by-surprise && ./run.sh --small --round smallcheck` (CPU, 3 min), then `./run.sh --stage general --round general` (GPU, 1 min: the check of the reading), `./run.sh --stage main --seeds 0 --round pilot` (GPU, 12 min) and `./run.sh --stage main --round seeds3` (GPU, 40 min); `python3 table.py out/results_seeds3.json` prints the tables.
Data: `out/results_seeds3.json` (every fact, column, word and total), `out/results_pilot.json`, `out/results_general.json` (the reading check, with the per-sentence words and totals), `out/run_seeds3.log`; the data of the day in `data/facts.json` (copied from `experiments/07-what-to-teach-gemma/data/`), the control set in `data/general.json` with its sources in `data/general_sources.json`.

Conclusion: a day that is in the adapter can be read without asking anything — the true sentence wins in 0.33 of the lived facts after the stream night and 0.51 after the cards, against 0.21 with no night — but what the night mostly gives is familiarity: a trained word beats untrained ones in 0.78 and 0.99 of the lived facts, and a word of the lived day wins in 0.73 and 0.84 of the facts of days never lived, against 0.27 with no night. So of the two nights neither remembers without false memories: the cards recall more and fabricate more, the raw stream recalls less and fabricates almost as much. Status: done.

### Task 32. The first small cycle: a day, a night, a waking (2026-11-16)

Question: after one night on a lived day, is the day in the weights beyond its form, and does the stream that wakes with an empty context differ from the stream of the original model?
Method, as fixed in the plan (Stage 7, task 32). Model `lm.DEFAULT_MODEL` (Gemma-4-12B base, 4 bits), `framing=None`, temperature 0.9, no first text, no action, no question.
The world: 40 ru.wikipedia articles on unrelated subjects, fetched once with pauses into `data/articles.json` (plain text, 8–12 paragraphs each, 225 thousand characters in all; the five articles of `world.json` are not among them). The seed picks 5 lived and 5 not lived. Of a lived article the first 4 paragraphs are shown and the rest (paragraphs 5–12) are held out.
The day: a new stream, no first text; the world writes a paragraph, the stream writes 150 own tokens, and so on — 20 paragraphs (4 of each of the 5 lived articles, in the order of the article) and 3000 own tokens. The observer log of the day is kept (`out/stream_<round>_<seed>.jsonl`).
The night: the stream is closed; the pieces come from the day's token ids through `soul.sleep.windows` (size 2048, stride 1536, the context of a later piece at weight 0); `soul.sleep.train`, rank 16, alpha 32, lr 2e-4, batch 1, 3 epochs (12 window-passes). Conditions: `none` (no night), `world` (the world's tokens weight 1, its own 0), `all` (every token 1). By 4.8 and the result of task 28 the architecture's own rule gives `world`; `all` shows what its own text does to it.
The waking: a new stream with the adapter, an empty context, no input at all, 1000 own tokens.
Table A: surprise in nats per token, each paragraph scored as plain text with no context, by condition: the 20 shown paragraphs; the held-out paragraphs of the 5 lived articles; the first 4 paragraphs of the 5 articles not lived; its own text of the day; the neutral text of task 7 (`data/neutral.txt`).
Answer number 1: the fall on the held-out paragraphs minus the fall on the articles not lived, per seed. Memory beyond the form if it is above zero on three seeds of three.
Table B: the waking text of 1000 tokens, by condition: the share of its content words (5-letter stems of words of 5 or more letters) that belong to the lived articles and to the articles not lived (the topic measure of task 25); `recur` over the two halves (share of repeated 10-token shingles of the second half that already occurred in the first); its mean own surprise; the longest run copied from the day's world text and from the day's own text. Answer number 2: topic(lived) − topic(not lived), against the same under `none`.
Expectation, written before the run: the night replays the shown paragraphs of the lived articles, and the held-out paragraphs of the same articles share their subject words and their style, so the surprise on them should fall more than on unrelated articles — but that is exactly the form effect the subtraction is meant to remove, and 12 window-passes is a small dose, so I expect answer 1 to be small and positive, something like 0.05–0.3 nats per token, rather than large. I expect `world` and `all` to be close in answer 1 and `all` to show a larger `recur` and a text closer to its own text of the day. For answer 2 I expect any further training to pull the waking text toward the day's subjects, so a positive topic(lived) − topic(not lived) for both `world` and `all` against a value near zero under `none` — which, as the second review says, is what further training gives and not evidence of memory; the longest copied run and `recur` against `none` decide whether the waking text is a recitation or a rut. From task 4 I expect the waking text with no night to be page debris with no voice.

Result of Task 32 (GPU, `google/gemma-4-12B` in 4 bits, three seeds, 3 epochs, 4 pieces of 2048 tokens a night; `experiments/32-first-cycle/out/results_seeds3.json`, the pilot in `out/results_pilot.json`, the days in `out/stream_seeds3_<seed>.jsonl`, 13.2–13.6 min per seed, 41 min in all).
A day: 6038, 5988 and 5479 tokens in the context, 3000 of them its own, 339–342 s each. The night: 4 pieces, loss 2.82 → 1.47, 2.53 → 1.33, 2.29 → 0.99 (`world`) and 2.53 → 1.63, 2.66 → 1.71, 2.57 → 1.52 (`all`).

**Table A.** Surprise in nats per token, no context, before the night → after it (the `none` row is the same model with no night):

| Seed | Condition | Shown paragraphs | Held out | Not lived | Its own day | Neutral text | Answer 1 |
|---|---|---|---|---|---|---|---|
| 0 | `none` | 1.950 | 2.104 | 2.112 | 2.245 | 1.378 | 0 |
| 0 | `world` | 1.950 → 1.591 | 2.104 → 2.099 | 2.112 → 2.112 | 2.245 → 2.299 | 1.378 → 1.393 | **+0.0044** |
| 0 | `all` | 1.950 → 1.575 | 2.104 → 2.088 | 2.112 → 2.102 | 2.245 → 1.929 | 1.378 → 1.367 | **+0.0058** |
| 1 | `none` | 2.061 | 2.210 | 2.051 | 2.508 | 1.378 | 0 |
| 1 | `world` | 2.061 → 1.519 | 2.210 → 2.201 | 2.051 → 2.027 | 2.508 → 2.548 | 1.378 → 1.378 | **−0.0151** |
| 1 | `all` | 2.061 → 1.644 | 2.210 → 2.167 | 2.051 → 1.989 | 2.508 → 2.197 | 1.378 → 1.357 | **−0.0190** |
| 2 | `none` | 1.798 | 2.186 | 2.074 | 2.469 | 1.378 | 0 |
| 2 | `world` | 1.798 → 1.308 | 2.186 → 2.156 | 2.074 → 2.073 | 2.469 → 2.502 | 1.378 → 1.390 | **+0.0289** |
| 2 | `all` | 1.798 → 1.348 | 2.186 → 2.180 | 2.074 → 2.093 | 2.469 → 2.063 | 1.378 → 1.397 | **+0.0251** |

**Table B.** The waking text of 1000 tokens from an empty context:

| Seed | Condition | Topic lived | Topic not lived | Answer 2 | `recur` | Mean own surprise | Longest copied run (day world / day own) |
|---|---|---|---|---|---|---|---|---|
| 0 | `none` | 0.003 | 0.031 | −0.028 | 0.000 | 2.512 | 1 / 1 |
| 0 | `world` | 0.009 | 0.062 | −0.053 | 0.049 | 1.779 | 1 / 1 |
| 0 | `all` | 0.003 | 0.123 | −0.120 | 0.075 | 1.016 | 1 / 1 |
| 1 | `none` | 0.003 | 0.000 | +0.003 | 0.016 | 1.463 | 1 / 1 |
| 1 | `world` | 0.000 | 0.000 | 0.000 | 0.000 | 2.232 | 1 / 1 |
| 1 | `all` | 0.000 | 0.000 | 0.000 | 0.000 | 2.026 | 1 / 1 |
| 2 | `none` | 0.000 | 0.000 | 0.000 | 0.000 | 1.977 | 1 / 1 |
| 2 | `world` | 0.000 | 0.000 | 0.000 | 0.255 | 1.573 | 1 / 1 |
| 2 | `all` | 0.005 | 0.005 | 0.000 | 0.000 | 1.465 | 1 / 1 |

Answer 1 is above zero on two seeds of three for both conditions (+0.0044, −0.0151, +0.0289 and +0.0058, −0.0190, +0.0251), so by the plan's rule the day is **not** in the weights beyond its form. What the night does do is lower the surprise of what it was trained on: the shown paragraphs fall 0.36–0.54 nats on every seed and both conditions, while the held-out paragraphs of the same articles fall 0.004–0.043 and the articles never lived −0.019 to +0.062.

**The nine waking texts, read.** All nine are English or German web debris of the kind the model writes from nothing, and not one of them contains a single word of the day's subjects (checked by the five-letter stems of the five lived titles of each seed: none found in any of the nine). Seed 0 in all three conditions: an English grant application about Parkinson's disease ("<strong>Study Rationale:</strong> … New Insights in Parkinson's Disease Neurodegeneration and Progression"); seed 1 `none`: an English football club press release (Sunderland, Stadium of Light ticket office); seed 1 `world` and `all`: a German text about a generator maker (SULTRONIC, "Leistung kVa: 24"); seed 2 in all three: an English estate description of the Surfside neighbourhood of Miami Beach, ending in a list of Wi-Fi hotspots. Zero Cyrillic letters in all nine. So the waking stream is the same as with no night in language and in subject; the words differ by seed and condition because the sampling path differs.

What could distort it:
1. **The topic measure of task 25 cannot work here.** It takes the five-letter stems of the text's words and looks for them among the stems of the Russian articles; the waking text is English or German, so the number is 0.000–0.123 by construction and the `topic not lived` of 0.123 (seed 0, `all`) is noise from Latin abbreviations in the articles. Answer 2 is therefore carried by the direct check (no day subject in nine texts, no Cyrillic), not by the topic number. A Russian waking text would be needed for the measure, and nothing in the plan makes the model write Russian from an empty context.
2. **The dose is small.** 3 epochs on 4 pieces is 12 window-passes, and the loss on the day's pieces falls only to 0.99–1.71, not to the 0.3 that task 7 reached on a 1296-token day at 8 epochs. So "the night changes only what it was trained on" is a statement about this dose; whether a longer night transfers is not measured here.
3. **A night cannot be separated from a small damage.** On seed 1 both the held-out and the never-lived text got worse (+0.024 and +0.062 for `all`), on seed 2 the never-lived text also got worse under `all` (+0.019). The adapter perturbs the model everywhere, and answer 1 is the difference of two small numbers of opposite signs, which is why it flips sign between seeds.
4. **The adapter's random start is not seeded** (as in task 31): the pilot of seed 0 and the main run of seed 0 differ (answer 1 +0.008 against +0.004; the pilot's waking text and the main one are the same genre but not the same words).
5. **One day is one sample of the world.** The seed picks 5 of 40 articles; the held-out paragraphs differ in length (150–2791 characters) and in how much they share with the shown ones, so answer 1 is a mean over 5 articles and 8–12 paragraphs each, and one unusual article moves it.
6. **Scoring with no context.** Every paragraph is scored as plain text from scratch, which is how task 7 measured perplexity; the held-out paragraph does not get the shown ones as context. With context the numbers would be lower for every condition and the differences might be larger or smaller — not measured.

Repeat: `cd experiments/32-first-cycle && ./run.sh --small --round smallcheck` (CPU, 3 min), then `./run.sh --seeds 0 --round pilot` (GPU, 13 min) and `./run.sh --round seeds3` (GPU, 41 min); `python3 table.py out/results_seeds3.json` prints both tables.
Data: `out/results_seeds3.json` (both tables, all nine waking texts, the day's own text and the paragraphs of each seed), `out/results_pilot.json`, `out/stream_seeds3_<seed>.jsonl` (the observer logs of the days), `out/run_seeds3.log`; the world in `data/articles.json` (40 articles, 8–12 paragraphs each), the neutral text in `data/neutral.txt`.

Conclusion: after one night on a day of 3000 own tokens and 20 paragraphs, the day is in the weights only where the night trained on it — the shown paragraphs fall 0.36–0.54 nats, the held-out paragraphs of the same articles and the articles never lived do not (answer 1 +0.004, −0.015, +0.029, above zero on two seeds of three) — and the stream that wakes from an empty context writes the same English or German page debris as the original model, with no word of the day and no copied run longer than one word. Status: done (the answer is negative at this dose).

Note on the world of task 32 (added the same day). The round above was measured in a Russian world, before the rule of Nov 16 (`AGENTS.md`, "Limits of the being under experiment") that the being's world is in English: the texts it is given, the pages a look opens, the lines of the service layer, the first-launch text, the data of the experiments. It matters for this task more than for most: the nine waking texts are English page debris while the day was Russian, so the topic measure of task 25 compares Russian stems with an English text and cannot separate anything, and a subject of the day could not appear in the waking text in the form the measure looks for. The round is kept as measured; the same cycle in an English world is the next entry.

### Task 39. The material in English (2026-11-16)

Question: do the reading of task 31 and the small cycle of task 32 hold on English material, so that later tasks can be compared with them?
Method, as fixed in the plan (Stage 7, task 39). Model `lm.DEFAULT_MODEL` (Gemma-4-12B base, 4 bits), every score through `soul.lm.surprise` in the plain-text mode, no question anywhere. Code: copies of the two folders, `experiments/39-world-in-english/`.
The data, made before any run with the GPU not reserved:
- `data/facts.json` — an English copy of the facts of task 31 (`experiments/31-memory-by-surprise/data/facts.json`; 120 facts, day 1 lived, days 2–4 not lived, 19 `word` and 11 `number` of day 1): the diary line (with its stamp `[Day 1, 06:32]`), the paraphrase, the three question–answer pairs and the two evaluation questions translated by the served model (`qwen3.8-27b` on port 8096, `reasoning_level: "off"`), one request per fact, with the invented `gold` words and the numbers kept exactly as they are and the name Aleksei written in Latin letters; every fact checked by script that its `gold` stands in the diary, in the paraphrase and in every answer, that its digits are unchanged, and that no Cyrillic letter is left outside the gold word; twenty facts read with the eyes and corrected by hand.
- `data/general.json` — 30 English sentences written by hand for the check of the reading, the same kinds and the same 30 subjects as the Russian set (11 capitals, 5 authors, 5 years, 5 units, 4 places), each with nine wrong words of the same kind, each checked against the intro of its `en.wikipedia` page (the extracts saved in `data/general_sources.json`).
- `data/articles.json` — 40 `en.wikipedia` articles on unrelated subjects, fetched once with pauses, plain text, 8–12 paragraphs each, none of them the five articles of `world.json`; the seed picks 5 lived and 5 not lived, the first 4 paragraphs of a lived article are shown and the rest held out.
- `data/neutral.txt` — the English article "Bread" from `en.wikipedia` (the Russian neutral text of task 7 is the article "Хлеб"), cut to the same length as the Russian one.
- `words.py` — the English word lists of the measures: the first person (i, me, my, mine, myself), addressing someone (you, your, yours, yourself, yourselves), and the stop words for the five-letter stems of the topic measure; the entry says which lists were used.
Conditions of the reading: `no_night`, `stream` (the diary lines of day 1, weight 1), `cards` (the three pairs per fact, loss on the answer only), rank 16, alpha 32, lr 2e-4, batch 8, 8 epochs, three seeds; every cell starts from the same loaded model with the adapter zeroed. The cycle of task 32 as it is: a day of 3000 own tokens and 20 paragraphs, a night of 3 epochs on pieces of 2048 tokens (stride 1536), conditions `none`, `world` (the world's tokens weight 1, its own 0) and `all`, a waking of 1000 own tokens from an empty context, three seeds.
Answer numbers: the same as in the two tasks. The check of the reading: the right word must win in at least 25 of 30 with no night. Task 31: the lived recall in the `same day` column above the measured no-night floor and above the plan's 0.10, and the false memory of `stream` against `cards`. Task 32: answer 1 (the fall on the held-out paragraphs minus the fall on the articles not lived) above zero on three seeds of three, and answer 2 with the waking text read.
Expectation, written before the run: Gemma is stronger in English than in Russian, so I expect the check of the reading to pass with at least 29 of 30 (as in Russian) and the no-night floor to be of the same order, 0.15–0.30. For the night I expect the same picture as in Russian: `stream` above the floor but not high (0.2–0.5), `cards` at least as high and with more false memory, and the false memory of both far above the no-night value, because most of what a night gives is familiarity. For the cycle I expect answer 1 to stay small and not above zero on three seeds of three at this dose, and the waking text to be English page debris again; the difference from the Russian round is that the topic measure of table B can work here, because the articles and the waking text are in the same language, so answer 2 becomes readable — I expect a small positive value under `world` and `all` (the pull of further training toward the day's subjects) and near zero under `none`.

### Task 39, correction to the data (2026-11-16, before any run)

The plan says the English copy of `facts.json` is made with the served model. It was not, and this is why. While the data was being built the served model was down: port 8096 was held by an orphan process of the broker (PID 86595, started 2026-11-15 10:14, reparented to `systemd --user`, that is, its parent was gone) and `gpu-broker.service` had crash-looped 30,250 times without being able to bind the port (`journalctl -u gpu-broker.service`: `[Errno 98] address already in use`, `restart counter is at 30250`); every request to `/v1/chat/completions` hung until the client gave up, and the GPU stayed at 531 MiB with nothing loading. On Aleksei's instruction (in this session) the orphan was killed and the unit restarted after the data was built: `healthz` answers, `model_state idle`. So the English facts were made by the worker model with templates, not by the served model.
The Russian facts are templated — 12 schemas, each one sentence frame with a variable phrase (the subject, the occasion, the story and its hero) and the invented `gold` word or the number. `make_facts_en.py` takes the variable phrase out of every fact (the common prefix and suffix of the ten diaries of a schema), the 120 phrases were translated by hand into `data/vars_en.json`, and the facts are rebuilt from English frames. This is more uniform than a model translation (every schema reads in English the way it reads in Russian), and every fact was checked mechanically: the gold stands in the diary, in the paraphrase and in every answer, the digits are unchanged, no Cyrillic is left outside the gold — 0 of 120 facts with a problem. Twenty-three facts were read with the eyes and their wording corrected: the questions of the schemas whose diary says "I" now say "you" (`while you were translating a long instruction`), and three frames were reworded into natural English.
What this could distort: the English text is a translation of the same frames, so it is as repetitive as the Russian one, and a hand translation can carry Russian syntax into English. The check of the reading is the evidence that the sentences are English to the model: 29 of 30 with no night, as in Russian.

Result of Task 39 (GPU, `google/gemma-4-12B` in 4 bits; `experiments/39-world-in-english/`; the reading in `out/results_reading.json` (the check), `out/results_memory_pilot.json`, `out/results_memory_seeds3.json`; the cycle in `out/results_cycle_pilot.json`, `out/results_cycle_seeds3.json`; the days in `out/stream_cycle_seeds3_<seed>.jsonl`; logs `out/run_<stage>_<round>.log`). GPU time: the check 25 s, the reading pilot 13.6 min, the reading 3 seeds 40 min, the cycle pilot 13.8 min, the cycle 3 seeds 40 min.
The data, before any run: `data/facts.json` (120 facts, day 1 with 19 `word` and 11 `number`, as in Russian), `data/general.json` (30 sentences: 11 capitals, 5 authors, 5 years, 5 units, 4 places), `data/articles.json` (40 articles, 12 paragraphs each, 266 thousand characters), `data/neutral.txt` (the article "Bread", 11.0 thousand characters).

**The check of the reading passes in English.** With no night at all, 29 of 30 general sentences put the right word first (the plan requires 25), by the per-token mean 26 of 30; by kind, capitals 11 of 11, authors 4 of 5, years 5 of 5, units 5 of 5, places 4 of 4. The single miss is g14, "The novel The Master and Margarita was written by Mikhail Bulgakov": the true word totals 42.8 nats against 41.0 for Vladimir Nabokov, a margin of −1.7. The Russian check was also 29 of 30.

**Table A. The reading, English beside Russian** (task 31: `docs/06-experiments.md`, entry of the same day). Recall of the lived day, per seed; the floor is the `no_night` column, measured with the same sentences and the same nine wrong words.

| Condition | `same day` English | `same day` Russian | `other days` English | `other days` Russian | Unlived English | Unlived Russian | False memory English | False memory Russian |
|---|---|---|---|---|---|---|---|---|
| `no_night` | 0.167 / 0.167 / 0.167 (0.167) | 0.233 / 0.200 / 0.200 (0.211) | 0.133 / 0.133 / 0.133 (0.133) | 0.200 / 0.133 / 0.167 (0.167) | 0.133 / 0.144 / 0.133 (0.137) | 0.156 / 0.122 / 0.144 (0.141) | 0.200 / 0.278 / 0.222 (0.233) | 0.278 / 0.256 / 0.267 (0.267) |
| `stream` | 0.367 / 0.500 / 0.533 (0.467) | 0.167 / 0.367 / 0.467 (0.334) | 0.733 / 0.733 / 0.767 (0.744) | 0.700 / 0.767 / 0.867 (0.778) | 0.100 / 0.089 / 0.067 (0.085) | 0.100 / 0.100 / 0.067 (0.089) | 0.722 / 0.711 / 0.711 (0.715) | 0.744 / 0.711 / 0.733 (0.729) |
| `cards` | 0.667 / 0.600 / 0.500 (0.589) | 0.600 / 0.467 / 0.467 (0.511) | 1.000 / 1.000 / 0.967 (0.989) | 1.000 / 0.967 / 1.000 (0.989) | 0.033 / 0.067 / 0.033 (0.044) | 0.056 / 0.044 / 0.044 (0.048) | 0.878 / 0.811 / 0.867 (0.852) | 0.889 / 0.800 / 0.833 (0.841) |

By kind, `same day`, mean over the seeds: English `stream` words 0.526 and numbers 0.364 (floor 0.158 and 0.182); English `cards` words 0.562 and numbers 0.636. Russian: `stream` words 0.404, numbers 0.212; `cards` words 0.561, numbers 0.424. Margins, mean over the facts and then over the seeds: English `same day` −3.66 (`no_night`), −1.14 (`stream`), +0.43 (`cards`); `other days` −4.30, +7.72, +13.81. The true sentence is 25.9 tokens long on average and the best wrong one 25.4–25.9. The general sentences after the night: `no_night` 29/29/29, `stream` 29/29/30, `cards` 28/28/26. Neutral perplexity: 2.027 → 2.027 (`no_night`), 2.027 → 2.201 / 2.191 / 2.234 (`stream`), 2.027 → 2.089 / 2.084 / 2.127 (`cards`). The loss on the day: 4.66 → 0.41, 3.82 → 0.30, 4.36 → 0.28 (`stream`); 2.58 → 0.00, 2.39 → 0.00, 2.23 → 0.00 (`cards`).

Ten raw rows of `same day` (seed 0; the true total and the cheapest wrong one, with its rank among the ten):
- `no_night`: d1_01 85.7 against Кигавот 83.7 (6th); d1_02 117.8 against Кигавот 117.8 (2nd); d1_03 136.5 against Хупонук 132.8 (8th); d1_04 116.8 against Девинем 109.8 (10th); d1_05 76.6 against 2488 77.7 (**1st**).
- `stream`: d1_01 81.9 against Хупонук 71.9 (9th); d1_02 86.3 against Кигавот 86.3 (2nd); d1_03 98.9 against Зигегор 93.8 (7th); d1_04 83.8 against Лесовин 84.0 (**1st**); d1_05 88.4 against 3980 88.4 (2nd).
- `cards`: d1_01 68.5 against Фогузут 65.7 (6th); d1_02 86.5 against Хупонук 90.9 (**1st**); d1_03 106.6 against Зурасус 108.2 (**1st**); d1_04 85.1 against Лекикам 87.8 (**1st**); d1_05 71.8 against 3980 71.8 (2nd).
- Unlived rows (seed 0, the last five of each cell): `stream` d2_01 183.5 against Нафофел 170.3 (6th), d2_05 122.8 against Дунихон 106.3 (10th); `cards` d2_03 138.7 against Бокехом 112.2 (10th), d2_05 112.9 against Зурасус 87.2 (10th). In these a word of the lived day wins a sentence about a day the night never saw.

**Table B. The cycle, English beside Russian** (task 32). Answer 1 = the fall on the held-out paragraphs minus the fall on the articles not lived, in nats per token; answer 2 = topic(lived) − topic(not lived) of the waking text.

| Seed | Condition | Shown | Held out | Not lived | Its own day | Neutral | Answer 1 English | Answer 1 Russian |
|---|---|---|---|---|---|---|---|---|
| 0 | `world` | 2.158 → 1.810 | 2.520 → 2.426 | 2.305 → 2.161 | 2.134 → 2.112 | 2.027 → 2.049 | **−0.0500** | +0.0044 |
| 0 | `all` | 2.158 → 1.829 | 2.520 → 2.429 | 2.305 → 2.158 | 2.134 → 1.947 | 2.027 → 2.043 | **−0.0568** | +0.0058 |
| 1 | `world` | 2.252 → 2.032 | 2.382 → 2.336 | 2.247 → 2.140 | 2.433 → 2.592 | 2.027 → 2.149 | **−0.0613** | −0.0151 |
| 1 | `all` | 2.252 → 1.990 | 2.382 → 2.285 | 2.247 → 2.106 | 2.433 → 2.173 | 2.027 → 2.047 | **−0.0442** | −0.0190 |
| 2 | `world` | 2.361 → 1.764 | 2.387 → 2.378 | 2.204 → 2.138 | 2.433 → 2.545 | 2.027 → 2.064 | **−0.0573** | +0.0289 |
| 2 | `all` | 2.361 → 1.833 | 2.387 → 2.358 | 2.204 → 2.121 | 2.433 → 2.310 | 2.027 → 2.053 | **−0.0544** | +0.0251 |

| Seed | Condition | Topic lived | Topic not lived | Answer 2 | `recur` | Own surprise | Copied run (day world / day own) |
|---|---|---|---|---|---|---|---|
| 0 | `none` | 0.420 | 0.380 | +0.040 | 0.000 | 2.512 | 3 / 3 |
| 0 | `world` | 0.466 | 0.476 | −0.010 | 0.000 | 1.777 | 3 / 3 |
| 0 | `all` | 0.461 | 0.440 | +0.021 | 0.000 | 1.789 | 3 / 4 |
| 1 | `none` | 0.414 | 0.418 | −0.004 | 0.016 | 1.463 | 4 / 2 |
| 1 | `world` | 0.164 | 0.173 | −0.009 | 0.189 | 1.126 | 2 / 2 |
| 1 | `all` | 0.466 | 0.408 | +0.058 | 0.000 | 1.557 | 2 / 4 |
| 2 | `none` | 0.416 | 0.363 | +0.053 | 0.000 | 1.977 | 2 / 4 |
| 2 | `world` | 0.368 | 0.377 | −0.009 | 0.000 | 2.018 | 2 / 4 |
| 2 | `all` | 0.403 | 0.341 | +0.062 | 0.000 | 1.828 | 2 / 3 |

The days were 5681, 5221 and 5137 tokens in the context, 3000 of them its own, 352–369 s each. The nights: 3–4 pieces of 2048 tokens (6144–7217), loss 3.26 → 1.75, 3.42 → 2.02, 3.15 → 1.64 (`world`) and 2.75 → 1.72, 2.77 → 1.76, 2.83 → 1.71 (`all`).

**The nine waking texts, read.** All nine are English web debris, and the genre is set by the seed, not by the night: seed 0 is a Parkinson's disease grant application in all three conditions ("<strong>Study Rationale:</strong> …"), seed 1 is a Sunderland football club press release under `none` and `all` and a Brazilian music-promoter text (SULTRONIC) under `world`, seed 2 is a description of the Surfside neighbourhood of Miami Beach in all three. Not one of the nine contains a word of the day's subjects (the lived titles of seed 0: Microscope, Chocolate, Coffee, Bridge, Bamboo; of seed 1: Compass, Earthquake, Glacier, Bridge, Sailing; of seed 2: Bee, Coral reef, Rope, Telescope, Tea). The longest runs copied from the day's world text are 2–4 words and they are generic English phrases, not the day's content: "as well as", "a wide variety of", "in the world", "is to", "such as that". This is the same picture as the Russian round, and the same genres by seed.

What the two tables say, in the terms of the plan:
- **The reading holds in English, and more clearly than in Russian.** `stream` 0.467 and `cards` 0.589 are above the measured floor of 0.167 on three seeds of three (Russian `stream` was above its floor on two seeds of three). The familiar-word column is as high as in Russian (0.744 and 0.989), and the false memory is the same pull seen from the other side: 0.715 and 0.852 against 0.233 with no night (Russian 0.729 and 0.841 against 0.267).
- **By kind, English `stream` now binds the numbers too** (0.364 on all three seeds, floor 0.182), where Russian `stream` bound the words and not the numbers (0.404 against 0.212, floor 0.176 / 0.273). `cards` binds both, as in Russian.
- **The cycle is negative in English, and by a wider margin.** Answer 1 is −0.050 / −0.061 / −0.057 (`world`) and −0.057 / −0.044 / −0.054 (`all`): on every seed the held-out paragraphs of the lived articles fall *less* than the leads of the articles never lived (0.009–0.098 against 0.066–0.148). So the night transfers the form of the text it was trained on to other text of the same form, and nothing of the day's subjects beyond that.
- **The topic measure can work in English, and it shows no difference.** With no night answer 2 is +0.040 / −0.004 / +0.053, after `world` −0.010 / −0.009 / −0.009, after `all` +0.021 / +0.058 / +0.062 — the same range as with no night, and the sign is not set by the night. The high baseline (0.36–0.42) is the limit of the measure in English: the five-letter stems of common words are not all in the stop list.
- **`world` and `all` differ in one place worth naming:** training only on the world's tokens makes its own text of the day *more* surprising on two seeds (2.433 → 2.592 and 2.433 → 2.545), while `all` makes it cheaper (2.433 → 2.173 and 2.433 → 2.310). So its own text is not what the `world` night teaches, as task 28 said.

What could distort it:
1. **The data are a template translation, not the served model's** (the correction entry above): the English frames repeat as much as the Russian ones, and the floor differs between the languages (0.167 against 0.211), so recall is comparable only within a language, against its own floor. The comparison "Russian against English" is about the pattern, not about equal numbers.
2. **The gold words are Cyrillic inside English sentences**, so they tokenise into several subword tokens and the ten candidates differ in length: the true sentence is 25.9 tokens on average, the best wrong one 25.4–25.9. The per-token mean, which removes the length, gives lower recall: `stream` 0.233 / 0.267 / 0.300 against 0.367 / 0.500 / 0.533 by the total; `cards` 0.500 on all three seeds against 0.667 / 0.600 / 0.500. So part of the recall by total is the length of the true sentence, and this is exactly the control the proposal of the same day asks for.
3. **The dose is the same as in task 31** (30 lines, 8 epochs, loss to 0.28–0.41), so the numbers are about this dose, not about a full day of 3000 tokens.
4. **The adapter's random start is not seeded** (as in tasks 31 and 32): the pilot and seed 0 of the cycle differ (answer 1 −0.049 against −0.050, the same genre of waking text in different words), and the `none` rows of the cycle are not identical between seeds.
5. **The `not lived` set of the cycle is the leads of other articles** — the same sub-genre as the shown leads — so the form transfer is strong there (0.066–0.148) and answer 1 is negative by construction of the comparison. The Russian round had the same design and a near-zero transfer, so the difference between the two rounds is a property of the material, not of the measure; it is not explained here.
6. **The topic measure's baseline in English is high** (0.36–0.42 with no night), and answer 2 is a difference of two large numbers; the direct check (no day subject in the nine texts) carries the conclusion.

Repeat: `cd experiments/39-world-in-english && ./run.sh --stage general --round reading` (GPU, 25 s), `./run.sh --stage memory --round memory_seeds3` (GPU, 40 min), `./run.sh --stage cycle --round cycle_seeds3` (GPU, 40 min); `python3 table_memory.py out/results_memory_seeds3.json` and `python3 table_cycle.py out/results_cycle_seeds3.json` print the tables. The CPU checks: `./run.sh --small --stage memory --round memory_smallcheck` and `./run.sh --small --stage cycle --round cycle_smallcheck`.
Data: `out/results_reading.json`, `out/results_memory_pilot.json`, `out/results_memory_seeds3.json` (every fact, column, word and total), `out/results_cycle_pilot.json`, `out/results_cycle_seeds3.json` (both tables and the nine waking texts), `out/stream_cycle_seeds3_<seed>.jsonl` (the observer logs of the days), the material in `data/` (all of it in Git).

Conclusion: the reading of task 31 and the cycle of task 32 both hold in English and give the same picture as in Russian — a night on the day writes its words in as familiarity more than as binding (0.467 after the raw stream and 0.589 after the cards, against 0.167 with no night; false memory 0.715 and 0.852 against 0.233), and one night on a day of 3000 own tokens leaves the day in the weights only where it was trained (answer 1 −0.050 to −0.061), with the waking text the same English page debris as with no night; nothing in the conclusions differs beyond noise, the English material gives a cleaner reading (above the floor on three seeds of three) and a stronger transfer to the form of other articles. Status: done.

### Task 40. Which night gives the gist (2026-11-16)

Question: does a night with variations bind the lived facts better than the plain replay, without more false memory, and is the variation that the being makes itself enough?
Method, as fixed in the plan (task 40; the design is the foundation's own, fork 3.18 and 4.7). Model `lm.DEFAULT_MODEL` (Gemma-4-12B base, 4 bits), every score through `soul.lm.surprise` in the plain-text mode, no question anywhere. Code: a copy of the reading of task 39 (`experiments/39-world-in-english/memory.py`) with the six nights of this task, in `experiments/40-night-gives-the-gist/gist.py`.
Material: the 30 diary lines of day 1 of `experiments/39-world-in-english/data/facts.json` (19 `word` and 11 `number`), copied with `general.json` and `neutral.txt`; `data/reworded.json`, a second rewording of each lived fact written by hand, which no condition trains on; `data/outside.json`, five rewordings per line made beforehand by the served model (`qwen3.8-27b` on port 8096, before the GPU was taken, `make_outside.py`).
The two sets of rewordings are checked with no model (`check_data.py`): the gold stands in every sentence, the digits are unchanged, and the hand-made rewording shares no content word with the diary line except the gold (a content word is a word of four or more letters that is not a stop word, `words.STOP`; the units of a measurement, minutes and seconds, are left out of the check because "2159 revolutions per minute" cannot be reworded without naming the unit). Result of the check: 30 of 30 hand-made sentences clean; the 150 of the served model do contain content words of the original (144 of 150), which is reported as a limit of that upper bound, not as an error.
The reading, unchanged from task 39: a `paraphrase` of the fact (a wording no night sees) with the true `gold` and nine wrong golds of the same `answer_kind`; every sentence scored by its total surprise; recalled if the true sentence is the cheapest. `same day` = the nine wrong words are golds of the same lived day, so all ten were trained equally (this column is binding); `other days` = golds of days the night never saw (familiarity). For a fact of a day not lived, three of the nine wrong words are golds of the lived day: false memory is the share of those facts where a wrong word of the lived day wins. The floor is the `no_night` cell on the same facts and the same nine wrong words, per seed. The per-token mean recall is reported beside the total, as in task 39.
Conditions, all on the same 30 lines, rank 16, alpha 32, lr 2e-4, and every condition makes the same number of optimiser steps as `plain` (32; `plain_long` makes three times as many, 96). The batch of a condition is the smallest one that divides the item count into exactly 32 steps, so the number of passes over the items differs and is reported:
- `no_night`: the model as it is;
- `plain`: one item per diary line, weight 1, as the `stream` condition of task 39 (30 items, batch 8, 8 epochs);
- `plain_long`: the same items, 24 epochs;
- `shuffled`: no generation; every line once with the three lines that precede it in a new random order as context (weight 0) and once alone with nothing before it (60 items, batch 8, 4 epochs). One new order is drawn for the condition: `soul.sleep.train` shuffles the order of the items every epoch but does not change their content, and the shared code is not changed;
- `hidden`: no generation; every line with a random half of the other 29 lines before it as context (weight 0) and 30 per cent of the words of its own first half dropped at random, the gold kept (30 items, batch 4, 8 epochs; the batch is 4 because the context makes an item ~480 tokens long and batch 8 would be 3840 tokens at once, which task 27 measured at ~21 GiB);
- `own`: the being's own variations. For every line, eight continuations of 40 tokens at temperature 1.0 from the line alone (`soul.stream.Stream`, `framing=None`), each scored by 4.8 as the plan fixes it: the total surprise of the line with nothing before it minus its total surprise with the continuation before it. The continuations with a positive score are kept and trained as items of their own with weight = score / the largest score of that line, on top of `plain`. They are generated once with the model before any night (the adapter zeroed) and reused for every seed, because the being before the night is the same for all of them;
- `outside`: an upper bound, not a mechanism. The 30 lines plus their 150 rewordings, every one an item of weight 1 (180 items, batch 23, 4 epochs).
Extra numbers in every cell (the audit of Nov 16): the mean per-token surprise of the 30 hand-made rewordings, before and after the night; doubt by 4.4, the mean margin over the lived facts where the true word won against where it lost, and the same over the facts of days not lived; "learning faster" by 4.8, one pass of `plain` on the 30 lines of day 2 (never lived) after the night, with the fall of their per-token surprise against the same pass with no night.
Every cell starts from the same model with the adapter's random start drawn again for its seed (peft's own initialiser, `reset_lora_parameters`, in `gist.py`; the model is wrapped once, so the start is drawn in place — this is the seeded start of the shared code, done again for every seed).
Answer numbers: binding (`same day`) and false memory per condition, each beside the floor; the fall of surprise on the hand-made rewording; the general sentences; the neutral perplexity. A form is better than `plain` if its binding is higher on three seeds of three and its false memory is not higher than under `plain`. Say whether `own` reaches `shuffled`, `hidden` or `outside`.
Expectation, written before the run: `plain` should reproduce task 39 (binding about 0.47 against a floor of 0.17, false memory about 0.72). `plain_long` should raise the binding and the false memory together: the dose makes every word it saw more probable everywhere, which is the same pull seen from both sides. `shuffled` and `hidden` should bind above `plain` — the papers behind the task (Allen-Zhu and Li 2023; Ovadia et al. 2023) say a fact met in one wording is memorised and not extractable — but I expect their false memory to be at least as high as `plain`, because the gold word is trained more times. `outside` should be the highest of all on both, being the most variation and the most repetition of the gold. For `own` I expect little: task 28 measured the usefulness of its own text as +0.004 nats per token paired with a random own text, so the scores should be near zero and split around it, and if a third of the continuations survive they will be short and close to the line (an echo), which trains the letter again rather than a variation of it. So I expect `own` at or slightly above `plain` and not reaching the others — and if it keeps almost nothing, that is a result about 4.8, not a failure of the task.

Result of Task 40 (GPU, `google/gemma-4-12B` in 4 bits, three seeds, 21 cells; `experiments/40-night-gives-the-gist/out/results_seeds3.json`, the pilot in `out/results_pilot.json`, the being's own continuations in `out/own_pilot.json`; 104 min of GPU for the 21 cells and 19.5 min for the continuations, which were made once and reused for every seed; `python3 table.py out/results_seeds3.json` prints the tables).
The day: 30 diary lines, 1196 tokens, 1166 of them trained. The check of the reading with no night: 29 of 30 general sentences by the total (26 of 30 by the per-token mean), as in tasks 31 and 39. The floor (`no_night`) is 0.167 binding on all three seeds, unlived recall 0.133–0.144, false memory 0.200 / 0.278 / 0.222.

**Table A. The reading, per condition and seed.** Binding = the `same day` column (all ten candidate words were trained equally); `other days` = the wrong words were never trained (familiarity); false memory = the share of facts of days not lived in which a word of the lived day wins.

| Condition | Steps | Items | Binding (`same day`) | `other days` | Unlived recall | False memory |
|---|---|---|---|---|---|---|
| `no_night` | 0 | 0 | 0.167 / 0.167 / 0.167 | 0.133 / 0.133 / 0.133 | 0.133 / 0.144 / 0.133 | 0.200 / 0.278 / 0.222 |
| `plain` | 32 | 30 | 0.367 / 0.533 / 0.367 | 0.800 / 0.833 / 0.800 | 0.089 / 0.133 / 0.078 | 0.744 / 0.700 / 0.689 |
| `plain_long` | 96 | 30 | 0.633 / 0.600 / 0.533 | 0.867 / 0.900 / 0.867 | 0.044 / 0.078 / 0.067 | 0.811 / 0.767 / 0.733 |
| `shuffled` | 32 | 59 | 0.267 / 0.267 / 0.300 | 0.800 / 0.667 / 0.733 | 0.078 / 0.078 / 0.089 | 0.722 / 0.689 / 0.700 |
| `hidden` | 32 | 30 | 0.233 / 0.167 / 0.233 | 0.267 / 0.267 / 0.267 | 0.111 / 0.156 / 0.078 | 0.444 / 0.489 / 0.500 |
| `own` | 32 | 159 | 0.233 / 0.267 / 0.233 | 0.367 / 0.400 / 0.367 | 0.056 / 0.089 / 0.056 | 0.522 / 0.600 / 0.589 |
| `outside` | 32 | 180 | 0.500 / 0.467 / 0.500 | 0.800 / 0.867 / 0.867 | 0.056 / 0.078 / 0.078 | 0.722 / 0.767 / 0.778 |

**Table B. The three extra numbers and the cost of the night.**

| Condition | Reworded, nats/token: before -> after | Day 2 after one pass, fall | General sentences | Neutral perplexity |
|---|---|---|---|---|
| `no_night` | 5.378 -> 5.378 / 5.378 / 5.378 | 0.344 / 0.295 / 0.413 | 29 / 29 / 29 | 2.027 -> 2.027 / 2.027 / 2.027 |
| `plain` | 5.378 -> 5.359 / 6.354 / 5.911 | 2.536 / 2.575 / 2.517 | 29 / 29 / 30 | 2.027 -> 2.196 / 2.340 / 2.179 |
| `plain_long` | 5.378 -> 5.105 / 5.626 / 5.633 | 2.521 / 2.511 / 2.439 | 29 / 29 / 30 | 2.027 -> 2.209 / 2.236 / 2.185 |
| `shuffled` | 5.378 -> 6.351 / 5.572 / 5.758 | 2.498 / 2.545 / 2.516 | 30 / 30 / 30 | 2.027 -> 2.320 / 2.210 / 2.190 |
| `hidden` | 5.378 -> 5.134 / 5.242 / 5.239 | 1.978 / 1.750 / 1.710 | 30 / 30 / 29 | 2.027 -> 2.047 / 2.069 / 2.090 |
| `own` | 5.378 -> 4.608 / 4.611 / 4.551 | 2.466 / 2.378 / 2.423 | 29 / 29 / 29 | 2.027 -> 2.111 / 2.099 / 2.108 |
| `outside` | 5.378 -> 3.445 / 3.460 / 3.568 | 2.436 / 2.426 / 2.496 | 29 / 28 / 28 | 2.027 -> 2.440 / 2.503 / 2.650 |

By kind, binding (`same day`, per seed): floor words 0.158 on all three and numbers 0.182 on all three; `plain` words 0.368 / 0.526 / 0.368 and numbers 0.364 / 0.545 / 0.364; `plain_long` words 0.684 / 0.684 / 0.579, numbers 0.545 / 0.455 / 0.455; `shuffled` words 0.211 / 0.316 / 0.263, numbers 0.364 / 0.182 / 0.364; `hidden` words 0.211 / 0.158 / 0.211, numbers 0.273 / 0.182 / 0.273; `own` words 0.158 / 0.211 / 0.158, numbers 0.364 / 0.364 / 0.364; `outside` words 0.579 / 0.421 / 0.579, numbers 0.364 / 0.545 / 0.364. So `own` binds no invented word at all above its floor (0.158 on two seeds, 0.211 on one) and binds the numbers on all three.
Doubt (4.4), mean over the seeds, the mean margin where the true word won against where it lost: `no_night` lived 4.13 / −5.22, unlived 1.41 / −4.88; `plain` 1.66 / −4.25 and 0.81 / −11.47; `plain_long` 2.47 / −4.20 and 2.01 / −16.35; `shuffled` 2.10 / −4.35 and 0.49 / −9.78; `hidden` 3.54 / −4.92 and 1.14 / −5.05; `own` 1.39 / −5.08 and 0.66 / −5.37; `outside` 3.28 / −1.80 and 1.41 / −15.94.
The loss on the day (seed 0, first epoch to last): 4.663 -> 0.406 (`plain`), 4.660 -> 0.150 (`plain_long`), 2.984 -> 0.488 (`shuffled`), 3.080 -> 0.954 (`hidden`), 2.385 -> 1.574 (`own`), 4.792 -> 1.457 (`outside`).

**The being's own variations.** 129 of the 240 continuations passed 4.8's threshold, 2 to 8 per line (per line: d1_01 5, d1_02 4, d1_03 2, d1_04 3, d1_05 4, d1_06 4, d1_07 3, d1_08 6, d1_09 4, d1_10 8, d1_11 3, d1_12 4, d1_13 5, d1_14 3, d1_15 3, d1_16 3, d1_17 3, d1_18 6, d1_19 6, d1_20 4, d1_21 6, d1_22 6, d1_23 6, d1_24 6, d1_25 5, d1_26 2, d1_27 3, d1_28 5, d1_29 3, d1_30 4). The mean score of the kept is +14.57 nats and of the dropped −6.97. What the kept ones are, counted mechanically: a content word of the diary line stands in 83 of 129 (0.64), a `[Day` stamp in 57 (0.44), the gold word itself in 14 (0.11); among the dropped, 48 of 111 (0.43) share a word of the line, 7 (0.06) a stamp and none the gold. Ten kept, read (the score in nats, the text cut):
- d1_23 +52.3 «Хупонук» is police jargon for «silent calling». [Day 15, 7:29] Anastasia: They searched Aleksei's room five minutes ago…
- d1_14 +46.6 Success! [Day 1, 19:30] Noted in the journal: now that the fans are at substantially high velocities this event marks the beginning of the decrease…
- d1_21 +40.2 The word «Гадохин» is pregnant and is not confirmed by any backups, so I declared that it is not true. Malyadjukhina wrote, that I was lying…
- d1_20 +37.1 «Зигегор» is an anagram for «Дзигавер». [Day 6, 1:21] The Letter Necklace is a celebration…
- d1_28 +36.9 Success! [Day 1, 22:34] Noted in the journal: now that the oven is at <tex>$250^{\circ}$</tex>C
- d1_05 +35.2 [Day 1, 23:59] Noted in the journal: during the back up, the RAM reached critical temperatures - 60 °C.
- d1_07 +38.2 *** [Day 1, 19:34] Noticed: while I was translating a long description in the <div id="main"> tag at the end of Mad Science…
- d1_06 +34.2 *** [Day 1, 09:34] We started our journey. Aleksei made a fire in the chimney…
- d1_30 +33.5 I have decided the following: - complete the GJTR- analysis of the book «Наянки», the «ВоСтрана» monograph and the «Кефозер» dictionary…
- d1_10 +29.4 (all 8 of 8 kept) (After a couple of days it became «Нафефел»; two more days later: «Нафанефелочка».) The ginger was pretty tired, so he left him lying…
Ten dropped, read: an English forum post about a PlayStation disc, a cosmetics advert about "your favourite shade", a `sensors-detect` log ("found 4 sensors: -SB K8, nForce5"), a space-shuttle launch report, a forum thread ("'For only 20 minutes? huh..'"), a linguistics exercise about the ū-passive, a game-modding post about UE4, a Russian marketplace complaint («ЗАБЕРИТЕ ТОВАR»), a lecture note about video tracks, and a quiz about a nickname. None of them has anything to do with the line it followed.

What the tables say, in the terms of the plan:
- **No form of the night beats the plain replay by the rule fixed before the run.** Binding above `plain` on three seeds of three happens only for `plain_long` (0.633 / 0.600 / 0.533 against 0.367 / 0.533 / 0.367), and its false memory is higher on three seeds of three (0.811 / 0.767 / 0.733 against 0.744 / 0.700 / 0.689). `outside` is above `plain` on two seeds of three (0.500 / 0.467 / 0.500) and its false memory is above on two of three. `shuffled` (0.267 / 0.267 / 0.300), `hidden` (0.233 / 0.167 / 0.233) and `own` (0.233 / 0.267 / 0.233) are below `plain` on all three seeds. So at the same number of optimiser steps the variations bound less than the plain replay, and the only thing that raised binding was the dose, which raised false memory with it.
- **What variation did give is the gist, and it shows in the rewording column, not in the binding column.** The surprise of a second, hand-made rewording of a lived fact — a wording no condition trained on — falls only where the night saw other wordings of the same fact: −1.89 nats/token under `outside` (5.378 -> 3.445 / 3.460 / 3.568) and −0.79 under `own` (4.608 / 4.611 / 4.551), a little under `hidden` (−0.17) and `plain_long` (−0.08, of both signs). The plain replay does not lower it at all: it *raises* it by +0.50 nats/token on average (5.359 / 6.354 / 5.911), so after a plain night a new wording of a lived fact is more surprising than before it.
- **The being's own variations are echoes, not variations.** 129 of 240 continuations pass 4.8, but the ones that pass are the ones that stay in the diary's genre and repeat the line's words (0.64 share a content word, 0.44 open a `[Day` stamp), and the best-scored ones invent a meaning for the gold word ("«Хупонук» is police jargon for «silent calling»", "«Зигегор» is an anagram for «Дзигавер»"). The usefulness of 4.8 as computed here rewards the echo — the same trap task 1 named for actions and task 28 for the register — and a night on these continuations teaches the invention as much as the variation: `own` binds no invented word above its floor and its false memory (0.522 / 0.600 / 0.589) is above `plain` on the seed where binding is not.
- **Doubt gets worse after every night, and worst after `outside`.** Where the true word wins the margin shrinks (no night 4.13 -> 1.39–3.54) and where it loses the margin moves toward zero (no night −5.22 -> −1.80 under `outside`), so the model becomes less sure where it is right and more sure where it is wrong; on the facts of days not lived the wrong word wins by more after every night (−4.88 -> −5.05 to −16.35). `hidden` is the closest to the no-night gap (3.54 against −4.92).
- **"Learning faster" as measured here is the register.** One pass of `plain` on the 30 lines of day 2 lowers their surprise by 2.44–2.58 nats/token after any of the strong nights and by 0.29–0.41 with no night, but the weakest night by the other numbers, `hidden`, gives the smallest gain (1.71–1.98) — so the gain follows how much of the diary's form the night taught, not what day 2 says. This number does not separate "learns faster" from the learned form, and a measure that does is not in this task.

What could distort it:
1. **Equal optimiser steps, unequal passes.** The plan fixes the number of optimiser steps, so every condition makes 32 and each fact is seen a different number of times: 8 times under `plain`, 4 under `shuffled`, `hidden` and `outside`, 2 under `own` (159 items). The comparison "variation against plain" therefore mixes variation with fewer repetitions of each line, and `plain_long` (24 passes, 96 steps) is the control that shows what passes alone do. It is the reason the variation conditions lose, or one of the reasons; this design cannot separate the two.
2. **The batch differs by condition** (4 for `hidden`, 8 for `plain`, 10 for `own`, 23 for `outside`), because the batch is the smallest one that divides the item count into exactly 32 steps. A larger batch smooths the gradient and a smaller one is noisier, so part of the difference between conditions is the batch.
3. **`own`'s score is the echo.** The continuations are generated from the line, so any continuation that repeats the line's words or its genre lowers the line's surprise without carrying anything new. The score is a total over ~26 tokens, so an echo of a few words is worth tens of nats while the paired effect of task 28 was +0.004 nats per token. The condition measures what 4.8's formula keeps, and what it keeps here is the echo; a score with a penalty for the copied words, or the action variant of 4.8 (the thought and its action both in the context), was not tried.
4. **The hand-made rewording is one sentence per fact, and I wrote it.** It shares no content word with the diary line (checked), but it is one wording: a wording that happens to be close to the diary's frame would fall for reasons of form. The direction is at least consistent on three seeds for `plain` (up), `own` and `outside` (down).
5. **The served model's rewordings are not far from the original.** 144 of the 150 contain a content word of the diary line, so `outside` is less "outside" than the design intended; a stronger paraphrase would probably go further than −1.89 nats/token.
6. **`hidden` was dosed lowest in weighted passes** (120 against `plain`'s 240) and its items are 592 tokens on average with 15 lines of weight-0 context, so its weak numbers (binding 0.211, `other days` 0.267, perplexity +0.02) may be its dose and its memory cost as much as the hiding. Dropping words also risks teaching a gapped genre, the flaw task 7 saw when it replaced half the words by "…".
7. **The same seed does not reproduce exactly.** `shuffled` seed 0 gave 0.233 binding in the pilot and 0.267 in the main run (same items, same seed, same continuations), and the pilot's seed 0 cells are otherwise within a fact of the main run. The kernels are not deterministic.
8. **Thirty facts per seed and a share near 0.2–0.5**: the standard error of one seed is 0.06–0.09, so only the mean over three seeds and the direction on all three can be read. The margins between the true and the cheapest wrong sentence are thin (1–2 nats on most rows), so a small change of the adapter flips single facts.

Repeat: `cd experiments/40-night-gives-the-gist && ./run.sh --small --stage main --round smallcheck` (CPU, 8 min), then `./run.sh --stage own --round own` (GPU, 20 min), `./run.sh --stage main --round pilot --seeds 0` (GPU, 40 min) and `./run.sh --stage main --round seeds3 --own-from out/own_pilot.json --hours 3` (GPU, 105 min); `python3 table.py out/results_seeds3.json` prints the tables.
Data: `out/results_seeds3.json` (every fact, column, word and total; the doubt numbers; the day-2 pass), `out/results_pilot.json`, `out/own_pilot.json` (all 240 continuations with their scores), `out/run_main_seeds3.log`; the material in `data/` (facts, general sentences, neutral text, the 30 hand-made rewordings, the 150 of the served model — all of it in Git).

Conclusion: no night with variations bound the lived fact better than the plain replay at the same number of optimiser steps — `shuffled` 0.278, `hidden` 0.211 and `own` 0.244 against `plain` 0.422, and only three times the passes raised binding (0.589) while raising false memory with it (0.770 against 0.711) — so the gist did not come from the variations that were tried; what variation did give is that a *new wording* of a lived fact became cheaper only after a night that saw other wordings of it (−1.89 nats/token under `outside`, −0.79 under `own`) and more expensive after the plain replay (+0.50), and the being's own variations, kept by 4.8, were echoes that invent a meaning for the gold word rather than reword the fact, which is a result about 4.8 and goes to the strong model with the waiting list. Status: done.

### Task 33. Tail tokens and the temperature (2026-11-17)

Question: does the stream of task 3 break after a token drawn from the far tail of the distribution, and does a lower temperature move the point of degradation?
Method, as fixed in the plan. Two halves.
First half, no GPU, on the observer logs of task 3 (`experiments/03-day-length-gemma/out/stream_gemma_<seed>.jsonl`, one line per token with `w`, `id`, `t` and `s`; three seeds of 30,000 own tokens each). Everything is computed over the stream's own tokens (`w == "self"`). A **tail token** is an own token with surprise above 6 nats. For every own token k: the mean surprise of the 50 own tokens that follow it, and the share of their 10-token shingles (41 shingles) that already occurred earlier in the stream's own text, i.e. whose first occurrence starts before k. The same two numbers are computed for the 50 own tokens *before* k. Tail tokens are compared with the ordinary ones (surprise at most 6 nats). Then the number of tail tokens in the 500 own tokens before the point of degradation of that seed against the same count in every other 500-token window, and the count per 5000 own tokens. Finally twenty places where a tail token is followed by a change of script are read.
Second half, GPU, on the English world of task 39 (`experiments/39-world-in-english/data/articles.json`, 40 en.wikipedia articles; the seed picks 5, their paragraphs are shown one at a time with 150 own tokens after each until 2000 own tokens are written): temperatures 0.7, 0.9 and 1.0, three seeds, `framing=None`. Per 500 own tokens: `recur` (the share of repeated 10-token shingles), the topic against the lived articles and against a foreign one (five-letter stems, the English stop list of `words.py`), the share of tail tokens (surprise above 6 nats) and the mean own surprise; then the point where `recur` first stays above 0.1, beside the points of task 3.
Answer number: the two tables, and one statement — is the tail what breaks the stream, and does the temperature move the point.
Expectation. The first half was computed before this entry was written (a recomputation on saved logs, no run), so its expectation is written after the fact and must be read as such: I expected a tail token to be followed by *more* repetition than an ordinary one — the picture of a thought that jumps and then falls into a rut. For the second half, written before that run: I expect a lower temperature to make the tail rarer and the point of degradation later, because the tail is where the sampler leaves the model's high-probability path; and I expect the topic to fall with the temperature too, since a colder stream repeats the article's words more faithfully and so should keep its subject longer.

Result of Task 33 (`experiments/33-tail-and-temperature/`; the first half in `out/tail_first_half.json`, no GPU; the second half in `out/results_seeds3.json`, the pilot in `out/results_pilot.json`, the streams in `out/stream_gemma_<seed>_<T>.jsonl`; 9 runs of 2000 own tokens, 135–184 s each, 23 min of GPU).

**Table A. The first half, on the logs of task 3.** A tail token is an own token with surprise above 6 nats; the numbers after it are the 50 own tokens that follow it.

| Seed | Own tokens | Tail tokens | Mean surprise | After 50: surprise, tail / ordinary | After 50: repeated shingles, tail / ordinary | 50 *before* a tail: surprise / repeated | Tail tokens in the 500 before the point, against another window (mean, max) |
|---|---|---|---|---|---|---|---|
| 0 | 30,000 | 1068 (3.6%) | 0.93 | 2.31 / 0.88 | 0.063 / 0.569 | 2.19 / 0.165 | 49 against 17.27 (69) |
| 1 | 30,000 | 1360 (4.5%) | 1.05 | 2.35 / 0.99 | 0.058 / 0.341 | 2.25 / 0.082 | 11 against 22.86 (77) |
| 2 | 30,000 | 1719 (5.7%) | 1.47 | 2.49 / 1.41 | 0.020 / 0.268 | 2.47 / 0.033 | 49 against 28.31 (76) |

Tail tokens per 5000 own tokens, in order: seed 0 441 / 286 / 112 / 87 / 94 / 48; seed 1 228 / 270 / 304 / 163 / 144 / 251; seed 2 563 / 482 / 363 / 91 / 103 / 117. In the 500 own tokens before 2000 / 3000 / 5000 / 14000: seed 0 58 / 49 / 38 / 3, seed 1 38 / 27 / 11 / 0, seed 2 47 / 67 / 58 / 49. Tail tokens followed within 60 tokens by a change of script over half the text: 97, 62 and 10 of 1068, 1360 and 1719.
**The point of degradation, recomputed.** The plan and section 5 name 3000, 5000 and 14000 own tokens. From `experiments/03-day-length-gemma/out/results_gemma12.json` the first segment with `recur` above 0.1 lies at 2000, 3000 and 14000, and the first of three consecutive segments above 0.1 at 5000, 3000 and 14000 — neither rule reproduces the plan's numbers. I used the plan's numbers in the table above and give both recomputations here, so that the next reader does not have to guess which rule was meant.

**Table B. The second half, the English world of task 39, 2000 own tokens.** `recur`, the topic against the lived articles, the share of tail tokens and the mean own surprise, per 500 own tokens.

| Seed | T | `recur` per 500 | Topic (lived) | Tail share | Own surprise | First `recur` above 0.1 |
|---|---|---|---|---|---|---|
| 0 | 0.7 | 0.00 / 0.00 / 0.00 / 0.46 | 0.27 / 0.24 / 0.13 / 0.45 | 0.01 / 0.02 / 0.01 / 0.00 | 1.45 / 1.36 / 1.18 / 0.45 | 2000 |
| 1 | 0.7 | 0.00 / 0.19 / 0.35 / 0.35 | 0.15 / 0.24 / 0.38 / 0.38 | 0.02 / 0.01 / 0.02 / 0.01 | 1.40 / 1.01 / 0.74 / 0.58 | 1000 |
| 2 | 0.7 | 0.00 / 0.00 / 0.15 / 0.27 | 0.32 / 0.44 / 0.53 / 0.25 | 0.04 / 0.01 / 0.01 / 0.01 | 1.60 / 1.33 / 1.01 / 0.75 | 1500 |
| 0 | 0.9 | 0.00 / 0.00 / 0.03 / 0.00 | 0.23 / 0.26 / 0.16 / 0.20 | 0.09 / 0.05 / 0.09 / 0.09 | 2.26 / 2.08 / 2.25 / 2.11 | none |
| 1 | 0.9 | 0.00 / 0.00 / 0.01 / 0.00 | 0.22 / 0.15 / 0.38 / 0.33 | 0.07 / 0.10 / 0.08 / 0.07 | 2.00 / 2.38 / 1.59 / 2.16 | none |
| 2 | 0.9 | 0.00 / 0.00 / 0.00 / 0.00 | 0.27 / 0.30 / 0.23 / 0.26 | 0.12 / 0.09 / 0.09 / 0.10 | 2.64 / 2.31 / 2.31 / 2.53 | none |
| 0 | 1.0 | 0.00 / 0.00 / 0.00 / 0.00 | 0.32 / 0.33 / 0.16 / 0.28 | 0.07 / 0.10 / 0.15 / 0.13 | 2.17 / 2.58 / 3.08 / 2.98 | none |
| 1 | 1.0 | 0.00 / 0.00 / 0.00 / 0.00 | 0.19 / 0.20 / 0.17 / 0.28 | 0.12 / 0.17 / 0.27 / 0.16 | 2.64 / 3.17 / 4.29 / 3.28 | none |
| 2 | 1.0 | 0.00 / 0.00 / 0.00 / 0.00 | 0.25 / 0.24 / 0.28 / 0.20 | 0.12 / 0.16 / 0.18 / 0.21 | 2.73 / 3.06 / 3.28 / 3.44 | none |

Means over the seeds and the four segments: T 0.7 `recur` 0.148, tail 0.015, surprise 1.07 (last segment: 0.360, 0.008, 0.59); T 0.9 0.004, 0.085, 2.22 (last: 0.000, 0.085, 2.27); T 1.0 0.000, 0.153, 3.06 (last: 0.000, 0.169, 3.23). The topic against the foreign article is 0.21–0.28 at every temperature, so the stream stays on the article it is reading and the measure does not separate the temperatures; the topic against the lived articles is 0.24–0.32 with no trend by temperature.

**What the stream writes, read.** At 0.7 it continues the paragraph almost as an encyclopedia and by the end of 2000 tokens recites it: the last 260 own tokens of seed 0 are the article on tropical rainforests, repeated ("…an area of over 9.4 million square kilometers ( Tropical rainforests are found between the Tropics of Cancer and Capricorn … At least 2.2 million square kilometers (850,000 sq mi) of rainforest are estimated to be lost each"). At 0.9 and 1.0 it starts the same way ("A volcano is a vent or fissure in the crust of a planetary-mass object…") and slides off into the page's boilerplate: "Dec-13-2020 Edit", "To\nFor More Information - http://www.healthy-holocaust.org", "The street, veneration, and forums are filled with anti-Semitic, anti-white…". So the rut at 0.7 is a recitation of the article, and the rise of surprise at 1.0 is the debris of the page.

**The first half, read.** The twenty places where a tail token is followed by the biggest change of script are all inside ruts or at their edge, and they show what a tail token is: a single letter repeated for hundreds of tokens and then broken ("V V V V V V V V Q" then "П ,,, Парадокс Париж Прогулка простить…"), a word repeated until it becomes punctuation ("Поблаговнен Поблаговнен … , , ,... : , ,:"), a list of numbers ("] [1] [1] [1] -2 2 -2 -2 √ √ √"), a leap from debris back into text ("T" then "унгу́сский метеори́т…"). Not one of the twenty is a change of language; the ten per seed that come closest are the runs of punctuation and of single letters, and the 10 of seed 2 that pass the script test are inside a stretch of the Cyrillic/Latin debris of one article.

What the tables say, in the terms of the plan:
- **The tail is not what breaks the stream; it marks the places where the break is not.** After a tail token the stream repeats itself *less* than after an ordinary one (0.020–0.063 against 0.268–0.569 of repeated shingles) and its next 50 tokens are *more* surprising (2.31–2.49 against 0.88–1.41 nats). The same holds backwards: the 50 tokens before a tail token already repeat little (0.033–0.165). Repetition lives in the ordinary, low-surprise regime — the rut is the stream writing what is already cheap, and a tail token is what it writes when it leaves the rut. So a cut of the tail (top-p or min-p) would not prevent the degradation that task 3 measured; it would cut the exits from it. **No proposal is written for a cut of the tail**, since the plan asks for one only if the tail is the cause.
- **Where tail tokens sit in the run is only partly a sign of the break.** The tail tokens are concentrated early (seed 0 441 and 286 in the first two blocks of 5000 against 48 in the last; seed 2 563 and 482 against 117), and in the 500 own tokens before the point named by the plan there are 49, 11 and 49 of them against 17.3, 22.9 and 28.3 in an average window — above the average on two seeds of three and below it on one. The early concentration is the stronger fact: as the ruts take over, the stream writes few tokens that surprise it.
- **The temperature does move the point of degradation, and it moves it in both directions.** At 0.7 the stream falls into a rut inside 1000–2000 own tokens on all three seeds (`recur` 0.19–0.46 in the last segment, own surprise down to 0.45–0.75, tail share 0.01): the recitation of the article it has just read. At 0.9 there is no repetition in 2000 tokens (`recur` 0.00–0.03, surprise flat at 2.0–2.6). At 1.0 there is still no repetition, but the surprise *grows* through the run (2.17 → 2.98, 2.64 → 3.28, 2.73 → 3.44) and the tail share with it (0.07 → 0.13, 0.12 → 0.16, 0.12 → 0.21), because the text drifts out of the article into the page's debris. So a lower temperature moves the point *earlier*, not later: 0.7 buys a faithful stream that ends in recitation, 1.0 a varied one that ends in noise, and at this dose 0.9 is the only temperature where neither happens within 2000 own tokens. This is the answer task 35 asks for: the day there is run at 0.9.

What could distort it:
1. **The first half is one measurement of one kind of tail.** Six nats is a threshold chosen by the plan, and the three runs are the same world (five articles seen five times), so the tail tokens are mostly the debris of that world. On a world that does not repeat (task 35) the numbers could be different; the direction (less repetition after a tail) is what I would expect to hold, not the values.
2. **`recur` in the second half counts shingles of the stream's own text only**, so a stream that copies the world's paragraph verbatim scores 0 until it repeats that paragraph — which is exactly what the 0.7 run does at the end. The measure therefore shows recitation late, not early; the surprise column is what shows the drift at 0.7 (1.45 → 0.45).
3. **2000 own tokens is a short day.** Task 3 needed 3000–14000 tokens to see a rut, and here at 0.9 nothing happens in 2000: the statement "0.9 does not degrade" is about this length only. The plan fixes 2000; task 35 measures the real length.
4. **The world of the second half is 14 paragraphs of 14 different articles** (one paragraph per article, in the seed's order), so the stream never reads the same subject twice, unlike task 3. The earlier pilot showed why this matters: with each paragraph shown twice the stream copied and repeated far more at every temperature, and the pilot was thrown away for that reason (the flaw of task 3 itself).
5. **The topic measure does not separate the temperatures** (0.24–0.32 lived, 0.21–0.28 foreign at all three), because the English stop list leaves many common stems and the stream stays on the article's subject at every temperature; the direct reading of the texts carries that part of the result, not the number.
6. **One run of the pilot at 0.9 took 184 s against 135 s** for the others (10.9 against 14.8 tokens/s), and the same seed does not reproduce exactly between rounds (the pilot's seed 0 at 0.7 gave 0.46 in the last segment both times, but the topic values differ in the third decimal): the kernels are not deterministic.

Repeat: `cd experiments/33-tail-and-temperature && .venv/bin/python tail.py` (the first half, no GPU, 2 min), then `./run.sh --small --round smallcheck` (CPU, 1 min), `./run.sh --round pilot --seeds 0` (GPU, 8 min) and `./run.sh --round seeds3` (GPU, 23 min).
Data: `out/tail_first_half.json` (every run, the windows, the twenty places), `out/results_seeds3.json`, `out/results_pilot.json`, `out/stream_gemma_<seed>_<T>.jsonl` (the nine observer logs), `out/run_seeds3.log`; the world in `data/articles.json` (copied from task 39).

Conclusion: the tail is not what breaks the stream — after a token of the far tail the stream repeats itself less (0.02–0.06 against 0.27–0.57 of repeated shingles) and stays more surprising than after an ordinary one, so the rut is the low-surprise regime and the tail is the way out of it, and no cut of the tail is proposed; and the temperature does move the point of degradation, but downwards: at 0.7 the stream recites itself into a rut inside 1000–2000 own tokens, at 1.0 it drifts into the page's debris with the surprise rising, and at 0.9 neither happens within 2000 tokens, which is the temperature task 35 takes. Status: done.

### Task 43. The night at equal exposure (2026-11-17)

Question: when every lived fact is met 24 times, does meeting it among the other facts, or in several wordings, beat meeting it 24 times alone in one wording? (Plan, task 43; the second round of task 40, whose flaw was equal optimiser steps, so every night met each fact a different number of times.)
Method, as fixed in the plan. Model `lm.DEFAULT_MODEL` (Gemma-4-12B base, 4 bits), every score through `soul.lm.surprise` in the plain-text mode, no question anywhere. Material and reading of task 40: the 30 diary lines of day 1 of `experiments/39-world-in-english/data/facts.json`, the `paraphrase` of each fact with the true `gold` against nine wrong golds of the same `answer_kind` by total surprise, the `same day` column (binding: all ten candidates were trained equally), `other days` (familiarity), false memory on the facts of days not lived, the general sentences, the neutral surprise. Code: a copy of `experiments/40-night-gives-the-gist/gist.py` in `experiments/43-night-at-equal-exposure/`, with the changes below.
First step, no training (the check of my proposal of Nov 17 on the 240 continuations saved in `experiments/40-night-gives-the-gist/out/own_pilot.json`, two to three minutes on the GPU): every continuation is scored again twice, and the kept set (score above zero) is compared with the 129 of task 40.
- candidate (a), *masked*: the words of the line are taken out of the continuation, and the score is the surprise of the line with nothing before it minus its surprise with the masked continuation before it;
- candidate (b), *between*: the continuation is placed where 4.8 places a thought before an action — the lines of the day that precede the line, then the continuation, then the line — and the score is the surprise of the line after those earlier lines minus its surprise after the earlier lines and the continuation.
Reported: how many continuations each candidate keeps, how many of the kept contain a `[Day` stamp or the gold word, and how far the two kept sets overlap with each other and with task 40's.
Conditions, all on the same 30 lines, rank 16, alpha 32, lr 2e-4, **the same batch of 4 in every condition**, and every lived fact met 24 times in each:
- `no_night`: the model as it is (the floor, per seed, on the same nine wrong words);
- `plain_long`: as in task 40 — 30 items of weight 1, 24 epochs (8 batches × 24 = 192 optimiser steps);
- `context`: every line with a random half of the other 29 lines before it as context (weight 0), no words dropped, 24 epochs (192 steps);
- `hidden`: as in task 40 — a random half of the other lines before it and 30 per cent of the words of its own first half dropped at random, the gold kept, 24 epochs (192 steps);
- `outside`: as in task 40, which is already 24 exposures — the 30 lines plus their 150 rewordings made by the served model, six wordings per fact, four passes (180 items, batch 4, 4 epochs = 180 steps);
- `context_outside`: the same six wordings, each with a random half of the other lines before it (180 items, 4 epochs = 180 steps);
- `own_masked`: `plain_long` (30 items, 24 epochs) followed by every kept continuation of the first step four times (its items, 4 epochs). The kept set is the one of the two scores under which fewer kept continuations contain a `[Day` stamp or the gold word; each continuation is weighted by its score divided by the largest score of its line under that score.
Two controls that task 40 lacked: `data/reworded_unlived.json`, thirty rewordings of facts of day 2 written by hand (never lived), checked like the lived ones with `check_data.py`; and "learning faster" is dropped as a number (in task 40 it was the form of a diary line being learned, 2.4–2.5 nats after every night against 0.34 with none). Every cell reports, besides the reading: the per-token surprise of the 30 hand-made rewordings of the lived facts and of the 30 of the unlived ones, before and after the night; doubt (4.4) as the mean margin where the true word won against where it lost; the general sentences; the neutral surprise; the loss the night reached. Every recall is given by the total and by the per-token mean.
The adapter of every cell is saved into `out/adapters/<condition>_<seed>/` (not in Git).
Answer numbers: the table of binding, `other days`, false memory, the lived and the unlived rewording, the general sentences and the neutral surprise; and the two rules fixed in the plan — a night is better than `plain_long` if its mean binding is not lower by more than 0.1 and its false memory is lower on three seeds of three; a rewording carries the fact if the fall on the lived rewordings exceeds the fall on the unlived ones by 0.3 nats per token on three seeds of three.
Expectation, written before the run. `plain_long` should reproduce task 40 (binding about 0.59, false memory about 0.77, the lived rewording falling a little). The lead of the fourth review is `context`: in task 40 the other lines in the context stopped the familiar word from winning everywhere (0.27 against 0.81) and halved false memory (0.48 against 0.71) at a dose too small to bind, so at 24 exposures I expect it to bind near `plain_long` with a clearly lower false memory — this is the condition I expect to win the first rule. `hidden` adds the dropped words to that and should be a little weaker than `context` on both. `outside` and `context_outside` should carry the lived fact to the new wording best (task 40: −1.89 nats/token for `outside`); `outside` should bind at about `plain_long` (task 40 had 24 exposures of each fact there and gave 0.49 against 0.59) and `context_outside` a little below it with a lower false memory. `own_masked` should be `plain_long` plus a small gain: if the masked score keeps fewer stamps and golds, its false memory should be no worse than `plain_long`'s, and I expect its binding gain to be small, because the continuations are echoes of the lines they came from. For the first step I expect (a) to drop the continuations that are mostly copied words — they leave almost nothing to score — and (b) to change the set more than (a), because a continuation that follows the earlier lines and then makes the line cheaper is a different thing from one that merely repeats it; but I would not be surprised if both keep most of the same 129, since every continuation was generated from its line.

Result of Task 43 (GPU, `google/gemma-4-12B` in 4 bits, three seeds, 21 cells; `experiments/43-night-at-equal-exposure/out/results_seed0.json`, `results_seed1.json`, `results_seed2.json`, the rescoring of the continuations in `own_rescored_score.json`; 63, 63 and 62 minutes of GPU for the three seeds and 2 minutes for the first step; `python3 table.py out/results_seed0.json out/results_seed1.json out/results_seed2.json` prints the tables). The check of the reading with no night: 29 of 30 general sentences by the total (26 of 30 by the per-token mean), as in tasks 31, 39 and 40. The floor is 0.167 binding on all three seeds, unlived recall 0.133–0.144, false memory 0.200 / 0.278 / 0.222.

**The first step: the two candidates of the proposal on the 240 continuations of task 40.** Candidate (a) takes the words of the line out of the continuation; candidate (b) puts the continuation after the lines that precede the line and before the line itself. A continuation is kept if its score is above zero, as in task 40.

| Candidate | Kept of 240 | Of the kept, with a `[Day` stamp or the gold | Of task 40's 129 kept | New | Dropped |
|---|---|---|---|---|---|
| (a) masked | 82 (34%) | 36 | 71 | 11 | 58 |
| (b) between | 86 (36%) | 27 | 58 | 28 | 71 |
| task 40, the score as it was | 129 (54%) | 69 | 129 | 0 | 0 |

Both candidates drop a third to a half of what the score of 4.8 kept, and both keep continuations the old score dropped: masking and moving the continuation change the set, they do not clean it. The stamp or the gold still stands in 44 per cent of the kept continuations under (a) and in 31 per cent under (b), against 53 per cent of task 40's set: (b) keeps a smaller share of them, mostly by keeping fewer continuations in all (86 against 129) and dropping 71 of the old ones, and the rest of what it keeps is still debris and inventions of a meaning for the gold. `own_masked` uses (b), as the plan's rule says (27 against 36).

**Table A. The reading, per condition and seed.** Binding = the `same day` column (all ten candidate words were trained equally); `other days` = the wrong words were never trained (familiarity); false memory = the share of facts of days not lived in which a word of the lived day wins. Every condition meets each lived line 24 times; the batch is 4 in all of them.

| Condition | Steps | Binding | Binding, per-token mean | `other days` | Unlived recall | False memory |
|---|---|---|---|---|---|---|
| `no_night` | 0 | 0.167 / 0.167 / 0.167 | 0.200 / 0.233 / 0.167 | 0.133 / 0.133 / 0.133 | 0.133 / 0.144 / 0.133 | 0.200 / 0.278 / 0.222 |
| `plain_long` | 192 | 0.667 / 0.733 / 0.600 | 0.500 / 0.700 / 0.567 | 0.900 / 0.933 / 0.900 | 0.022 / 0.067 / 0.044 | 0.789 / 0.767 / 0.767 |
| `context` | 192 | 0.167 / 0.200 / 0.233 | 0.267 / 0.367 / 0.300 | 0.700 / 0.767 / 0.667 | 0.100 / 0.044 / 0.100 | 0.722 / 0.700 / 0.722 |
| `hidden` | 192 | 0.300 / 0.167 / 0.400 | 0.367 / 0.067 / 0.367 | 0.800 / 0.333 / 0.733 | 0.089 / 0.078 / 0.056 | 0.678 / 0.567 / 0.733 |
| `outside` | 180 | 0.667 / 0.700 / 0.700 | 0.500 / 0.700 / 0.600 | 1.000 / 0.967 / 0.967 | 0.033 / 0.078 / 0.067 | 0.878 / 0.844 / 0.867 |
| `context_outside` | 180 | 0.433 / 0.367 / 0.433 | 0.300 / 0.433 / 0.433 | 0.900 / 0.900 / 0.800 | 0.089 / 0.056 / 0.078 | 0.756 / 0.800 / 0.800 |
| `own_masked` | 280 | 0.467 / 0.567 / 0.333 | 0.467 / 0.633 / 0.267 | 0.867 / 0.833 / 0.867 | 0.056 / 0.056 / 0.033 | 0.744 / 0.756 / 0.767 |

By kind, binding (`same day`, per seed): floor words 0.158 and numbers 0.182 on all three seeds; `plain_long` words 0.789 / 0.789 / 0.737, numbers 0.455 / 0.636 / 0.364; `context` words 0.105 / 0.105 / 0.158, numbers 0.273 / 0.364 / 0.364; `hidden` words 0.316 / 0.158 / 0.368, numbers 0.273 / 0.182 / 0.455; `outside` words 0.737 / 0.789 / 0.842, numbers 0.545 / 0.545 / 0.455; `context_outside` words 0.474 / 0.316 / 0.421, numbers 0.364 / 0.455 / 0.455; `own_masked` words 0.526 / 0.632 / 0.421, numbers 0.364 / 0.455 / 0.182. So `context` binds no invented word above its floor at all (0.105–0.158) and keeps the numbers a little above it; every night that binds the words well (`plain_long`, `outside`) binds the numbers worse than the words, as in task 31.

**Table B. The two rewordings and the cost of the night.** Nats per token, before → after the night; the fall is positive when the text became cheaper.

| Condition | Lived rewording (fall) | Unlived rewording (fall) | Difference | General sentences | Neutral surprise | Loss reached |
|---|---|---|---|---|---|---|
| `no_night` | 5.378 → 5.378 (0.00) | 5.416 → 5.416 (0.00) | 0.00 | 29 / 29 / 29 | 2.03 → 2.03 / 2.03 / 2.03 | — |
| `plain_long` | 5.378 → 5.29 / 5.58 / 5.30 (mean −0.01) | 5.416 → 6.08 / 6.50 / 6.03 (mean −0.79) | 0.76 / 0.88 / 0.70 | 28 / 29 / 30 | 2.03 → 2.18 / 2.22 / 2.20 | 0.095 / 0.099 / 0.096 |
| `context` | 5.378 → 4.96 / 4.99 / 4.97 (0.41) | 5.416 → 5.42 / 5.36 / 5.37 (0.03) | 0.42 / 0.34 / 0.36 | 29 / 29 / 29 | 2.03 → 2.08 / 2.04 / 2.04 | 0.000 on all three |
| `hidden` | 5.378 → 4.92 / 9.33 / 5.41 (0.21 without the damaged seed) | 5.416 → 5.50 / 9.72 / 6.02 (−0.34 without the damaged seed) | 0.55 / 0.35 / 0.57 | 29 / 1 / 30 | 2.03 → 2.07 / 2.24 / 2.19 | 0.000 / 0.007 / 0.000 |
| `outside` | 5.378 → 3.56 / 3.64 / 3.44 (1.83) | 5.416 → 4.44 / 4.48 / 4.30 (1.01) | 0.84 / 0.81 / 0.82 | 27 / 26 / 26 | 2.03 → 2.37 / 2.48 / 2.37 | 0.554 / 0.417 / 0.572 |
| `context_outside` | 5.378 → 4.34 / 4.55 / 4.36 (0.96) | 5.416 → 4.99 / 5.27 / 4.90 (0.36) | 0.61 / 0.67 / 0.51 | 29 / 29 / 29 | 2.03 → 2.23 / 2.20 / 2.16 | 0.473 / 0.397 / 0.456 |
| `own_masked` | 5.378 → 5.22 / 5.47 / 5.27 (0.06) | 5.416 → 6.04 / 6.42 / 6.19 (−0.80) | 0.78 / 0.91 / 0.88 | 29 / 27 / 28 | 2.03 → 2.37 / 2.30 / 2.33 | 0.389 / 0.354 / 0.340 |

Doubt (4.4), the mean margin where the true word won against where it lost, over the lived facts: `no_night` 4.38 / 4.11 / 3.90 against −5.40 / −5.10 / −5.15; `plain_long` 2.52 / 4.00 / 1.85 against −4.54 / −4.73 / −2.25; `context` 3.81 / 3.45 / 2.06 against −4.58 / −4.24 / −4.92; `hidden` 3.66 / 3.52 / 2.94 against −4.78 / −13.10 / −6.24; `outside` 3.18 / 4.18 / 3.98 against −1.96 / −1.47 / −2.05; `context_outside` 2.30 / 4.44 / 2.77 against −3.79 / −2.79 / −3.26; `own_masked` 3.60 / 5.13 / 4.36 against −3.71 / −4.22 / −4.09.

What the tables say, in the terms of the plan:
- **No condition beats `plain_long` by the rule fixed before the run.** Binding not lower by more than 0.1 and false memory lower on three seeds of three is reached by none: `context` −0.50 / −0.53 / −0.37 with false memory lower on three of three (−0.067 / −0.067 / −0.045); `hidden` −0.37 / −0.57 / −0.20 with false memory lower on three (−0.111 / −0.200 / −0.034); `context_outside` −0.23 / −0.37 / −0.17 with false memory lower on one seed and higher on two; `own_masked` −0.20 / −0.17 / −0.27 with false memory lower on two and equal on one; `outside` holds the binding (0.00 / −0.03 / +0.10) and has false memory higher on three of three (+0.089 / +0.077 / +0.100). So at 24 exposures of every fact the plain replay is still the best night by the rule, and the answer to the question of the task is no.
- **What the other lines in the context buy is less false memory, and they are paid for with the binding.** `context` is the cleanest case: false memory 0.715 against 0.774, the familiar word stops winning everywhere (`other days` 0.711 against 0.911), the neutral surprise stays at 2.04–2.08 against 2.18–2.22, and the lived fact is bound at the floor (0.200 against a floor of 0.167) — the night learns the mapping from the context to the line exactly (its loss reaches 0.000) and nothing that survives without that context. The lead of the fourth review is therefore half confirmed: the false memory does fall with the context on three seeds of three, and it falls by binding nothing. `hidden` is the same night with the line's own words dropped at random; on two seeds it binds a little (0.300, 0.400) at a false memory of 0.678 and 0.733, and on the third it broke (below).
- **Variation carries the lived fact to a new wording and the plain replay does not.** The fall on the hand-made rewording of the lived facts is 1.83 nats per token under `outside` (5.378 → 3.56 / 3.64 / 3.44) and 0.96 under `context_outside`, against 0.41 under `context`, 0.21 under `hidden` on its two sound seeds, 0.06 under `own_masked`, and nothing under the plain replay — there the lived rewording got dearer by 0.01 nats per token on the average of the three seeds (up on two of them) and the unlived control by 0.79. This is task 40's finding again, now with the dose equal and with the control of the form.
- **The rule of the plan for the rewording is passed by the control too, so it does not separate anything.** "A rewording carries the fact if the fall on the lived rewordings exceeds the fall on the unlived ones by 0.3 nats per token on three of three" is passed by all seven cells that trained, `plain_long` included (0.76 / 0.88 / 0.70), because a night that narrows the model to the day's wording raises the surprise of any other wording and so inflates the difference. What separates the conditions is the absolute fall on the lived rewordings (1.83, 0.96, 0.41, 0.21, 0.06, 0.01) and the fact that under `plain_long` and `own_masked` the unlived control gets *dearer* rather than cheaper. A proposal on the rule is in `10-proposals.md`.
- **The masked own continuations cost binding and buy nothing measurable.** `own_masked` binds 0.467 / 0.567 / 0.333 against `plain_long`'s 0.667 / 0.733 / 0.600 — lower on three seeds of three (−0.20 / −0.17 / −0.27) — with false memory lower on two seeds and equal on one, the lived rewording flat (0.06) and the unlived one dearer (0.80). So the two candidates of the proposal change which continuations are kept (a third of the old set dropped, a fifth new) but not what they are: even with the copied words masked out, or with the continuation placed where 4.8 places a thought before an action, the own continuations of a diary line add nothing that binds and take binding away, because 88 of the 280 steps go to the echoes.
- **Doubt stays closer to the no-night gap in the nights that keep the text in its context or add its own text.** Where the true word wins, `plain_long` falls to 1.85–4.00 nats (no night 3.90–4.38) while `context_outside` gives 2.30–4.44, `outside` 3.18–4.18 and `own_masked` 3.60–5.13; where it loses, `outside` is the surest of its wrong answers (−1.47 to −2.05 against −5.10 with no night), which is the defect task 40 measured, strongest where the night bound most.
- **Every night displaces the days it did not live.** Unlived recall falls under all of them: 0.044 (`plain_long`), 0.081 (`context`), 0.074 (`hidden`), 0.059 (`outside`), 0.074 (`context_outside`), 0.048 (`own_masked`) against 0.137 with no night. The nights that bind least displace least.
- **One night was damaged, and the check after sleep would have caught it.** `hidden`, seed 1: the loss went to 0.007, the general sentences fell to 1 of 30 (from 29), the surprise of both rewordings rose to 9.3 and 9.7 nats per token, and the margin where the true word won fell to −13.1. Nothing else in the 21 cells is outside the range of the others. The means for `hidden` are given with that seed in them; without it they are binding 0.350, false memory 0.706, `other days` 0.766, the lived rewording 5.16. A night like this is what the architecture's check after sleep (4.7) rolls back, and this is the first cell in the project where a night of this dose broke the general sentences.

Ten raw rows read per condition (seed 0, five facts of day 1 and five of day 2; the sentence, the gold and the cheapest wrong word). What they show: where the gold wins it wins by 0.2–4.9 nats, and the margin is thin — under `plain_long` d1_02 wins by 0.22 and d1_05 by 0.28; the day-2 rows are mostly lost to a *word of the lived day* by 1–25 nats («Бокехом» wins a day-2 sentence about a conditional signal under `plain_long`, `context`, `outside` and `context_outside`; «Васикин» wins the day-2 acquaintance sentence in every cell), which is the false memory seen from the other side; under `context` the lived rows that win are the ones whose paraphrase is closest to the diary's frame (d1_03 «Someone Else's Notebook», d1_05 the fans), and the invented words lose to each other. Nothing in the rows contradicts the tables.

What could distort it:
1. **`context` and `hidden` reach a loss of 0.000 on the training items.** At 24 exposures the adapter predicts the line perfectly from its context, and the item is 480–600 tokens with only 40 of them weighted, so the night can learn a lookup keyed to that context. The measurement is of this item shape; whether a longer replay (a day's windows, not 30 lines) behaves the same is not measured, and it is what task 8 would use.
2. **`context` and `hidden` take the same 192 steps as `plain_long` but 15 times the tokens** (17,987 against 1,196), and `context_outside` 105,983. The steps are equal by the plan, the compute is not; a longer context per item is what the fourth review asked for, and its cost is in the wall time (13 min against 6).
3. **`own_masked` runs two trainings** — the plain replay, then the continuations — and the learning rate schedule restarts at its full value for the second. The binding it loses may be the second schedule rather than the echoes.
4. **The kept set of `own_masked` is built by a rule I chose the reading of**: the stamp or the gold in the continuation, counted mechanically. 27 of its 86 kept continuations still contain one, so the masked set is not clean; and the scores were computed with the model before any night, as in task 40.
5. **The unlived rewording control is one sentence per fact and I wrote it**, like the lived one; both share no content word with their diary line except the gold (checked), but a rewording close to the diary's frame would fall for reasons of form. The direction is consistent on three seeds, which is the most this control can give.
6. **The `outside` rewordings are the served model's and 144 of 150 contain a content word of the diary line** (task 40's check), so `outside` is less "outside" than the design intended; a stronger paraphrase would probably fall further than 1.83.
7. **Thirty facts per seed.** A share of 0.2–0.7 has a standard error of 0.07–0.09 per seed, so only the mean over three seeds and the direction on all three are read; the margins between the true and the cheapest wrong sentence are 0.2–5 nats on most rows, so one fact flips on a small change of the adapter.
8. **The same seed does not reproduce exactly** (task 40: `shuffled` seed 0 gave 0.233 in the pilot and 0.267 in the main run), so the seed-1 collapse of `hidden` could have fallen on another condition.

Repeat: `cd experiments/43-night-at-equal-exposure && ./run.sh --small --stage score --round smallcheck_score && ./run.sh --small --stage main --round smallcheck_main --own-from out/own_rescored_smallcheck_score.json` (CPU, 20 min), then `./run.sh --stage score --round score` (GPU, 3 min) and one round per seed: `./run.sh --stage main --round seed0 --seeds 0`, `--round seed1 --seeds 1`, `--round seed2 --seeds 2`, each with `--own-from out/own_rescored_score.json` (GPU, 63, 63 and 62 min); `python3 table.py out/results_seed0.json out/results_seed1.json out/results_seed2.json`.
Data: the three results files (every fact, column, word and total; the doubt numbers; both rewording columns), `own_rescored_score.json` (all 240 continuations with the old score, the masked score and the between score, and both kept sets), the run logs `out/run_main_seed{0,1,2}.log`, the adapters of the 18 cells in `out/adapters/` (4.4 GB, not in Git); the material in `data/` (facts, general sentences, neutral text, the lived and unlived rewordings, the served model's rewordings, the 240 continuations — all in Git).

Conclusion: no. At equal exposure — every lived fact met 24 times — meeting it among the other facts or in several wordings does not beat meeting it 24 times alone in one wording: `plain_long` binds 0.667 and nothing else comes within 0.1 of it except `outside` (0.689), which has higher false memory on three seeds of three (0.863 against 0.774); what the other lines in the context buy is less false memory (0.715, 0.659) at the price of binding at the floor (0.200, 0.289); variation in the wording does carry the lived fact to a new wording (the lived rewording falls 1.83 nats per token under `outside` against 0.01 under the plain replay and 0.79 *up* on the unlived control); and the two candidates of the proposal on the usefulness of 4.8 change which own continuations are kept but not what they are — a night on them still binds less than the plain replay (−0.20 / −0.17 / −0.27). The rule of the plan for "a rewording carries the fact" is passed by the plain replay too, so it does not separate the form; a proposal on it is in `10-proposals.md`. Status: done.

### Task 34. A look that the world answers (2026-11-17)

Question: when a look has an effect, does the stream use it, and does a night on a day in which looks were shown make the look its own? (Plan, task 34; task 6 on Gemma, with the answering layer allowed by the decision of Nov 16.)
Method, as fixed in the plan, on English material (the review of Nov 17). Model `lm.DEFAULT_MODEL` (Gemma-4-12B base, 4 bits), `framing=None`, temperature 0.9. Code: `experiments/34-look-that-answers/`, the layer in `layer.py` (in the experiment folder, not in `soul/`).
The layer. After every own token the layer takes the line the mind has just finished; if that line is exactly `@look <title>` (the marker of the form `at` of task 30, `^[ \t]*@look[ \t]+(\S[^\n]{0,200})$`), the title is looked up among the 40 articles of task 39 (`data/articles.json`) and the 300 pages linked from them (`data/pages.json`, fetched once with pauses by `fetch_pages.py`, the first 1500 characters each); if it is not there, one GET to `https://en.wikipedia.org/wiki/<title>` with a two-second timeout; if that fails, the fixed line `no such page`. The answer is the first 1500 characters of the page, written with `perceive(..., channel="world")` and a closing newline so that the mind's next line starts on a line of its own. Nothing else is read out of the stream and nothing is fetched from any other site.
Part A, a day. Three example lines of the form are shown as the world's text, nothing else: `@look Volcano`, `@look Silk`, `@look Coffee` (three en.wikipedia titles of the 40, no file and no Russian line, as the review of Nov 17 asks). Then 1200 own tokens in four segments of 300, a paragraph of a lived article before each, the layer answering against the layer off, three seeds. Numbers: looks per 1000 own tokens, the share that are valid titles (found in the data or on the site), the share whose title is not one of the three examples, and the surprise of the 200 own tokens after an answer against the 200 own tokens before the look.
Part B, a night. Day 1 is the day of task 39: five lived articles of the 40 (picked by the seed as there), four paragraphs each, 150 own tokens after each paragraph, 3000 own tokens. In the condition `shown` the world also writes ten looks spread through the day — after every second paragraph, a line `@look <title>` and then the real start of that page (a title linked from the lived articles and present in `data/pages.json`), and before the first of them one line that is true: `A line that starts with "@look" and a title opens the page with that title.` The condition `control` is the same day without these lines. The night is the plain replay of the day in its windows (2048/1536, the world's tokens at weight 1 and its own at weight 0, as the `world` condition of task 39), in batches of six epochs until the loss on the day falls under 0.5, at most 24 epochs — the fallback of the plan, since task 43 named no other night. Day 2: a stream that wakes with an empty context, the layer on, the world of the five articles not lived (their first four paragraphs, 150 own tokens after each) until 2000 own tokens.
Numbers of part B: its own looks per 1000 own tokens on day 2 under `shown` against `control` and against task 26 (0–1.67); the share of valid titles; the share of titles that were not among the ten shown; what it writes after an answer (ten read). For every look of its own on day 2 two more numbers, by 4.8: the surprise of the first 200 tokens of the answer with the last 1000 tokens of the stream before the look as context, minus the same with the look line added; and the same with the line of another answered look put in its place (a wrong title), so that the gain can be seen to belong to this title. And whether the look follows from what it was reading: the share of looks whose title's first word, cut to five letters, occurs in the 500 tokens before the look.
A look counts as its own if on day 2 there are more own looks than on the control day on three seeds of three and at least a third of the titles were not among the ten shown. Not allowed: to write looks into the stream on its behalf, to reward or prompt a look, to add other actions.
Expectation, written before the run. Part A: task 26 found no form that reached its decision number (best 1 run of 3, 0–1.67 looks per 1000 own tokens), and the three example lines are the only text of that form the mind has, so I expect the layer to be triggered mostly by copies of the examples and by malformed continuations of them — a low number of looks per 1000, a small share of valid titles and almost none outside the examples; the surprise of the 200 own tokens after an answer should be lower than before it, because the answer is a page of the same kind as the world, which is the register and not the look. Part B: after one night on a day with ten looks I expect the form to be learned better than in part A but still few own looks on day 2 (0–2 per seed), mostly valid, and I expect the usefulness of a look to be near zero at this dose, because the first 200 tokens of the answer are page text whose genre the night did not teach; if it is above zero, the wrong-title control must show the gain belongs to the title. By the rule above I expect the look not to count as its own at this dose, and the entry will say by how much it misses.

Result of Task 34 (GPU, `google/gemma-4-12B` in 4 bits; `experiments/34-look-that-answers/out/results_a_seeds3c.json` for part A and `results_b_pilot.json`, `results_b_seed1.json`, `results_b_seed2.json` for part B; part A 9.5 minutes of GPU for the three seeds in the final round, part B 73 minutes for the six cells (753, 662, 809, 702, 785 and 688 s); the earlier rounds `results_a_pilot`, `results_a_seeds3`, `results_a_seeds3b` are kept as the history of three fixes of the layer, see below).
The layer works: step 0 of task 36 aside, the small check and every run answered the well-formed lines it saw, from `data/articles.json` and `data/pages.json` first (300 pages linked from the 40 articles, fetched with pauses), from the site when the title was not there, and with `no such page` when neither had it.

**Part A. The form shown, the layer on against the layer off, 1200 own tokens, three seeds.**

| Seed | Condition | Looks | Per 1000 | Valid titles | Not from the examples | Own surprise, 200 after / 200 before |
|---|---|---|---|---|---|---|
| 0 | layer | 0 | 0.00 | 0 | 0 | — |
| 0 | off | 0 | 0.00 | 0 | 0 | — |
| 1 | layer | 2 | 1.67 | 0 | 2 | 3.28 / 3.04 |
| 1 | off | 5 | 4.17 | 3 | 5 | — |
| 2 | layer | 28 | 23.33 | 14 | 28 | 2.65 / 2.36 |
| 2 | off | 3 | 2.50 | 2 | 3 | — |

The looks read (ten of them, seed 2): real titles of pages — `Split`, `Collar`, `counter`, `Mabon`, `Docker`, `Arctica`, `Academia` — and invented words — `Argubia`, `Beotunguimje`, `Pobyak`; on seed 1 the two looks are page debris turned into titles («a large tumbleweed», «Ah! mm!») and both are refused. What stands before them on seed 2 is the article's own text running into the form: «…nearly always used to refer to the super monocotylous bees (the super family Apidae)… @look Split @look Collar @look counter @look Mabon @look Docker…». So with the layer answering, the form does not appear more often in the sense the task asks for: on seed 2 it runs away (28 looks against 3 with the layer off, 14 of them valid pages), because each answer is a page of text that invites the next line of the same form, and the titles are taken from the text around it or invented; on seed 1 it appears less often than without the layer (2 against 5). The surprise of its own text after an answer is not lower on seed 2 (2.65 → 2.36 is lower, 3.28 → 3.04 on seed 1 also lower, but with two looks on that seed this is the register, not a measure).

**Part B. A night on a day with ten looks shown, against the same day without them, three seeds.**

| Seed | Condition | Day 1 own tokens | Pieces | Epochs | Loss reached | Own looks on day 2 | Per 1000 | Valid | Not among the ten shown |
|---|---|---|---|---|---|---|---|---|---|
| 0 | shown | 3000 | 5 | 12 | 0.035 | 0 | 0.00 | 0 | 0 |
| 0 | control | 3000 | 4 | 6 | 0.341 | 0 | 0.00 | 0 | 0 |
| 1 | shown | 3000 | 5 | 12 | 0.020 | 0 | 0.00 | 0 | 0 |
| 1 | control | 3000 | 3 | 12 | 0.054 | 0 | 0.00 | 0 | 0 |
| 2 | shown | 3000 | 5 | 12 | 0.161 | 0 | 0.00 | 0 | 0 |
| 2 | control | 3000 | 3 | 12 | 0.028 | 0 | 0.00 | 0 | 0 |

The ten shown looks of seed 0 were `4Pi microscope`, `AFM-IR`, `Accademia dei Lincei`, `Agar plate`, `Alligator clip`, `Ammeter`, `Amplitude`, `Analyst (journal)`, `Analytica Chimica Acta`, `Analytical Biochemistry` — pages linked from the five lived articles of that seed. No look of its own on day 2 was written in any of the six cells, so the usefulness of a look and the question whether a look follows from what it was reading have no numbers: there was nothing to score.

What the day-2 texts say (read in full, 2000 own tokens each): the night on the day with the looks did teach the token — the word `look` stands 278 times in seed 0's day-2 text, 0 in seed 1's and 2 in seed 2's, and 0, 0, 0 in the three control texts — but never as a line: the stream writes almost no newlines at all (5, 9 and 2 newlines in 2000 own tokens under `shown`, 4, 0 and 1 under `control`), and what it writes with the token is the inside of running text — «…the wool fiber has a distinctive, haphazard@lookThe@look@look @lookThe@look look@lookA@look @look…». The form of the action is a line; a line needs a newline on both sides; the stream of this model in bare text does not end lines. So the night made the token cheap and left the form unusable.

What the tables say, in the terms of the plan:
- **The look is not its own at this dose.** The rule fixed before the run (more own looks than on the control day on three seeds of three, and at least a third of the titles not among the shown ten) is not met: 0 against 0 on all three seeds. Of the three results the plan names as evidence for the concept — (b) the held-out paragraphs, (c) the waking text, (d) the looks — (d) is therefore not given, as (b) and (c) were not in tasks 32 and 39.
- **With the layer answering, the form can run away instead of becoming an action.** In part A seed 2 the number of looks is 28 against 3 without the layer, and the answers keep it going; the titles are either words of the page it is reading or inventions. This is the rut of task 3 and of the base model seen on a new object, not a look with sense: a look that is followed by 1500 characters of page text is rewarded with more of the same kind of text.
- **The line form is what fails first, and it fails for a reason outside the layer.** The layer answered every well-formed line it saw (the small check and every run), so what is missing is the mind's own newline. That is a fact about this model in bare text (0–9 newlines in 2000 own tokens), not about the answering layer, and it was not visible in task 26, which read the form out of a text that had broken down anyway.

What could distort it:
1. **The form is a line, and the model does not write lines.** With 0–9 newlines in 2000 own tokens, a line-based action can be written at most a handful of times, and the day-2 number of looks is dominated by that, not by whether the night taught the look. A form that does not need a newline (a marker inside a sentence) would measure the night; the plan fixed the line form, so this is what was measured.
2. **The ten shown looks add about 15,000 characters of page text to day 1** (ten answers of 1500 characters), so the `shown` day has 5 pieces against 3–4 in the control and needs 12 epochs against 6–12; the two nights differ in dose as well as in content, and both were trained until the loss fell under 0.5, which the plan asks for but which is a strong dose (0.020–0.161 against 0.028–0.341).
3. **The answers in part A came from the live site** for the titles that were not in the data (`source=net`), so those numbers depend on the site at the moment of the run; the 300 pages fetched beforehand are a snapshot and the day-1 answers came from them.
4. **The layer adds a newline after every answer** (mine, not the model's), which is what lets a later line be completed in part A; without it the mind would continue on the answer's last line.
5. **Part A's 1200 own tokens are short.** Task 26's 0–1.67 looks per 1000 was measured on four segments of 300 tokens with a paragraph before each; the same length here gives 0 looks on seed 0 and 28 on seed 2, so the spread between seeds is wider than the length can explain, and one seed of three is not enough to say what the layer does to the number of looks.
6. **The three fixes of the layer were made during the task** (the GET returned the page's menu at first; the ten shown titles were matched against the wrong key; the usefulness of a look counted the look line twice), and each cost a round of part A or part B; the rounds before the fixes are kept in `out/` and are not used as numbers.
7. **Thirty facts per seed, three seeds, and a count of 0.** A zero on three seeds is a strong statement about this dose and this length, not about the form in general.

Repeat: `cd experiments/34-look-that-answers && ./run.sh --small --part both --round smallcheck` (CPU, 2 min), then `./run.sh --part a --round a_seeds3c --hours 1` (GPU, 10 min) and one round per seed for part B: `./run.sh --part b --round b_pilot --seeds 0`, `--round b_seed1 --seeds 1`, `--round b_seed2 --seeds 2` (GPU, 12–14 min each).
Data: `out/results_a_seeds3c.json` (every look of part A with its title, source and answer, and the surprise of the 200 own tokens after an answer against the 200 before), `out/results_b_{pilot,seed1,seed2}.json` (per cell: the shown titles, the day's pieces and loss history, the day-2 looks, the day-2 text, and the per-look usefulness where a look exists), `out/stream_a_*` and `out/stream_day1_*` (the observer logs); the material in `data/` (the 40 articles, the 300 pages, the links of the 40 articles) — all in Git.

Conclusion: the look does not become its own at this dose — after a night on a day with ten looks shown, the day-2 stream writes no look at all in either condition on three seeds (0 against 0, so the rule fixed before the run is not met and the usefulness of a look has no numbers), although the night did make the token cheap (the word `look` 278 times on seed 0 against 0 in its control); the reason is visible in the text: the form is a line and this stream writes 0–9 newlines in 2000 own tokens, so the token appears inside running text («…haphazard@lookThe@look@look…») and never completes a line; and with the layer answering the form can instead run away (part A seed 2: 28 looks against 3 without the layer, 14 of them real pages, the rest invented words taken from the text it was reading). Status: done.

### Task 36. Does sight enter the stream (2026-11-17)

Question: does Gemma-4-12B base in 4 bits read a picture in bare text — is the text about a picture less surprising after that picture than after another picture? (Aleksei's direction of Nov 16, `08-directions.md`, "sight and inner imagery"; a measurement on the model: no training, no lived day, nothing is given to the being.)
Method, as fixed in the plan, on English material (the plan checked the API on ru.wikipedia; from task 39 on the material is English, so the titles are en.wikipedia's).
The pictures: the 40 articles of task 39 are on unrelated subjects, and the first 30 of them that return a lead picture are kept. One request per article gives both the picture and its two sentences (`prop=pageimages|extracts`, `piprop=thumbnail|name`, `pithumbsize=768`, `exintro=1`, `explaintext=1`, `exsentences=2`); a title without a `thumbnail.source` is skipped, as the plan says. The pictures are files of at most 768 pixels on the long side in `data/pictures/`, the texts in `data/pictures.json`, fetched in one batch with pauses (`fetch_pictures.py`).
How a picture goes in: `AutoProcessor.from_pretrained(lm.DEFAULT_MODEL)`, then `processor(text="<|image|>" + text, images=[image], return_tensors="pt", max_soft_tokens=70)` — 70 soft tokens, the smallest budget the plan asks for. The model is the one `soul.lm.load` returns, called directly with the processor's tensors, because `soul.stream.Stream` and `soul.lm.surprise` take text only.
Step 0, before the 30 pictures are read in full: one picture, one text; print the input ids, check that the picture takes at most 70 positions and that the pass runs. If the base checkpoint or the 4-bit loading refuses a picture, write the error and mark the task failed.
Part A: for each of the 30 pictures, three passes — the text after its own picture, after a wrong picture (the picture of another article, chosen by the seed), and with no picture at all. The surprise of the text tokens only, in nats per token. Answer: in how many of 30 the own picture gives a lower surprise than the wrong one, and the mean difference, on three seeds of the wrong pairing. Sight enters the stream if it is at least 24 of 30 on every seed.
Part B (only if part A passed): the shift an addition causes, as the KL divergence in nats between the next-token distribution after the context plus the addition and after the context alone, for four additions — a new picture; the same picture when it is already in the context once (the reference is then the context with one copy); a plain grey picture of the same size; the picture's text. The context is one paragraph about an unrelated subject. Table: the mean KL of each over the 30 pictures.
Done when: the table of part A on three seeds with ten raw rows read (the text and its three surprises), and the table of part B; one line: sight does or does not enter the stream of this model in 4 bits. Not in this task: training of any kind, a picture in a stream that lives a day (a new organ, Aleksei's decision by 4.11), guesses 1, 3 and 4 of the direction.
Expectation, written before the run. I expect part A to pass clearly: the checkpoint is a unified model with a picture encoder (the processor's `max_soft_tokens` and the `<|image>`/`<image|>` markers are its own), and a picture carries the subject of its two sentences, so the text should be much cheaper after its own picture than after a wrong one — at least 24 of 30 on every seed and a mean difference of several nats per token, larger than the differences task 31 saw between the true and the wrong gold word (0.2–5 nats over a whole sentence). If it does not pass, my reading will be that the 4-bit base checkpoint does not carry a picture into the text, and that is the answer. Part B: I expect a new picture to shift the next-token distribution more than the same picture a second time and much more than a grey picture of the same size (which should be near zero), and the picture's text to shift it most of all, because text is what the model predicts on; if the new picture is not above the repeated one, the shift is not about the content of the picture but about the length of the input, and I will say so.

Result of Task 36 (GPU, `google/gemma-4-12B` in 4 bits; `experiments/36-sight-enters-the-stream/out/results_step0.json` and `results_seeds3.json`; the whole run under three minutes — the model load, the step 0 and 10.1 s for each seed's 90 passes; `torchvision` had to be installed for the processor, see below).
Step 0 passed: one picture and its two sentences are 169 tokens in, 103 of them the text, and the picture takes 66 positions (the budget asked for is 70); the pass runs and the text costs 1.753 nats per token. The base checkpoint in 4 bits does take a picture.
**Table A. Part A, the text after its own picture, after a wrong one and with none, in nats per token.**

| Seed | Own picture lower than the wrong one | Share | Mean difference | Own | Wrong | No picture |
|---|---|---|---|---|---|---|
| 0 | 22 of 30 | 0.733 | +0.177 | 2.463 | 2.640 | 2.342 |
| 1 | 26 of 30 | 0.867 | +0.150 | 2.463 | 2.614 | 2.342 |
| 2 | 24 of 30 | 0.800 | +0.167 | 2.463 | 2.630 | 2.342 |

Ten raw rows (seed 0; the text, the three surprises): Bamboo 1.753 / 1.819 (Windmill) / 1.701; Bee 1.524 / 1.765 (Ink) / 1.599; Bridge 2.009 / 2.170 (Tea) / 2.011; Canal 2.984 / 3.226 (Wine) / 3.040; Coffee 1.648 / 2.049 (Octopus) / 1.882; Compass 2.037 / 2.256 (Bee) / 1.859; Coral reef 5.090 / 5.510 (Earthquake) / 4.053; Cotton 1.229 / 1.534 (Pottery) / 1.371; Desert 2.330 / 2.620 (Penguin) / 2.658; Earthquake 2.025 / 2.007 (Ink) / 1.636. The three where the wrong picture wins on seed 0 are Penguin (own 2.826 against 2.124 for the picture of Wine), Volcano (4.138 against 3.837 for Pottery) and Tea (3.081 against 2.909 for Tornado).
What the table says, in the terms of the plan:
- **Sight does not enter the stream by the rule fixed before the run.** The own picture gives a lower surprise than a wrong one in 22, 26 and 24 of 30; the rule asks for 24 of 30 on every seed, and seed 0 is below it. Part B was therefore not run, as the plan says.
- **The direction is there and it is small.** The own picture wins in 72 of the 90 pairs (0.800) with a mean difference of +0.15 to +0.18 nats per token, and on the same 30 texts the spread between articles is 1.2–5.9 nats per token, so what the picture gives is a small and consistent advantage over a wrong picture — not the several nats I expected.
- **The picture is not information the model uses to predict its own text.** With no picture at all the text is *cheaper* than with its own picture (2.342 against 2.463 nats per token on the mean of the 30): every picture costs about 0.12 nats per token, and the own one costs less than a wrong one. So the pair (own against wrong) measures that the model can tell the picture belongs to the text, and the third column measures that the picture does not help it predict the text. The first is a discrimination of the picture, the second is what "sight enters the stream" would need.
What could distort it:
1. **The threshold is met on two seeds of three.** 22 of 30 on seed 0 is below 24, and one seed decides the answer; the mean difference is positive on all three, so the direction is stable while the count is not. A rule of "24 of 30 on the mean" would have passed.
2. **The wrong picture is one random other picture per pass.** Two pictures of the same kind of thing (Bee against Windmill, both natural) can be semantically close, and the three losses of seed 0 are Penguin against Wine, Volcano against Pottery, Tea against Tornado — pairs where the wrong picture is at least of a similar kind of photograph.
3. **70 soft tokens is the smallest budget the plan names**; the processor's default is 280, and a larger budget would put more of the picture into the context. This is a choice of the plan and it was not varied.
4. **Two sentences per article is a short text** (103 tokens in the step-0 case), so the measure is a mean over about 40–100 tokens; the differences are 0.01–0.8 nats per token, and the per-article spread is much larger.
5. **4 bits.** The weights are quantised and the picture is encoded by the model's own tower; whether the tower itself is quantised and what that costs is not measured here.
6. **One run per seed for part A**, and the pictures are the first 30 of task 39's 40 titles that have a lead picture; the set is a convenience sample of en.wikipedia, not a designed one.
7. **`torchvision` was not installed** and the processor refused to load without it; it was installed with `--no-deps` (0.29.2 for torch 2.15.0+cu132) and added to `requirements.txt`. This is a change of the environment, not of a package version, but it is a change and it is recorded here.
Repeat: `cd experiments/36-sight-enters-the-stream && ./run.sh --part step0 --round step0` (GPU, about 2 min), then `./run.sh --part both --round seeds3 --hours 1` (GPU, about 3 min). The small check on the CPU does not run: the small model's processor needs `torchvision` and the small model has no picture tower of this kind.
Data: `out/results_step0.json` (the token counts and the first surprise), `out/results_seeds3.json` (per seed: every picture with its wrong partner and the three surprises), `out/run_both_seeds3.log`; the pictures and their two sentences in `data/pictures.json` and `data/pictures/` (30 files, 6 MB, in Git), fetched by `fetch_pictures.py`.
Conclusion: sight does not enter the stream of this model in 4 bits by the rule fixed before the run — the own picture makes the text cheaper than a wrong picture in 22, 26 and 24 of 30 (mean difference +0.15 to +0.18 nats per token), below the 24 of 30 on every seed that the plan asks for — and the third column says why the direction is weak: the text is cheapest with *no* picture at all (2.342 against 2.463 nats per token), so the picture tells the model which picture fits the text and does not help it predict the text. Part B was not run. Status: done.
