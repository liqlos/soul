# experiments

All new work by the plan lives here, one folder per task. The `sketches/` folder holds the first sketches; they are not changed and not copied into new work.

## How to start an experiment

    bin/new-experiment.sh 03 day-length        # creates experiments/03-day-length/

The folder will contain:

    README.md      the question, how to run, what came out: 5–15 lines
    run.py         the experiment code; the shared soul library is already connected
    run.sh         ./run.sh --small — a check on the CPU; ./run.sh — a run on the GPU
    out/           raw data and logs (not in Git)
    results.json   the numbers (appears after the run)

`run.sh` takes the GPU itself and gives it back whatever the outcome. A long run: `tmux new-session -d -s soul-03 './run.sh'`, then read `out/run.log`.
What the `soul/` library contains is in `AGENTS.md`, the section "Shared code and scripts".

## Template for an entry in docs/06-experiments.md

    ### Task NN. Title (date)
    Question: what we are answering.
    Method: model, data, conditions, control condition, number of seeds.
    Answer number: what exactly we measure.
    Expectation: what should come out if the architecture is right.

    Result: a table.
    Raw examples: 3–5 of them.
    What could distort it: at least two items.
    Repeat: the command.
    Data: the path.
    Conclusion: one or two sentences. Status: done / failed.

The first four lines are written before the run, the rest after. The log is only appended to: write a correction as a new entry.
