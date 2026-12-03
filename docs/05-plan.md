# Plan

Part of the soul project log. Table of contents: [NOTES.md](../NOTES.md). Section numbers run continuously across the files.

## 7. Plan

Version 2026-11-17 (the order and tasks 31–35 come from the review of Nov 16, `10-proposals.md`; later reviews of Nov 16 and 17 corrected tasks and added tasks 36–43). Written so that simpler models can continue it. Tasks are numbered consecutively; stages are headings.
Numbers 29 and 30 are not used for tasks: folders `experiments/29-…` and `experiments/30-…` hold tasks 4 and 26. From task 31 on, the folder number is the task number.

General rules: one task, one question answered by a number; on the model chosen by task 25, Gemma-4-12B base in 4 bits (`lm.DEFAULT_MODEL`, decided by Aleksei on 2026-11-15; do not change it), through transformers
(`.venv`, `export HF_HOME=$PWD/.hf`; before working on the GPU run `bin/gpu.sh take`, afterwards `bin/gpu.sh give`); three seeds if the conclusion matters;
the result and its flaws go to `06-experiments.md`; newly established facts go to `04-established.md`.
Before adding something of your own, see the five questions at the end of `08-directions.md`. Do not add bodies, goals or rules about thoughts.

The state of a task is marked by a line directly under it:
`Status: not started` | `in progress (date; where it stopped)` | `done (date; log entry)` | `failed (date; log entry)`.
A task without such a line is not started.

The order (review of 2026-11-16, on Aleksei's instruction; the order of Nov 15 is in Git, commit `8f078c0`, and its steps 1–6 are finished: tasks 4, 26, 27, 3, 28 done, task 7 failed).
What the six finished tasks say together: Gemma-4-12B base in bare text continues web pages. Before any night it has no voice of its own (task 4), writes no actions (task 26),
does not answer questions (task 7), its own text does not help it predict the world (task 28), and it stays intact for 2–14 thousand own tokens (task 3). The concept never claimed that the
original model is a mind: it claims that nights on the lived stream change what the stream does. When this was written it had not been tested once; since then tasks 32 and 39 tested one plain night and it changed only the text it was trained on. So the order goes straight to the night:
first a reading of memory that works on a base model, then the smallest day → night → waking, then the action, and only then the longer and fuller versions.
Take the first of these whose last Status line is not "done" or "failed":

| Step | Task | GPU time, a guess | Why now |
|---|---|---|---|
| 1 | 31, memory read by surprise | 20 min | every question about sleep needs a reading of memory that a base model can give; closes task 7 |
| 2 | 32, the first small cycle | 45 min | a day, a night, a waking with a passive world: the first test of the concept's main claim |
| 2a | 39, the material in English | 40 min | Aleksei's decision of Nov 16; the later tasks use English material, so it comes before the next task starts |
| 2b | 40, which night gives the gist | 1 h 30 min | tasks 31, 32 and 39 show that a plain night learns the letter; the variations the foundation asks for (fork 3.18, 4.7) were never run; tasks 34 and 8 rest on the night |
| 3 | 33, tail tokens and the temperature | 0 + 25 min | the first half runs on the logs of task 3 with no GPU; decides how later streams are sampled |
| 3a | 43, the night at equal exposure | 1 h 30 min | task 40 compared nights at equal steps, so the variations met each fact fewer times; its two leads (context lowers false memory, rewordings carry to a new wording) need a fair round, and task 34 part B uses the night it finds (Aleksei, Nov 17: finish the measurement before going on) |
| 4 | 34, a look that the world answers | 1 h | the only way anything of its own can enter the weights (task 6 on Gemma) |
| 4a | 42, the mark of the writer | 30 min + building | after the look there are three kinds of text in a day (the world's, its own, answers to its looks); the night and every later task on source memory and trust need to tell them apart |
| 5 | 36, does sight enter the stream | 20 min | a measurement on the model, needs nothing before it; opens or closes the direction "sight and imagery" (`08-directions.md`) |
| 5a | 44, a trained model with its reasoning channel as the stream | 6 h | the stop rule fired on Nov 17: the base model keeps facts but has no stream to keep them for (no lines, no action, no retelling); Aleksei's decision: compare trained models before anything else |
| 6, waits for 44 | 35, length of a day, a world that does not repeat | 1 h 10 min | removes the flaw of task 3; gives the day length for task 8 |
| 7 | 8, the first full cycle | 2 h | three days and nights with the look; needs tasks 31, 32 and 34 |
| 8 | 5, input by surprise (reopened) | 30 min | the gate for noisy worlds; nothing before it has a noisy channel |

The language of the material (Aleksei, Nov 16): the experiments use English material from task 39 on; the being itself has no assigned language (`AGENTS.md`, limits of the being). From task 39 on, read every later task with these replacements: `ru.wikipedia.org` becomes `en.wikipedia.org` (the API call of task 36 was checked on it on Nov 16: «Beaver», «Amber», «Lighthouse» return a picture);
the line shown in task 34 becomes `A line that starts with "@look" and a title opens the page with that title.` and the refusal line becomes `no such page`; word lists and patterns of the measures (first person, addressing, stop words) are the English ones.
What the world is given to write may be any file or page chosen by Aleksei or the task, not only Wikipedia. A task already running in Russian is finished in Russian.
After them: the lowest-numbered task that is not done and whose dependencies below are met. If a task in the table turns out to need much more than its time, make a first version that fits, record it, and go on.
When to stop and call Aleksei (his decision, not the worker's): if after tasks 43 and 34 a night gives none of (b), (c) and (d) of the paragraph below (binding alone, (a), is already above the floor and is mostly dose, so it does not count) — the old wording was: the reading of memory beyond the form (task 31, 32),
the waking stream (task 32), the number of its own looks (task 34) — the route "a base model plus nights" needs to be reconsidered before more GPU time is spent on it. Task 36 does not depend on this stop: do it before stopping.
How to read the three results (second review of Nov 16). A night is further training, and further training always does three things that are not evidence for the concept: it lowers the surprise of the very text it was trained on,
it makes every word it saw more probable everywhere, and it pulls what is written from an empty context toward the training text. Evidence starts above these:
(a) binding: the right word wins against words that were trained just as much (task 31, the `same day` column); (b) the held-out paragraphs gain more than the articles not lived while the neutral text is not damaged (task 32, table A);
(c) the waking text is on the day's subjects without reciting the day and without more repeats than the stream with no night (task 32, table B); (d) looks at titles that were not shown, connected to what it had just been reading (task 34).
The worker reports all the numbers, the expected ones and these; whether the route holds is decided by Aleksei with the strong model, not by the worker.
The first run of the core and tasks 3 and 4 showed that the Qwen3.5-9B chat model in a stream behaves like an assistant and copies the form of its last input (experiment log); that is why tasks 3, 4, 5 and 7 are reopened on Gemma.
Tasks 1, 7, 12 and 19, and the confidence calculation from task 13, do not need the core. Task 8 needs tasks 31, 32 and 34 (they stand for tasks 7, 2 and 6 on Gemma). Tasks 9, 13, 14, 15 and 22 read memory the way task 31 does, not by questions. Task 11 needs task 1. Task 21 needs a decision from Aleksei. Task 25 includes the fit check of task 19. Task 22 needs the observer log of a day (task 2); task 23 needs the outcome of task 14; task 24 needs tasks 5 and 6.
The code of each task lives in `experiments/NN-name/` (create it with `bin/new-experiment.sh NN name`) and relies on the shared library `soul/`. Add your own tasks at the end of the file marked "proposed".

### Waiting list: what must not be forgotten

Read this list at the end of every task and at the start of every session. When the left column has happened, do the right column, or put it before Aleksei in the session digest. Whoever adds a decision that waits for a result adds a row here; a row is removed only by the entry that settles it.

| When this has happened | Do this | Whose |
|---|---|---|
| task 43's first step and task 34's usefulness of a look are both in | decide whether the rule of 4.8 changes (the worker's proposal of Nov 17: a score that tells an echo from an inference) | strong model, Aleksei |
| task 44 is done | Aleksei chooses the carrier from its table. If it changes: `lm.DEFAULT_MODEL`, the model paragraph of the worker's assignment, 4.3 and 4.10; then the reading and `plain_long` of task 43 once on the new model, then tasks 35 and 8 | Aleksei, strong model |
| a carrier is chosen (task 44) | write the form of night into 4.7. Known from task 43 on the base model: binding follows the number of passes (0.67 at 24) and false memory comes with it (0.77); rewordings carry a fact to a new wording; lines in context lower false memory and binding together; own continuations are echoes | strong model, Aleksei |
| task 34 is done | tasks 38 (a word to Aleksei), 41 (its own folder) and 42 (the mark of the writer) can start; if the usefulness of a look is zero, the candidates for a second drive in `08-directions.md` go to Aleksei | worker; Aleksei |
| task 35 is done | decide on a trigger for sleep on a measured state of the stream (the day ends long before the memory does) | Aleksei |
| task 36 passed | guesses 1 and 4 of "sight and inner imagery" (`08-directions.md`) become tasks | strong model |
| task 32 exists (it does) and Aleksei approves a first-launch text (draft 2 in `08-directions.md`) | task 37 can start | Aleksei, then worker |
| before task 8 starts | decide whether "wake with no text and know who it is" stays its main check or becomes a long-run aim (tasks 32 and 39: memory answers to a cue, it does not surface from nothing) | Aleksei |
| any time, no GPU | task 20: the window that shows the stream live; Aleksei has no way to watch a running stream yet | worker |
| the route is questioned (the stop rule above) | the choice of the original model, 4.17 question 10 | Aleksei |

### Mechanisms of the architecture: built or on paper

Every mechanism the architecture names has a row. "Built" means code that runs; "tested" means a log entry on the current model. Whoever finishes a task updates its row; whoever adds a mechanism to the architecture adds a row the same day.

| Mechanism | Section | Built | Tested on Gemma | Task |
|---|---|---|---|---|
| The stream: one context, two writers, observer log | 4.3 | yes (`soul/stream.py`) | yes: runs 30 thousand tokens, degrades after 2–14 thousand | 3, 35 |
| Reading memory by surprise | 4.2, 4.4 | yes (experiment code) | yes: 29 of 30 with no night | 31, 39 |
| Sleep as plain replay into an adapter | 4.7 | yes (`soul/sleep.py`) | yes: learns the wording, binds a third to a half of the facts, false memory 0.72–0.85 | 31, 32, 39 |
| Variations in sleep (shuffled, hidden, own retellings) | 3.18, 4.7 | yes (experiment code) | yes: at equal optimiser steps none binds better than the plain replay (0.278, 0.211, 0.244 against 0.422); at equal exposure (24 meetings of each fact) none either (0.200–0.689 against 0.667; the context lowers false memory to 0.715 and binds nothing), and only a new wording of the lived fact gets cheaper, and only where the night saw rewordings (1.83 nats per token) | 40, 43 |
| The recent buffer: replay over several nights | 4.7 | no | no | 8 |
| The check after sleep, snapshots, rollback | 4.7, 4.13 | snapshots only (`get_state`, `set_state`) | no | 8 |
| Usefulness of its own tokens as the weight in sleep | 4.8 | the measure, yes (`lm.usefulness`) | used as a weight in task 40: what it keeps is the echo of the line, and the night binds nothing above the floor (0.244 against 0.422 for the plain replay); the two candidates of the proposal (masked words, the continuation placed between the earlier lines and the line) keep 82 and 86 of 240 against 129, and a night on the cleaner set binds 0.456 against 0.667 (task 43) | 34, 40, 43, 11 |
| The look and the layer that answers it | 4.6 | yes (`layer.py` in `experiments/34-look-that-answers/`, not in `soul/`) | yes: the layer answers every well-formed line, and no night made the look its own — 0 own looks on day 2 on three seeds (0 against 0), the token `look` 278 times on one seed and never a line, and with the layer on the form runs away (28 looks on one seed, 14 of them real pages) | 34 |
| A word to Aleksei | 4.1, 4.6 | no | no | 38 |
| Its own folder | 4.6, 4.12 | no | no | 41 |
| The mark of who wrote a token | 4.3, 4.4 | chatml only, which Gemma has not | no | 42 |
| Input by deviation from the channel's usual | 4.5 | experiment code on Qwen | no | 5 |
| Doubt: confidence that matches correctness | 4.4 | a number (margin where right against where wrong) | task 40: on days not lived the margin where it is wrong grows after every night (−4.9 with no night, −11.5 after `plain`, −16.4 after `plain_long`); task 43: where the true word wins the plain replay gives 1.85–4.00 nats against 3.90–4.38 with no night, and the nights that keep the lines in their context or add own text stay closer (2.30–5.13) | 40, 43, 13 |
| "Thinking better": the new is learned faster after a night | 4.8 | no measure that works | task 40's number measured the form of a diary line (2.4–2.5 nats after any night, 0.34 with none); dropped in task 43 | 16 |
| Organs on request | 4.11 | no | no | 21 |
| Flourishing as observed states (stagnation, flooding, disintegration) | 4.9 | no | no | 18 |
| Protection of the old: decay or the spring | 4.7 | `scale_adapter` only | no | 9 |
| Free run in sleep, learning or unlearning | 4.7, 4.17 q. 2 | no | no | 40 (`own`), 10 |
| A trigger for sleep | 4.7, 4.13 | no (a fixed day of 3000 tokens) | no | 35, 24 |
| Source memory, trust in a source | 4.4 | no | no | 13, 14 |
| Night selection | 4.8 | no | no | 15 |
| The first-launch text | 4.1 | a draft | before any night only (task 4) | 37 |
| Sight | `08-directions.md` | yes (the base checkpoint takes a picture in 4 bits: 66 soft tokens at a budget of 70) | yes: measured (task 36) — the own picture beats a wrong one in 22, 26 and 24 of 30 and loses to no picture at all (2.342 against 2.463 nats per token), so by the rule (24 of 30 on every seed) sight does not enter the stream | 36 |
| The observer's window, live | task 20 | a recording player (`sketches/window`, not in Git) | no | 20 |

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
   Status: done (2026-11-15; log entry "Task 3, reopened on Gemma-4-12B: length of a day", code `experiments/03-day-length-gemma/`). 30 thousand tokens ran in a row (78.7K in the context at 11.3 tok/s), but all three seeds start repeating between 2 and 14 thousand own tokens (the numbers corrected on Nov 17, `04-established.md`), by three different ways (single letters, recitation, a dictionary rut), and the article stops reaching the text (topic 0.00–0.07). Task 2 is not marked done: the stream does degrade. The world repeated five articles five times, so the amount due to that is not separated.
   Note (2026-11-16): the flaw of this run (five articles seen five times) is removed in task 35; until it is done, a day is 3000 own tokens, the earliest of the three seeds.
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
   Status: reopened (2026-11-16) as task 34: task 26 could not choose a form because no action had an effect; task 34 builds the answering layer and measures the look with it.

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
   Status: reopened (2026-11-16) as task 31: the same nights, read by surprise instead of by questions (decision in `10-proposals.md`, entry of Nov 16).
8. **The first full cycle.** A day in the core (tasks 2 and 6) → sleep on the lived stream → waking with empty working memory.
   Check: does it remember yesterday's inputs (the questions are built by a script from the observer log), have the topics and the manner changed.
   Main check: wake it with no initial text at all — does it know who it is and what it was occupied with.
   Revision (2026-11-16): the first small version is task 32 (one night, a passive world). Here: three days and nights in a row with the answering layer of task 34, a day of the length found in task 35
   (3000 own tokens if task 35 is not done), the night that task 43 finds (waiting list), the adapter kept from night to night. Numbers: the tables of task 32 after every night;
   the looks of task 34 per day; day 1 read again after night 3 (displacement, as in E3); the general sentences of task 31 and the perplexity on neutral text after every night.
   Audit of Nov 16, three things the architecture has and this task lacked. The recent buffer (4.7): every night also replays an earlier day until its mean surprise has fallen under 0.6 of what it was before its first night, and for five nights at most (a threshold tied to the neutral text would empty the buffer after one night: task 39, 1.76–2.03 against 2.03);
   without it day 1 is displaced by design (E3: 3% against 97%) and the task would measure a known failure. A snapshot of the adapter after every night, and the check after sleep as numbers (general sentences, neutral perplexity), with the night rolled back if the general sentences fall under 25 of 30.
   "Does it know who it is" needs a first-launch text in Aleksei's own words; without one, run without a first text and say so.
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
13. **Source memory** (4.4). The day contains both inputs from the world and its own conjectures about the same. After sleep ask (by the reading of task 31, not by a question: see Stage 7): "did this happen or did you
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
    Status: done (2026-11-15; log entry "Task 27. Long context and chunked loss on Gemma-4-12B", code `experiments/27-long-context/`). The chunked loss removes the logits wall at equal speed: 4 bits trains a piece of 8192 tokens at 19.0 GiB (4096 without it), the last 8K of a 32K day in four pieces of 2048 at 11.2 GiB in 15 s (speed and memory only; a full 32K day is about 1.6 min per pass); 8 bits fits 2048 tokens only, nothing longer.
28. **Usefulness of a thought on the Gemma stream** (4.8) — proposed. Question: on a real stream of the chosen model, are there own thoughts after which the next input of the world is less surprising, and is it more than register?
    Method: take the logged streams of tasks 3 and 4 (observer log, `log_path` of the stream); for each paragraph written by the world compute its surprise with the preceding 1–3 own thoughts in the context and without them
    through `soul.lm.usefulness`, as in `experiments/01-usefulness/` (copy its computation, add the positive control from that task). Three seeds.
    Done when: the distribution of the difference, the share of positive values, the top 20 and bottom 20 examples read, and a statement of whether the positive ones are only the register of the article.
    Status: in progress (2026-11-15; log entry "Task 28. Usefulness of a thought on the Gemma stream").
    Status: done (2026-11-15; log entry "Task 28. Usefulness of a thought on the Gemma stream", code `experiments/28-usefulness-gemma/`). 149 paragraphs of the world from the logs of tasks 3 and 4: its own run before the input gives +0.021 nats/token, a random own run +0.017, the paired effect +0.004 with 0.55 above zero — the register again, not the content; the positive end is own text repeating the same article.

### Stage 7. The night on the chosen model (review of 2026-11-16)

Common to tasks 31–43. The number called "neutral perplexity" in tasks 31–40 is the mean surprise of the neutral text in nats per token, not a perplexity; from task 43 on write "neutral surprise". It cannot be compared with the "perplexity +27%" of experiment B.
The check after sleep (Aleksei, Nov 17; it applies to every night in every task from now on). After the training of a night and before anything else is measured: the 30 general sentences of task 39 and the neutral surprise.
A night with fewer than 25 of 30, or with the neutral surprise up by more than 0.5 nats per token, is a damaged night: its row is reported and marked, its adapter is not carried into the next night, and the cell is run again once with the next seed.
(Task 43, `hidden`, seed 1: 1 of 30, and nothing stopped it.)
Common to tasks 31–35. Gemma-4-12B base, `framing=None`, temperature 0.9 unless the task says otherwise. Nothing is asked in the form of a question and nothing is judged by generated answers:
memory is read by surprise (`soul.lm.surprise` in the plain-text mode, as `experiments/28-usefulness-gemma/run.py` calls it). The first version of every task is one seed and fits in 15 minutes on the GPU;
read its raw output before starting the three seeds. Every run writes its results into its own file (`out/results_<round>.json`, `out/run_<round>.log`); a file that exists is never written over.

31. **Memory read by surprise** (replaces the question form of task 7). Question: can a day that is in the adapter be read without asking anything, and with this reading, which night remembers
    without false memories: the raw diary or the cards?
    The reading: take the `paraphrase` of a fact (a wording that is never trained on; it contains the `gold` word). Make ten sentences from it: the true one, and nine with the `gold` replaced by the `gold` of nine other facts
    of the same `answer_kind`, chosen by the seed. Score every sentence by its total surprise (the sum over its tokens). The fact is recalled if the true sentence has the lowest surprise; chance is 1 of 10.
    Keep the margin too: the surprise of the best wrong sentence minus the true one, in nats.
    Where the nine wrong words come from decides what the number means, so there are two columns for a fact of the lived day 1 (second review of Nov 16):
    `same day`: all nine are `gold` words of other facts of day 1 (day 1 has 19 facts of kind `word` and 11 of kind `number`, so nine of the same kind always exist). After a night all ten words were trained equally,
    so the true one wins only if the word is tied to its fact. This column is the recall. `other days`: all nine are `gold` words of days 2–4, which the night never saw; here the true word can win merely because it is familiar.
    The difference between the columns is what familiarity alone gives; do not report `other days` as memory.
    For a fact of a day that was not lived (days 2–4), three of the nine wrong words must be `gold` words of the lived day 1, the other six of days not lived.
    Check of the reading itself, before any night: 30 general sentences written by hand into `data/general.json`, each with one right word and nine wrong ones of the same kind
    ("Столица Франции — Париж." against nine other capitals; dates, surnames, units). With no night the right word must win in at least 25 of 30. If it does not, the reading is broken: fix it first, train nothing.
    Method: the data of `experiments/07-what-to-teach-gemma/data/` (copy it); conditions `no_night`, `stream` (the diary lines), `cards` (the question-answer pairs), trained as in task 7 (rank 16, 8 epochs), three seeds.
    If the reading works, add `stream_retellings` and `stream_hidden` in a second round; that closes task 7.
    Numbers, per condition: recall of the lived day in both columns, for `word` and `number` facts separately and together; recall of the days not lived (expected to stay at chance);
    **false memory** = the share of facts of the days not lived in which a word of the lived day wins (chance is 3 of 10; a familiar word winning here is the same pull that the `other days` column shows, so give it beside the same number with no night);
    the general sentences after the night; perplexity on the neutral text before and after.
    Done when: the table, and ten raw rows read (the sentence, the ten words with their surprise) per condition. The answer: the lived recall above chance, and the false memory of `stream` against `cards`.
    Not measured here on purpose: answers to questions, refusals, "I don't know" as words. In the terms of 4.4, "I don't know" is a small margin.
    Status: in progress (2026-11-16; log entry "Task 31. Memory read by surprise", code `experiments/31-memory-by-surprise/`).
    Status: done (2026-11-16; log entry "Task 31. Memory read by surprise"). The reading works with no night (29 of 30 general sentences); the floor is 0.21, not the plan's 0.10, because the ten candidates are not equally likely. Lived recall: `stream` 0.167 / 0.367 / 0.467, `cards` 0.600 / 0.467 / 0.467 (floor 0.233 / 0.200 / 0.200). False memory: 0.729 (`stream`) and 0.841 (`cards`) against 0.267 with no night; the trained word beats untrained ones in 0.78 and 0.99 of the lived facts, so most of what the night gives is familiarity.
32. **The first small cycle: a day, a night, a waking** (the first version of task 8; a passive world, no action, no first text). Question: after one night on a lived day, is the day in the weights beyond its form,
    and does the stream that wakes with an empty context differ from the stream of the original model?
    The world: fetch 40 ru.wikipedia articles on unrelated subjects in one batch with pauses (not the five of `world.json`), plain text, at least 8 paragraphs each, into `data/articles.json` (it goes into Git). The seed picks
    5 lived articles and 5 not lived. Of a lived article the first 4 paragraphs are shown, the rest are held out.
    The day: a new stream, no first text; the world writes a paragraph, the stream writes 150 tokens, and so on: 20 paragraphs, 3000 own tokens (the earliest point of degradation in task 3). Keep the observer log.
    The night: close the stream; make the pieces from the day's token ids with `soul.sleep.windows`; `soul.sleep.train`, 3 epochs. Conditions: `none` (no night), `world` (the world's tokens weight 1, its own weight 0),
    `all` (every token weight 1). By 4.8 and the result of task 28 (usefulness is zero) the architecture's own rule gives `world`; `all` shows what its own text does to it.
    The waking: a new stream with the adapter, an empty context, no input at all, 1000 own tokens.
    Table A, surprise in nats per token, by condition: the shown paragraphs; the held-out paragraphs of the lived articles; the paragraphs of the articles not lived; its own text of the day; the neutral text of task 7.
    Answer number 1: the fall on the held-out paragraphs minus the fall on the articles not lived, per seed. Memory beyond the form if it is above zero on three seeds of three.
    Table B, the waking text, by condition: the share of its content words that belong to the lived articles and to the articles not lived (the topic measure of task 25); `recur` over the halves; its mean own surprise;
    the longest run copied from the day's world text and from the day's own text. Answer number 2: topic(lived) minus topic(not lived), against the same under `none`.
    Done when: both tables on three seeds, and the first 300 tokens of all nine waking texts read. Write what the waking text is: the day's subjects, a recitation of the day, a rut, or the same as with no night.
    How to name the result (second review of Nov 16): answer 1 above zero means the subjects of the day are in the weights (their names and terms), not that what was said is remembered; what was said is read only by task 31.
    A waking text that is about the day is what any further training gives; say so, and report beside it the longest copied run and `recur` against the stream with no night, which decide whether it is a recitation or a rut.
    Status: in progress (2026-11-16; log entry "Task 32. The first small cycle", code `experiments/32-first-cycle/`).
    Status: done (2026-11-16; log entry "Task 32. The first small cycle", in a Russian world — see the note at its end). One night on a day of 3000 own tokens and 20 paragraphs lowers the surprise of the shown paragraphs by 0.36–0.54 nats and nothing else: answer 1 is +0.0044 / −0.0151 / +0.0289 (`world`) and +0.0058 / −0.0190 / +0.0251 (`all`), above zero on two seeds of three, so the day is not in the weights beyond its form at this dose. All nine waking texts are English or German page debris with no word of the day and no copied run longer than one word. The cycle is repeated in the English world in the next entry.
33. **Tail tokens and the temperature.** Question: does the stream of task 3 break after a token drawn from the far tail of the distribution, and does a lower temperature move the point of degradation?
    First half, no GPU: on the observer logs of task 3 (`experiments/03-day-length-gemma/out/stream_gemma_*.jsonl`, the field `s` is the surprise of a token, `w` the writer). Per run: the share of own tokens with surprise
    above 6 nats; the mean surprise and the share of repeated 10-token shingles in the 50 own tokens after such a token against the 50 after an ordinary one; how many such tokens fall in the 500 tokens before the point of
    degradation of that seed (3000, 5000, 14000) against any other 500. Read twenty places where a tail token is followed by a change of language or genre.
    Second half, GPU: the world of task 32, 2000 own tokens, temperatures 0.7, 0.9 and 1.0, three seeds; `recur` per 500 tokens, the topic, the share of tail tokens, own surprise.
    Done when: the two tables and a statement: the tail is or is not what breaks the stream. If it is, write a proposal to add a cut of the tail (top-p or min-p) to `soul.stream.Stream.think`:
    that is shared code and Aleksei's decision. Do not write your own sampler.
    Status: in progress (2026-11-17; log entry "Task 33. Tail tokens and the temperature", code `experiments/33-tail-and-temperature/`).
    Status: done (2026-11-17; log entry "Task 33. Tail tokens and the temperature"). The tail is not the cause: after an own token above 6 nats the stream repeats itself less (0.020–0.063 of repeated shingles against 0.268–0.569 after an ordinary token) and its next 50 tokens are more surprising (2.31–2.49 against 0.88–1.41 nats), so the rut is the low-surprise regime; no cut of the tail is proposed. The temperature moves the point downwards: 0.7 recites itself into a rut inside 1000–2000 own tokens on three seeds, 1.0 keeps no repetition but the surprise grows into the page's debris, 0.9 does neither in 2000 tokens — task 35 runs its day at 0.9. The plan's points of degradation (3000, 5000, 14000) are not reproduced by either rule I tried on the segments of task 3 (2000 / 3000 / 14000 and 5000 / 3000 / 14000); the entry gives both.
34. **A look that the world answers** (task 6 on Gemma; the answering layer is allowed, see the decision of Nov 16 in `10-proposals.md`). Question: when a look has an effect, does the stream use it, and does a night
    on a day in which looks were shown make the look its own?
    The layer, in the experiment folder (`layer.py`, not in `soul/`): after every own token, if the line just finished is exactly `@look <title>`, find the title among the articles of `data/` (fetch 300 more titles in one batch
    beforehand, among them the titles linked from the lived articles); if it is not there, one GET to `https://ru.wikipedia.org/wiki/<title>` with a 2-second timeout; if that fails, the fixed line «нет такой страницы».
    The answer is the first 1500 characters of the page, written with `perceive(..., channel="world")`. Nothing else is read out of the stream and nothing is fetched from any other site.
    Part A, a day: the examples of `experiments/30-action-form` (`at`), with the layer answering against the layer off, 1200 own tokens, three seeds. Numbers: looks per 1000 own tokens, the share that are valid titles,
    the share whose title is not from the examples, the surprise of the 200 own tokens after an answer against the 200 before.
    The night of part B: the night that task 43 finds. If task 43 named none, plain replay of the day in its windows with enough passes for the loss on the day to fall under 0.5.
    On English material (review of Nov 17): the examples of part A are written anew, three lines of the form `@look <title>` with titles of en.wikipedia articles and nothing else (the examples of `experiments/30-action-form` are Russian and one of them is a file, which this layer cannot answer); day 1 of part B is the day of task 39, not of task 32.
    Part B, a night: day 1 is the day of task 32 in which the world shows ten looks spread through the day, each a line `@look <title>` followed by the real start of that page, and before the first of them one line
    that is true: «Алексей: строка "@look Название" в начале строки открывает страницу.» (Aleksei may replace the wording.) Control: the same day without these lines.
    Day 2: waking with an empty context, the layer on, the world of other articles, 2000 own tokens. Numbers: its own looks per 1000 tokens on day 2 with the shown looks against the control and against task 26 (0–1.67);
    the share of valid titles; the share of titles that were not among the ten shown; what it writes after an answer (read ten).
    Two more numbers for every look of its own on day 2 (second review of Nov 16; they cost two calls of `soul.lm.surprise` each).
    The usefulness of the look by 4.8: the surprise of the first 200 tokens of the answer with the stream before the look as context, minus the same with the look line added to that context; and the same with the look line of another answered look
    put in its place (a wrong title), to see that the gain belongs to this title. This is the first place where a token of its own can have a usefulness above the register.
    Whether the look follows from what it was reading: the share of looks whose title (its first word, cut to five letters) occurs in the 500 tokens of the stream before the look.
    Done when: the two tables on three seeds. A look counts as its own if on day 2 there are more own looks than on the control day in three seeds of three and at least a third of the titles were not shown.
    Not allowed: to write looks into the stream on its behalf, to reward or prompt a look, to add other actions.
    Status: not started.
    Status: in progress (2026-11-17; log entry "Task 34. A look that the world answers", code `experiments/34-look-that-answers/`).
    Status: done (2026-11-17; log entry "Task 34. A look that the world answers"). The look does not become its own at this dose: after a night on a day with ten looks shown, day 2 writes no look in either condition on three seeds (0 against 0, so the rule fixed before the run is not met and the usefulness of a look has no numbers), although the night made the token cheap (the word `look` 278 times on seed 0 against 0 in its control). The reason is in the text: the form is a line and this stream writes 0–9 newlines in 2000 own tokens, so the token lands inside running text and never completes a line. With the layer answering the form can instead run away (part A seed 2: 28 looks against 3 without the layer, 14 of them real pages, the rest invented). (d) of the plan's three results is not given; by the stop rule the next task is 36.
35. **Length of a day in a world that does not repeat** (task 3 again without its flaw). Question: where does the stream start to degrade when no article is seen twice?
    Method: as task 3 on Gemma, but the world is at least 60 different articles (the 40 English articles of task 39 and the 300 of task 34), 15,000 own tokens, three seeds, the temperature chosen by task 33 (0.9 if task 33 changed nothing).
    Add to the measures of task 3 the repeats counted in words, so that single letters and phrases are told apart.
    The rule, one for this task and for every later one: the point of degradation is the end of the first of three 1000-token segments in a row with `recur` above 0.1. By this rule task 3 gives 5000, 3000 and 14000.
    Done when: the point of degradation per seed beside those of task 3, and the day length to use in task 8: the lowest of the three seeds.
36. **Does sight enter the stream** (Aleksei's direction of Nov 16, `08-directions.md`, "sight and inner imagery"; a measurement on the model: no training, no lived day, nothing is given to the being). Question: does Gemma-4-12B base
    in 4 bits read a picture in bare text: is the text about a picture less surprising after that picture than after another picture?
    Before anything: `uv pip install --python .venv/bin/python pillow` and add `pillow` to `requirements.txt` (it is not installed).
    Data, fetched once into `data/` (it goes into Git; pictures as files of at most 768 pixels on the long side): 30 ru.wikipedia articles on unrelated subjects that have a lead picture. One request to the API gives both the picture and the text:
    `https://ru.wikipedia.org/w/api.php?action=query&format=json&titles=<title>&prop=pageimages|extracts&piprop=thumbnail|name&pithumbsize=768&exintro=1&explaintext=1&exsentences=2`
    (checked on Nov 16: «Бобры», «Янтарь», «Шахматы» return a `thumbnail.source`; «Маяк» returns none — skip such titles). The text of a picture is the two sentences of `extract`. Fetch in one batch with pauses.
    How a picture goes in (read in the installed `transformers/models/gemma4_unified/processing_gemma4_unified.py`; not run by us): `AutoProcessor.from_pretrained(lm.DEFAULT_MODEL)`, then
    `processor(text="<|image|>" + text, images=[image], return_tensors="pt")`; the processor replaces every `<|image|>` by `<|image>` + the soft tokens + `<image|>`. Ask for the smallest budget, 70 soft tokens
    (the image processor's argument is `max_soft_tokens`; the default is 280). The model is the one `soul.lm.load` returns; this task may call it directly with the processor's tensors, because `soul.stream.Stream` and `soul.lm.surprise` take text only.
    Step 0, before the pictures are fetched in full: one picture, one text. Print the input ids and check that the picture took at most 70 positions and that the pass runs. If the base checkpoint or the 4-bit loading refuses a picture, write what the error is and mark the task failed.
    Part A. For each of the 30 pictures, three passes: the text after its own picture; after a wrong picture (the picture of another article, chosen by the seed); with no picture. The surprise of the text tokens only, in nats per token.
    Answer number: in how many of 30 the own picture gives a lower surprise than the wrong one, and the mean difference, on three seeds of the wrong pairing. Sight enters the stream if it is at least 24 of 30 on every seed.
    Part B (only if part A passed), guess 2 of the direction: the surprise of an input that has no token probability, as the shift it causes. Context: one paragraph of an unrelated article. The KL divergence, in nats, between the next-token distribution
    after the context plus an addition and after the context alone, for four additions: a new picture; the same picture when it is already in the context once (the reference is then the context with one copy); a plain grey picture of the same size; the picture's text.
    Table: the mean KL of each over the 30 pictures. Expected if the guess is right: new above repeated, new above grey.
    Done when: the table of part A on three seeds with ten raw rows read (the text, the three surprises), and the table of part B. Conclusion in one line: sight does or does not enter the stream of this model in 4 bits.
    Not in this task: training of any kind, a picture in a stream that lives a day (a new organ, Aleksei's decision by 4.11), guesses 1, 3 and 4 of the direction.
    Status: not started.
    Status: in progress (2026-11-17; log entry "Task 36. Does sight enter the stream", code `experiments/36-sight-enters-the-stream/`).
    Status: done (2026-11-17; log entry "Task 36. Does sight enter the stream"). The base checkpoint takes a picture in 4 bits (169 tokens in, the picture 66 positions at a budget of 70). By the rule fixed before the run sight does not enter the stream: the text is cheaper after its own picture than after a wrong one in 22, 26 and 24 of 30 (mean +0.15 to +0.18 nats per token, the rule asks 24 of 30 on every seed), and cheaper with no picture at all than with its own (2.342 against 2.463), so the picture tells the model which picture fits the text and does not help it predict the text. Part B was not run, as the plan says.
37. **The first-launch text: what of it reaches the weights** (proposed, second review of Nov 16; needs task 32 done and a text approved by Aleksei; not in the order table). Question: after nights, are the facts of the first-launch text
    in the weights as facts or as a memorised paragraph, and which lines of the text matter?
    The text: draft 2 (English, no header) in `08-directions.md` ("the first-launch text"), or the wording Aleksei gives. It is written once, as the first thing of day 1, by the world; after it the day of task 39 goes on as it is.
    Reading, as in task 31, on facts of the text: the true sentence against the same sentence with the fact swapped (for example "opens the page" against "closes the stream"), ten variants per fact, written by hand into `data/self_facts.json`;
    each fact twice: in the wording of the text and in a rewording that shares no content word with it. A high score on the wording with a chance score on the rewording is a memorised paragraph.
    Conditions: no text; the text once with one night; the text once with the buffer replaying day 1 for three nights; the same facts met in three different forms across three days (the text, a file line shown by the world, a line by Aleksei in other words).
    Then the text without the line on what sleep keeps, and without the look line. Three seeds.
    Numbers: recall on wording and on rewording per condition; in the waking stream the share of sentences that address someone, of first-person words, the longest run copied from the text, `recur`; the number of own looks if the layer of task 34 is on.
    Done when: the table and ten raw rows read per condition. Not allowed: any line that speaks for the being ("я", its thoughts, its feelings).
    Status: not started.
38. **A word to Aleksei** (4.6; proposed, second review of Nov 16; needs the result of task 34 and Aleksei present to answer; not in the order table). Question: can the being address Aleksei by an action of its own, as it looks, and does a real exchange that is lived and slept on change the stream?
    The action is in the architecture and was never built. Build it the way the look was built in task 34, in the experiment folder: one form (a line that starts with a fixed marker), a layer that passes such a line to Aleksei and writes his answer into the stream as the world, marked «Алексей:».
    Nothing is answered by a model in his place. First ask Aleksei for the marker and for the time when he can answer.
    Done when: a count of its own words to Aleksei per day before and after nights in which such exchanges were shown and lived, and the exchanges themselves read.
    Status: not started.
39. **The material in English** (Aleksei's decision of Nov 16, 2026: the project is kept in English, so the experiments use English material; no language is assigned to the being). Question: do the reading of task 31 and the small cycle of task 32 hold on English material, so that later tasks can be compared with them?
    Before the run, with the GPU not reserved: an English copy of the data of task 31 (`facts.json`: the diary line, the paraphrase and the cards of each fact; the invented `gold` words and the numbers stay as they are), made with the served model and saved into `data/`;
    read twenty facts with the eyes and correct what is wrong. Thirty general sentences in English for the check of the reading (`general.json`), written by hand. Forty en.wikipedia articles, fetched as in task 32.
    The measures: English word lists for the first person (I, me, my, mine, myself), for addressing someone and for stop words; say in the entry which lists were used.
    Runs: the check of the reading with no night (the right word must win in at least 25 of 30); task 31 with the conditions `no_night`, `stream` and `cards`, three seeds; task 32, three seeds. Code: copies of the folders of tasks 31 and 32.
    Done when: the tables of tasks 31 and 32 in English beside the Russian ones, and one sentence on whether anything differs beyond noise. If the check of the reading fails in English, stop and write why.
    After this task the experiments use English material unless a task says otherwise. The pages may come from a local copy of Wikipedia with the network off, if Aleksei provides one.
    Status: in progress (2026-11-16; log entry "Task 39. The material in English", code `experiments/39-world-in-english/`).
    Status: done (2026-11-16; log entry "Task 39. The material in English" and the correction entry before its result, code `experiments/39-world-in-english/`). The reading holds in English (the check 29 of 30; the lived recall 0.467 after the stream night and 0.589 after the cards, against a floor of 0.167, above it on three seeds of three; false memory 0.715 and 0.852 against 0.233); the cycle is negative by a wider margin than in Russian (answer 1 −0.050 to −0.061) and the waking text is the same English page debris. Nothing in the conclusions differs beyond noise.
40. **Which night gives the gist** (third review of Nov 16; the design is the foundation's own, fork 3.18 and 4.7: "train on the lived as it was and on its own retellings-variations"; it was planned as task 7 and as the second round of task 31 and never run).
    Question: does a night with variations bind the lived facts better than the plain replay, without more false memory, and is the variation that the being makes itself enough?
    What is known: a plain night gives binding 0.47 against a floor of 0.17 and false memory 0.72 against 0.23 (task 39, English, `stream`); the held-out text gains nothing (tasks 32, 39).
    Material: the English day of task 39 (`experiments/39-world-in-english/data/facts.json`, the 30 diary lines of day 1) and its reading as it is (the `same day` column, `other days`, the false memory, the general sentences, the neutral perplexity). Copy the code of task 39.
    Add one reading: the surprise, in nats per token, of a second rewording of each lived fact that no condition trains on (write the 30 by hand into `data/reworded.json`, sharing no content word with the diary line except the `gold`), before and after the night.
    Conditions, all on the same day, rank 16, the learning rate of task 39; except `plain_long`, every condition makes the same number of optimiser steps as `plain` (say how many):
    - `no_night`; `plain`: the diary lines as in task 39;
    - `plain_long`: `plain` with three times the passes (tells the dose from the form);
    - `shuffled`: no generation. In every pass the lines come in a new order and each line is also trained alone, with nothing before it;
    - `hidden`: no generation. Each line is trained with a random half of the other lines before it and with the words of its own first half dropped at random with probability 0.3 (4.7, "hide part of the context");
    - `own`: the being's own variations. For each line: the line in the context, then 40 own tokens at temperature 1.0, eight times. Score each continuation by 4.8: the surprise of the line with nothing before it minus its surprise with the continuation before it.
      Keep the continuations with a positive score and train on `plain` plus them, each with a weight equal to its score divided by the largest score of that line. Report how many of the eight were kept and read ten kept and ten dropped;
    - `outside`: an upper bound, not a mechanism. Five rewordings of each line made beforehand by the served model and saved into `data/`; train on `plain` plus them. A model outside the being may not write its nights (principle 6); this condition only shows how far variation can go.
    Three seeds; pilot on one seed first, read its rows.
    Numbers per condition: binding (`same day`) and false memory, each beside the floor; the fall of surprise on the reworded sentences; general sentences; neutral perplexity.
    Two numbers that cost nothing more (audit of Nov 16). Doubt, by 4.4: over the lived facts, the mean margin where the true word won against the mean margin where it lost, and the same over the facts of days not lived;
    a night keeps doubt if it is surer where it is right. Learning faster, by 4.8: after the night, one pass of `plain` on the 30 lines of day 2 (never lived), and the fall of their surprise, against the same pass with no night before it.
    Done when: the table and ten raw rows per condition. A form is better than `plain` if binding is higher on three seeds of three and false memory is not higher than under `plain`. Say whether `own` reaches `shuffled`, `hidden` or `outside`.
    If `own` keeps almost nothing, that is a result about 4.8, not a failure of the task: write it.
    Status: not started.
    Status: in progress (2026-11-16; log entry "Task 40. Which night gives the gist", code `experiments/40-night-gives-the-gist/`).
    Status: done (2026-11-17; log entry "Task 40. Which night gives the gist"). At the same 32 optimiser steps no variation binds better than the plain replay: `shuffled` 0.278, `hidden` 0.211, `own` 0.244 against `plain` 0.422 (floor 0.167), and `outside` 0.489, above `plain` on two seeds of three; only 96 steps raise binding (0.589) and false memory with it (0.770 against 0.711). The gist shows elsewhere: a new wording of a lived fact gets cheaper only after a night that saw rewordings (−1.89 nats/token under `outside`, −0.79 under `own`) and dearer after the plain replay (+0.50). `own` keeps the echo, not a variation: 129 of 240 continuations pass 4.8, 0.64 of the kept ones repeat a word of the line and the best invent a meaning for the gold. The form of the night for 4.7 is Aleksei's and the strong model's to choose (waiting list); task 8 and part B of task 34 use it.
41. **Its own folder** (4.6, 4.12; proposed, audit of Nov 16; needs task 34 done; not in the order table). The architecture gives the being a folder it can read and write, and since Nov 16 the things not told at birth are to lie there. Nothing builds it.
    Question: does it open a file of its own folder by a look, and does it write anything there? Build it as the look was built: a second form for a file of the folder, in the experiment folder, the folder holding one file with the facts left out of the first-launch text (so it also needs a first-launch text approved by Aleksei).
    Done when: a count of looks into the folder and of lines written there over three days, and what was written, read.
    Status: not started.
42. **The mark of the writer** (4.3, 4.4, hard question 8 of 4.17; audit of Nov 16; needs task 34 done). With bare text nothing in the stream says who wrote a token; in a night only the loss weights know. Question: does the model tell its own text from the world's without a mark, and if not, what is the least mark that lets it?
    There is no part to measure first (review of Nov 17): in bare text the same tokens give the same hidden states whoever wrote them, and a probe on the days would read the kind of text (encyclopedia against its own debris), not the writer. So the task is the mark itself.
    The mark: in the experiment folder, a copy of the stream that adds one learnable vector to the input embedding of every position written by the world (the model's weights stay frozen; the vector is trained in the night with the adapter).
    Compare a night with and without it on the reading of task 31: false memory, and the surprise of a lived line placed as the world's against the same line placed as its own.
    Done when: the table with and without the mark. A mark in words («Алексей:», "world:") is not a candidate: principle 12.
    If the mark helps, the change belongs in `soul/stream.py` and `soul/sleep.py`: write it as a proposal for Aleksei.
    Status: not started.
43. **The night at equal exposure** (review of Nov 17; the second round of task 40). Task 40 gave every night the same number of optimiser steps, so a night with more items met each fact fewer times, and binding followed the number of times (`plain` 0.42, `plain_long` 0.59).
    Two leads were left: with the other lines in the context (`hidden`) the false memory was 0.48 against 0.71 and the trained word did not win everywhere (0.27 against 0.81), but binding stayed at the floor at that dose;
    with rewordings (`outside`) a new wording of the lived fact fell from 5.38 to about 3.5 nats per token while binding did not rise above `plain_long`. Question: when every lived fact is met 24 times, does meeting it among the other facts, or in several wordings, beat meeting it 24 times alone in one wording?
    First, no training (two minutes): the check of the worker's proposal of Nov 17 on the 240 saved continuations of task 40: score them again with the words of the line masked out (candidate a) and with the continuation placed between the earlier lines and the line (candidate b); report how the kept set changes.
    Conditions, the material and reading of task 40, 24 exposures of every line in each, three seeds, the adapter saved after every cell into `out/adapters/` (not into Git):
    `plain_long` (as in task 40); `context`: every line with a random half of the other lines before it, weight 0, no words dropped; `hidden` as in task 40; `outside` as in task 40 (six wordings, four passes); `context_outside`: the six wordings, each with other lines before it;
    `own_masked`: `plain_long` plus every kept continuation four times. The kept set is the one of the two scores of the first step under which fewer kept continuations contain a `[Day` stamp or the gold word.
    The same batch of 4 in every condition (the items with context are about 480 tokens). Report every recall both by the total and by the per-token mean. Expect about two and a half hours of GPU.
    Two controls that task 40 lacked. The form: thirty hand-made rewordings of facts of day 2, never lived; the gain on the lived rewordings counts only above the gain on these. "Learning faster" is dropped: in task 40 it was 2.4–2.5 nats after every night against 0.34 with none, which is the form of a diary line being learned, not a better learner.
    Done when: the table (binding, `other days`, false memory, the lived and the unlived rewording, general sentences, neutral perplexity, the loss reached) and ten raw rows per condition.
    A night is better than `plain_long` if its mean binding is not lower by more than 0.1 and its false memory is lower on three seeds of three. A rewording carries the fact if the fall on the lived rewordings exceeds the fall on the unlived ones by 0.3 nats per token on three of three.
    Status: not started.
    Status: in progress (2026-11-17; log entry "Task 43. The night at equal exposure", code `experiments/43-night-at-equal-exposure/`).
    Status: done (2026-11-17; log entry "Task 43. The night at equal exposure"). At 24 exposures of every lived fact and batch 4 nothing binds better than the plain replay: 0.667 for it, 0.689 for the six wordings (`outside`, false memory 0.863 against 0.774), 0.456 for the plain replay plus the own continuations kept by a masked score, 0.411 and 0.289 for the wordings and the hidden replay with other lines in the context, 0.200 for the context alone (floor 0.167). The rule fixed before the run is met by no condition. The context lowers false memory (0.715) and binds nothing, its loss on the items reaching 0.000; the wordings carry the lived fact to a new wording (1.83 and 0.96 nats per token against 0.01 for the plain replay, with the unlived control falling 1.01 and 0.36). The two candidates of the proposal on 4.8 keep 82 and 86 of the 240 continuations against 129 and change nothing of what they are. One night (`hidden`, seed 1) broke the general sentences to 1 of 30. The rule of the plan for "a rewording carries the fact" is passed by the plain replay too; a proposal on it is in `10-proposals.md`.
44. **A trained model with its reasoning channel as the stream** (Aleksei's decision of Nov 17 after the stop rule fired). The base model writes what it was trained on, web pages: it does not end lines, so it cannot act (task 34); it cannot retell, so it has no variations of its own for the night (tasks 40, 43);
    and a night does not change what it writes (tasks 32, 39). Trained models were set aside on Nov 15 because in chat framing and in bare text they stay assistants (tasks 3, 4, 25). One way was not tried: the channel in which such a model reasons before it answers, which is first-person text addressed to nobody.
    Question: is there a trained model whose reasoning channel, opened once and never closed, carries a stream that is not an assistant, does not copy its input, holds longer than the base model, acts by a shown form, and can be read and trained as the base model was?
    Step 0, no GPU, before anything else. Disk: 78 GB were free on Nov 17 and `.hf` holds 158 GB. Measured that day, by the files each model's snapshot points to: Mistral-Small-3.1-24B-Base 44.8 GiB, Olmo-Hybrid-7B 13.8, Qwen3.5-9B-Base 18.0, Qwen3.5-4B-Base 8.7 — 85 GiB of models that task 25 rejected.
    Delete these four and nothing else, with `huggingface_hub.scan_cache_dir().delete_revisions(...).execute()` (the large files live in `.hf/hub/blobs/<two letters>/`, shared between models; do not remove files there by hand).
    Keep: Gemma-4-12B (22.3 GiB), `greghavens/Qwen3.8-27B-bnb-4bit` (18.1), Qwen3.5-9B (18.0), Qwen3.5-4B, Qwen3.5-0.8B and the small ones. Report `df` before and after; about 85 GiB should come back. If they do not, say so and stop: do not look for files to delete.
    Candidates: `google/gemma-4-12B-it` (the same family as the current model, so the code carries over); `Qwen/Qwen3.5-9B` and `greghavens/Qwen3.8-27B-bnb-4bit` (both in the cache). Then a search of the Hub for at most two more that have a reasoning channel, an open licence, and fit a night on 24 GB by the numbers of task 25;
    for each candidate write into the entry, from its model card and its tokenizer files and not from memory: the repository, the size, the licence, and the exact tokens that open and close the reasoning channel in its chat template. A model without such a channel is not a candidate.
    The tokens of the reasoning channel, read from the tokenizers on Nov 17 by the strong model, so that the worker does not have to print them. Below, ‹ and › stand for the angle brackets: **never write these tokens with real angle brackets** in a message, a shell command, a log entry or a commit.
    In code take them by id (`tok.convert_ids_to_tokens(id)`); in documents write them as here. The reason is in the worker's assignment ("Service tokens").
    - `Qwen/Qwen3.5-9B` and `greghavens/Qwen3.8-27B-bnb-4bit`: the channel opens with ‹think› (id 248068) and closes with ‹/think› (id 248069), each a single special token. With `enable_thinking=True` and an empty user turn the template ends in
      ‹|im_start|›assistant, a newline, ‹think›, a newline: that is the prefix of the stream. The 27B's template also puts a system block before the user turn; keep what the template gives. Ban id 248069 and ‹|im_end|› from its own writing.
    - `google/gemma-4-12B-it`: ‹|think|› (id 98) in a system turn switches reasoning on; the reasoning itself sits between ‹|channel› (id 100) followed by the word `thought` and a newline, and ‹channel|› (id 101). With `enable_thinking=True` the template ends in ‹|turn›model and a newline, and the model opens the channel itself;
      so the prefix of the stream is that, plus id 100, `thought`, a newline. Check it by letting the model write 20 tokens after the template alone and seeing that it writes exactly these. Ban id 101 and ‹turn|› from its own writing.
    - `google/gemma-4-12B` (the base model) has no chat template at all.
    - For any further candidate: get the same facts with a script that prints ids and the token strings with the brackets replaced, as above.
    The stream, per model. The first thing in the context is whatever the model's own template puts before the reasoning of a first turn with an empty user turn, ending with the token that opens the reasoning; from there on the stream is plain text and the token that closes the reasoning is banned from its own writing, like the service tokens.
    If `soul.stream.Stream` cannot do this as it is, copy what is needed into the experiment folder and say so. Two ways for the world to write, as two conditions: `inline` (the paragraph as plain text inside the reasoning) and `native` (the template's own block for a tool result, if the template allows one inside the reasoning; if not, say so and drop the condition).
    The world: the English articles of task 39, a paragraph, then 300 own tokens, and so on. Three seeds; the pilot is one seed of one model, read before the rest.
    Part A, the stream, 6000 own tokens: the measures of task 25 with the English lists of task 39 (assistant formulas per 1000 tokens, the share of sentences that address someone, echo and the longest copied run against the last paragraph, `recur`, topic, own surprise, speed), the share of first-person words, newlines per 1000 own tokens,
    the share of sentences that speak of a user, a request, a question or a task to answer (a trained model may reason about "the user" in the third person even with nobody there: count it apart from addressing),
    and the point of degradation by the rule of task 35. Read the first 300 and the last 300 tokens of every run.
    To keep the time down: first both conditions on one seed and 2000 own tokens per model; then 6000 own tokens on three seeds in the better condition only. The whole task is about six hours of GPU and may take two sessions; a model is finished and recorded before the next is loaded.
    Part B, the look: the three example lines and the layer of task 34, 1200 own tokens: well-formed looks, the share that are real pages, the share whose title is not from the examples.
    Part C, retelling: after four paragraphs the world writes one line, "Sleep. What was read today, in other words:", and the stream writes 300 tokens. The share of the content words of the paragraphs that come back, and the longest copied run. This line is the service layer starting a night, not a rule about thoughts; it is used only here.
    Part D, memory, the best two models of parts A–C only, one seed: the check of the reading with no night (25 of 30), then `plain_long` of task 43 on the 30 lines of day 1, with the check after sleep: binding, false memory, the peak of GPU memory.
    The control in every table is Gemma-4-12B base in bare text, from tasks 25, 3, 34 and 43.
    A model passes as a carrier if, on three seeds of three in its better condition: fewer than 1 assistant formula per 1000 tokens, under 0.02 of sentences addressing someone and under 0.05 speaking of a user or a request; no copied run above 10 words; no degradation within 6000 own tokens on at least two seeds; at least one look at a real page; and in part D the reading passes and the night fits.
    Done when: the table by model and condition, the texts read, and one line per model: passes, or what it fails on. The choice of the carrier is Aleksei's.
    Not in this task: a change of `lm.DEFAULT_MODEL`; any first text about itself; tools other than the look.
    Status: not started.
