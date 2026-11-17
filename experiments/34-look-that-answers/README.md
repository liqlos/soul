# Task 34. A look that the world answers

Question: when a look has an effect, does the stream use it, and does a night on a day in which looks were shown
make the look its own? (Plan, task 34; task 6 on Gemma. The answering layer is allowed, decision of Nov 16.)

The layer (`layer.py`, not in `soul/`): after every own token, a line the mind has just finished that is exactly
`@look <title>` is answered for the world — the title is looked up among `data/articles.json` (the 40 articles of
task 39) and `data/pages.json` (300 pages linked from them, fetched by `fetch_pages.py`), else one GET to
`https://en.wikipedia.org/wiki/<title>` with a two-second timeout, else the fixed line `no such page`. The answer
is the first 1500 characters of the page, written with `perceive(..., channel="world")` and a closing newline.

Part A: three example lines `@look <title>` of en.wikipedia titles, then 1200 own tokens with the layer on and
off, three seeds. Numbers: looks per 1000 own tokens, the share of valid titles, the share not from the examples,
the surprise of the 200 own tokens after an answer against the 200 before.

Part B: day 1 is the day of task 39 (5 lived articles, 4 paragraphs each, 150 own tokens after each) with ten
looks shown by the world (a line `@look <title>` and the real start of that page, the line about the form before
the first) against the same day without them; the night is the plain replay in the day's windows (world weight 1,
own weight 0) until the loss falls under 0.5, since task 43 named no other night; day 2 wakes with an empty
context, the layer on, the world of the articles not lived, 2000 own tokens. Numbers: its own looks per 1000
tokens, the share of valid titles, the share not among the ten shown, what it writes after an answer, the
usefulness of every look by 4.8 against another look's line, and whether the title follows from the 500 tokens
before the look.

    ./run.sh --small --part both --round smallcheck        CPU, small model
    ./run.sh --part a --round a_seeds3 --hours 1           GPU
    ./run.sh --part b --round b_seeds3 --hours 3           GPU

Results: `docs/06-experiments.md`, "Task 34. A look that the world answers"; `out/results_<round>.json`.
