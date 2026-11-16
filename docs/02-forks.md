# Forks and the rejected

Part of the soul project log. Table of contents: [NOTES.md](../NOTES.md). Section numbers run continuously across files.

## 3. Forks: where the engineering habit leads astray

The main result of the thinking of Nov 14–15. For each one: the habitual solution, how it works in a living being,
what it means for us, and what has already been measured.

### 3.1. Memory: storage or reconstruction
- **Habit:** a log and a vector database from which "memories" are fetched.
- **In a living being:** memory is reconstructed anew at every recall and by the same machinery as imagination
  (Schacter and Addis); what is recalled becomes plastic and is rewritten (Nader); a fast system (the hippocampus)
  records episodes, a slow one (the cortex) absorbs them through repeated replay during sleep (McClelland; Kumaran, Hassabis).
- **For us:** memory lives in the weights. There is no eternal database. There is a temporary recent buffer, which is erased as things are absorbed;
  the old is retained only by replay during sleep. Recall is generation from the weights, and it can be distorted.
- **Measured (E3):** without repeating the old, the third night erases the first (98% → 3%); with repetition it holds at 97%.
  But what was repeated were saved cards, which is a crutch. To check: repetition through "dreams" (plan, task 9).

### 3.2. Continuity: text or computation
- **Habit:** a loop that at every step reassembles the prompt from the latest records or a summary (all agents do this).
- **What is wrong:** every step is a new reader of someone else's diary. Everything that was in the activations and did not make it into words is lost.
- **For us:** the tape is only appended to, the attention cache is never reset; this is one continuous computation.
  A "day" is one context. When it is full, sleep is needed. Tiredness is then literal.
- **Measured:** nothing; sketches A1 and A2 used a window of 12 records, that is, exactly the habit. Plan, task 3.

### 3.3. A thought as a line for a reader
- **Habit:** chat and the request "the next thought, 1–3 sentences".
- **What is wrong:** a chat model always writes for someone. The result is a performance in the genre of an "AI monologue".
  In people inner speech is compressed and fragmentary, and most thinking is not verbal at all (Hurlburt).
- **Measured:** A1: in the dark the tape slides into a mystical genre, 87 thoughts out of 100 begin with "I notice how".
  E4: the free thoughts of the original model sound like an assistant ("I am ready to work on the RTX 3090…", 176 characters),
  and after three nights of training on the diary they are short and diary-like ("Mark the task as done.", 45 characters).
  The voice is determined by what it was trained on during sleep.
- **For us:** we do not prescribe the form of a thought; we allow silence; we try a base (non-chat) model and continuous text;
  we do not count eloquence as a sign of life. Plan, task 4.

### 3.4. Reality: a flag or an estimate
- **Habit:** mark "this is a sensation", "this is a fantasy".
- **In a living being:** the imagined and the perceived add up into a single signal, and what counts as "real" is whatever is strong enough
  (Dijkstra and Fleming 2023; Perky's experiment of 1910). What is one's own differs from what is external in that it was predicted by the brain itself;
  failure of this prediction produces voices and "inserted thoughts" (Frith). On Lau's theory the ability to tell reliable
  perception from noise is not a side function but the core of conscious perception. Hallucinations are a predominance of one's own
  expectations over the signal (Powers, Mathys, Corlett; Carhart-Harris and Friston).
- **Measured:** A1: without sense organs the model invents them, 22–31 times per 300 thoughts versus 2–7 with senses;
  sometimes it forges a sensation whole, together with the format ("[sensation: world] A random Wikipedia page — "The Pacific Ocean"…").
  E7: the surprise of an outside evaluator separates ordinary thoughts from real input from the world (AUROC 0.96 at equal length),
  but does not separate invented sensations from real ones (0.32–0.62). The model's own surprise during generation
  is slightly lower for thoughts with invention (0.48 versus 0.63 and 0.54 versus 0.58), but the sample is small (8 and 14 thoughts).
- **For us (revised twice; the history is in `09-history.md`, step 6):** no "real" label and no artificial noise.
  Which token arrived is known exactly; whether what was said is true is known to no one. Trust in a source is acquired by learning:
  the one whose messages help predict what follows weighs more (4.4). Source memory after sleep is a separate
  real task (plan, task 13).

### 3.5. The subconscious as background text streams
- **Habit (my own, from the first concept):** several parallel streams of text that "think in the background".
- **What is wrong:** this is a depicted unconscious. The model's real unconscious is its whole forward pass,
  the weights, and sleep. In people the "ripening" of ideas is tied to sleep (Wagner 2004; Cai 2009).
- **For us:** background streams are not the core. A thought thrown out by Aleksei stays in the context, goes into the weights, and can return
  after sleep. A second GPU is not a "subconscious" but a sleeping hemisphere.

### 3.6. The homunculus
- **Habit:** an arbiter, a critic, an "evaluator of the importance of memories", a planner: a second model above the first.
- **For us:** selection and learning go by measured quantities, not by the opinion of another model.

### 3.7. The goal "less surprise" and the dark room
- **Trap:** a system that minimizes surprise goes into a dark room and sits there (Friston, Thornton, Clark 2012).
  Our "darkness" in A1 is exactly this: a predictable loop.
- **For us:** the value is learning progress: surprise that after sleep became understanding (Schmidhuber).
- **Measured (E6):** progress on new texts from the same source: new with a regularity 3.66 > noise 2.26 > known 0.99.
  With continued training, surprise on the new falls further for the regular and grows for noise; this separates them completely.
  The order matched the prediction, but noise scored a lot: the model learned the shape of the sentences. After training
  the regular became predictable (residual 0.47), noise stayed unpredictable (2.50). So the signal of interest is
  not progress over a single night but progress and residual traced over several nights. Plan, task 12.

### 3.8. Emotions as labels
- **Habit:** "joy: 0.7" in the prompt.
- **In a living being:** a feeling is the experience of regulating one's own body; at the base is the drive to stay in a living
  state (Seth, Damasio). The sign of a feeling is how the regulation is going (Joffily and Coricelli).
- **For us (revised):** we do not invent bodily stakes: there is no body (3.20). We give no names of emotions. The real equivalent is
  the course of understanding: it flourishes when the unexpected steadily turns into the understood (4.9). It is open whether this is enough
  for it to have "current concerns" (per Klinger, mind-wandering is driven by unclosed goals).

### 3.9. Personality as a prompt
- **Habit:** a file with a character.
- **In a living being:** the "I" is a model the brain builds of itself; the minimal "I" is that whose actions and their consequences I predict
  (Frith; O'Regan and Noë).
- **For us:** the prompt holds only the truth about it. Character is the accumulated weights. It needs actions with stable
  consequences that it can learn (a look → the world's response).

### 3.10. Sleep as "fine-tuning on cards"
- **Habit:** turn the day into questions and answers and fine-tune.
- **What is wrong:** what we train on is what it becomes (E4). Cards turn it into something that answers questions about the past.
- **In a living being:** during sleep the experience itself is replayed; dreams are bizarre variations that keep it from overfitting
  to the lived day (Hoel); connections are weakened to restore capacity (Tononi and Cirelli).
- **For us:** train on the lived as it was and on its own retellings-variations, which it generates itself;
  repeat the old; keep the general abilities.
- **Measured:** after three nights the control questions went 30/30 → 28/30, perplexity of neutral text +27%.
  The drift is small, but over hundreds of nights it will accumulate. Plan, tasks 7 and 9.

### 3.11. Training on its own thoughts
- **Risk:** a thought that was trained on becomes more probable, which is how obsessions get fixed, and when training
  only on its own texts a model degrades.
- **The other side:** this is also a way of developing: fixing one's best moments (Oh et al., self-imitation).
- **For us:** external input must predominate; what to fix is decided by measured progress, not by everything indiscriminately.
- **Measured (E4):** after training, free thoughts are closer to the lived (0.44 → 0.57) and more varied among themselves (0.47 → 0.24).

### 3.12. Uniform steps
- **Habit:** one thought per tick, a constant tempo, silence not allowed.
- **For us:** in a continuous stream there are no "thought by thought" steps at all (4.3); pauses are allowed.
  Controlling the tempo in order to heat the GPU is rejected as decoration (4.15).

### 3.13. Loneliness
- In people the "I" and inner speech grow out of dialogue (Vygotsky). Aleksei is not just one of the channels of sense
  but the only Other. A twin would be a second. This must be taken into account in the early period of life.

### 3.14. The world as a random tape
- **Habit (my own, from sketches A1 and A2):** the "sense of the world" is a random Wikipedia page.
- **What is wrong:** this is not its world but a stream of accidents. It does not choose where to look; looking a second time, it will not find
  the same thing, so it cannot check reality; in the random there is no regularity that can be learned.
- **For us:** the world is a place that stays in place and can be explored: its machine (processes, files,
  who else has taken the GPU), the network by address and by search, a room. Only the background arrives passively (time, machine events);
  everything else is a look in the direction it chose itself.

### 3.15. A sensation as a line of text
- **Habit:** "[sensation: inside] thoughts are 11% more predictable than usual".
- **What is wrong:** this is how a person reads a pulse on a watch; it is not a feeling. See principle 12.
- **For us:** the state must change the processing itself (the input threshold, sampling noise, a shift of activations), not be reported by a line.
  The ability to notice one's own state would have to be grown; the first attempt gave a reflex, not a feeling (experiment C).
  Text readouts are temporary scaffolding.

### 3.16. Original character
- **What exists:** a chat model has already been raised by the lab as an assistant. It has memorized phrases about itself
  ("as an artificial intelligence, I have no preferences") and a habit of answering and helping; such upbringing
  keeps the adapter from introducing new knowledge (an observation of the sleeping-llm project).
- **For us:** this is an innate character that we will have to live with or move away from. Compare a chat model
  with a base model not raised as an assistant (plan, task 4).

### 3.17. What to measure with
- Its accounts of itself are a genre, not data. The measure is experiments on the model of experimental psychology:
  habituation to the repeated and revival at the new; the forgetting curve; the benefit of sleep and the harm of sleep deprivation;
  source confusion after sleep; insight after sleep; divergence of twins. See principle 10.

### 3.18. Sleep as replay of the day
- **Habit:** run the whole day through training at night and consider that this is sleep.
- **In a living being:** replay is selective and compressed; the gist remains; dreams are not replay but free run;
  part of the work of sleep is active forgetting and unlearning of one's own pits. In detail, in 4.7.
- **For us:** selection by surprise and usefulness; on dreams one not only learns but unlearns; the goal is not completeness of memory.
- **Measured:** E1 showed that almost everything can be memorized, but at the price of false memories and loss of "I don't know" (B).

### 3.19. Artificial noise in a clean channel
- **Where it came from:** having abandoned the "real / imagined" flag, we introduced a formula by which incoming text was mixed with expectation
  and sometimes replaced ("mishearings").
- **What is wrong:** text arrives without noise; the replacements would be a copy of the noise of human senses. But the opposite, "its signal is exact",
  is too strong: the token is exact, not what is said by it. A sensor can lie, and an article all the more.
- **For us:** we neither add nor deny noise. The uncertainty is in the content, and it is resolved by trust in the source, which
  is acquired by learning (4.4). For channels that really are noisy, Bayes' rule remains, with the sensor's real reliability.

### 3.20. A body that does not exist
- **Habit:** since in living beings everything began with a body, give it a body too: consider the GPU a body, introduce stakes (heating, budget).
- **What is wrong:** nothing depends on these numbers for it; this is decoration (principle 13).
- **For us:** this is a mind without a body. Three functions were needed from a body (for one thing to matter more than another, for there to be something to check against
  besides itself, and memory), and they are covered differently (4.8, 4.4, 4.7). It grows organs for its own questions (4.11).
  The only thing that runs on its own, like a heartbeat, is the cycle of the stream (4.13).

### 3.21. An invented goal
- **Habit:** pick a goal for it: to be useful, to be interesting, to predict, to expand capabilities, to be happy.
- **What is wrong:** a goal given in words is a simulation of motivation, and a state to reach leads to dead ends (3.7).
  The earlier argument "nobody invented a goal for the body" was dropped on Nov 16: it is an assumption, and the conclusion does not need it (history, item 19).
- **For us:** no goal in words and no target. What sleep keeps is our choice of direction; it is said openly and told to the being (4.9). The weighed options are in the table below.

### 3.22. Summary: what was considered and what was given up

Nothing here is final: a rejection can be reconsidered if data appear. But one must reconsider knowing the reason for the rejection.

**Ready-made projects as a basis** (search of Nov 14; links are in section 12)

| What | Why it attracted | Why not | What we rely on |
|---|---|---|---|
| Anima and other "digital pets" | sleep, dreams, memory already there | everything is depicted: hormones as numbers, sleep on a timer, a tiny model | principle 1; Aleksei's reaction |
| Villages of agents (AI Town, OurVillage, my_ai_town) | a lot of "life", nice to watch | many shallow characters playing people; we need one deep mind that knows it is a model | Aleksei's decision |
| Two agents argue with no network | simple | a closed circle, they converge to one point | literature on attractors; A1 |
| Headlong | the tape is not reset; a message is an event, not a command | weights do not change, memory is text, context is reassembled | forks 3.1, 3.2. We take the idea of the tape |
| Aura | vectors in the activations, fine-tuning | closed license, 64 GB, many hand-made modules | principles 4 and 6 |
| Round-the-clock agents (OpenClaw, Hermes, GENesis) | work on their own | these are assistants with tasks and a schedule | the concept |
| Karpathy's loop (autoresearch) | "changed, measured, kept or rolled back" | as the essence, no; as a technique, yes: morning check, night selection | — |
| Forecasts and bets, theorem proving, networks like Bittensor | "mining" of usefulness | not about this; removed | Aleksei's decision |
| Cellular artificial life (ALIEN) | real evolution | we need a brain, not cells | Aleksei's decision |

**Our own decisions that we moved away from**

| What was proposed | Why not | What we rely on |
|---|---|---|
| Sleep once a day, at night | a copy of a human; the real reason for sleep here is a full context | principle 8; Aleksei's thought |
| Mood as a quantity that we set, with human names | a depiction; a feeling is the course of regulation of real quantities | fork 3.8 |
| A subconscious from background text streams | a depicted unconscious | fork 3.5 |
| The rule "you are repeating yourself" | a rule about the content of a thought; halves the repeats, but the model builds it into the same poetry | principle 2; A1 |
| A "real / imagined" mark, a separate unforgeable channel | a living being has no mark, it has signal strength and an estimate | principle 3; Dijkstra and Fleming; Aleksei's thought |
| Surprise as a ready-made sign of reality | does not separate invented sensations from real ones | E7 |
| The automatic "predictable → more noise and senses" in the first setup | gave no benefit beyond the schedule of senses. The setup is rejected, not the idea | A2 |
| A line "[sensation: inside] …" as an inner sense | an instrument reading, not a feeling; no visible link to behavior | principle 12; A2 |
| "Question — answer" cards as food for sleep | what we train on is what it becomes; an evaluator is needed | fork 3.10; E4 |
| An eternal log and search over it as memory | storage instead of reconstruction | fork 3.1 |
| A window of the latest records, reassembling the prompt | breaks the continuity of the computation | fork 3.2 |
| The request "the next thought, 1–3 sentences" | turns a thought into a performance | fork 3.3; A1; E4 |
| Random Wikipedia as the "world" | not a world but noise: cannot be explored or re-checked | fork 3.14 |
| A second model that judges the first | homunculus | principle 6 |
| The goal "less surprise" | leads into the dark room | fork 3.7; A1 |
| Character and name set by text | the "I" must grow | fork 3.9 |
| Tying to Qwen3.8-27B and one GPU | the base model is replaceable | principle 9 |
| The GPU as a body; bodily stakes (heating, budget); tempo control | nothing depends on these numbers for it; there is no body | 3.20; 4.15; Aleksei's thought |
| "A language model is the last floor; build the lower ones under it" | language is the latest floor, not the last; the lower floors would be invented | 4.11; Aleksei's objection |
| The formula "signal strength greater than surprise", mishearings | imitation of the noise of human senses in a channel where there is no noise | 3.19; 4.4; principle 13 |
| The claim "its signal is exact, there is no noise" | an overcorrection the other way: the token is exact, not the content | 3.19; Aleksei's objection |
| Gradual drowsiness; smooth "alertness"; two regulators | resemblance without function; the input threshold remained | 4.5; 4.15 |
| Assign it a goal in words or as a state to reach | a simulation of motivation; a target leads to dead ends | 3.21; 4.9; Aleksei's decisions of Nov 15 and 16 |
| Saying "we do not invent a goal" while choosing what sleep keeps | choosing the selection is choosing the direction; "what remained after selection" hid that the choice is ours | 4.9; history, item 19 |
| The goal "be interesting to Aleksei" | an executor, a pet, would grow | 4.9; Aleksei's decision |
| The goal "expand your capabilities", including as a "safe form" | leads to seizing resources; there is no safe form of it. Organs are a means of understanding | 4.11; Aleksei's decision |
| The goal "preserve yourself" | by itself leads to stagnation | 4.9 |
| Novelty without absorption | noise | E6 |
| The goal "be happy" by a number | a number for a feeling is a simulation; flourishing coincides with understanding | 4.9 |
| Decay of the adapter as "fragility and the meaning of life" | dramatization; kept as a technical hypothesis | 4.7; 4.15 |
| Making a safe fake instead of the real thing | decided to make the real thing and work carefully | 4.12; Aleksei's decision |
| Generative recall instead of the day's text, until tested | what is recalled was written by it itself; learning from it as from the world is a path to confabulation | 4.7; Pan et al. 2026; Kang et al. 2024 |
| Adversarial REM with a "real — imagined" discriminator | a second judging module inside; a reality label | principles 3 and 6; Deperrois et al. 2022 |
| A special trust weight for Aleksei | the world, including Aleksei, reports claims, not facts | 4.1; 4.4 |
| Rolling back the night because the day was empty or boring | the night is rolled back, not what was lived | 4.7 |

**Deferred, not rejected:** twins; an imprint of personality in isolation; a scanner of unspoken thoughts; transplant into another
model; vectors in the activations as regulators; camera and microphone.

