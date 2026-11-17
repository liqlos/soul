# Working rules in the soul project

For any model or person continuing the work. Start with [NOTES.md](NOTES.md): it is the table of contents of the log, which lives in `docs/`,
and the reading order. It holds the concept, the principles, everything already verified, and the plan. This file is about how to work here.
Assignments for models are in `prompts/`: [worker.md](prompts/worker.md) — run experiments by the plan, [thinker.md](prompts/thinker.md) — reason about the foundation.

## What this is

An attempt to build, on home hardware, a real consciousness: one continuously thinking mind without a body, whose memory goes
into the model's weights during sleep. It is not an assistant, not an agent with tasks, and not a simulation of life. The concept belongs to Aleksei.

## Who may change what

| What | Who | How |
|---|---|---|
| The foundation: `docs/01-concept-principles.md`, `docs/02-forks.md`, `docs/03-architecture.md`, `docs/09-history.md`, `AGENTS.md`, `NOTES.md`, `README.md`, `prompts/` | only Aleksei or a model he has directly instructed to | not the worker; disagreements and ideas go in `docs/10-proposals.md` |
| Shared code: `soul/`, `tests/`, `bin/`, `.githooks/`, `experiments/_skeleton/`, `experiments/README.md` | the same | an error found goes in `docs/10-proposals.md`; in your own experiment, work around it with a copy of the function |
| First sketches: `sketches/` | no one | may be read and run, should not be changed |
| `docs/06-experiments.md`, `docs/10-proposals.md` | everyone | only append to the end; a correction is a new entry |
| `docs/04-established.md` | everyone | only what was measured, with a link to the experiment entry |
| `docs/05-plan.md` | everyone | mark the status of tasks; new tasks go at the end marked "proposed"; do not delete or rewrite existing ones |
| `docs/07-reference.md`, `docs/08-directions.md` | everyone | may be extended |
| `SESSIONS.md` | everyone | one short entry at the end of a working session, appended; the only status file |
| `experiments/NN-name/` | everyone | all new work lives here |

The ban is checked at commit time (`.githooks/pre-commit`). Bypassing the check (`--no-verify`, the variables `SOUL_ALLOW_CORE` for the foundation and `SOUL_ALLOW_REWRITE` for the append-only logs)
without Aleksei's direct instruction is not allowed. Reasons for the ban: the foundation was derived through long reasoning with Aleksei, and an edit "by feel"
quietly brings back decisions that were already rejected; the shared code must be one for all experiments, otherwise their numbers cannot be compared.

## If you disagree with the foundation, have thought of something better, or found an error

Append an entry to `docs/10-proposals.md` following the sample there: what you propose, what it affects, the arguments, what you rely on,
how to check it in minutes. Do not touch the foundation and continue by the plan. Do the same if an experiment result contradicts the architecture:
the result goes in the log as it is, the conclusion about the architecture goes in the proposals.

## How to make decisions

- The current architecture is only in `docs/03-architecture.md`. Earlier variants are in `docs/09-history.md` and `docs/02-forks.md`; do not rely on them.
- Before adding a mechanism, check it against the principles and the five questions at the end of `docs/08-directions.md`. Three are broken most often:
  "simulate nothing" (do not portray a state in text if it can be measured),
  "hard rules only in the service layer" (no checks or bans on the content of thoughts), and
  the "removal test" (do not add what gives only a resemblance to a human).
- Do not add a body, bodily states, emotions with human names, or a goal in words or as a state to reach: this is a mind without a body, and the only direction it gets is what sleep keeps, a rule only Aleksei changes
  (`docs/03-architecture.md`, 4.1 and 4.9). Do not put a second evaluator model inside.
- If you feel like writing a rule about what it should or should not think, instead give it a real measured signal and an action
  it can use by itself, and measure what comes out.
- Do not tie decisions to one model or one GPU: the base model is replaceable.

## Shared code and scripts

| What | Why |
|---|---|
| `bin/check.sh` | the state of the project and the machine; run at the start and at the end of every session |
| `bin/new-experiment.sh NN name` | creates an experiment folder from the template: `README.md`, `run.py`, `run.sh` |
| `./run.sh --small` / `./run.sh` in an experiment folder | a check on the CPU / a run on the GPU (it takes and gives back the GPU itself) |
| `bin/gpu.sh take [hours]`, `give`, `status` | reserving the GPU by hand, if a run does not go through `run.sh` |
| `bin/test.sh`, `bin/test.sh --gpu` | 11 checks of the shared code: on the CPU (half a minute) and on the GPU |

The `soul/` library (in an experiment folder it connects itself, through `PYTHONPATH` in `run.sh`):

- `soul.lm` — `load(model_id)` returns the model and the tokenizer (on the GPU in 4 bits); `surprise(model, tok, text, context)` —
  the surprise of each token of the text in nats; `usefulness(model, tok, before, thought, after)` — the usefulness of a thought (section 4.8).
  `DEFAULT_MODEL` is Gemma-4-12B base (4 bits), `SMALL_MODEL` is Qwen3.5-0.8B for checks.
- `soul.stream.Stream` — the stream (section 4.3): `perceive(text, channel)` — writes the world, tokens are recorded exactly;
  `peek_surprise(text, channel)` — the surprise of a candidate input without recording it in the stream (section 4.5);
  `think(n)` — it writes n tokens itself; `mean_surprise(writer, last)`; `save` and `restore`; the `limit` parameter and the `ContextFull` exception —
  the limit of working memory; `log_path` — the observer log, one line per token. It cannot write special tokens itself.
  `framing="chatml"` wraps the turns of both writers in special tokens (`writer="frame"`), `framing=None` feeds bare text; task 4 showed that chat framing does not stop the assistant form; with Gemma-4-12B (task 25) always pass `framing=None`, because the default is chatml and Gemma has no chatml tokens.
- `soul.sleep` — the adapter: `add_adapter` (its random start is fixed by `seed`; pass the seed of the run), `item` and `windows` (text and a long stream into examples with a weight on each token),
  `train`, `get_state` and `set_state` (a snapshot), `scale_adapter` (weaken everything learned), `save_adapter`, `load_adapter`.

Do not write your own versions of model loading, surprise measurement, the stream, and training. Do not copy code from `sketches/` into new work.

## How to set up experiments

- One experiment — one question, answered by a number. The question, the method, and the expectation are written in the log before the run.
- First `./run.sh --small`. The first version of an experiment on the GPU should fit in 15 minutes.
- A control condition is needed: what we compare with. Before trusting the numbers, look at 10 raw examples with your own eyes.
- Keep measurements for the observer (similarity, share of repeats) separate from what it sees itself.
- Every night is followed by the check after sleep (plan, Stage 7): general sentences and neutral surprise first, the task's own numbers after. A damaged night is reported and not built upon.
- One run is a hint. A conclusion needs three seeds; always write how many there were.
- Report only what was measured. Failures and flaws of successful experiments stay in the log.
- If it does not work, simplify. After three different attempts, write "failed" with details and move on to the next task.

## Known traps

- **Truncated answers.** With a limit of 32 tokens the original model "made mistakes" on 11 of 30 questions only because it started to explain.
- **Form drowns out meaning.** Surprise drops on any text of a familiar form; measure on retellings and on new material.
- **"Question — answer" cards** teach it to always answer: the model stops saying "I don't know" and makes things up.
- **A chat model stays an assistant.** In the stream it takes the input for a user's request and starts to analyse it.
- **Memory during training.** `soul.sleep.train` on the GPU turns on memory saving itself; without it a 12B model does not fit in 14 GB.
- **Precision on the GPU.** With 4-bit weights, the stream with a cache and a full pass diverge by up to 0.1 nat on a single token. This is not an error.
- **The network.** Wikipedia limits frequent requests (error 429): fetch pages in a batch and keep a margin.
- **Long commands.** A session may be cut off together with the task: anything longer than a few minutes, run in tmux
  (`tmux new-session -d -s soul-NN './run.sh'`) and read the log of the run (`out/run_<round>.log`).
- **The served model** on port 8096 handles one request at a time; a second one gets error 409.
- **A base model does not answer.** Gemma-4-12B base continues a question as text: 0–1 of 30 on general knowledge with no training (task 7). Read memory by surprise
  (the true sentence against the same sentence with other words, plan task 31), and first check the reading where the answer is known.
- **A results file written twice.** A second round into the same `out/` file erased the first round of task 7. Every run gets its own file name.
- **The GPU taken by hand.** If you take it before `./run.sh`, the script leaves it reserved after the run. Let the script take it.
- **A world that repeats.** Five articles fed five times made the long run of task 3 unreadable as a measure of memory filling. Fetch enough different pages first.
- **Service tokens in your own text.** A worker that is itself a reasoning model ends its own reasoning when it writes the closing token of a reasoning channel literally, and then loops (two sessions, Nov 17). Write such tokens by id or with ‹ › for the brackets; scripts print templates with the brackets replaced.
- **The being's words about itself** are a genre, not data.

## Limits of the being under experiment

When you start a stream, only reading is available to it. Text reaches it in two ways (Aleksei, Nov 16, 2026):
- what the world is given to write: any file or page that Aleksei or the task chooses. The source is not limited to Wikipedia; it is fetched beforehand and saved in the experiment's `data/`;
- what its own look brings: files from the allotted folder and GET requests to the sites on the list in the experiment code (by default only `en.wikipedia.org`), or a local copy of them with the network switched off. Aleksei extends the list.
No language is assigned to the being (Aleksei, Nov 16, 2026): a mind is not born with one, and it may be given text in any language. What is in English from task 39 on is the material of the experiments
(the texts, the pages, the lines of the service layer, the data), because the project is kept in English and the measures need one set of word lists. That is a choice of the experiments, not a limit of the world;
an experiment that gives it another language says which. Everything measured before that date was measured on Russian material; say so when comparing.
No shell commands, keys, accounts, or writing outside its own folder.
New abilities only by Aleksei's decision (`docs/03-architecture.md`, 4.11 and 4.12).

## How to write things down

- Every experiment gets an entry in `docs/06-experiments.md` following the sample in `experiments/README.md`.
- Change `docs/04-established.md` only on measured facts, with a link to the experiment entry.
- Mark the status of tasks in `docs/05-plan.md`. Do not create separate files for status, handover, or lists of what was done;
  the one exception is `SESSIONS.md`, a digest of each session that Aleksei asked for.
- Raw thoughts and new sources go in `docs/08-directions.md` and `docs/07-reference.md`.
- Nothing is left to memory between sessions either (Aleksei, Nov 16, 2026). Three things in `docs/05-plan.md` keep the work from drifting, and every session keeps them true:
  the order table; the waiting list (a decision or a step that waits for a result is a row there, written the day it arises, and read at the end of every task);
  the table of mechanisms (every mechanism of the architecture has a row saying whether it is built and whether it was tested on the current model; a mechanism without a row or a task is a gap to report).
  A task is done when every round its text names has run; with rounds left its status is "in progress". A result is about the form and dose that were run: write "plain replay, one night", not "sleep".
- Nothing from memory (Aleksei, Nov 16, 2026). Every source, identifier, number and claim that goes into the documents is checked at the moment of writing against the thing itself:
  the page of the paper, the file, the log, the output of the command. A summary by a search engine or by a model is not a source. What could not be checked is left out,
  or written with the words "not checked" and how far the check went (for a paper: read, abstract only, or known from a list). Errors in the documents are built upon by everyone after, so one wrong line costs more than a slow entry.
- Documents are in English; plain language, no jargon where an ordinary word exists.
- A commit after every finished task; do not rewrite history.

## The machine

- The project: `~/Projects/soul` on the homelab machine (Ubuntu, RTX 3090 24 GB, 64 GB of memory). This is the only working copy; keep data inside it.
- The environment: `.venv` (Python 3.12); the model cache: `.hf` (`run.sh` and `bin/test.sh` connect them themselves). Do not change package versions;
  add a missing package with `uv pip install --python .venv/bin/python <package>` and update `requirements.txt`.
- The GPU is shared, and Aleksei's other work runs on it too:
  - the served model Qwen3.8-27B answers at `http://127.0.0.1:8096/v1/chat/completions` (fields `model: "qwen3.8-27b"`,
    `reasoning_level: "off"`, `logprobs` is supported); it comes up by itself in about 15 s and unloads after 5 minutes of idleness;
  - while the GPU is reserved by us, the served model is unavailable to everyone; reserve only for the duration of a run and no longer than 6 hours;
  - if the GPU is busy, do something that does not need it and try again later;
  - if you yourself work on the served model, you are left without it for the time of the reservation: start the run with a single command `./run.sh`
    and wait for it to finish, do not poll a background job.
- Do not touch anything else on the machine: other people's processes, containers, services, and folders outside the project; `sudo` is not needed.
- Keep at least 25 GB of disk free. Delete large weights after an experiment; they are not in Git (see `.gitignore`). Keep `models--google--gemma-4-12B` in `.hf`: it is the project's model.
