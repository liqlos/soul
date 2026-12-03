# soul — log and plan

Table of contents. The log itself lives in `docs/`; section numbers run straight through, so a reference like "4.9" leads to the "Architecture" file.
The main copy is on homelab: `~/Projects/soul`. Working rules are in [AGENTS.md](AGENTS.md).
There are no final decisions here: what was weighed and what was rejected is recorded too, with reasons.

| File | Sections | What is inside |
|---|---|---|
| [docs/01-concept-principles.md](docs/01-concept-principles.md) | 1–2 | the concept and the 15 principles against which any decision is checked |
| [docs/03-architecture.md](docs/03-architecture.md) | 4 | the current architecture: one consistent version, without earlier variants |
| [docs/04-established.md](docs/04-established.md) | 5–6 | what has been measured; what remains a hypothesis |
| [docs/05-plan.md](docs/05-plan.md) | 7 | the tasks by stage, and at the top the order in which to take them |
| [docs/06-experiments.md](docs/06-experiments.md) | 8 | the experiment log: entries are appended, earlier ones are not rewritten |
| [docs/02-forks.md](docs/02-forks.md) | 3 | forks where the habitual decision leads astray, and a table of what was rejected, with reasons |
| [docs/09-history.md](docs/09-history.md) | — | how we got here: a chronology of turns |
| [docs/08-directions.md](docs/08-directions.md) | — | raw directions: where to dig, and five questions for every new idea |
| [docs/07-reference.md](docs/07-reference.md) | 9–12 | comparison with the signs of consciousness, housekeeping, glossary, sources |
| [docs/10-proposals.md](docs/10-proposals.md) | — | proposals and disagreements: write here instead of changing the foundation |
| [prompts/worker.md](prompts/worker.md) | — | the assignment for the model that runs experiments by the plan |
| [prompts/thinker.md](prompts/thinker.md) | — | the assignment for the strong model: reasoning about the foundation and revision |
| [experiments/README.md](experiments/README.md) | — | where new work lives and how to write up an experiment |
| [SESSIONS.md](SESSIONS.md) | — | a short digest of every working session, newest last |
| `soul/`, `tests/`, `bin/` | — | shared code and scripts; described in [AGENTS.md](AGENTS.md) |

## Reading order

To work: 01 → 03 → 04 → 05. Before proposing your own idea: 02 and 09, so as not to repeat what was rejected.
The foundation (01, 02, 03, 09) is changed only by Aleksei; for everyone else, the rules are in [AGENTS.md](AGENTS.md).

## State as of 2026-11-16

- The model of the project is Gemma-4-12B base in 4 bits (task 25, Aleksei's decision of Nov 15). Earlier results on the Qwen chat model are about another model.
- Six tasks ran on it (4, 26, 27, 3, 28, 7). Together: before any night it continues web pages — no voice of its own, no actions, no answers to questions, its own text does not help it predict the world,
  and the stream stays intact for 2–14 thousand own tokens. Training fits with room to spare (the last 8K tokens of a 32K stream in about 15 s; a full 32K day is about 1.6 min per pass). Task 7 failed as a measurement: a base model cannot be asked questions.
- The concept's main claim — nights on the lived stream change what the stream does — was tested once (tasks 32, 39: one plain night changes only the text it was trained on). The plan goes on with the night (task 43) and then:
  task 31 (memory read by surprise), 32 (the first small cycle), 33 (tail tokens and the temperature), 34 (a look that the world answers), 35 (length of a day), then 8 and 5.
- The review behind this order, the decisions on the open proposals and what is needed from Aleksei: `docs/10-proposals.md`, entries of Nov 16. What each session did: `SESSIONS.md`.
- A second review of Nov 16 tightened the reading of memory (task 31 now tells binding from familiarity), wrote down what a night gives trivially and what counts as evidence (plan, "How to read the three results"),
  and added the direction "sight and inner imagery" (`docs/08-directions.md`) with its first check as task 36. Rule from Aleksei of the same day: nothing goes into the documents from memory (`AGENTS.md`, "How to write things down").
