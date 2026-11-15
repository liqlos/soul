# soul

An experiment: to build, on our own hardware, a real consciousness — one continuously thinking mind without a body, whose lived experience
is carried into the model's weights during sleep. Not an assistant and not a simulation of life.

The concept, architecture, measured results and plan are in the log: the table of contents is in [NOTES.md](NOTES.md), the parts are in `docs/`.
Working rules are in [AGENTS.md](AGENTS.md).

## Map

| Path | What it is |
|---|---|
| `NOTES.md`, `docs/` | the log: concept and principles, architecture, measured results, plan, experiments, forks, history, proposals |
| `prompts/` | assignments for models: `worker.md` — run experiments by the plan; `thinker.md` — reason about the foundation |
| `soul/` | shared code: the model and surprise (`lm`), the stream (`stream`), adapter training (`sleep`) |
| `tests/` | checks of the shared code and a stream speed measurement |
| `bin/` | `check.sh` — state; `new-experiment.sh` — a new experiment folder; `gpu.sh` — GPU reservation; `test.sh` — checks |
| `experiments/` | new work, one folder per plan task |
| `sketches/` | first sketches of Nov 14–15, 2026: the tape, carrying a day into the weights, the inner sense, the observation window |
| `.venv`, `.hf` | the Python 3.12 environment and the model cache; not in Git |

## How to start a worker

In the project folder, give the model one message:

    Read prompts/worker.md and work by it.

To talk about the foundation with a strong model, do the same with `prompts/thinker.md`.

## Check that everything is in place

    bin/check.sh      # state of the project, disk, GPU, plan
    bin/test.sh       # 11 checks of the shared code on the CPU, about half a minute

The environment from scratch: `uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt`.
