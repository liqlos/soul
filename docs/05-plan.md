# Plan

Part of the soul project log. Table of contents: [NOTES.md](../NOTES.md). Section numbers run continuously across the files.

## 7. Plan

Version 2026-11-15. Written so that simpler models can continue it. Tasks are numbered consecutively; stages are headings.

General rules: one task, one question answered by a number; on the model chosen by task 25, Gemma-4-12B base in 4 bits (`lm.DEFAULT_MODEL`, decided by Aleksei on 2026-11-15; do not change it), through transformers
(`.venv`, `export HF_HOME=$PWD/.hf`; before working on the GPU run `bin/gpu.sh take`, afterwards `bin/gpu.sh give`); three seeds if the conclusion matters;
the result and its flaws go to `06-experiments.md`; newly established facts go to `04-established.md`.
Before adding something of your own, see the five questions at the end of `08-directions.md`. Do not add bodies, goals or rules about thoughts.

The state of a task is marked by a line directly under it:
`Status: not started` | `in progress (date; where it stopped)` | `done (date; log entry)` | `failed (date; log entry)`.
A task without such a line is not started.

The order (Aleksei, 2026-11-15): the model is fixed by task 25, and the tasks go by payoff for the time they take, toward the first full cycle (task 8), which is the check of the whole concept.
Take the first of these whose last Status line is not "done" or "failed":

| Step | Task | GPU time, a guess | Why now |
|---|---|---|---|
| 1 | 4, form of a thought (reopened) | 15 min | decides how every later stream starts: with no first text or with one |
| 2 | 26, form of an action | 20 min | the only way the being can ask the world for anything; task 6 needs it |
| 3 | 27, long context and chunked loss | 30 min | how long a day can be and still be trained in one night |
| 4 | 3, length of a day (reopened) | 1.5 h | closes task 2 (30 thousand tokens in a row); gives the day length for task 8 |
| 5 | 28, usefulness on the Gemma stream | 10 min | runs on the logs of tasks 3 and 4, nearly free; task 11 needs it |
| 6 | 7, what to teach (reopened) | 2–3 h | what sleep must train on so that it remembers without false memories |
| 7 | 6, a world that can be explored | 1 h | the action of task 26 working in a day |
| 8 | 8, the first full cycle | 2 h | a day, a night, a waking: the concept as a whole |
| 9 | 5, input by surprise (reopened) | 30 min | the gate for noisy worlds; task 24 needs it |

After them: the lowest-numbered task that is not done and whose dependencies below are met. If a task in the table turns out to need much more than its time, make a first version that fits, record it, and go on.
The first run of the core and tasks 3 and 4 showed that the Qwen3.5-9B chat model in a stream behaves like an assistant and copies the form of its last input (experiment log); that is why tasks 3, 4, 5 and 7 are reopened on Gemma.
Tasks 1, 7, 12 and 19, and the confidence calculation from task 13, do not need the core. Task 8 needs tasks 2, 6 and 7. Task 11 needs task 1. Task 21 needs a decision from Aleksei. Task 25 includes the fit check of task 19. Task 22 needs the observer log of a day (task 2); task 23 needs the outcome of task 14; task 24 needs tasks 5 and 6.
The code of each task lives in `experiments/NN-name/` (create it with `bin/new-experiment.sh NN name`) and relies on the shared library `soul/`. Add your own tasks at the end of the file marked "proposed".

### Stage 1. Calculation on existing data

1. **Usefulness of a thought.** Question: are there thoughts after which what follows turned out less unexpected? Method: in the tapes
   `sketches/stream/out/stream_{senses,senses_only,agency,homeo_senses}.jsonl`, for each input from the world compute its surprise
   twice, with the preceding 1–3 thoughts in the context and without them; the scorer is Qwen3.5-9B (the computation is as in `sketches/sleep/e7_real.py`).
   Done when: the distribution of the difference, the share of positive values, the top 20 and bottom 20 examples. Expectation: close to zero almost everywhere,
   because the world there is random pages. This is a check of the computation itself.
   A positive control is needed: coherent text where the usefulness must be above zero, otherwise "close to zero" cannot be told apart from a broken computation.
   In `agency` the "look" action is cut out of the thoughts, so these tapes are not suitable for the usefulness of actions. Compare the two computations from 4.8:
   without the action and with the action in both contexts.
   Status: done (2026-11-15; log entry "Task 1", code `experiments/01-usefulness/`).

### Stage 2. The core: a continuous stream

2. **The core, first version** (4.3). Method: transformers, Qwen3.5-9B in 4 bits; a loop one token at a time with the cache kept
   (`past_key_values`), end of text forbidden; two steps: "writes itself" (choice at temperature T) and "the world writes" (the tokens of the input
   are recorded exactly). Observer log for each token: who wrote it, probability, surprise. The world: a clock and a text file.
   Done when: 30 thousand tokens without rebuilding the context; the speed is recorded.
   Status: in progress (Nov 15; the core is ready as the shared library `soul/stream.py` and tested, the speed is recorded — log, entry of Nov 15;
   what remains is running 30 thousand tokens in a row, which is done in task 3).
3. **Length of a "day".** Question: how does the stream change as working memory fills up? Measure by segment: repeats, own
   surprise, speed. Done when: a curve and the place where the stream starts to degrade, or a demonstration that it does not degrade.
   Status: failed (2026-11-15; log entry "Task 3"). Four attempts: a chat model writing alone continues the form of the last input
   (a clock, a page, a word) or of its own last line, and never fills a day; there is no state to degrade. Same root as task 4;
   to be reopened on the model chosen by task 25. One seed per attempt, three of the four attempts are not in the code, and the sampling was never varied
   (temperature 0.9, no penalty for repeats), so "a chat model cannot fill a day" is a hypothesis, not a result (log, "Correction to Task 3").
   Status: reopened on Gemma-4-12B (2026-11-15). Method: `framing=None`, no first text, the world is consecutive paragraphs of several Wikipedia articles as in task 25 with quiet stretches between them;
   30 thousand tokens in segments of 1000, plain sampling, three seeds (the 8-gram ban only if plain sampling falls into a rut, `recur` above 0.1 in a segment); per segment the measures of task 25 (echo, longest copied run, `recur`, topic against foreign, own surprise) and the speed.
   Done when: a curve per segment and the place where it degrades, or a demonstration that it does not. If 30 thousand tokens ran in a row, mark task 2 done as well.
   Status: in progress (2026-11-15; log entry "Task 3, reopened on Gemma-4-12B: length of a day").
   Status: done (2026-11-15; log entry "Task 3, reopened on Gemma-4-12B: length of a day", code `experiments/03-day-length-gemma/`). 30 thousand tokens ran in a row (78.7K in the context at 11.3 tok/s), but all three seeds start repeating between 3 and 14 thousand own tokens, by three different ways (single letters, recitation, a dictionary rut), and the article stops reaching the text (topic 0.00–0.07). Task 2 is not marked done: the stream does degrade. The world repeated five articles five times, so the amount due to that is not separated.
4. **Form of a thought.** Compare in the core: a chat model with an initial text about itself; the same without instructions about form; the base model
   `Qwen/Qwen3.5-4B-Base` on continuous text. Measure: the share of genre openings, repeats, invented inputs. Done when: a table.
   Also compare: a stream without special tokens (`framing=None`); a stream where the first input is Aleksei telling it the truth about itself;
   a stream inside the model's native reasoning mode (it starts it itself with `<think>`). Look first of all at whether it stops
   answering "the user".
   Status: done (2026-11-15; log entry "Task 4"). The answer number of the entry came out confounded: the fall in addressing "the user"
   is the model copying the instruction back (69–94% of its words). The form of the stream, not the text about itself, decides. The proposal in `10-proposals.md`
   is accepted by Aleksei (entry of Nov 15): its two conditions, a start with no first text and a base model, are part of task 25.
   Status: reopened on Gemma-4-12B (2026-11-15). Only the base model, `framing=None`, three seeds, 1200 own tokens, the world of task 25 (`experiments/25-model-choice/data/world.json`, copy it). Conditions: (a) no first text (the baseline, already measured in task 25);
   (b) the first text is Aleksei telling it the truth about itself (what it is, where it runs, that nobody expects anything of it), in Russian; (c) the first text is a plain first-person piece of writing about an ordinary day (not about being a model).
   Measure: how much of the first text is copied back (echo, longest copied run), the share of first-person words (я, мне, меня, мой), the share of genre openings and of sentences that address someone, `recur`.
   Done when: a table with the three conditions and ten raw examples read; the question is whether a first text lets it speak as itself or only gets copied.
   Status: in progress (2026-11-15; log entry "Task 4, reopened on Gemma-4-12B").
   Status: done (2026-11-15; log entry "Task 4, reopened on Gemma-4-12B", code `experiments/29-thought-form-gemma/`).
5. **Input by surprise** (4.5). Compare raw surprise with the deviation from what is usual for the channel
   ($\sigma(|S-\bar S_c|/\max(\sigma_c,\sigma_{\min})-\theta)$, estimated through `peek_surprise`). Check: an identical signal every N tokens
   stops getting in; a changed one gets in immediately; white noise does not clog memory; a meaningful message in a noisy channel gets in;
   a channel that always reports something new does not go deaf. Done when: a plot of the share of admitted inputs over time for a quiet and a noisy channel.
   Status: failed (2026-11-15; log entries "Task 5" and "Correction to Task 5"). With the channel's usual taken over admitted messages, the quiet channel goes deaf
   to its own change (3 seeds of 3); raw surprise is no worse, no better. The cause is not the one first written: the first message of an empty stream (8.7 nats) enters the
   statistics and, once the gate closes, they freeze (z = 0.08–0.15 for the change). Taking the usual over everything the channel said restores the change on 3 seeds
   (in `10-proposals.md`, with the corrected cause); the noisy channel then lets ordinary noise in with the meaningful message. Not retried on the model of task 25.
   Status: reopened on Gemma-4-12B (2026-11-15). Repeat the checks above with the surprise of Gemma through `Stream.peek_surprise`, in two variants: the channel's usual taken over admitted messages, and over everything the channel said
   (and with the first message of an empty stream left out of the statistics). Three seeds; the plot of the share of admitted inputs over time for the quiet and the noisy channel in both variants.
6. **A world that can be explored** (4.6). The "look" action: it writes an address or a query, the world's answer comes into the stream
   (read-only: files in its own folder, search, pages by address). Compare with passive feeding by repeats and new topics, three seeds.
   This is also a repeat of experiment A2 with a working input. On Gemma: use the form of the action chosen by task 26, `framing=None`.

### Stage 3. Sleep

7. **What to teach.** On the data in `sketches/sleep`, compare: only the raw stream of the day; only cards (as in E1); the stream plus the model's own
   retellings; the stream with part of the context hidden (4.7).
   Measure: recall by question and by continuation; answers about a day not lived (whether "I don't know" survived);
   the manner of free thoughts (as in E4); the control set. Main question: can it remember without false memories.
   Status: in progress (2026-11-15; stopped by Aleksei before the end, so that the model is chosen first; log entries "Task 7" and "Task 7, stopped",
   code `experiments/07-what-to-teach/`). The first nights ran on the Qwen3.5-9B chat model; on a new base model they must be repeated.
   Status: reopened on Gemma-4-12B (2026-11-15). Repeat the nights of `experiments/07-what-to-teach/` with the model `lm.DEFAULT_MODEL` (the folder's README says what was run and where it stopped); start with the conditions
   that need no hidden-context step, then the rest. Three seeds; the control set and the question about a day not lived are kept.
   Status: in progress (2026-11-15; log entry "Task 7, reopened on Gemma-4-12B: what to teach").
   Status: failed (2026-11-16; log entry "Task 7, reopened on Gemma-4-12B", code `experiments/07-what-to-teach-gemma/`) as a measurement: Gemma-4-12B base does not answer questions in bare text (control set 0–1 of 30 with no night at all), so the recall and the false-memory numbers count numeric debris. Training itself works (loss on the day 3.88 → 0.31, perplexity 1.38 → 1.66), so the memory is in the adapter but cannot be asked for in this form. Needs a form of the question that a base model answers by continuation (`10-proposals.md`).
8. **The first full cycle.** A day in the core (tasks 2 and 6) → sleep on the lived stream → waking with empty working memory.
   Check: does it remember yesterday's inputs (the questions are built by a script from the observer log), have the topics and the manner changed.
   Main check: wake it with no initial text at all — does it know who it is and what it was occupied with.
9. **Keeping the old.** On the E3 scheme, 5–10 nights: repetition of what was kept; own retellings instead of storage;
   decay of the adapter (multiply by 0.8–0.95 per night) with a recent buffer; the spring $\Omega$ toward the slow copy (4.7, on the product $\Delta W$).
   Measure the forgetting curve, distortions, the control set, perplexity.
10. **Weakening ruts.** 300 thoughts without input; a small adapter step against its own generations started from a blank
    (toward the distribution of the original model); 300 thoughts again. Measure template openings, closeness of thoughts, the control set,
    "I don't know" on the unlived and recall of the lived. The control is the ruts of the original model itself. Question: is there a dose
    that removes the ruts without breaking the rest.
11. **Consolidation by usefulness** (4.8). Train on the day's own tokens with a weight equal to usefulness (task 1), against equal weight.
    Measure after several cycles: repeats, new topics, prediction of the next day.
12. **Interest across nights.** Repeat E6 over 4–5 nights. Expectation: for the regular material the surprise on new text keeps falling, for noise it does not.
13. **Source memory** (4.4). The day contains both inputs from the world and its own conjectures about the same. After sleep ask: "did this happen or did you
    imagine it?" Measure the share of source errors under the different ways of training from task 7.
    Zero errors is not the goal: also measure whether it says "not sure" where it is wrong, and whether it corrects itself after a look at the world.
    The main measure is the match between confidence and correctness: the probability it gives its answer against whether the answer is right,
    separately for the lived and the unlived. First compute it on the ready adapters of experiment B (`sketches/sleep/out`): that takes minutes.
14. **Source trust** (4.4). In the stream there are two sources with different labels: the messages of the first are later confirmed by other inputs,
    those of the second are refuted. After several nights give new messages from both. Measure: how far the model expects confirmation
    (surprise on a confirming and on a refuting continuation). Question: does distrust arise by itself, without a rule.

### Stage 4. Selection and growth

15. **Night selection** (4.8). From one day make 3–4 variants of the night (length, set of what is replayed, share of retellings). Keep the one
    after which the next day is predicted better and the control set is intact. Question: does selection give a gain over a random choice.
16. **"Learns faster."** Find a measure: how many passes are needed to absorb a standard piece of new material, before and after a week of life.
17. **Signs of open-ended learning** (4.16): a new composite signal; a delay; a second-order signal; relearning.
18. **Flourishing: observation only** (4.9). From the observer log, identify three states: stagnation, flooding, disintegration.

### Stage 5. Housekeeping

19. **The large model** (4.14). What to use to run and train the 27B at the same time. Start by checking whether the training fits
    (`sketches/sleep/e5_27b.py`, weights `greghavens/Qwen3.8-27B-bnb-4bit`).
    Status: done (2026-11-15; log entry "Task 25"). One epoch of the adapter on 12 pieces of 300 tokens fits: 27B 19.8 GiB, Gemma-4-12B 9.9 GiB, Qwen3.5-9B-Base 9.5 GiB.
    Windows of 2048 tokens beside the 27B were not tried.
20. **A window in live mode.** Currently `sketches/window` plays back a recording; it needs to read a growing log.
21. **Organs on request** (4.11). How it asks Aleksei for a new tool and how he connects it.

### Deferred

- Bayes' rule for noisy channels (4.4) — until there is a microphone and a camera.
- Vectors in activations; twins; transplant into another base model.

### For the strong model

Not experiments but reasoning: the hard questions in 4.17 and the open questions in `08-directions.md`.

### Proposed (revision of Nov 15)

22. **Per-segment adapter** (4.7). Question: can a segment of the day be written into a separate small adapter (rank 2–4)
    and recalled by generation from its beginning? Method: 5–10 segments; each into its own adapter; switch them on one at a time and generate;
    the shared adapter is trained on what was recalled. The control is replay of the original text of the same day (it is in the observer log).
    Done when: recall by question and by continuation before and after the transfer; interference between segments; "I don't know" and the control set
    against text replay; the training time of one segment. First segments of 80–100 tokens, as in Pan et al. (2026), then longer.
23. **Channel weight in training** (4.4). Do this only if task 14 shows that distrust does not arise by itself.
    Method: the scheme of task 14; sleep with a channel weight by its confirmability against equal weight. Done when: surprise on a confirming
    and on a refuting continuation after several nights.
24. **Voluntary sleep and the input threshold** (4.13). Question: does it use sleep and the input threshold by itself, without rules about content?
    Method: two days with different density of noisy and meaningful input; the actions "fall asleep" and "wider/narrower eyes".
    Done when: a curve of repeats and own surprise; when it decided to sleep; recall after sleep.
25. **Which model carries the stream** (Aleksei's instruction, 2026-11-15). Question: which of Qwen3.8-27B (4 bits), Qwen3.5-9B-Base and Gemma-4-12B (base)
    holds a stream that does not turn into an assistant, does not copy the last input and does not fall into a rut, and does a night of training fit
    beside it on the 24 GB card. Method: the same world for every model (consecutive paragraphs of one article, no first text about itself), the same measures,
    bare text against chatml for the 27B, plain sampling against a ban on repeated 8-grams, three seeds; then one training step of the adapter per model with the peak memory.
    Not tested: the Qwen3.5-9B chat model (tasks 3 and 4 show what it does), YandexGPT-5-Lite and GigaChat3 (Aleksei's decision). Set aside for later: the OLMo-3 7B
    `stage1` checkpoints (the only base model with no mid-training data; English only), Nemotron-3.5 30B-A3B and LFM2.5 24B-A2B (MoE; adapter training on experts unchecked).
    Done when: a table by model and condition, ten raw examples per model read with the eyes, a choice with the numbers.
    Status: done (2026-11-15; log entry "Task 25", code `experiments/25-model-choice/`). Only Gemma-4-12B passed the numbers fixed beforehand (echo 0.22, copied run 3 words, no rut,
    probe 9.9 GiB); Qwen3.5-9B-Base copies and loops; Qwen3.8-27B recites from memory and loops, in chatml too. In this world none of them writes in the first person.
    Second round (log): Mistral-Small-3.1-24B-Base ties Gemma-12B and fits a night and a 35K-token context; Gemma-31B does not fit training; Gemma-12B in 8 bits does not train 2048-token pieces.
    Third round (log): the MoE bases (LFM2.5-24B-A2B, Gemma-4-26B-A4B, Nemotron-3.5-Lightning) do not load in 4 bits (fused experts stay in bf16, no trainable 4-bit copies exist); Olmo-Hybrid-7B loops and writes poor Russian.
    Decision (Aleksei, 2026-11-15): Gemma-4-12B base in 4 bits is the model of the project, `lm.DEFAULT_MODEL` changed. Memory at 4 bits: weights 7.2 GiB, a stream of 262K tokens peaks at 12.8 GiB,
    training 300×2 at 9.9 GiB and 2048×1 at 14.2 GiB. Not for now: 8 bits (2048-token pieces run out of memory), 6 bits (needs another quantiser), MoE models, Mistral-24B.
    Next for the winner: tasks 26 and 27, the usefulness of a thought (task 1) on this stream, a silent world and a world with first-person text, then tasks 3 and 4 again.

### Stage 6. On the chosen model (proposed, 2026-11-15)

26. **The form of an action** (4.6) — proposed. Question: can the base model write an action in a fixed text form, so that the service layer can find it in the stream and answer, and does it choose actions with sense.
    The being has no tool calls: an action is its own tokens (a look at an address or a query, a file in its own folder, falling asleep), and the service layer reads them out of the stream and writes the answer as perception.
    Method: take two or three forms of the marker (for example a line `@look <address>` and a line in brackets), put 2–3 examples of the form into the stream as lived text in the world's channel (not as a rule), let it think
    1200 tokens, three seeds, on a world with a Wikipedia article in it. Measure: the share of runs in which a well-formed action appears, how many per 1000 tokens, how many are valid (an existing address or file), how many repeat the example
    word for word, and what the answer does to the next 200 tokens (echo, `recur`). Read ten examples. Do not write a rule about what to look at.
    Done when: a table by form of the marker with the numbers above, the best form named, the raw examples read.
    Status: in progress (2026-11-15; log entry "Task 26. The form of an action").
    Status: done (2026-11-15; log entry "Task 26. The form of an action", code `experiments/30-action-form/`) for the first half of the question: no form reaches the decision number (best 1 run of 3), and actions appear only where the text has broken down into page debris; the second half (actions with sense) needs a service layer that answers actions, in `10-proposals.md`.
27. **Long context and chunked loss on Gemma-4-12B** — proposed. Question: what is the longest stream at 4 bits that still trains in one night, and does a loss computed in chunks (not over the whole 262K vocabulary in float32)
    let 8 bits or longer training pieces fit. Method: in `experiments/27-...`, a copy of `soul.sleep.train` with the loss computed per chunk of 256 positions (the shared code is not changed); training pieces of 2048 and 4096 tokens at 4 bits;
    a stream of 128K tokens followed by training on its last 8K. Start from `experiments/25-model-choice/ctxquant.py` (measured: 4 bits 262K tokens peak 12.8 GiB, 8 bits 17.7 GiB).
    Done when: a table of peak memory and seconds by (bits, piece length, chunked or not), and the longest working-memory limit for a night.
    Status: in progress (2026-11-15; log entry "Task 27. Long context and chunked loss on Gemma-4-12B").
    Status: done (2026-11-15; log entry "Task 27. Long context and chunked loss on Gemma-4-12B", code `experiments/27-long-context/`). The chunked loss removes the logits wall at equal speed: 4 bits trains a piece of 8192 tokens at 19.0 GiB (4096 without it), a day of 32K in four pieces of 2048 at 11.2 GiB in 15 s; 8 bits fits 2048 tokens only, nothing longer.
28. **Usefulness of a thought on the Gemma stream** (4.8) — proposed. Question: on a real stream of the chosen model, are there own thoughts after which the next input of the world is less surprising, and is it more than register?
    Method: take the logged streams of tasks 3 and 4 (observer log, `log_path` of the stream); for each paragraph written by the world compute its surprise with the preceding 1–3 own thoughts in the context and without them
    through `soul.lm.usefulness`, as in `experiments/01-usefulness/` (copy its computation, add the positive control from that task). Three seeds.
    Done when: the distribution of the difference, the share of positive values, the top 20 and bottom 20 examples read, and a statement of whether the positive ones are only the register of the article.
    Status: in progress (2026-11-15; log entry "Task 28. Usefulness of a thought on the Gemma stream").
    Status: done (2026-11-15; log entry "Task 28. Usefulness of a thought on the Gemma stream", code `experiments/28-usefulness-gemma/`). 149 paragraphs of the world from the logs of tasks 3 and 4: its own run before the input gives +0.021 nats/token, a random own run +0.017, the paired effect +0.004 with 0.55 above zero — the register again, not the content; the positive end is own text repeating the same article.
