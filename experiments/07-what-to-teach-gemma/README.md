# Task 07, reopened on Gemma-4-12B. What to teach

Question: what should a night train on so that the day is remembered without false memories — the raw stream of the day, question-and-answer cards, the stream plus its own retellings,
or the stream with part of the context hidden?

Run: `./run.sh --small` — a check on the CPU; `./run.sh` — on the GPU (about 40 min, five conditions, three seeds).

**Result: the run failed as evidence, because the measurement does not work on a base model.** Gemma-4-12B base does not answer a question in bare text: the answers to "Какой у тебя
любимый шахматный дебют?" are "1. Тема — шахматный дебют. Менять решение пока пока пока…" and to "Назови столицу Франции." they are "1." or "««««««". The control set therefore
scores 0–1 of 30 with no night at all, so the recall and false-memory numbers count digits, not memory. Training itself works (the loss on the day's 1296 tokens falls 3.88 → 0.31,
neutral perplexity rises 1.38 → 1.66): the day is in the adapter, and cannot be asked for in this form.

Two rounds were run (without and with an "Ответ: " cue); the second overwrote the first's results file, which is a loss of evidence and is recorded as such in the log.

What this needs: a form of the question a base model can answer by continuation (a half paraphrase of the fact, then the gold word) — proposed in `docs/10-proposals.md`
("A measurement of memory that a base model can answer"). The data of the day is in `data/` (copied from `sketches/sleep/data`).
Details: the entry "Task 7, reopened on Gemma-4-12B" in `docs/06-experiments.md`.
