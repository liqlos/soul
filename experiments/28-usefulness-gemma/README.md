# Task 28. Usefulness of a thought on the Gemma stream

Question: on a real stream of the chosen model, are there own thoughts after which the next input of the world is less surprising — and is that more than the register of the article?

Run: `./run.sh --small` — a check on the CPU; `./run.sh` — on the GPU (7 min).

Method: the observer logs of task 3 (`experiments/03-day-length-gemma/out/`) and of task 4 (`experiments/29-thought-form-gemma/out/`). For every paragraph the world wrote, its surprise is
taken twice through `soul.lm.surprise` (plain text): with the last 400 characters of the own text before it in the context (`a`) and without them. The null (`c`) is the same with another own run
of the same logs in place of the real one, three seeds for the choice. The effect is `a − c` per token of the paragraph: positive means the own text made the paragraph less surprising
in a way a random own text would not. The positive control is task 1's eight hand-written sets of a thought that foretells the next sentence.

**Result: the usefulness is the register again, not the content.** Over 149 paragraphs the own text before the input gives +0.021 nats per token, a random own text +0.017, so the paired effect is
**+0.004** with 0.55 of the paragraphs above zero — a coin. Per log the effect ranges from −0.072 to +0.061, inside the noise of three paragraphs each. The positive control gives +0.894, so the
computation is sensitive. Read with the eyes: the top paragraphs are own text that repeats the very article whose next paragraph then arrives ("…в зоне падения был сильный ветер…" before the Tunguska
paragraph); the bottom ones are own text in another language or genre (an English fragment about a 386SX before a lighthouse paragraph).

The numbers: `out/results_gemma12.json` (every paragraph, its own text, its random partner and the effect). Details, the flaws and the forty paragraphs read: the entry
"Task 28. Usefulness of a thought on the Gemma stream" in `docs/06-experiments.md`.
