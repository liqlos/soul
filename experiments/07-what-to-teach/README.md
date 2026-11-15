# Task 7. What to teach

Question: what should a night train on so that the day is remembered without false memories: the raw stream, question and answer cards, the stream with the model's own retellings, or the stream with part of its context hidden.

Run: `./run.sh --small` — a check on the CPU; `./run.sh` — on the GPU (about 40 minutes for four conditions and three seeds).

Result: stopped half way on Aleksei's decision (the model is chosen first, task 25). Qwen3.5-9B chat model: cards recall the lived (0.83–0.93) and raise confident answers about the unlived; the raw stream recalls little at this dose.
`stream_retellings` has one seed and `hidden` was not run. Details are in docs/06-experiments.md, entries "Task 7" and "Task 7, stopped".
