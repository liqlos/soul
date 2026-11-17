# Sessions — short digests

One entry per working session, newest last. Written on Aleksei's request; it is a digest only.
The detailed results are in [docs/06-experiments.md](docs/06-experiments.md), the state of the tasks is in
[docs/05-plan.md](docs/05-plan.md), the proposals are in [docs/10-proposals.md](docs/10-proposals.md).

## 2026-11-15 → 11-16. Tasks 4, 26, 27, 3, 28, and 7 (failed)

Six tasks, five of them finished, all committed, GPU returned, `bin/check.sh` says "All good."

- **Task 4, form of a thought (reopened on Gemma-4-12B).** A first text is not copied back: at most 0.28 of its words come back and the
  longest copied run is 14 words. It does not become a thought either: the first person that appears belongs to a borrowed genre — a
  poem-like monologue, a dialogue with an invented Aleksei, an astronomer's memoir, pronouns quoted from a syntax textbook — rides on one
  seed of three and is gone by the end of 1200 tokens. `experiments/29-thought-form-gemma/`.
- **Task 26, form of an action.** None of the five forms reaches the decision number: the best is 1 run of 3, and there the argument is
  copied from the example while the answer is invented. Without a service layer that answers an action, the second half of the question
  cannot be measured; a proposal is in the log. `experiments/30-action-form/`.
- **Task 27, long context and chunked loss.** The wall is not the model but the logits over the whole 262K vocabulary. Computing the loss
  in chunks of 256 is the same computation at the same speed and raises the longest piece that trains in one night from 4096 to 8192
  tokens (19.0 GiB). A day of 32K trains in four pieces of 2048 at 11.2 GiB in about 15 s after the stream is built. 8 bits still does
  not fit a night. `experiments/27-long-context/`.
- **Task 3, length of a day (reopened).** 30 thousand tokens ran in a row (78.7K in the context), but the stream does not stay intact:
  repetition starts somewhere between 3 and 14 thousand own tokens, and differently per seed — single letters, recitation of the page,
  a dictionary rut. What they share: the article's words stop reaching the text (topic 0.28–0.53 → 0.00–0.07). Task 2 is therefore not
  marked done. `experiments/03-day-length-gemma/`.
- **Task 28, usefulness of a thought.** Its own text before an input lowers the surprise of that input by +0.021 nats/token, but a random
  own text does the same by +0.017, so the paired effect is +0.004 with half the values above zero. The register again, not the content:
  the top cases are the ones where the text repeats the same article, the bottom ones are text in another language. `experiments/28-usefulness-gemma/`.
- **Task 7, what to teach — failed, and the failure is the measurement.** Gemma-4-12B base does not answer questions in bare text: the
  control set scores 0–1 of 30 with no night at all, and the raw answers are "1.", "««««", "1555555". Training itself works (the day's
  loss 3.88 → 0.31, neutral perplexity 1.38 → 1.66), so the day is in the adapter but cannot be asked for in this form. `experiments/07-what-to-teach-gemma/`.

**Mistakes of the session.** The second round of task 7 overwrote the first round's results file — a real loss of evidence, recorded in the
log entry. I once edited `NOTES.md` (a foundation file) and reverted it before committing. I once created an experiment folder with a typo in
its name and deleted it.

**Proposals waiting for Aleksei's decision.** (1) A service layer that reads an action out of the stream and writes the world's answer back —
needed by tasks 26, 6 and 8; it gives the being a new ability, so it is his call. (2) A form of memory measurement that a base model can
answer by continuation (half a paraphrase, then the gold word), replacing the question-answer form for tasks 7, 13, 14, 15 and 22.
(3) My own correction: the skeleton's `run.sh` is not buggy — the reservation stayed because I took it by hand before the run.

**Where to start next time.** Task 6 (a world that can be explored), and better after a decision on the service layer; the alternative that
needs no new ability is task 5 (the input-by-surprise gate, reopened on Gemma).

## 2026-11-16. Research only: sight and inner imagery

No experiments, no GPU. On Aleksei's request the direction "an inner picture in the same weights as the inner voice" was searched and read, and written into
`docs/08-directions.md` (the section of Nov 16 on sight and imagery) with the sources in `docs/07-reference.md`. No such model exists; the closest work (Mirage, Latent Sketchpad, LatentUM) fails the removal test
in two independent papers of 2026. Gemma-4-12B takes raw picture patches and sound into the same space as its tokens, so four cheap checks without training are listed; none is run, none is in the plan yet.

## 2026-11-16. Second review: sources checked, plan tightened, task 36 added

No experiments, no GPU. Strong model, on Aleksei's instruction.
- **Correction to the entry above.** It said the imagery of existing models fails the removal test "in two independent papers"; the checked count is five papers of 2026 (`docs/07-reference.md`, "The negative results").
  The imagery section of `docs/08-directions.md` was rewritten from checked sources only; two arXiv numbers that had been written from memory were confirmed, several statements were narrowed or removed.
- **Rule added on Aleksei's instruction:** nothing goes into the documents from memory (`AGENTS.md`, `prompts/worker.md`). Old "from memory" citations were checked where possible (Pezdek 1997 in 4.4; three sources in `07-reference.md`).
- **Plan.** Task 31: the recall column now uses wrong words of the same lived day, so it reads binding and not familiarity. Task 32: how to name its result. Task 34: the usefulness of an own look by 4.8 and whether a look follows from the text.
  New paragraph in the plan head: what any night gives trivially and what counts as evidence. New task 36 (does sight enter the stream), step 5 of the order. Details: `docs/10-proposals.md`, second entry of Nov 16.
- **Next:** the worker starts with task 31. Needed from Aleksei: the three items listed at the end of the proposals entry.

## 2026-11-16. Task 39: the material in English

One task, done, committed, GPU returned, `bin/check.sh` says "All good."
- **Task 39, the material in English.** The English material was made first: `facts.json` (120 facts of task 31 translated by templates — the plan named the served model, see below), 30 general sentences written by hand and checked against the en.wikipedia pages, 40 en.wikipedia articles, the article "Bread" as the neutral text, and the English word lists. The check of the reading passes: 29 of 30 with no night, as in Russian.
  The reading holds in English and more clearly than in Russian: the lived recall is 0.467 after the raw stream night and 0.589 after the cards, against a floor of 0.167, above it on three seeds of three (Russian 0.334 on two of three and 0.511, floor 0.211); false memory 0.715 and 0.852 against 0.233; by the per-token mean 0.233–0.300 and 0.500, so part of the total is the length of the true sentence.
  The cycle is negative by a wider margin than in Russian: answer 1 (held-out minus never-lived) −0.050 / −0.061 / −0.057 (`world`) and −0.057 / −0.044 / −0.054 (`all`), because the leads of other articles gain more (0.066–0.148 nats) than the held-out paragraphs of the lived ones (0.009–0.098). The nine waking texts are the same English page debris as with no night (Parkinson's grant, Sunderland press release, Miami Beach estate), no word of the day's subjects, no copied run longer than four words. The topic measure works in English now and shows no difference (answer 2 from −0.01 to +0.062). `experiments/39-world-in-english/`.
- **What failed.** The first attempt at the check of the reading ran the whole main stage instead of the check: `run.sh` took `--stage` for itself and did not pass it to the script. I stopped it at 15 minutes; the partial file is kept as `out/results_interrupted_main.json`.
- **Mistakes of the session.** (1) That `--stage` bug, and with it 15 minutes of GPU. (2) Both stages write `out/results_<round>.json`, so the CPU check of the cycle collided with the memory one; the rounds are now named by stage. (3) I wrote "translated by the served model" into the log before checking that the served model worked; it did not, and the data were made by templates. The correction is a separate entry in the log.
- **The served model was down, and this is why.** Port 8096 was held by an orphan broker process (started 2026-11-15 10:14, reparented to `systemd --user`) while `gpu-broker.service` crash-looped 30,250 times on "address already in use". On Aleksei's instruction in this session I killed the orphan and restarted the unit; `/healthz` answers and `model_state idle` again. Until then every request to the served model hung.
- **Proposals added:** none.
- **Needed from Aleksei:** nothing new for this task. Still open from the review: the yes or no on the answering layer of task 34, the first-launch text in his own words, the decision on a cut of the tail after task 33. The verdict on the route (the plan's "How to read the three results") is his, not the worker's.
- **Where to start next time.** Task 33 (tail tokens and the temperature): its first half runs on the logs of task 3 with no GPU, its second half on the world of task 32; then task 34.

## 2026-11-17. Task 40: which night gives the gist

One task, done, committed, GPU returned, `bin/check.sh` says "All good."
- **Task 40, which night gives the gist.** Six nights on the same day (30 diary lines of task 39), 32 optimiser steps each, three seeds, plus `plain_long` with 96. No variation bound the lived fact better than the plain replay: `shuffled` 0.278, `hidden` 0.211, `own` 0.244 against `plain` 0.422 (floor 0.167), and `outside` (an upper bound) 0.489, above `plain` on two seeds of three; only three times the passes raised binding (0.589) and false memory rose with it (0.770 against 0.711, 0.233 with no night). The gist showed in the other column: a second, hand-made rewording of a lived fact got cheaper only after a night that saw other wordings of it (−1.89 nats/token under `outside`, −0.79 under `own`, −0.17 under `hidden`) and dearer after the plain replay (+0.50, up on all three seeds). `own` kept 129 of 240 continuations and they are echoes: 0.64 repeat a word of the line, 0.44 open a `[Day` stamp, the best invent a meaning for the gold («Хупонук» is police jargon for «silent calling»); of the dropped, none contains the gold. Doubt got worse after every night (margin where right 4.13 -> 1.39–3.54, where wrong −5.22 -> −1.80 to −4.92; on the unlived facts the wrong word wins by more). "Learning faster" as measured is the register: 2.44–2.58 nats/token on day 2 against 0.35 with no night, and the weakest night by the other numbers gives the smallest gain (1.71–1.98). `experiments/40-night-gives-the-gist/`.
- **What failed.** Nothing failed as a measurement; the reading still passes with no night (29 of 30). What did not work as the design hoped: the variation conditions, for the reason written in the entry (equal steps, unequal passes), and `own` as a source of variation at all.
- **Mistakes of the session.** (1) Three shell commands were issued with a 1 ms timeout and died at once; wasted time, no other harm. (2) I wrote one fabricated quote of a kept continuation into the log entry (d1_10) and corrected it against `out/own_pilot.json` before committing — the rule of Nov 16 is exactly about this and it caught me. (3) The `shuffled` builder crashed on a list-index bug in the CPU check, fixed before the GPU run. (4) The pilot's seed 0 was repeated in the main run on purpose, but the same seed does not reproduce exactly (`shuffled` 0.233 against 0.267) — recorded among the distortions.
- **Proposals added:** one — the usefulness of 4.8 keeps the echo; a score that tells an echo from an inference (three candidates, a check in two minutes on the saved continuations).
- **Needed from Aleksei.** (1) The waiting-list row for task 40 has fired: the form of the night that won goes into 4.7 — but nothing won by the rule, so this is a decision, not a transcription: what a night replays (plain, plain with more passes, rewordings, or a mixture), and whether the false memory that comes with the dose is acceptable. It is the strong model's and Aleksei's. (2) The verdict on the route stays his, not the worker's. (3) Still open from before: the first-launch text in his own words; the decision on a cut of the tail after task 33; the yes or no on the answering layer of task 34.
- **Where to start next time.** Task 33 (tail tokens and the temperature): the first half on the logs of task 3 with no GPU, then the second half on the world of task 32; after it task 34.

## 2026-11-17. Task 33: tail tokens and the temperature

One task, done, committed, GPU returned, `bin/check.sh` says "All good."
- **Task 33, the tail and the temperature.** First half, no GPU, on the logs of task 3: an own token above 6 nats (3.6–5.7% of the stream) is followed by *less* repetition than an ordinary one (0.020–0.063 against 0.268–0.569 of repeated 10-token shingles) and by *more* surprise (2.31–2.49 against 0.88–1.41 nats); the 50 tokens before it already repeat little. So the tail is not what breaks the stream — the rut is the low-surprise regime and the tail is the way out of it; no cut of the tail is proposed. Tail tokens are concentrated early (seed 0: 441 and 286 in the first two blocks of 5000, 48 in the last); in the 500 tokens before the plan's points they are above the average window on two seeds of three. Second half, GPU, English world of task 39, 2000 own tokens, three seeds: at 0.7 the stream recites itself into a rut inside 1000–2000 tokens (`recur` 0.19–0.46, surprise down to 0.45–0.75), at 0.9 nothing in 2000 (`recur` 0.00–0.03, surprise flat 2.0–2.6), at 1.0 no repetition but the surprise grows (2.17 → 2.98 and worse) into the page's debris (tail share up to 0.21). So a lower temperature moves the point *earlier*, and task 35 takes 0.9. `experiments/33-tail-and-temperature/`.
- **A discrepancy in the documents, not fixed by me.** The plan and section 5 name the points of degradation of task 3 as 3000, 5000 and 14000 own tokens; neither rule I can reproduce on `results_gemma12.json` gives them (first segment above 0.1 `recur`: 2000 / 3000 / 14000; first of three in a row: 5000 / 3000 / 14000). The entry gives both and uses the plan's numbers in the table. Fixing the line is Aleksei's, since both files are the foundation.
- **What failed.** The first pilot of the second half showed a flaw of my own making: the world loop showed each paragraph twice, so the stream copied and repeated at every temperature (that is the flaw of task 3 again). Thrown away and fixed before the real runs; the pilot's numbers are not used.
- **Mistakes of the session.** (1) I ran the first half before writing the entry, so the entry's expectation for the first half is written after the fact and says so. (2) The pilot of the second half was run with the paragraph loop wrong (each paragraph twice) and cost 8 minutes of GPU. (3) The first version of the second half measured per paragraph (150 tokens) instead of per 500 own tokens; killed after one temperature. (4) Twice I wrote shell commands with a 1 ms timeout by mistake; harmless.
- **Proposals added:** none. The plan asks for a proposal on a cut of the tail only if the tail is the cause, and it is not.
- **Needed from Aleksei.** (1) The waiting-list row for task 33 has fired: the decision on a cut of the tail in `soul.stream.Stream.think` — the measurement says a cut would remove the exits from a rut, so my reading is "no cut", but the shared code is his. (2) Still open: the form of the night for 4.7 after task 40, the first-launch text, the answering layer of task 34, the verdict on the route.
- **Where to start next time.** Task 34 (a look that the world answers): part A with the layer against no layer, part B a night on a day with ten looks, day 2 with the layer on; it needs the English titles of 300 more articles fetched before the run.

## 2026-11-17. Review by the strong model, no experiments

The documents were read through by a second model for contradictions; the fixes are in `docs/10-proposals.md` (entry "Consistency pass"). **Where to start next time is task 43, not task 34** as the entry above says: the fair second round of the night goes first.

## 2026-11-17. Task 43: the night at equal exposure

One task, done, committed, GPU returned, `bin/check.sh` says "All good."
- **Task 43, the night at equal exposure.** Three seeds, 21 cells, batch 4 in every condition, every lived line of task 39's day 1 met 24 times; 3 h 8 min of GPU (63, 63 and 62 min per seed and 2 min for the first step). No condition beat the plain replay by the rule fixed before the run: binding 0.667 for `plain_long`, 0.689 for the six wordings (`outside`, false memory 0.863 against 0.774), 0.456 for the plain replay plus the own continuations kept by a masked score, 0.411 for the wordings with other lines in the context, 0.289 for the replay with other lines in the context and words dropped, 0.200 for the context alone (floor 0.167). The context lowers false memory (0.715 against 0.774) and binds nothing — its loss on the items reaches 0.000, so it learns the mapping from that context to that line. Variation does carry the lived fact to a new wording: 1.83 nats per token under `outside` and 0.96 under `context_outside`, against 0.41, 0.21, 0.06 and −0.01 for the plain replay, with the never-lived control falling 1.01 and 0.36. The two candidates of my proposal on 4.8 (masked words, the continuation placed between the earlier lines and the line) keep 82 and 86 of the 240 continuations of task 40 against 129, and 31–44 per cent of what they keep still holds a `[Day` stamp or the gold; a night on the cleaner set binds 0.456 against 0.667 and takes 88 of its 280 steps for the echoes. One night broke: `hidden`, seed 1, general sentences 1 of 30, loss 0.007, both rewordings dearer by 4 nats — the case the check after sleep rolls back. Every night displaces the days not lived (unlived recall 0.044–0.081 against 0.137). `experiments/43-night-at-equal-exposure/`.
- **What failed.** Nothing as a measurement. The rule of the plan "a rewording carries the fact if the fall on the lived rewordings exceeds the fall on the unlived ones by 0.3" is passed by the plain replay too (0.76 / 0.88 / 0.70) and by every condition that trained, so it separates nothing; the absolute fall is what does. A proposal on it is in `10-proposals.md`.
- **Mistakes of the session.** (1) The first GPU run of seed 0 died on a `KeyError: 'd3_01'`: the rewording control of day 2 was read for all the unlived days, which have no hand-made rewordings; fixed, checked on the CPU, committed as `7c31d40`; about 4 minutes of GPU lost. (2) I wrote the result entry's numbers from the printed tables and then checked them against the results files, which caught three: 69 and not 66 stamp-or-gold continuations in task 40's kept set, and the sign of the mean fall for `plain_long` and `hidden` (the mean hides the damaged seed). Corrected before the commit. (3) Several shell commands were mistyped into `cd` chains and produced nothing; harmless.
- **Proposals added:** one — the floor on the absolute fall of the rewording rule.
- **Needed from Aleksei.** (1) The waiting-list row for task 43 has fired: the form of the night goes into 4.7 — and this task does not give a winner, it gives what each form costs (the plain replay binds most, the wordings carry the fact, the context lowers false memory and binds nothing), so this is a decision, not a transcription. (2) The row on the rule of 4.8 is half fired: the first step is in, the usefulness of a look (task 34) is not. (3) Still open from before: the first-launch text in his own words; the verdict on the route.
- **Where to start next time.** Task 34 (a look that the world answers): part A with the layer against the layer off on English examples, part B a night on the day of task 39 with ten looks. Part B needs the night that task 43 finds, and task 43 found no winner by its rule, so that choice is Aleksei's and is on the waiting list; if he has not decided, part A does not depend on it. The English titles of 300 more articles are fetched before the run.
