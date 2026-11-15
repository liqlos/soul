# Task 25. Which model carries the stream

Question: which of Qwen3.8-27B (4 bits), Qwen3.5-9B-Base and Gemma-4-12B (base) holds a stream with no first text about itself that does not turn into an assistant,
does not copy the last input and does not fall into a rut, and does a training step of the adapter fit next to it on the 24 GB card.

Run: `./run.sh --small` — a check on the CPU (Qwen3.5-0.8B); `./run.sh` — the whole comparison on the GPU (about an hour; the 27B first, then the two smaller models at the same time,
then their training probes). `python report.py` prints the table from `out/results_*.json`. The raw texts are in `out/texts_*.json`. The world is in `data/world.json` (`fetch_world.py`).

Result: see docs/06-experiments.md, entry "Task 25".
