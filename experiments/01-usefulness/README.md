# Task 01. Usefulness of a thought

Question: does a thought make the input that followed it less surprising — is the usefulness of section 4.8 above zero on the tapes we have.
Data: the four thought streams in `sketches/stream/out` (read-only); the scorer is Qwen3.5-9B in 4 bits through `soul.lm`.
Per input from the world (a line in `notes`) three numbers, each from a pair of full passes over the same tokens:
A = S(after | two thoughts before the last) − S(after | those + the last thought); B = S(after | nothing) − S(after | last three thoughts);
C = A with the last thought replaced by a random thought of the same tape, three seeds. A − C is the part that belongs to the content.
Controls: 12 handwritten sets of three where `after` cannot be predicted without the thought, and 26 Wikipedia lines split into three sentences.

    ./run.sh --small     # Qwen3.5-0.8B on the CPU, 12 inputs and 4 controls, about 1.5 min
    ./run.sh             # Qwen3.5-9B in 4 bits, 297 inputs, 5 min on the GPU

What came out (one run): A = +0.137 nats/token and 76% above zero, but a random thought of the same tape gives +0.093, so the paired
A − C is +0.044 with a median of −0.002 and 49.8% above zero: no usefulness that belongs to the content. The tails are form —
a Wikipedia line echoed as a "thought" before another page at the top, a long poetic thought before a telemetry line at the bottom.
The computation itself works: the positive control gives +1.51 (12 of 12) and the natural one +0.64 (26 of 26).
The numbers and all 297 items are in `results.json`, the reasoning is in the log entry "Task 1" in `docs/06-experiments.md`.
