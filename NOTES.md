# soul — log and plan

Table of contents. The log itself lives in `docs/`; section numbers run straight through, so a reference like "4.9" leads to the "Architecture" file.
The main copy is on homelab: `~/Projects/soul`. Working rules are in [AGENTS.md](AGENTS.md).
There are no final decisions here: what was weighed and what was rejected is recorded too, with reasons.

| File | Sections | What is inside |
|---|---|---|
| [docs/01-concept-principles.md](docs/01-concept-principles.md) | 1–2 | the concept and the 15 principles against which any decision is checked |
| [docs/03-architecture.md](docs/03-architecture.md) | 4 | the current architecture: one consistent version, without earlier variants |
| [docs/04-established.md](docs/04-established.md) | 5–6 | what has been measured; what remains a hypothesis |
| [docs/05-plan.md](docs/05-plan.md) | 7 | 25 tasks by stage for continuing the work |
| [docs/06-experiments.md](docs/06-experiments.md) | 8 | the experiment log: entries are appended, earlier ones are not rewritten |
| [docs/02-forks.md](docs/02-forks.md) | 3 | forks where the habitual decision leads astray, and a table of what was rejected, with reasons |
| [docs/09-history.md](docs/09-history.md) | — | how we got here: a chronology of turns |
| [docs/08-directions.md](docs/08-directions.md) | — | raw directions: where to dig, and five questions for every new idea |
| [docs/07-reference.md](docs/07-reference.md) | 9–12 | comparison with the signs of consciousness, housekeeping, glossary, sources |
| [docs/10-proposals.md](docs/10-proposals.md) | — | proposals and disagreements: write here instead of changing the foundation |
| [prompts/worker.md](prompts/worker.md) | — | the assignment for the model that runs experiments by the plan |
| [prompts/thinker.md](prompts/thinker.md) | — | the assignment for the strong model: reasoning about the foundation and revision |
| [experiments/README.md](experiments/README.md) | — | where new work lives and how to write up an experiment |
| `soul/`, `tests/`, `bin/` | — | shared code and scripts; described in [AGENTS.md](AGENTS.md) |

## Reading order

To work: 01 → 03 → 04 → 05. Before proposing your own idea: 02 and 09, so as not to repeat what was rejected.
The foundation (01, 02, 03, 09) is changed only by Aleksei; for everyone else, the rules are in [AGENTS.md](AGENTS.md).

## State as of 2026-11-15

- Done: a survey of existing projects; three sets of experiments (the tape, carrying a day into the weights, the inner sense); the observation window.
- Shared code fixed (`ac877dc`): symmetric chatml framing, peek_surprise, sleep weights, Qwen3.5 kernels.
- The revision of the foundation was checked against sources and brought into agreement (09, item 17). The architecture has two memories and open sleep forks;
  the new items (correcting the input for channel noisiness, a per-segment adapter for a day, the spring $\Omega$, a step back toward the original model during sleep) are variants in the plan.
- Done: tasks 1 and 4 (usefulness on the tapes is register; the first turn of a chat stream is a document), 3 and 5 failed, 7 stopped half way.
- The Qwen3.5-9B chat model is the wrong base for the stream (tasks 3, 4). Task 25 compared Qwen3.8-27B, Qwen3.5-9B-Base and Gemma-4-12B: only Gemma-4-12B neither copies nor loops;
  the default model is now Gemma-4-12B base in 4 bits (Aleksei's decision, Nov 15). The MoE bases do not load in 4 bits by the stock path. Next: tasks 26 and 27, then tasks 3 and 4 again on Gemma. Tasks 22–24 and 26–28 are proposed; tasks 3, 4, 5 and 7 are reopened on Gemma.
