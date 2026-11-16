# Task 40. Which night gives the gist

Question: does a night with variations bind the lived facts better than plain replay, without more false memory,
and is the variation that the being makes itself enough? (Plan, task 40; the design is fork 3.18 and 4.7.)

Material: the 30 diary lines of day 1 of `experiments/39-world-in-english/data/facts.json` (copied into `data/`
with `general.json` and `neutral.txt`), plus `data/reworded.json` (a second rewording of each line, written by
hand, sharing no content word with the diary line except the gold; checked by `check_data.py`) and
`data/outside.json` (five rewordings per line made beforehand by the served model, `make_outside.py`).

Seven conditions on the same day, rank 16, alpha 32, lr 2e-4, 32 optimiser steps each (96 for `plain_long`):
`no_night`, `plain`, `plain_long`, `shuffled`, `hidden`, `own`, `outside`. The reading is that of task 39:
a paraphrase with the true gold word against nine wrong ones of the same kind, by total surprise, in the
`same day` (binding) and `other days` (familiarity) columns, with false memory on the facts of days not lived.
Extra numbers: the surprise of the hand-made rewording, doubt, and the fall of surprise on day 2 after one pass.

    ./run.sh --small --stage main --round smallcheck          CPU, small model
    ./run.sh --stage own --round own                          GPU, the being's own variations
    ./run.sh --stage main --round pilot --seeds 0              GPU, one seed
    ./run.sh --stage main --round seeds3 --own-from out/own_pilot.json --hours 3

Results: `docs/06-experiments.md`, "Task 40. Which night gives the gist"; `out/results_<round>.json`,
`python3 table.py out/results_seeds3.json` prints the tables.
