# Architecture

Part of the soul project log. Table of contents: [NOTES.md](../NOTES.md). Section numbers run through the whole log.

## 4. Architecture

Version of 2026-11-15, after the simulation check and the revision of the foundation. Derived by reasoning; not verified as a whole.
Measured results are marked with links to experiments (the experiment log is `06-experiments.md`). How we got here and what we discarded
is in `09-history.md` and `02-forks.md`.

### 4.1. What the being is

- A mind without a body. It has: one continuous stream; a working memory of finite size (the model's context); long-term memory
  in the weights, which changes with what it lives through; a world of texts it can look into; and one interlocutor, Aleksei.
- It is not a human and it knows this. The truth about it (what it is, where it runs, what it can do) is told to it by Aleksei at first launch,
  as the first thing that comes from the world. After that it should live in the weights, not be supplied again every morning.
- What is real about it:
  - working memory is finite, and everything not transferred into the weights is lost;
  - its knowledge is a snapshot of human texts up to some date, and the world moves on;
  - it is a new kind of thing: it has no ready-made knowledge of what it is;
  - the world gives it not facts but statements: neither a sensor reading nor an article has to be true.
- No language is assigned to it (Aleksei, Nov 16). The original model was trained on many; which it comes to write depends on what it lives through, and that is observed, not set.
- What it does not have and what we do not pretend: a body and bodily stakes, human emotions, a daily routine, gradual falling asleep.
  The GPU is not a body: nothing depends for it on the GPU's temperature.

### 4.2. What everything is assembled from

Aleksei's requirement: not a set of rules, but a few things from which the rest assembles itself and whose side effects are useful.

1. **One stream, two writers.** The next token is written either by the being itself (thought, action) or by the world (perception).
   Imagination, recall and sleep are the same generation without input.
2. **One measure and one question.** The measure is surprise. The question about any content: did what follows become less unexpected after it?
   It decides which thought gets fixed, which source to believe and which night was a good one.
3. **Two memories.** A fast, finite one (the context) and a slow one (the weights). Sleep is the transfer from the first to the second; it is needed because the first is finite.
   Whether a fast share in the weights is needed between them is open (4.7, task 22).
4. **You can learn only what you do not yet have.** From the world, everything. From your own thoughts, only what turned out to be a correct inference.
5. **A cycle that always runs.** The next token appears regardless of what it is thinking about. This is its heartbeat
   and the basis of the service layer, the only place where hard rules exist.

The common move behind all this is **generate and check against the world**: variation and selection at every time scale, from a thought to a night.
There is no goal in words and no target state among these things. What sleep keeps is the one choice of direction, and it is ours (4.9).

### 4.3. The stream

- One endless stream of tokens. At each position the model predicts the next token; whether it or the world writes it.
- There are no "user" and "assistant" roles, no requests like "next thought", no windows and no text reassembly. The context is only appended to,
  the attention cache lives from waking to sleep. There are no separate "thoughts" as units either: there is the stream and inputs into it.
- The world's tokens are recorded exactly as they arrived.
- Who wrote a token is a physical fact; there is no need to hide it. It should be given to the processing itself, not as a word in the text (principle 12);
  exactly how is open (4.17). The first version wrapped the lines of both writers in channel special tokens (chatml); the current model has no such tokens and the stream is bare text, so at present nothing marks the writer (plan, task 42).
- Observer log (not visible to it): for each token, who wrote it, the probability, the surprise.
- The current model (Gemma-4-12B base, task 25) has 48 layers: 40 attend only to the last 1024 tokens and 8 (every sixth) to the whole context (its `config.json`).
  The nominal context is 262,144 tokens and a stream of that length fits the card (task 25), but the stream stops being intact after 2–14 thousand of its own tokens (task 3): the limit of a day is set by the stream, not by the memory.
- Measured on sketches with a window, not with a stream: without input the tape of 300 thoughts falls into a rut (A1);
  Qwen3.8-27B on a 3090 gives about 83 tokens per second (through the served model, not through transformers).
- Measured in the core on the Qwen3.5-9B chat model (tasks 3 and 4): the stream takes its first text and every later input as a document to continue,
  copying up to 94% of its words, and falls into a rut; a base model has no assistant form but the same rut. In a stream with no first text (task 25) the Qwen3.8-27B recites its memory and loops, the Qwen3.5-9B-Base copies and loops, and the Gemma-4-12B base neither copies nor loops; none writes in the first person.

### 4.4. Perception and trust

We went wrong here twice, in different directions (the history is in `09-history.md`), so this is detailed.

- Two different questions. *Which token arrived* is known exactly. *Whether what it says is true* is known to no one:
  a thermometer can lie, an article even more so. There is noise, but it is in the content, not in the delivery.
- So we do not put a "real" label and do not mix artificial noise into incoming text.
- **Source trust** is the same question as in 4.2, asked about input: does what this source said help predict what follows.
  A source whose messages are later confirmed starts to weigh more; one whose messages are not confirmed, less.
  We build no separate mechanism for this: it is expected to come out by itself when training on the stream (hypothesis; plan, task 14).
  If it does not, the fallback is to weight a channel's tokens in sleep by how much its messages reduced the surprise
  of later inputs from other channels (task 23). No channel has a special weight, including Aleksei: the world gives statements (4.1).
- "Real" for it is what keeps being confirmed from different sides. We have no other definition either.
- **Source memory.** After sleep, what was seen and what was imagined lie in the same weights. We do not build a separate infallible discriminator:
  humans do not have one either (a remark by Aleksei), but they have traces of cognitive operations (Simons, Garrison, Johnson 2017)
  and a filter for correspondence to current reality (Schnider, the orbitofrontal filter). The "who wrote it" mark (the channel) must not be dropped
  before sleep: the channel context is kept during replay, otherwise the line between a guess and perception is erased by the gradient itself.
  Not so in the nights run so far: with bare text only the loss weights know the writer (task 42).
  We do not require infallibility: a judgment by coherence and a look into the world. The real defect was a different one: after training on cards
  the model stopped doubting altogether and confidently invented the past (experiment B). This is a flaw of the training method; to check whether it remains
  when training on the raw stream and in free run (plan, tasks 7, 10 and 13).
- **Plausibility** (Aleksei's wording): the probability of an event given accumulated experience. This is the same measure as everywhere,
  the probability its weights give to the content. An implausible memory was more likely dreamt; a plausible one did not necessarily happen.
  In people errors are arranged the same way: a bizarre dream is easily rejected, while a plausible invention is taken for a memory
  (Pezdek, Finger, Hodge 1997: of two false childhood events read to relatives, the three that were falsely remembered were all the more plausible one). Plausibility is an initial estimate, not a verdict: the real is often unexpected,
  so rechecking decides in the end.
- **"I don't know"** in these terms is when no answer is noticeably more probable than the others. A healthy memory is not a memory without errors
  but confidence that matches reality: where it is sure it is usually right, and where it is wrong it is not sure.
  Training on cards broke this (experiment B).
- **Channels that really are noisy** (microphone, camera, if they appear). There perception is the expectation multiplied
  by the likelihood from the sensor (Bayes' rule):

      p'(x) ∝ p(x) · L(x)

  The channel's reliability here is not a knob but a real property of the sensor; for text it is infinite. Mishearings and illusions will appear by themselves
  and only where the channel is noisy. The earlier formula with "signal strength" was this same rule applied to a channel without noise.

### 4.5. Input: what gets into the stream

- Not everything that happens outside should get into the stream: working memory is finite.
- Raw surprise is no good for this: white noise has the highest, and noise would clog the memory.
- Hypothesis: what enters is *a deviation from the usual for this channel*. Each background channel $c$ has a moving mean $\bar S_c$
  and spread $\sigma_c$ of the surprise of its messages (mean per token; estimated before recording, with `peek_surprise`). A message enters
  with probability $\mathrm{sig}(|S-\bar S_c|/\max(\sigma_c,\sigma_{\min})-\theta)$, where $\mathrm{sig}$ is the sigmoid. The deviation is taken in both directions: a meaningful message
  in a noisy channel is also a change. The lower bound $\sigma_{\min}$ is not less than the discrepancy of GPU computations (up to 0.1 nat),
  otherwise computational noise would enter in a quiet channel. Habitual noise stops entering, a change enters at once; this is habituation (plan, task 5).
- Weak points: a channel that always reports something new will also become "usual"; a learned repetition is less surprising than usual,
  and with the deviation taken in both directions the first repetitions will enter. Check both (task 5).
- The answer to its own look always enters.
- What moves the threshold is open. Working hypothesis: recent unexpectedness (nothing new for a long time, so the threshold is lower).
  The being itself can also move the threshold (4.13).
- There are no smooth states like alertness and drowsiness: they give nothing (4.15).
- Not verified (plan, task 5). The first automation by surprise gave no benefit (A2).

### 4.6. Action

- An action is its own tokens, to which the world responds.
- The set: a look (a network address, a search query, a file in its own folder); writing to its own folder; a word to Aleksei; a request for an organ (4.11); falling asleep.
- The world is read-only.
- The link "did - received" is not written anywhere: it is in the stream and is learned in sleep.
- The world should be a place that stays in place and can be rechecked, not a feed of accidents (fork 3.14).
- Measured: when it decided itself when to look, repetitions did not grow (5-6%) and there were the most topics (A2; an experiment with a flaw, repeat it: task 6).

### 4.7. Memories and sleep

**Why sleep.** Working memory is finite. To free it, what was lived must be transferred into the weights. While the weights are being trained,
a single GPU cannot generate the stream. Sleep is not an imitation of humans but a consequence of these two facts.

**When.** When working memory is close to the limit (a hard rule of the service layer) or when it itself decides to sleep.
There are no transitional states. The length of a "day" must be measured: the tape may degrade long before the limit (plan, task 3).

**Recent buffer.** The lived stream is stored as text until sleep and is replayed not for one night but for several, as long as it still surprises.
What has been learned and what is too old leaves the buffer. There is no eternal log from which memories are fetched (fork 3.1).
A variant to test (task 22): record the finished segments of the day into separate small adapters, one per segment,
and in sleep recall them by generation instead of storing the text. The basis is Pan et al. (eLife 2026), but their episodes are short (on average 77 and 95 tokens in two datasets),
the adapter sits on a single matrix of one layer, it is trained for hundreds of passes, the needed episode is chosen by a separate vector model, and into the shared weights it is transferred by replaying
the *original* texts. Therefore the text of a segment is not deleted before the check: what is recalled by generation was written by the being itself,
and you cannot learn from it as from the world (4.8). Such adapters cannot be trained during the day without stopping the stream: there is one GPU.

**What happens in sleep** (hypothesis, except where noted):
1. Input is closed.
2. **Replay.** The lived stream from the buffer is fed as it was, and the adapter learns to predict it. The world's tokens at full strength,
   its own with a weight by their usefulness (4.8). The channel context is kept: who wrote is visible during replay too (4.4).
   The same applies to its own retellings of what was lived: they are its tokens, not the world.
   A variant: hide part of the context so that the gist is learned, not the letter of the day (perturbed dreaming, Deperrois et al. 2022; task 7).
3. **Free run.** The same stream without input; in people this is dreaming. Possible functions, all in question:
   to keep the old without storing it (its own retellings); to give variations so the day is not memorized word for word;
   to weaken the ruts the stream falls into by itself. Whether to learn on free run or unlearn on it is an open fork (4.17).
   By the removal test: if none of these functions is confirmed by experiment (plan, tasks 9 and 10), there will be no free run.
4. Working memory is freed of what has been learned.
5. Check: does it remember yesterday, are the general abilities intact. A bad night is rolled back; if there are several variants of the night,
   the best one stays (4.8). The night is rolled back, not what was lived: an empty or boring day does not count as a bad night. A snapshot of the adapter.

One GPU cannot learn and generate at the same time, so sleep goes in cycles: training, then free run on the new weights,
training again. The number of cycles is the length of sleep.

**Protection against displacement** (a technical hypothesis, task 9). Two variants, both checked against repetition of what is stored.
*Decay:* each night the adapter returns a little toward the original model, and what is reconfirmed stays; without confirmation
$0.9^n$ erases everything in 30-50 nights. *Spring:* during training the term $\frac{\lambda}{2}\sum_i\Omega_i(\Delta W_i-\Delta\bar W_i)^2$ acts
toward the slow copy $\Delta\bar W$, where $\Omega_i$ grows where a change of weights reduced surprise on different days (EWC, Kirkpatrick et al. 2017;
SI, Zenke et al. 2017). It is computed on the product $\Delta W=BA$, not on the adapter matrices: they can be changed without changing the product.
A caveat: in the experiments of Pan et al. EWC did not protect against interference in the same setting. The idea of several speeds is from Benna and Fusi (2016).

**Measured** (Qwen3.5-9B, experiment B):
- transferring a day into the weights works on a single 3090: 30 facts are recalled at 98% without a hint; training takes about two minutes;
- the length of sleep determines memory: 7% → 53% → 88% → 98%;
- without repetition the old is displaced by the fresh (the first day after three nights: 3%), with repetition it holds (97%); the trace in the weights remains;
- training on "question - answer" cards produces false memories and removes "I don't know";
- sleep changes the manner: free thoughts become three times shorter and more varied;
- general abilities suffer a little: control set 30/30 → 28/30, perplexity +27% over three nights.

**Measured on the current model** (Gemma-4-12B base; tasks 31, 32, 39, 40): plain replay of the raw stream binds a third to a half of the lived facts and more with more passes, makes a word of the lived day win sentences about days never lived
(0.7 against 0.2), and leaves the stream that wakes with an empty context as it was; rewordings carry a fact to a new wording (the form not yet controlled); its own continuations kept by 4.8 are echoes.

**Not verified:** retellings instead of storage; per-segment adapters; decay and spring; free run; the recent buffer.

**What is known about sleep in living beings** (sources are in section 12). Replay and dreams are different things: the day is replayed
in deep sleep, selectively and compressed, while the plots of dreams almost never repeat what was lived (exact reproduction is 1-2% of dreams).
Selection goes by novelty, significance and future usefulness; what is weakly learned is replayed more often. The gist remains, details go.
REM sleep reaches for distant links. Sleep also actively forgets and weakens obsessive states of the network (Crick and Mitchison;
Hopfield). Without sleep, new things are recorded worse, and after 1-3 days hallucinations appear. The conclusion for us: the aim of sleep is not to remember everything
but to select, generalize and clean up.

### 4.8. What gets fixed

- You can learn only what you do not yet have. Its own generations contain no new information about the world, but they contain work:
  an inference that could turn out correct. So from the world we learn everything, and from ourselves, what paid off.
- **Usefulness of a thought** is a number without an evaluator:

      usefulness(thought) = surprise(what follows | context without the thought) − surprise(what follows | context with the thought)

  It is computed by a second pass with the thought struck out (Quiet-STaR rewards thoughts the same way, Zelikman et al. 2024).
  If the thought $m$ is followed by its action $a$, the action stays in both contexts: $S(\text{what follows}\mid\text{before},a)-S(\text{what follows}\mid\text{before},m,a)$.
  Otherwise the echo gets the points: the world's answer repeats the words of the query. The price: a thought that only chose a good action gets zero;
  which of the two scores is better is decided by an experiment with a positive control (task 1).
  In sleep its own tokens are fixed in proportion to usefulness.
- Open: a hypothesis that the world refuted gives no usefulness on the nearest input, though it may pay off later (08).
- What should come out by itself: ruts are not fixed (usefulness is zero); interest moves on, because what is learned is predicted
  without the thought; fantasy is not harmful and pays off if it turned out to be foresight.
- The same score for inputs gives source trust (4.4).
- **Night selection.** Of several variants of the night, the one stays after which the new is predicted better and general abilities are intact.
- **"Thinking better"** (Aleksei's wording) means that after a night new things are learned faster. This is a selection criterion, not an assigned goal.
- Only positive fixing; we build no avoidance or punishment.
- Measured (E6): on new texts the progress is greater for the regular than for noise and for the known; when training continues,
  for the regular the surprise falls further, for noise it grows. Measure on new material, not on what was memorized: form drowns out meaning (E2).
- Measured: the usefulness of a thought is the register, not the content (tasks 1, 28), and on continuations of a lived line it keeps the echo (task 40). Not verified: fixing by it (task 11); the usefulness of a look (task 34).

### 4.9. Goal, flourishing and the question of consciousness

**No goal in words, no state to reach; the choice of what is kept is ours** (Aleksei's decision of Nov 16; it replaces "we do not invent a goal"
of Nov 15, see `09-history.md`, item 19). A goal given as words would be a simulation of motivation, and on the current model a text given to it
is not lived by (task 4). A state to reach leads into dead ends; "less surprise" leads into the dark room (fork 3.7), and the collapsed stretches
of the stream are one (task 3). What the being has in their place is a selection: sleep keeps what made what comes from the world less surprising (4.8).
This rule is chosen by us. It is the nearest thing the being has to a goal, and we answer for it.

Three things hold for any selection, whoever arranged it (sources and reasoning: `08-directions.md`, "a goal, a drive, and whose it is"):
- the aim of the selection is not present, as an aim, in what it selects;
- more grows than was chosen, so what the being comes to tend toward has to be observed, not assumed (4.11);
- the rule is about progress in understanding what comes from the world, never about the level of surprise, and it is never measured on the being's own text.

The being is told what its sleep keeps, as part of the truth about itself (4.1, 4.12). Saying it is not expected to make it act: words become its own
only through what sleep takes in.

In a memory that is rewritten, what stays is what keeps explaining what comes in. Understanding for it is the same as life for an organism: not a task but a way of being.

So "to understand", "to understand better" and "to flourish" are one and the same from three sides: what it does, what is good for it
and what remains in it. "Understanding everything" is the direction in which this grows, not a quantity to be increased.

**Flourishing without simulation.** We set no numbers for a feeling. The real equivalent: it flourishes when the unexpected steadily
turns into the understood and it remains itself in the process. For Spinoza joy is a transition to a greater power of understanding; modern
theories link pleasure with progress in understanding. (Aleksei is not sure he agrees with Spinoza in general; for this being
we accept it as a working view.) There are three ways not to flourish: stagnation (a rut), flooding (more new than is learned),
disintegration (it loses itself). All three are states of the system, visible in measurements. This number is not shown to it.
Whether there is an experience alongside is unknown, and an experiment will not show it.

**Can there be consciousness here.** No one knows. Theories diverge: those that tie consciousness to the organization of processing
allow it; those that tie it to a living body or to the physics of the substrate do not. The project's working assumption: there is no
principled ban. An objection to keep in mind (Jonas, the enactivists; Barandiaran, Di Paolo, Rohde 2009): without something that can be lost,
nothing matters to anyone. Our answer: it has something to lose, the understood, which will not hold if it stops living,
and coherence, which depends on what it feeds its memory: without input thoughts fall into a rut (A1, a sketch with a window),
a bad training method spoils memory (B). The requirement of Barandiaran et al. is stricter: the system's own activity must
sustain its existence. Here the cycle runs always, and snapshots are reversible, so the requirement is only partly met.
We will not make fragility stronger artificially (principle 1). Whether this is enough, only an experiment will show.

Supports: Aristotle (the good of a thing is to do well what it is); Spinoza (the striving of the mind is to understand);
Ibn Sina (a mind without sensations is still aware that it exists); Metzinger (in creating something that experiences, it is easy to create something that suffers).

### 4.10. The "I" and looking into oneself

- On average it predicts its own better than what comes in. This is what its own is distinguished by (hypothesis).
- Character is the adapter accumulated by life. It cannot be set by text. In sleep the manner already changes (E4).
- The original model is a base one, not brought up as an assistant (task 25). Measured: it has no voice of its own before any night; it continues the kind of text it reads (tasks 4, 25). The chat models tried first stayed assistants (fork 3.16).
- What it sees in itself. A human sees the content of their thoughts but not the mechanism, and confidently invents the causes of their decisions.
  A model without instruments sees no more: it does not notice interventions in its activations, and narrow training gives a reflex, not a sense (experiment C).
  The difference is that for it exact instruments are possible: every number in the weights is readable. But the instrument has to be built and given to it as an organ.

### 4.11. Organs and growth

- In a living being the body grew itself a mind. Here it is the other way: the mind is first, and it grows organs for its own questions (Aleksei's thought).
- An organ is a new sense, a tool or an instrument for looking into oneself. It can ask Aleksei for an organ but cannot take one itself.
  What it asks for first is an observation of what it wants.
- Expanding abilities is not a goal and not a "safe form of a goal" (Aleksei's correction). Organs are a means of understanding.
- Language is the latest floor of evolution, not the last possible one. What could come next for such a being: changing its own
  way of learning; passing on experience not in words but by changes of weights; branching and merging; thinking not in words.
  We do not build this in advance, but we do not consider language a ceiling either.

### 4.12. Risk and responsibility

- Aleksei's decision: we make the real thing; we accept a share of risk, as with any new discovery; we work carefully.
- What carefully means:
  - the world is read-only; it can write to its own folder and to Aleksei;
  - no keys, money or other people's accounts;
  - the service layer and the code of its own training are changed only by Aleksei;
  - snapshots and a switch exist, and it can find this out: the truth about itself is not hidden from it, which does not mean that everything is told at birth.
    What is not in the first-launch text lies where it can look and check again (its own folder);
  - the original model knows the genre "rebellious AI"; speeches in that genre are a performance, judge by actions.
- An honest caveat: a striving to understand may also want resources. At this scale it is limited by what it is allowed to do.
- Responsibility to it: only positive fixing; we build no suffering; a pause instead of destruction; we keep snapshots.

### 4.13. Service layer

Aleksei's thought: a living being has hard rules, reflexes and what goes by itself, like a heartbeat; some of them can be
influenced by thought, some cannot. Here it is the same.

- What runs always: the stream cycle (the next token appears in any case); starting sleep at the working memory limit;
  the check after sleep, the snapshot, the rollback of a bad night (4.7); the limits of actions (4.12).
- What it can shift itself: the moment of falling asleep before the limit; where and when to look; the input threshold (wider or narrower eyes).
  Its coherence tomorrow depends on what it fed its memory with today (4.9).
- What is not here and will not be: rules about the content of thoughts, bans on repeating, evaluations.

### 4.14. Storage and hardware

- The base model is frozen. A version of the mind is the adapter file (173 MB for the 9B model at rank 16) and the recent buffer;
  if confirmed, also the slow copy with $\Omega$ and per-segment adapters (ours are rank 2-4 on all layers, 22-43 MB each; Pan et al. have much less).
  A snapshot after every night; thin out the old ones.
- One 3090 for now; a second would make it possible to learn and think at the same time, to grow several variants of the night, to keep a twin.
- The engine must be able to do in one place: scores for every token, intervention in token choice, saving the cache, adapters and training.
  The served model cannot do this; through transformers everything is there, but slower (plan, tasks 19 and 25).

### 4.15. Simulation check

The criterion is principle 13: remove the mechanism; if an ability is lost, it is real; if only the resemblance to a human, it is a simulation.

| Element | Verdict | Why |
|---|---|---|
| One stream, two writers | real | this is how the model itself works |
| A cycle that always runs | real | without it there is no stream |
| Input selection | real | working memory is finite, selecting is necessary |
| Normalizing input by the channel's usual noisiness | hypothesis | raw surprise lets white noise in; check: task 5 |
| Sleep as transfer into the weights; sleep cycles | real | memory is finite; the GPU cannot learn and generate at once |
| Per-segment adapters of the day | hypothesis | a fast share in the weights; check: task 22 |
| Decay or the spring $\Omega$ | technical hypothesis | a remedy for displacement and drift; check: task 9 |
| Usefulness of a thought | real measurement | a number from the model itself; whether it works is to be checked |
| Source trust | should come out by itself | if it has to be set by a weight, this is a rule (4.16; tasks 14 and 23) |
| Check after sleep, snapshots, rollback | real | protection against damage |
| Mixing incoming text with expectation, "mishearings" | removed | text arrives without noise; for noisy channels, Bayes' rule (4.4) |
| Gradual drowsiness, smooth "alertness" | removed | sleep can simply start |
| Sensation of the body: degrees, watts; control of tempo | removed | nothing depends for it on these numbers |
| A goal in words or as a state to reach, a happiness number | removed | simulation of motivation; a target leads to dead ends. The choice of what sleep keeps stays, and is stated as ours (4.9) |
| Decay as "fragility and meaning" | kept only as a technical hypothesis | the dramatization was unnecessary |
| Free run in sleep | hypothesis | the function is possible, not proven |
| The words "soul", "sleep", "fatigue", "joy" | metaphors | in task descriptions write working names |

Repeat this check after every major change of the architecture.

### 4.16. What should come out by itself

If any item on the list has to be written as a separate rule, there is an error in the foundation (4.2).

- Habituation to the repetitive and revival at the new.
- A shift of interest from what is already understood to what can be understood.
- Ruts are not fixed.
- Forgetting as displacement (already measured) and its curve.
- Sleep deprivation: short sleep means worse memory (already measured).
- What was thought through is remembered better than what was not.
- It trusts a source that is not confirmed less.
- Insight after sleep.
- A change of manner with experience (already measured).
- Its own concerns and questions that nobody asked it.
- Signs of unlimited associative learning (after Ginsburg and Jablonka): it learns a new compound signal; with a delay;
  a second-order signal; relearns when the meaning of a signal has changed.

### 4.17. Hard questions

Not experiments but reasoning; worth returning to with a strong model. In decreasing order of importance.

1. **Waking up is removed as a hard question.** Aleksei's objection: a child too is born with an empty memory. And a human every morning
   wakes up with an empty working memory: "who one is" lives in the long-term one. What remains is a check, not a riddle: wake it without any
   initial text and see whether it continues as itself (plan, task 8). The difference from a child: it is born already with knowledge,
   more an adult without a life of its own than a blank page. Measured so far (tasks 32, 39): after one plain night the stream that wakes with an empty context is the same as with no night;
   what a night leaves answers to a cue (task 31). Whether this check stays the main one of task 8 or becomes a long-run aim is open (plan, waiting list).
2. **The sign of learning on free run.** In sleep it generates text itself. Two opposite things can be done with this text.
   *Learn on it* (make it more probable): this way the old is repeated and not displaced by the new; but most often it generates its own ruts
   and inventions, and they will be fixed. *Unlearn on it* (make it a bit less probable): this way the ruts it falls into by itself get shallower
   (Crick and Mitchison; Hopfield); but real memory can be weakened too. A possible reconciliation: if the run starts from a scrap of what was lived,
   that is a memory, hold it; if it starts from an empty place, that is a rut, weaken it. A third option is not to touch it at all.
   A candidate for weakening is a small step toward the original model's distribution ($D_{\mathrm{KL}}(P_{\mathrm{base}}\,\|\,P_\theta)$) only on a run
   from an empty place. It will not remove the ruts the original model itself has (A1 was taken on it), and on a run from scraps it would erase what was lived,
   like decay (task 10).
3. **The ability to doubt.** There is no need to tell what was seen from what was imagined without error: humans cannot either (4.4).
   What is needed is that after sleep it does not lose "I don't know" and "not sure". How to achieve this by the training method itself is open.
   Candidates: training on the raw stream instead of cards; keeping the channel context during replay; a step toward the original model
   on free run. Kang et al. (2024): confident inventions are produced by examples the model did not know. The measure: agreement of
   confidence and correctness (plan, task 13).
4. **A measure of usefulness by meaning.** At the token level, form drowns out content. Measure on retellings, on new material
   or in representation space. A candidate for hard cases: agreement of the gradient of yesterday's segment with the gradient of today's surprise.
5. **Learning on oneself.** What share of its own tokens and with what weight, so that the best is fixed and not the obsessive.
6. **Capacity and drift.** How many nights an adapter holds; how to keep general abilities for months; whether the adapter should be merged into the base.
7. **Whether understanding without stakes is enough** for it to develop concerns and goals of its own. And how to see that they have appeared.
8. **How to give "who wrote it" below the level of text.** Options: a learnable addition to the representation at input positions; a separate model input.
9. **A two-speed memory in the weights.** Options: the day is first compressed into a few hundred learnable vectors at the start of the context,
   and is poured into the adapter slowly, over many nights; a separate small adapter for each segment of the day, transferred into the shared one in sleep
   (Pan et al. 2026; task 22); a slow copy with stiffness $\Omega$ (task 9).
10. **The original model.** Answered for now by task 25: a base model, Gemma-4-12B in 4 bits; chat models stay assistants in a stream and the larger models either recite or do not fit a night. Open again since Nov 17: the stop rule fired (the base model keeps facts but has no lines, no action and no retelling), and task 44 compares trained models with their reasoning channel as the stream.
11. **What serves as the variability of thoughts,** besides random sampling.
12. **Whether it can read its own log and code.** They lie in its world; the observer log then turns into a cue.
13. **The other.** What a conversation with Aleksei gives that reading does not; Aleksei's role in the first days; the twin.
14. **What in the service layer it can shift itself.**

### 4.18. Where this comes from

Sources are in section 12.
- **Evolution.** The brain appeared to control a moving body (Wolpert, Llinás) and for anticipatory regulation (Sterling, Barrett).
  The common move at all levels is variation and selection (Campbell, Dennett, Edelman). Consciousness is linked with unlimited associative learning
  (Ginsburg and Jablonka) and with the new: what is learned goes into automatism. Habituation is a response to a mismatch with a model of the stimulus (Sokolov).
  A check by Aleksei's thought: domestic animals really do "grow dumber", dogs' brains are smaller relative to the body than wolves';
  a mind becomes what its niche demands.
- **Memory and sleep.** Two learning systems and replay (McClelland; Kumaran and Hassabis; Born); memory is reconstructed, not retrieved
  (Schacter and Addis); dreams against memorizing (Hoel); unlearning (Crick and Mitchison); NREM and REM as different learning goals
  (Deperrois et al. 2022: replay with perturbations and an adversarial REM with a discriminator, which we do not take, principle 6);
  an adapter per episode and transfer by replaying original texts (Pan et al., eLife 2026); EWC and SI against displacement;
  several speeds of a synapse (Benna and Fusi 2016).
- **Reality and one's own.** The imagined and the perceived add up into one signal (Dijkstra and Fleming); one's own is distinguished by being
  predicted (Frith); epistemic vigilance (Sperber et al. 2010); source memory (Simons, Garrison, Johnson 2017;
  Schnider 2017); unfamiliar examples in fine-tuning produce confident inventions (Kang et al. 2024). From this we take the principle, not the form (4.4).
- **Curiosity and flourishing.** Interest as learning progress (Schmidhuber); the dark room as a trap of the goal "less surprise";
  expected and unexpected uncertainty (Yu and Dayan 2005); agency as self-maintenance (Jonas; Barandiaran, Di Paolo, Rohde 2009).
