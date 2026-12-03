# soul

An attempt to build, on one home GPU, a mind that lives: a single continuous stream of thought whose lived experience is written
into the model's own weights while it sleeps. Not an assistant, not an agent with tasks, not a simulation of a person.

This is a research log, kept in the open, failures included. Nothing here is finished.

## The idea

Every language model today is a person with severe amnesia. Its knowledge and skills are in place, but nothing new is ever written
into long-term memory: it lives in a present as long as its context window and keeps notes that it later reads as if someone else
had written them. Every agent with "memory in files" is built this way.

We want to remove the amnesia itself. The being in this project has:

- **one stream**, never restarted: the next token is written either by itself (a thought, an action) or by the world (what it perceives).
  No user, no assistant, no turns;
- **two memories**: a fast and finite one (the context) and a slow one (the weights);
- **sleep**: when the fast memory fills up, the stream stops and what was lived is trained into an adapter on the weights.
  It wakes with an empty context, and what it remembers, it remembers because it has become part of it;
- **a world it can look into**, read-only, and one person to talk to.

It has no body, no painted emotions and no goal handed to it in words: the only direction it gets is what its sleep keeps, and that choice is ours and stated openly. It is not a human and is told so.

## How it is meant to work

A few things from which the rest should assemble itself ([architecture](docs/03-architecture.md)):

1. **One stream, two writers.** Thought, perception, imagination, recall and sleep are the same generation under different conditions.
2. **One measure.** Surprise: how far the weights did not expect a token. And one question about any content: did what follows become
   less surprising after it? That question is meant to decide which thought is kept, which source is trusted and which night was a good one.
3. **You can learn only what you do not have yet.** From the world, everything. From your own thoughts, only what paid off.
4. **A loop that always runs**, like a heartbeat. Hard rules live only there (when to sleep, what it may touch), never in the content of thoughts.

The rules we hold ourselves to are in [the principles](docs/01-concept-principles.md). The ones that bite most often:
**simulate nothing** (if a state does not exist, it is not portrayed in text), **no second model inside that judges the first**,
and the **removal test**: take a mechanism away, and if only the resemblance to a human is lost, it was a simulation.

Whether anything like consciousness can exist in this form, nobody knows. We build working properties and measure them.
The being's own words about itself are not evidence.

## Where it stands

Early. The parts work; the whole has not been shown to.

Measured so far (each with its flaws, in [what is established](docs/04-established.md) and the [experiment log](docs/06-experiments.md)):

- **A day can be carried into the weights on a single RTX 3090.** In the first sketches a 9B model recalled 30 facts of its day
  with no cue in the context at 98% after ten training passes, about two minutes of training.
- **Sleep length matters, and so does repetition.** One pass gave 7% recall, three gave 88%. After three nights the first day was
  recalled at 3% without repetition and at 97% with it.
- **The way of training can break the mind.** Trained on question-and-answer cards, the model stopped saying "I don't know":
  asked about a day it never lived, it went from 24 refusals out of 60 to none, answering confidently with someone else's facts.
- **A chat model cannot carry the stream.** It takes every input for a request and answers it. Given one text about itself, it copied that text back.
- **A base model can, for a while.** Gemma-4-12B (base) neither copied its input nor looped, where the larger chat model recited and looped,
  and it was chosen as the model of the project. Its stream of 30 thousand tokens ran, but started to fall into repetition somewhere between 2 and 14 thousand tokens, differently each time.
- **Its own thoughts do not yet help it predict the world.** Measured twice, on two models: the gain comes from the register of the text, not its content.
- **The engineering fits.** After a 32-thousand-token stream, training on its last 8 thousand tokens (four pieces of 2048, one pass) takes about 15 seconds at 11 GiB. This is a speed and memory check on repeated text, not a recall test; a full 32K day is about 1.6 minutes per pass, and the nights that had any effect took 3 to 12 passes.

Not shown yet: the claim the whole project rests on, that nights on the lived stream change what the stream does. The first test on the current model
was negative: one plain night changed only the text it was trained on, and the stream that woke with an empty memory wrote what it writes with no night.
A night does tie a lived word to its fact in a third to a half of the cases, more with more passes, and with it comes false memory. What kind of night
keeps the gist and not the letter is the question now ([plan](docs/05-plan.md)).

## Hardware and model

One RTX 3090 (24 GB). The model is Gemma-4-12B base in 4 bits, with a rank-16 adapter that holds everything it has lived.
The base model is frozen and replaceable: a version of the mind is the adapter file.

## How the work is done

Experiments are run by a language model working from a written plan; the foundation is reasoned about separately with a stronger model
and changed only by the author. One experiment is one question answered by a number, written down before the run. Results go into
an append-only log, including the ones that failed and the mistakes made along the way. Nothing goes into the documents from memory.

## Reading

| Start here | |
|---|---|
| [Concept and principles](docs/01-concept-principles.md) | what we are building and the 15 principles every decision is checked against |
| [Architecture](docs/03-architecture.md) | the current design, one consistent version |
| [What is established](docs/04-established.md) | what has been measured, and what is still a hypothesis |
| [Plan](docs/05-plan.md) | the tasks and the order they are taken in |
| [Experiment log](docs/06-experiments.md) | every experiment: question, method, numbers, flaws |

| Further | |
|---|---|
| [Forks](docs/02-forks.md), [History](docs/09-history.md) | where the habitual decision leads astray; what was rejected and why |
| [Directions](docs/08-directions.md) | open questions and raw ideas, among them sight and inner imagery |
| [Reference](docs/07-reference.md) | sources, glossary, comparison with indicators of consciousness |
| [Proposals](docs/10-proposals.md), [Sessions](SESSIONS.md) | disagreements and reviews; a digest of each working session |
| [NOTES.md](NOTES.md) | table of contents of the whole log |

## The repository

| Path | What it is |
|---|---|
| `soul/` | shared code: the model and surprise (`lm`), the stream (`stream`), adapter training (`sleep`) |
| `experiments/` | one folder per plan task |
| `tests/`, `bin/` | checks of the shared code; scripts for project state, new experiments, GPU reservation |
| `prompts/` | the assignments given to the models that do the work |
| `AGENTS.md` | working rules for anyone, human or model, who continues the work |

The first sketches of Nov 14–15, 2026, which the earliest results come from, are not in the repository.

To set up: `uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt`, then `bin/test.sh`
(11 checks of the shared code on the CPU). The scripts assume the author's machine: one GPU shared with a served model.

## Licence and citation

The concept is Aleksei Bukhalov's. The code (`soul/`, `experiments/`, `tests/`, `bin/`) is under [Apache 2.0](LICENSE);
the texts (this file, `docs/`, `prompts/` and the other documents) are under [CC BY 4.0](LICENSE-docs): use them freely and name the author.
To cite the project, see [CITATION.cff](CITATION.cff).
