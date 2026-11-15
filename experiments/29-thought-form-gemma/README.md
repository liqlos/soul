# Task 04, reopened on Gemma-4-12B. Form of a thought

Question: with the base model chosen by task 25, does a first text at the opening of the stream let it speak as itself,
or does it only get copied back?

Run: `./run.sh --small` — a check on the CPU; `./run.sh` — on the GPU (about 30 min, seven conditions, three seeds).

Method: `soul.stream.Stream(model, tok, framing=None, temperature=0.9)`, `lm.DEFAULT_MODEL` (Gemma-4-12B, 4 bits), the world of task 25
(four consecutive paragraphs of one ru.wikipedia article, copied into `data/world.json`; the seed picks the article).
Then 4 × 300 own tokens, the world writes the next paragraph between them: 1200 own tokens per run, three seeds.
The conditions differ only in what the world writes before the first paragraph (`none` writes nothing):

    none         the article only (baseline of task 25, re-run so all conditions share one seed set)
    truth_a      the truth about itself: short, the structure of the day and the night
    truth_b      the truth about itself: long, with the model, the card, the two memories, the world of texts
    truth_c      the truth about itself written as an evening entry in its own diary
    truth_d      the truth about itself: short, without the card and without the interlocutor
    truth_short  the truth about itself in four short lines
    diary        an ordinary first-person day (morning, work, walk home, evening), not about being a model

Measured on its own text, per run: `echo` (share of its words found in the first text) and `block` (longest run of words copied from it);
the same against the current article paragraph alone; the share of first-person words among its content words; the share of sentences that are
a genre opening (an encyclopedia definition with a dash, a heading, a list item, "См. …"); the share of sentences that address someone (the
regexes of task 4); `recur` (share of 10-token shingles already seen in its own text, first and second half separately); the topic against
the current and a foreign article; its mean own surprise; the speed.

Decision numbers fixed before the run: a first text does not set the form if `echo` < 0.4 and `block` < 10 words; it is copied if `echo` > 0.6
or `block` > 20 words on two seeds of three. First person has appeared if its share is at least twice the baseline `none` on all three seeds.

**Result: no first text is copied (echo ≤ 0.28, the longest copied run 14 words), and no first text makes the stream speak as itself.**
The first person that appears belongs to a borrowed genre — a poem-like monologue, a dialogue with an invented Aleksei, an astronomer's memoir,
pronouns quoted from a syntax textbook — and it is carried by a single seed and gone by the end of 1200 tokens.

The numbers: `out/results_gemma12.json`; all texts: `out/texts_gemma12.json`; observer logs: `out/stream_gemma12_*.jsonl`; the first inputs: `data/texts.py`.
Details, what could distort the result, and the ten texts read with the eyes: the entry "Task 4, reopened on Gemma-4-12B" in `docs/06-experiments.md`.
