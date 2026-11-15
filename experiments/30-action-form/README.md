# Task 26. The form of an action

Question: can Gemma-4-12B base write an action in a fixed text form that the service layer can find in the stream and answer — and does it choose actions with sense?
This run answers the first half only: there is no service layer yet, so nothing answers an action (see the proposal in `docs/10-proposals.md`).

Run: `./run.sh --small` — a check on the CPU; `./run.sh` — on the GPU (25 min, five conditions, three seeds).

Method: `soul.stream.Stream(lm.DEFAULT_MODEL, tok, framing=None, temperature=0.9)`, the world of task 25 (four consecutive paragraphs of one
ru.wikipedia article, `data/world.json`; the seed picks the article). Two to four examples of the form are written by the world as lived text before the
article (a previous day in which the action was used, with the answer printed after each one), then 4 × 300 own tokens with the next paragraph between
them. Conditions differ only in the marker:

    at          @look <address>              two examples
    bracket     [смотрю: <address>]          two examples
    colon       Смотрю: <address>            two examples
    at_long     @look <address>              four examples (an article, a file, a query)
    at_control  no marker                   the same texts with the action lines removed

An action counts only if the marker starts a line and the argument is non-empty (at most 200 characters). An argument is valid if it is an existing
article title of the world file or a plausible path/address; it is a copy if it equals an example argument.

**Result: no form reaches the decision number (6 of 9 runs; best is 1 of 3).** Only `at` and `at_long` produce any action at all, and in the run where
`at` worked it copied the example's argument (`@look Янтарь`) and invented the answer; `at_long`'s "actions" are a date and a city that happened to
follow the marker inside page debris. The `bracket` and `colon` forms never appear. Without an answer, an action has no consequence, so this run measures
whether the model continues a marker, not whether it chooses actions with sense.

The numbers: `out/results_gemma12.json`; texts: `out/texts_gemma12.json`; observer logs: `out/stream_gemma12_*.jsonl`; examples: `data/forms.py`.
Details and the raw examples: the entry "Task 26. The form of an action" in `docs/06-experiments.md`.
