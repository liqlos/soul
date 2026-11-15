# Task 03, reopened on Gemma-4-12B. Length of a "day"

Question: how does the stream change as working memory fills up — where, if anywhere, does it start to degrade?

Run: `./run.sh --small` — a check on the CPU; `./run.sh` — on the GPU (2 h 12 min, three seeds of 30,000 tokens).

Method: `soul.stream.Stream(lm.DEFAULT_MODEL, tok, framing=None, temperature=0.9)`, no first text, no limit. The world is consecutive paragraphs of the five ru.wikipedia articles of `data/world.json`
(twelve paragraphs per turn, the article's paragraphs repeated to fill them), and between the articles the being writes 300 tokens alone (a quiet stretch). 30,000 own tokens per run in segments of 1000,
plain sampling, three seeds. Per segment: `recur` (repeated 10-token shingles), the echo of the paragraph just before, the longest copied run from any of the last four world texts,
the topic against the current and a foreign article, the mean own surprise, and where in the stream the segment lies.

**Result: 30 thousand tokens run in a row, and the stream does not stay intact.** By the rule fixed before the run, all three seeds degrade, but at 3,000, 5,000 and 14,000 own tokens — a range of four times,
not one wall. The way it degrades differs by seed: one collapses to single letters for hundreds of tokens, one recites the chess article back (copied run 43 words), one falls into a dictionary rut of invented entries.
What they share: the article's words stop reaching the text (topic 0.28–0.53 at the start, 0.00–0.07 at 30 thousand). A flaw: to fill 78K tokens of context the five articles were fed in five times, so part of the
repetition may be copying a world seen five times, and this run does not separate that from running out of working memory.

The numbers: `out/results_gemma12.json`; texts: `out/texts_gemma12.json`; observer logs: `out/stream_gemma12_*.jsonl`.
Details, the curve and the raw examples: the entry "Task 3, reopened on Gemma-4-12B: length of a day" in `docs/06-experiments.md`.
