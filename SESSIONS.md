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
