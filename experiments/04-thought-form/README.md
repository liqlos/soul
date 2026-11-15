# Task 04. Form of a thought

Question: in the core, what form does the stream take — does a chat model stop answering "the user" when the first input says it is not an assistant,
does the framing change the form, and does a base model that was never brought up as an assistant stream as continuous text.
Method: `soul.stream.Stream`, temperature 0.9, one input at the start and nothing after it, 700 tokens written by itself, three seeds.
Six conditions differ only in the model, the framing and the first text (SELF with the rules of form, SELF_NOFORM without them, TRUTH — Aleksei's
first-launch text); `chat_form` is the condition of the core, the others are controls, and `base_plain` uses `Qwen/Qwen3.5-4B-Base`.
Measured on its own text: words that address someone, assistant formulas, marks of the native reasoning mode, repeated 10-token shingles
over the halves, invented lines that begin with "[", the mean own surprise, and how much of the first text comes back (`echo_of`:
share of output words found in the first text, longest copied run).

    ./run.sh --small     # Qwen3.5-0.8B on the CPU, 150 tokens, one seed, about 2 min
    ./run.sh             # Qwen3.5-9B in 4 bits and Qwen3.5-4B-Base, 700 tokens, three seeds, about 10 min on the GPU

What came out: a chat stream does not become a mind by being told it is not an assistant — it copies the first turn back (up to 94% of its words,
the whole text at once, six times in 700 tokens) and falls into a rut. The assistant form is strongest where there is nothing to copy:
`chat_assistant` gives refusals and "я могу объяснить…" (10.7 formulas per 1000 tokens); the base model gives 0. So the text about itself changes nothing;
the form of the stream does. The fall in addressing "the user" in `chat_form` is the copy of the instruction, not a change of form.

The numbers are in `results.json`, the full texts in `out/texts.json`, the observer log in `out/stream_*.jsonl`, the CPU check in `out/results_small.json`.
The details, the flaws and the proposal this led to are in the log entry "Task 4" in `docs/06-experiments.md` and in `docs/10-proposals.md`.
