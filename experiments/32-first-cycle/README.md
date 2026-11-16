# Task 32. The first small cycle: a day, a night, a waking

Question: after one night on a lived day, is the day in the weights beyond its form, and does the stream that wakes
with an empty context differ from the stream of the original model?

    ./run.sh --small --round smallcheck   # CPU, 3 min: the mechanics with the small model
    ./run.sh --seeds 0 --round pilot      # GPU, 13 min: one day, three conditions
    ./run.sh --round seeds3               # GPU, 41 min: three seeds
    python3 table.py out/results_seeds3.json

A day: 5 lived articles of 40, the first 4 paragraphs of each shown, 150 own tokens after every paragraph, 3000 own
tokens in all, the observer log kept. The night: `soul.sleep.windows` on the day's ids, `soul.sleep.train` 3 epochs,
conditions `none` / `world` (the world's tokens weight 1, its own 0) / `all`. The waking: an empty context, no input,
1000 own tokens.

What came out (Russian world, three seeds): the night lowers the surprise of the shown paragraphs by 0.36-0.54 nats per
token and nothing else — answer 1 is +0.0044, -0.0151, +0.0289 (`world`) and +0.0058, -0.0190, +0.0251 (`all`), above zero
on two seeds of three. All nine waking texts are English or German page debris with no word of the day and no copied run
longer than one word. The entry is in `docs/06-experiments.md`, "Task 32. The first small cycle".
