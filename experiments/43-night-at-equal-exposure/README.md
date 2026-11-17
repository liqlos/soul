# Task 43. The night at equal exposure

Question: when every lived fact is met 24 times, does meeting it among the other facts, or in several wordings,
beat meeting it 24 times alone in one wording? (Plan, task 43; the second round of task 40, whose flaw was equal
optimiser steps.)

Material: the 30 diary lines of day 1 of `experiments/39-world-in-english/data/facts.json` (copied with
`general.json`, `neutral.txt`, `reworded.json`, `outside.json` from task 40), plus `data/reworded_unlived.json`
(thirty hand-made rewordings of facts of day 2, never lived — the control of the form for the rewording column)
and `data/own_continuations.json` (the 240 continuations saved by task 40, `out/own_pilot.json`).

First step: the 240 continuations are scored again by candidate (a) *masked* and (b) *between*; `own_masked`
uses the kept set of the one under which fewer kept continuations contain a `[Day` stamp or the gold word.

Seven conditions, batch 4 in all of them, every lived line met 24 times: `no_night`, `plain_long`, `context`,
`hidden`, `outside`, `context_outside`, `own_masked`. The reading is that of tasks 39 and 40 (binding,
`other days`, false memory, by the total and by the per-token mean), plus the two rewording columns, doubt, the
general sentences and the neutral surprise. The adapter of every cell is saved into `out/adapters/` (not in Git).

    ./run.sh --small --stage score --round smallcheck_score      CPU, the two candidates
    ./run.sh --small --stage main  --round smallcheck_main       CPU, the seven conditions
    ./run.sh --stage score --round score                         GPU, the two candidates (3 min)
    ./run.sh --stage main  --round seed0 --seeds 0               GPU, one seed (~1 h)
    ./run.sh --stage main  --round seed1 --seeds 1 --own-from out/own_rescored_score.json --hours 2
    ./run.sh --stage main  --round seed2 --seeds 2 --own-from out/own_rescored_score.json --hours 2

Results: `docs/06-experiments.md`, "Task 43. The night at equal exposure"; `out/results_<round>.json`,
`python3 table.py out/results_seed0.json out/results_seed1.json out/results_seed2.json` prints the tables.
