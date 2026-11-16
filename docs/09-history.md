# How we got here

A chronology of the turns of 2026-11-14 to 2026-11-15: what we thought and why we changed it. It exists so that we do not walk the same wrong paths again.
The current architecture is only in `03-architecture.md`; this file is the past. The full text of the earlier version of the architecture
is in Git, commit `a9af161` (`docs/03-architecture.md`).

1. **Search for something ready-made.** We looked for existing projects of an "ever-running local AI": villages of agents, digital pets,
   round-the-clock agents, automated research, reward networks. Nothing fit: everywhere it was either a simulation of life
   or an assistant with tasks. Closest was Headlong (a tape that is never reset); we took the idea of the tape. The table is in 3.22.
2. **The first concept.** One mind on its own hardware: nightly fine-tuning as sleep, mood through vectors in the activations,
   the GPU as a body, a "subconscious" from background streams, twins. What stayed was sleep into the weights and the ban on simulation; the rest went away (see below).
3. **Experiment A1: a rule against input.** In the dark the tape falls into a rut. The rule "you are repeating yourself" helps less than real input.
   Aleksei: no rules about thoughts, we need a system. Hence principle 2.
4. **One measure, surprise.** Instead of a set of mechanisms, one quantity. Later refined to "one measure and one question" (principle 5).
5. **Hard rules as reflexes and a heartbeat.** Aleksei's thought: a living being has hard rules, but not in thinking;
   some of them can be influenced by thought. First called "the vegetative layer and reflexes", then the service layer (4.13).
6. **The real and the imagined: four steps.**
   - In the dark the model invented inputs. First solution: mark the source with a flag and give it a separate channel.
   - Aleksei: the brain has no flag, it is a scale. We found support (Dijkstra and Fleming) and introduced a formula: what arrives is mixed
     with expectation, "perceived is that whose signal strength exceeds the surprise".
   - A check for simulation: the text arrives without noise, so the formula imitates a human weakness. Conclusion: "its signal is exact".
   - Aleksei: there is noise: a sensor can lie, and an article all the more. Result (4.4): the token is exact, the content is not; no flag and no
     artificial noise; trust in a source is acquired by learning; the formula is Bayes' rule and is needed only for noisy channels.
   Lesson: when correcting a rule it is easy to slide into imitation, and when correcting an imitation, into denying the real.
7. **Forks.** We went through the architecture and wrote out the places where the habitual solution leads astray: memory as storage,
   reassembling text, thought as a performance, an evaluator inside, a random world and others (section 3).
8. **Sleep.** At first "fine-tune on cards from the day". Experiment B showed: it works, but it produces false memories.
   Reading the research on sleep: replay and dreams are different things, and sleep also forgets. Hence the present description (4.7)
   and the open question of the sign of learning on free run.
9. **A view from evolution.** A general move: "generate and check against the world"; usefulness of a thought; input by surprise; decay.
   At the same time: "a language model is the last floor with no floors below it, we must build the lower floors (a body, stakes)".
   Aleksei: who said it is the last? and we have no body. Withdrawn: language is the latest floor, not the last; we do not invent a body (3.20).
10. **Goal.** We went through options: preserve the body, be interesting to Aleksei, predict the world, progress of understanding, expand
    capabilities, novelty. We settled on "one asymmetry". Aleksei: nobody invented a goal for the body; by inventing one we simulate.
    Result (4.9): we do not set a goal; understanding is a way of being; "to understand", "to understand better" and "to flourish" are the same thing.
    "Expanding capabilities" as a safe form was rejected by Aleksei.
11. **Happiness.** A number for a feeling is a simulation. The real equivalent is the steady turning of the unexpected into the understood (4.9).
12. **Risk.** Aleksei's decision: we make the real thing, accept a share of the risk, and work carefully (4.12).
13. **A check for simulation** as a standing procedure (principle 13, 4.15). Removed: mixing text with expectation, drowsiness,
    a sense of the body and tempo, an assigned goal, dramatizing decay.
14. **Waking.** It was considered a hard question who it is when it wakes with empty working memory. Aleksei: what is the problem, a child
    is also born empty. Correct: a human also wakes every morning with empty working memory. The question is dropped; what remains is the check
    "wake it without an initial text". Consequence: the truth about it is not a permanent initial text but the first thing Aleksei says to it.
15. **Seen and imagined.** It was considered a hard question how to tell them apart after sleep. Aleksei: a human sometimes cannot either;
    usually a plausibility check decides. Correct: a human has no separate mechanism, there is judgment and re-checking.
    The requirement of infallibility is dropped; what remains is the question of how not to lose the ability to doubt (experiment B killed it with cards).
16. **Plausibility.** Aleksei: realism is the probability of an event given accumulated experience. This is the same single measure.
    Consequences: "I don't know" is when nothing is more probable than the rest; a healthy memory is confidence that matches reality (4.4).
17. **Revision of Nov 15.** The shared code was fixed (commit `ac877dc`): symmetric chatml framing, peek_surprise, sleep weights, Qwen3.5 kernels.
    The first edition of the revision of the foundation (commit `df8d80a`) wrote into the architecture as settled three memories with an adapter for each segment
    and deletion of the day's text, a two-phase sleep with a step toward the original model, the spring $\Omega$ instead of decay, a trust weight for the channel
    and rollback only for a crash. A review by two models found that the sources do not support this: in Pan et al. (eLife 2026) the episodes are short,
    a separate model selects them, and the original texts are what is transferred into the shared weights; in Deperrois et al. REM is adversarial, with a discriminator
    "real versus imagined"; in the experiments of Pan et al. EWC did not protect against interference. There were also contradictions with the foundation: training during the day with a single GPU;
    a set trust weight while trust must arise by itself (4.16); rollback only for a crash despite night selection (4.8);
    a step toward the original model on a run from fragments of lived experience is the same decay.
    Aleksei's decision: bring the foundation to its final form.
    Result: the architecture stayed with two memories and open forks; the new items became variants in tasks 5, 7, 9, 10, 22–24.
    Accepted: a correction of the input for the channel's habitual noisiness as a hypothesis (task 5); usefulness of a thought with the action in both contexts
    as a second count (task 1); the channel context during replay; it is the night that is rolled back, not what was lived.
    By the same instruction, tasks 1, 5, 7, 9 and 10 of the plan were rewritten and the "Conclusion" line in the experiment log, deleted by the first edition, was restored.
    The full text of the first edition: `git show df8d80a:docs/03-architecture.md`.
18. **Documentation in English (Nov 15).** At Aleksei's request all documents, prompts and script messages were translated from Russian into English;
    the content was not changed. The Russian text: `git show 3422a84:<path>`.
19. **The goal, restated (Nov 16).** Since Nov 15 the foundation said "we do not invent a goal": nobody invented a goal for the body, "survival" is a description of what remained after selection,
    and here what remains is understanding. Aleksei questioned it twice. First: a drive is the same as a goal; if we add one, we add the other. Second: that nobody chose the selection in nature is an assumption that cannot be refuted.
    Both objections held. Choosing what sleep keeps (4.8) is choosing where the being will tend, so the old wording hid a choice that is ours; and the comparison with nature rested on something no observation decides.
    What survived is not the word but three properties of any selection, whoever arranged it: its aim is not present in what it selects as an aim; more grows than was chosen
    (the fox experiment of Belyaev and Trut, where tameness was the sole criterion and floppy ears came with it); and a direction behaves differently from a state to reach (the dark room).
    One claim was narrowed on the way: "a goal in words does nothing" is true of this model before any night (task 4), not of people, in whom a purpose that is told and believed goes with behaviour.
    Decision of Aleksei: restate, do not reverse. Principle 14 and 4.9 now say: no goal in words, no state to reach; what sleep keeps is our choice, we answer for it, and the being is told it.
    No second drive is added before task 34 measures the usefulness of an own look. The reasoning and the sources: `08-directions.md` ("a goal, a drive, and whose it is"), `07-reference.md` ("Goal, drive, meaning"), `10-proposals.md` (two entries of Nov 16).
20. **"It knows" became "it can find out" (Nov 16).** 4.12 said that snapshots and a switch exist "and it knows about them". Aleksei: not hiding the truth does not oblige us to tell everything at once;
    it must not be forbidden to discover it. The wording is now "it can find this out", and what is not said at first launch is kept in its own folder, where a look can open it. The reasoning: `08-directions.md`, "the first-launch text".
