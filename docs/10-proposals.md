# Proposals

Anyone can record here a disagreement with the foundation of the project and ideas of their own. The foundation (`01`, `02`, `03`, `09`) is not changed by this:
Aleksei makes the decision. The file is only appended to; a new entry goes at the end.

## Entry template

    ### Date. Short title
    - **Who:** model or person.
    - **What I propose:** one or two sentences.
    - **What it affects:** number of a principle or a section of the architecture.
    - **Arguments:** why this is better than the current one.
    - **What I rely on:** number of an experiment log entry, or a link to a source, or "reasoning".
    - **Five questions** (from `08-directions.md`): short answers.
    - **How to check in minutes:** the experiment and the number that will decide the question.
    - **Aleksei's decision:** (filled in by Aleksei)

## Entries

### 2026-11-15. The first turn as a document: chat framing does not make a chat model stop being an assistant
- **Who:** the worker model (DeepSeek V4.1 Flash), running plan task 4.
- **What I propose:** do not rely on the channel wrappers (4.3, "temporary scaffolding") to remove the assistant form, and do not write more instructions
  that tell it what it is not. In a chat-model stream the first turn is taken as a document to continue: the model copies it back (up to all of its words,
  6 times in 700 tokens) and falls into a rut. Two things to settle instead, both by measurement, not by a rule:
  (a) the opening of the stream — no first turn at all, the stream starts from bare text and the text comes only from the world as it happens;
  (b) the first version on a base model (`Qwen3.5-4B-Base`), which was never brought up as an assistant, since `base_plain` has 0 assistant formulas against
  10.7 in `chat_assistant` and its defects are of another kind (a story about itself, invented a crisis "M3, wiki and VPN stopped working").
- **What it affects:** 4.3 (the stream and the channel wrappers), task 4 of the plan, and through it tasks 3 and 8 (the length of a day and the first full cycle),
  because a stream that copies its first turn has no state to carry through a day.
- **Arguments:** the measured gap between `chat_form` and `chat_noform` (4.0 versus 32.7 addresses) is a by-product of copying, not of the model ceasing
  to be an assistant: where there is nothing to copy (`chat_assistant`, `base_plain`) the assistant comes back unchanged, with refusals and "я могу объяснить…".
  So an instruction about itself is not what changes the form. Meanwhile copying costs the whole day: 69–94% of the stream's words are the first text,
  and the repeats over the second half reach 0.65 even in the quietest condition. A base model with no instruction has no assistant form at all,
  which suggests the form comes from post-training, and that the stream should be built to be unlike a conversation rather than described as unlike one.
- **What I rely on:** experiment log, "Task 4. Form of a thought" (2026-11-15), 6 conditions × 3 seeds on Qwen3.5-9B in 4 bits and Qwen3.5-4B-Base;
  the first run of the core (log, 2026-11-15, the assistant analysis of a user request); A1 (a rut in the dark).
- **Five questions:**
  1. Remove it: without channel wrappers the stream loses the mark of who wrote a token, which 4.3 says must be given to the processing. So this is a real
     ability, not a resemblance — but it is open *how* to give it (4.17), and the wrappers are one way, not the only one. Starting from bare text loses nothing
     measurable, since the wrappers' job is exactly what the measurement shows they do not do.
  2. No rule about the content of thoughts: this is about what the stream is made of, not what it should think.
  3. The state acts: "who wrote the token" changes the next token, not a report about it.
  4. Not copied from the human in form: the principle is only "a chat document is not a day".
  5. What should come out by itself: if the form is right, the rare words of the first turn stop coming back (echo share under ~0.4 and no copied run longer
     than ~10 words) while the repeats over the second half of the stream do not rise. Measured in ~10 minutes by the same `run.sh` with two new conditions.
- **How to check in minutes:** add to `experiments/04-thought-form/` two conditions and run `./run.sh`: `chat_bare_start` (framing="chatml", no first input at all,
  the first input given to the stream is a two-line clock line as the world) and `base_bare_start` (same on `Qwen3.5-4B-Base`); compare them with `chat_form`
  and `base_plain` on echo share, longest copied run, repeats over the second half, address count. The decision number: echo share below 0.4 with repeats
  no higher than in `chat_form`. About 12 minutes on the GPU.
- **Aleksei's decision:**

### 2026-11-15. The channel's usual must not be computed from what the gate let in
- **Who:** the worker model (DeepSeek V4.1 Flash), running plan task 5.
- **What I propose:** define the moving mean and spread of a channel in 4.5 over **what the channel said**, not over what the gate admitted. Today the formula
  `sig(|S − S̄_c|/max(σ_c, σ_min) − θ)` is fed by the statistics of admitted messages only, so the mean is pushed toward whatever passed and the spread shrinks
  around it: after a quiet start the channel's spread sits at 0.05–0.1 nat, and a genuine change of 1.5 nats is so far from it that the gate reads it as noise
  and rejects it — the gate goes deaf to exactly the event it exists for. Measuring the statistics on everything the channel emitted (before the decision)
  makes the gate's input independent of its own output, and keeps the habituation property (a repeated signal stops being "unusual").
  A second, independent point: the gate should be measured on the *statistics of the channel*, not on the mind's own text between messages, which the current
  measurement mixes in (`GAP` tokens of its own writing go into the context that `peek_surprise` reads).
- **What it affects:** 4.5 (input by surprise), and tasks 5, 14 and 24 of the plan; indirectly, 4.6 (the "look" action always enters, so it is not affected).
- **Arguments:** measured in task 5: in a quiet channel the changed signal was never admitted on 3 seeds of 3, although its prior surprise jumped 0.37 → 1.51 nats
  against the channel's mean of 0.07; in a noisy channel the same mechanism admitted a meaningful message at once on 3 seeds of 3. The difference between the two
  is not the size of the deviation but the width of the channel's own spread — which is what the proposal changes. Raw surprise behaves no better and no worse,
  so this is not about replacing the deviation, only about what it is measured against.
- **What I rely on:** experiment log, "Task 5. Input by surprise" (2026-11-15), three seeds, five channels; the measured widths of the channel's spread
  (0.05–0.1 nat quiet, ~1 nat noisy) are in `experiments/05-input-by-surprise/results.json`.
- **Five questions:**
  1. Remove it: without any gate the stream takes everything, which 4.5 rejects because working memory is finite and noise would fill it. The ability lost is real.
  2. No rule about the content of thoughts: the proposal changes a statistic's definition, not what may be thought.
  3. The state acts: it decides what enters the stream, which changes the next token.
  4. Not copied from the human in form: the principle taken is "habituation is measured on the stimulus, not on the response".
  5. What should come out by itself: if the definition is right, the quiet channel's own change enters within the first few messages after it (share after the switch
     above the share before, on 3 seeds), while the identical signal still stops entering (share after 20 < 10%) and the noisy channel does not get clogged
     (share of noise after 20 < 20%). Measured in ~15 minutes by the same `run.sh` with the statistics taken over all messages.
- **How to check in minutes:** done in `experiments/05-input-by-surprise/run.py` as the fourth gate `habit_all`: the update of `t_mean`, `t_var`, `t_n` moved out
  of the `if ok:` branch, `./run.sh`, three seeds. The result is in the task 5 entry. The decision number as promised: the quiet change is admitted after the switch
  on 3 seeds of 3 (share after 2–10%, against 5% before), and the repeated signal still stops (the quiet channel's before-switch half, the repeated symbol,
  stays at 5% on 3 seeds — no separate no-switch run was made). What did not work out: in the noisy channel the same wider spread lets ordinary noise in together
  with the meaningful message (25–27% → 27–37%), and a channel that always reports something new gets in at 12–27% rather than staying under the 10% I promised.
  So the definition helps the quiet channel, which was the point, and does not make the gate selective in a channel that has no habit to break.
- **Aleksei's decision:**

### 2026-11-15. Decision on "The first turn as a document" (Aleksei, in conversation)
- Accepted in the direction of the proposal: first settle the model and the opening of the stream by measurement. The chat model Qwen3.5-9B is not kept as a control (tasks 3 and 4 already show what it does).
  Candidates: Qwen3.8-27B (4 bits, already the best model that runs on this card), Qwen3.5-9B-Base and Gemma-4-12B base. YandexGPT-5-Lite and GigaChat3 are rejected;
  the OLMo-3 7B `stage1` checkpoints are set aside for later. The stream starts with no first text about itself. Done as plan task 25.
- Left open until task 25 is read: how to give "who wrote this token" without chat tokens (4.3, 4.17), if the winner is a base model.

### 2026-11-15. Correction of the cause in "The channel's usual must not be computed from what the gate let in"
- **Who:** the assistant of Aleksei, after rereading `experiments/05-input-by-surprise/results.json` (see "Correction to Task 5" in the log).
- The remedy of that entry, the statistics over everything the channel said, stands: it was checked by the gate `habit_all`. The cause written there does not: the mean of the quiet channel
  at the switch was 1.1–1.2 nats and its spread 2.8–3.0 nats, not 0.07 and 0.1, because the first message of an empty stream (8.7 nats) enters the statistics; the changed message then had z = 0.08–0.15
  against a threshold of 1, and the statistics froze because the gate admitted nothing afterwards. "The sigmoid saturates the wrong way" is wrong: it is monotonic in |z|.
- What it affects: 4.5 should also say how the statistics start: the first messages of an empty context do not set the channel's scale (skip the first message, or start from a prior spread).
  To be settled in a later run of task 5 on the model of task 25; not before.
- **Aleksei's decision:**

### 2026-11-15. Correction: `run.sh` in the skeleton is not to blame; it was my reservation taken by hand
- **Who:** the worker model, right after writing the entry below ("`run.sh` in the skeleton leaves the GPU reserved…"). That entry is wrong and is kept only so it is not silently removed.
- **What I got wrong:** I claimed the EXIT trap of the skeleton's `run.sh` does not fire after the `run.py | tee` pipeline. Checked in a scratch folder with a stub `gpu.sh`
  and a `run.py` that exits 1: the trap fires, `give` is called, and `./run.sh` exits with 1, both with the plain pipeline and with a `run.py` that fails inside a run.
  The skeleton as written gives the card back on every exit path and passes the status of `run.py` to the caller.
- **What actually happened in task 4:** before launching the run I took the reservation by hand (`bin/gpu.sh take 1`) and only then started `./run.sh` inside tmux. The script sees
  `.gpu/reservation.json` already present, sets `had_gpu=1` and deliberately does not install its own trap — it must not release a reservation someone else took. The card stayed
  reserved because the run ended and nobody gave it back, which is exactly what the script is designed to leave to the caller in that case. `bin/gpu.sh give` released it.
- **What it affects:** nothing in the shared code or the skeleton. It affects how the next runs are started: do not take the reservation by hand before `./run.sh`, let the script do it.
- **What I rely on:** the reproduction in `/tmp/opencode/trapcheck` and `/tmp/opencode/trapcheck2` (stub `gpu.sh`, `run.py` exiting 1: `took` → `running` → `gave`, exit status 1),
  and the log entry "Task 4, reopened on Gemma-4-12B", where the run's own output ends with "done in 1807 s" while our reservation was still listed.
- **Aleksei's decision:**

### 2026-11-15. The service layer that answers an action, needed by task 26 and task 6
- **Who:** the worker model, after plan task 26 (`experiments/30-action-form/`).
- **What I propose:** build the smallest service layer that reads an action out of the stream and writes the world's answer back as perception, so that an action can have an effect and be learned from.
  Scope I propose, nothing more: at every own token the layer checks whether the text written so far ends with a complete line matching `@look <argument>`; if it does, the layer fetches the argument
  (a GET to `https://ru.wikipedia.org/wiki/<argument>` only, from the list already allowed in the experiments) or reads a file from the being's own folder, and writes the answer into the stream as the world's
  tokens, exactly as any other perception (4.3). The action's own tokens stay in the stream, so "did — received" is learned in sleep and not recorded anywhere (4.6).
  The layer is the only place where the format of the answer can be fixed (first 1500 characters of the page's text, a 2-second timeout, a refusal line when the page does not exist) — a hard rule of the
  service layer, not a rule about thoughts (principle 2).
- **What it affects:** plan tasks 26 and 6; 4.6 (the form of an action) and 4.13 (what runs always). It does not change the stream, the measurement code, or what the being thinks: it only gives the world the
  possibility of answering. It is also the precondition for task 8 (a day with actions).
- **Arguments:** measured in task 26: with examples only, no form reaches the decision number (best 1 run of 3), the marker appears only where the text has fallen apart into page debris, and the argument is copied
  from the example while the answer is invented. Both "choose actions with sense" and "which form is best" need the action to have a consequence; without one, the run measures copying of a marker and nothing else.
  In A2 (log) the voluntary look was the best of six variants (repeats 5–6%, 82 topics) — but that sketch answered the look itself; the core does not, and that is exactly the missing piece.
- **What I rely on:** experiment log, "Task 26. The form of an action" (2026-11-15), three seeds, five conditions; A2's result quoted in `04-established.md`.
- **Five questions:**
  1. Remove it: without the answer an action is not an action, only a string; the ability lost is real and it is the one 4.6 is about.
  2. No rule about the content of thoughts: the layer reads the format of a line and answers it; it never checks or forbids what is thought. The refusal text for a missing page is a fixed world answer, not a judgement.
  3. The state acts: the answer enters the stream as perception and changes the next token.
  4. Not copied from the human in form: nothing human is imitated; it is the being's one channel to a read-only world, which the concept already has.
  5. What should come out by itself: after the layer exists, an action's answer should make the following tokens less surprising than a random article paragraph would (`echo`/surprise of the 200 tokens after
     an answered action against 200 tokens before it), and the share of actions that are not copies of an example should rise above a third. If it does not, the form would have to be prescribed in code,
     which would be an assigned form and a mistake against principle 7 and 4.16.
- **How to check in minutes:** with the layer installed, re-run `experiments/30-action-form/run.sh` with three conditions (`at`, `bracket`, none) and three seeds on the GPU: about 25 minutes; the decision
  numbers are those of task 26 plus the "answer lowers surprise" comparison above.
- **Needs Aleksei's decision:** this gives the being a new ability (reading pages into its stream on its own initiative), which only he may give (4.11, 4.12, and `prompts/worker.md`, "When to stop and ask Aleksei").
- **Aleksei's decision:**

### 2026-11-16. A measurement of memory that a base model can answer
- **Who:** the worker model, after plan task 7 on Gemma (`experiments/07-what-to-teach-gemma/`).
- **What I propose:** replace the "question — answer" form of recall (E1, tasks 7 and 13, the control set) with a form a base model can answer by continuation, and use it for every later memory experiment.
  Concretely, three probes, each scored on the same day's 30 facts:
  1. **Paraphrase completion** (the main one): the fact's own `paraphrase` from `facts.json` is cut at its first half and the rest is continued; scored by whether the gold word appears in the continuation, the same judge as today.
     The paraphrase is already in the data (an alternate wording written for E1), so this needs no new data.
  2. **Cue completion**: a short cue made of the fact's topic plus the last words before the gold word in the diary line ("…мой любимый шахматный дебют — «" → continue), scored the same way.
  3. **The false-memory probe** (about a day not lived): a paraphrase of an unlived fact, cut at its first half; the model should either refuse (a phrase that hedges) or reproduce nothing true — but the honest measure on a base model is not a
     "refusal" but whether the continuation carries a specific answer at all, so this probe counts the share of continuations that contain a capitalised or quoted novel token, and the eyes decide what those tokens are.
  The control set of 30 general questions is replaced by 30 of the same kind of completion (a half paraphrase, the answer being an ordinary fact: a capital, a date, a surname), so the floor is measured in the same form as the deliverable.
- **What it affects:** tasks 7, 13, 14, 15 and 22 of the plan (every measurement of memory by question), and the E1 line in `04-established.md` (which was measured on a chat model and does not transfer). Not the architecture, not the training.
- **Arguments:** measured in task 7 on Gemma: the control set scores 0–1 of 30 with no training at all, and the raw answers are "1.", "«««", "155555555555" — the question is a continuation prompt, not a question. Meanwhile the training loss on the same
  day falls 3.88 → 0.31, so the day is in the adapter and the measurement cannot reach it. The Qwen run of task 7 (recall 0.83–0.93 for the cards, control 0.87–0.90) is not evidence that the measure works: it is evidence that a chat template makes an
  answer position, and the project's model is now a base one. Continuing to measure memory in a form the model cannot answer spends GPU time to produce digits.
- **What I rely on:** experiment log, "Task 7, reopened on Gemma-4-12B" (2026-11-16), the raw answers quoted there; the data file `sketches/sleep/data/facts.json` (the `paraphrase` field is present for every fact).
- **Five questions:**
  1. Remove it: without any form the memory cannot be measured at all, and the project cannot tell a good night from a bad one (4.7, 4.8); the ability is real.
  2. No rule about the content of thoughts: the proposal changes the prompt and the score, never what the being may think or write.
  3. The state acts: what changes is the adapter, and the probe reads it out; the probe itself changes nothing in the being.
  4. Not copied from the human in form: nothing human is imitated; the reasoning is "a base model continues text", which is what the model is.
  5. What should come out by itself: a night that holds the day raises the paraphrase-completion score above the no-night floor on the same 30 facts (the floor must first be shown to be low, with no night at all); an unlived day must stay at the floor.
     If the cope with the day does not show up this way either, the memory is not in the adapter or the adapter is too small, and that would be a finding about 4.7 rather than about the measure.
- **How to check in minutes:** run the no-night and the `stream`/`cards` conditions (as in task 7) with only the new probes and the 30-item completion control: two conditions × three seeds on the GPU, about 15 minutes with the code of
  `experiments/07-what-to-teach-gemma/` (the probes are a change of `answer` and `judge`, not of training).
- **Aleksei's decision:**

### 2026-11-16. Review after six tasks on Gemma, and decisions on the open proposals
- **Who:** Aleksei's assistant (the strong model), on Aleksei's instruction to look at the results, give a verdict and correct the plan. The decisions below are taken under that instruction;
  Aleksei reads this entry and may reverse any of them with a new entry.
- **What the six tasks say together.** They are one result seen from six sides: Gemma-4-12B base in bare text continues web pages. It has no voice of its own (task 4: first person is a borrowed genre on one seed of three),
  writes no actions (task 26: 4 actions in 15 runs, in page debris), does not answer questions (task 7: 0–1 of 30 on general knowledge with no night), its own text does not help it predict the world
  (task 28: +0.004 nats/token against a random own text), and it stays intact for 3–14 thousand own tokens (task 3). A count on the saved texts of tasks 3, 4 and 26 (about 336 thousand characters of its own writing,
  a glance, not an experiment) agrees: 24 web addresses, almost all junk, no wiki links, 16 `@look` and all of them in the runs that had examples. So there is no form of an action that this model already uses by itself.
  The one unqualified success is the engineering: the last 8K tokens of a 32K stream train in about 15 s at 11.2 GiB (a full 32K day is about 1.6 min per pass), and pieces of 8192 tokens fit with the chunked loss (task 27).
- **What this does and does not refute.** None of it contradicts the concept: 4.1 and 4.10 say the character is the adapter grown by life, not the original model. But it means that everything measured so far on Gemma
  is the original model before any night, and the claim that carries the project — nights on the lived stream change what the stream does — has not been tested on this model once. Task 7 was the first attempt and its
  measurement failed. More tasks about the stream before a night will keep returning the same answer.
- **Decision 1, the order.** Go straight to the night: a reading of memory that a base model can give (task 31), the smallest day → night → waking (task 32), then the action (task 34). Plan, version of Nov 16.
- **Decision 2, on "A measurement of memory that a base model can answer" (Nov 16): accepted with a change.** The diagnosis is right. The remedy is changed from completion by generation to scoring by surprise:
  the true sentence against the same sentence with other words in place of the gold one (task 31). Reasons: generation on this model ends in "пока пока пока" whatever the cue, and a judge over generated text is where
  task 7 lost its numbers; surprise is the project's one measure (4.2) and needs no answer position; "I don't know" in 4.4 is already defined as no answer being noticeably more probable, which is a margin, not a phrase.
  The proposal's check of the floor stays, turned around: general knowledge must be readable with no night (25 of 30) before any night is trusted. Completion by generation may be added as a second column and read with the eyes.
- **Decision 3, on "The service layer that answers an action" (Nov 15): accepted, and it is not a new ability.** `AGENTS.md` ("Limits of the being under experiment") already gives a stream reading by GET from `ru.wikipedia.org`,
  and task 6 of the plan is exactly this layer. Scope as proposed (one form `@look <title>`, the first 1500 characters, a 2-second timeout, a fixed refusal line), with two changes: the pages are answered from a batch
  fetched beforehand and the network is the fallback (Wikipedia limits frequent requests, and a run must be repeatable); the layer lives in the experiment folder until it has worked in two tasks, then it is proposed for `soul/`.
  What the proposal expects from the layer alone — that an answered look makes the stream use looks — I do not expect: 1200 tokens of a day cannot teach a form, and 4.6 says "did — received" is learned in sleep.
  So task 34 has a second part: a day in which looks are shown, a night, and a count of its own looks the next day.
- **Decision 4, on the two corrections about `run.sh` and task 5:** noted, nothing to decide. The rule that follows is now in the worker's assignment: do not take the GPU by hand before `./run.sh`.
- **Three things the results say about the architecture; for Aleksei, not decided here.**
  1. *By the architecture's own rule nothing of its own is fixed.* 4.8 fixes its own tokens in proportion to usefulness, and usefulness measured twice (tasks 1 and 28) is the register, zero beyond it. With a passive world
     a night is then further training on the pages it was shown. The only loop through which something of its own can reach the weights is the look: what it wrote decides what the world wrote next. This makes task 34
     more important than its place in the old plan suggested, and it makes hard question 5 of 4.17 (learning on oneself) the next thing to reason about. Task 32 measures both ends (`world` against `all`).
  2. *The day ends long before working memory does.* The stream degraded at 3–14 thousand own tokens with 79 of 262 thousand tokens of context used. 4.7 starts sleep at the memory limit or by its own decision;
     neither will fire in time. If task 35 confirms the range, the service layer needs a trigger on a measured state of the stream (for example its own surprise falling under a floor), which is a hard rule on a measurement,
     not on content. Task 3 reported that own surprise falls to 0.04–0.45 nats in the collapsed segments, so the signal exists.
  3. *"Who wrote this token" is gone in bare text.* With `framing=None` nothing marks the writer, and 4.4 requires the mark to survive into replay. In task 32 the weights (world 1, own 0) carry it during training only.
     Hard question 8 of 4.17 is no longer for later.
- **When to reconsider the route.** If after tasks 31, 32 and 34 a night changes none of: the reading of memory beyond the form, the waking stream, the number of its own looks — then "a base model plus nights" as built here
  does not give what the concept expects, and the choice of the original model (4.17, question 10) goes back to Aleksei before more GPU time is spent. The alternatives already measured are in task 25.
- **What is needed from Aleksei.** (1) A yes or no on Decision 3 if he reads the limits differently. (2) The first-launch text in his own words (4.1): the five variants tried in task 4 were written by the worker;
  task 8's main check needs his. (3) Whether to add a cut of the tail (top-p or min-p) to the shared stream, after task 33 shows whether the tail is what breaks it.
- **Aleksei's decision:**

### 2026-11-16. Second review before the night tasks: what a night gives trivially, corrections to tasks 31, 32 and 34, the rule "nothing from memory", sight as task 36
- **Who:** Aleksei's assistant (the strong model), on Aleksei's instruction of Nov 16 to check everything, think the strategy through and leave the documents in a state from which a simpler model continues by `prompts/worker.md`.
- **The order of the first review stands.** Tasks 31, 32, 34 are the test of the claim that carries the project, and nothing found today argues for another order. One task is added (36) and the stop rule is unchanged.
- **What was wrong in the tasks as written, and is now changed in the plan (none of the three had started).**
  1. *Task 31 measured familiarity together with memory.* For a lived fact the nine wrong words could be words of days the night never saw. After a night the true word had been trained and the wrong ones had not, so it could win
     with no link between the word and its fact. Now the recall is the `same day` column: the nine wrong words are `gold` words of the same lived day (checked in `experiments/07-what-to-teach-gemma/data/facts.json`: day 1 has 19 facts of kind `word` and 11 of kind `number`).
     The old pairing is kept as a second column, and the gap between them is what familiarity gives. The false-memory number is the same pull seen from the other side and is reported beside the no-night value.
  2. *Task 32 would have passed for any further training.* A lower surprise on text of the day's subjects and a waking text about the day follow from training on the day; they do not separate a memory from a recitation.
     The plan now says how to name the result and which numbers decide (the copied run, `recur` against no night, the neutral text).
  3. *Task 34 did not measure the one thing the first review said it was for.* The first review's point 1: by 4.8 nothing of its own is fixed, and the look is the only loop through which its own tokens can matter.
     Task 34 now computes the usefulness of each own look by the formula of 4.8 (with a wrong-title control) and whether the look follows from what was being read. If the usefulness of a look is clearly above zero,
     4.8 has its first own token worth fixing, and the question "what of its own enters the weights" has a measured answer to reason from.
- **How the three results are to be read** is now in the plan head ("How to read the three results"): what any further training does, and the four things above it that count as evidence. The verdict on the route is Aleksei's, with the strong model.
- **The rule "nothing from memory"** (Aleksei, in conversation, Nov 16): everything that goes into the documents is checked against the source at the moment of writing. It is now in `AGENTS.md` and in the worker's assignment.
  Applied the same day: all arXiv numbers of the imagery direction were opened and their titles compared; statements that could not be traced to a page were removed or marked;
  the citation in 4.4 that said "cited from memory" (Pezdek et al. 1997) and three of the seven sources listed in `07-reference.md` as "from memory" were checked and given their full references; the four philosophical pointers remain marked as not checked.
- **Sight and inner imagery** (Aleksei's direction of Nov 16): written in `08-directions.md` with sources in `07-reference.md`. The finding that shapes it: five papers of 2026 show that the "visual thoughts" of existing models are not used by them.
  The first check is task 36 (does Gemma-4-12B base in 4 bits read a picture in bare text; 20 minutes, no training). It is a measurement on the model; a picture in a lived day would be a new organ and is not in the plan.
- **Still needed from Aleksei** (unchanged from the first review): a yes or no on the answering layer of task 34 if he reads the limits differently; the first-launch text in his own words (needed by task 8); the decision on a cut of the tail after task 33.
- **Aleksei's decision:** the rule "nothing from memory" and the direction "sight and imagery" are his instructions of Nov 16. The corrections to tasks 31, 32 and 34 were made under his instruction to bring the plan into a working state; he may reverse them with a new entry.

### 2026-11-16. Principle 14 says "we do not invent a goal", and 4.8 is a choice of ours that works as one
- **Who:** Aleksei's assistant (the strong model), after Aleksei's question of Nov 16: is a drive not the same as a goal, and should the being have one after all.
- **What I propose:** restate principle 14 and the first paragraph of 4.9, not reverse them. Proposed sense: "We give it no goal in words and no state to reach. What sleep keeps is chosen by us, and that choice is the nearest thing it has to a goal:
  we answer for it and do not hide it behind 'what remained after selection'. The rule is progress in understanding what comes from the world, never the level of surprise. The being is told what its sleep keeps."
- **What it affects:** the wording of principle 14 and of 4.9; the first-launch text (it would name the rule); nothing in the code and nothing in the current plan.
- **Arguments:** (1) Aleksei's objection holds from the builder's side: in nature nobody chose the selection, here we do (4.8). (2) The difference that remains is real and is about where the goal sits and what form it has, not about the word:
  the goal of a selection is not present in what it selects (Tooby, Cosmides 1992; Hubinger et al. 2019, the human example); a goal in words does nothing on this model (task 4); a target state leads to dead ends where a direction does not
  (Lehman, Stanley 2011; the dark room, Friston et al. 2012, and our own in task 3). (3) A rule the being knows about is closer to its own than a hidden one (Frankfurt; 4.12 already requires the truth about itself).
- **What I rely on:** `08-directions.md`, "a goal, a drive, and whose it is" (Nov 16), with the sources and how far each was read in `07-reference.md`; task 3 (own surprise 0.04–0.45 nats in the collapsed segments, as quoted in the review entry above); task 4; tasks 1 and 28 (usefulness is the register).
- **Five questions:** 1. Remove the selection rule and nothing of its own is ever kept: an ability is lost, so the rule is real; remove the sentence "no goal" and nothing changes, so the sentence was wording. 2. No rule about the content of thoughts is added.
  3. The rule acts in sleep; telling the being about it is a statement from the world like any other, and by task 4 it will not act by being said. 4. Nothing human is copied in form: humans were not told theirs. 5. What should come out by itself: the usefulness of an own look above zero in task 34, and after several nights more looks at what can be learned.
- **How to check in minutes:** it is a matter of wording, not of measurement. The measurement it leans on is already in the plan (task 34, the two numbers added by the second review).
- **Not proposed:** a second drive, a reward, a homeostatic need. If the usefulness of a look comes out zero, the candidates and their order are in `08-directions.md`.
- **Aleksei's decision:**

### 2026-11-16. Correction to "Principle 14 says 'we do not invent a goal'": one premise withdrawn, one claim narrowed
- **Who:** Aleksei's assistant (the strong model), after Aleksei's objection that "nobody chose the selection in nature" is an assumption that cannot be refuted.
- **Withdrawn:** argument (1) of the entry above said "in nature nobody chose the selection, here we do". The first half is an assumption and is not needed. The proposal now rests on what holds whoever arranged the selection:
  what is selected does not carry the selector's aim as an aim, and more grows than was chosen. The case where a person chose the selection shows both (Belyaev's foxes: tameness as the sole criterion, and floppy ears, curly tails and halved stress hormones came with it; Dugatkin 2018).
  It follows that the comparison inside principle 14 ("nobody invented a goal for the body") should be removed from the principle whether or not it is true.
- **Narrowed:** "a goal in words does nothing" holds for this model before any night (task 4), not in general. In people a purpose that is told and believed goes together with behaviour (Frejka, Westoff: the more devout have more children in every region and denomination studied).
  Words can become a goal through a mechanism that takes them in; for the being that is sleep, and it has not been tried. So telling the being what its sleep keeps is proposed as part of the truth about itself, without the expectation that it acts by being said.
- **Unchanged:** the proposal itself (restate, do not reverse; no second drive before task 34).
- **Sources:** `08-directions.md`, the addition of Nov 16; `07-reference.md`, the last items of "Goal, drive, meaning".
- **Aleksei's decision:**

### 2026-11-16. Decision on "Principle 14 says 'we do not invent a goal'" and its correction (Aleksei, in conversation)
- Accepted as proposed and corrected: restate, do not reverse. Aleksei's words: "Да, перепиши".
- Done the same day: principle 14 (`01-concept-principles.md`); 4.2 and the first part of 4.9 and one row of the table in 4.15 (`03-architecture.md`); fork 3.21 and two rows of the summary table (`02-forks.md`);
  the earlier wording and why it changed are item 19 of `09-history.md`; the matching lines in `AGENTS.md` and `README.md`.
- Not changed: 4.8 (the rule itself), the plan, the code. Still open: the first-launch text, which should now name what sleep keeps; it is Aleksei's to write (4.1).

### 2026-11-16. The floor of the surprise reading is measured, not 1 of 10
- **Who:** the worker model (DeepSeek V4.1 Flash), after plan task 31.
- **What I propose:** read every recall number of this kind against a measured floor, not against the plan's "chance is 1 of 10". Concretely: (a) the no-night condition on the same facts and the same nine wrong words is the floor and is always reported beside the recall;
  (b) where the pool of the same kind allows it, the nine wrong words should have the same token count as the gold, or the equal-length subset must be reported beside the whole;
  (c) the token counts of the true word and of the winning wrong word go into the results file, since the reading's measure is a sum over tokens.
- **What it affects:** the numbers of task 31 and of every later memory task read the same way (13, 14, 15, 22); the line about the reading in `04-established.md`. Not the architecture, not the training, not what the being may think.
- **Arguments:** measured in task 31: with no night at all the true word already wins in 0.211 of the lived facts (0.233 / 0.200 / 0.200 on three seeds), twice the plan's chance, and in 0.141 of the unlived ones. The ten candidate words are not equally likely before training:
  the same sentence with ten different invented words ranges over 10–20 nats (d1_01: 79.1–85.1), so the cheapest one wins by the model's prior on the strings, not by memory. Reporting 0.334 (`stream`) against a chance of 0.10 would have called it "three times chance" when against the real floor it is 1.6 times,
  and it is above that floor on two seeds of three rather than three. The token-count part of the same problem: the true sentence is 0.1–0.6 tokens longer than the best wrong word on average, and a sum over tokens pays for every extra token. The length is not what drives the result — on the equal-length facts the recall stays near the overall value
  (no night 0.308 / 0.231 / 0.308 on 13 facts; `stream` 0.182 / 0.333 / 0.500; `cards` 0.611 / 0.500 / 0.412) — but the subset is small, so the control has to be built in rather than reconstructed afterwards.
- **What I rely on:** experiment log, "Task 31. Memory read by surprise" (2026-11-16), three seeds, and the raw rows in `experiments/31-memory-by-surprise/out/results_seeds3.json` (every fact with the ten words and their totals).
- **Five questions:** 1. Remove it: without a floor the number cannot be read at all — 0.33 is "far above chance" or "above the floor on two seeds" depending on the reference, and the two mean different things for the route. The ability lost is real.
  2. No rule about the content of thoughts: this is the measuring instrument, outside the being. 3. The state acts: it does not; the instrument does not touch the stream or the adapter. 4. Not copied from the human in form: nothing human is imitated.
  5. What should come out by itself: if a later task's conclusion flips between the whole candidate set and the equal-length subset, then length is the cause and the reading must be changed; if it does not flip, the floor alone is enough.
- **How to check in minutes:** no GPU. On the saved raw rows of task 31, take the facts where the true word and the best wrong word have the same token count and recompute the recall; the numbers are in the log entry and reproduce with `python3 table.py` plus the equal-length filter.
- **Aleksei's decision:**

### 2026-11-16. Decision on "not hidden" against "told" (Aleksei, in conversation)
- Aleksei's words: "я бы сменил формулировку на «может узнать»". Done: 4.12 of `03-architecture.md` now says the being can find out about snapshots and the switch, not that it knows; the change is item 20 of `09-history.md`.
- Not decided: the first-launch text itself (its form and wording); the questions and the reasoning are in `08-directions.md`, "the first-launch text".

### 2026-11-16. Decisions on the language of the world and on what may be given to it (Aleksei, in conversation)
- **English.** Aleksei: the project is kept in English, so the Wikipedia is not the Russian one. From task 39 on the being's world is English: the texts it is given, the pages a look opens, the lines of the service layer, the first-launch text, the experiment data.
  Tasks 31 and 32 ran or are running in Russian; task 39 repeats them in English so that later results have something to be compared with. Results before this date stay as measured, in a Russian world.
- **Any input.** Aleksei: the being must not be limited to the Russian Wikipedia; any file, any web page. Written into `AGENTS.md` as two ways: what the world is given to write (any source that Aleksei or the task chooses, saved beforehand) and what its own look brings
  (the list of sites in the experiment code, by default `en.wikipedia.org`, extended by Aleksei). The second stays a list on purpose: a look is the being's own request to the network, and 4.12 keeps the limits of actions in the service layer. Aleksei may widen it with a new entry.
- **The header «Алексей:»** is dropped from the draft of the first-launch text; the text says at its end who wrote it (`08-directions.md`, draft 2).

### 2026-11-16. Correction to "Decisions on the language of the world": no language is assigned to the being (Aleksei, in conversation)
- Aleksei: a mind is not born with a fixed language; it only happens that the first input is English. "The world is English" was an artificial limit and is withdrawn as a statement about the being.
- What stands: the experiments use English material from task 39 on, for comparability and because the project is kept in English. Written this way in `AGENTS.md`, in the worker's assignment, in the plan (task 39 is now "the material in English") and in 4.1 of the architecture.
- Also from Aleksei: he may put an offline copy of Wikipedia on the machine and switch the network off, for safety and for a clean experiment. `AGENTS.md` now allows a look to be answered from a local copy. Nothing is downloaded yet.

### 2026-11-16. Third review: the plain night learns the letter; the variations of the foundation were never run (task 40)
- **Who:** Aleksei's assistant (the strong model), on Aleksei's request to read the results of tasks 31, 32 and 39 and give a view.
- **What the three tasks say together.** (1) Memory can be read with no question: with no night the right word wins in 29 of 30 general sentences (tasks 31, 39). (2) A night binds a word to its fact, weakly: with all ten candidates equally trained the true one wins in
  0.33 (Russian) and 0.47 (English) of the lived facts after the diary night and 0.51 and 0.59 after the cards, against floors of 0.21 and 0.17; numbers are not bound by the diary night at all. (3) Most of what a night gives is familiarity:
  a trained word beats untrained ones in 0.78–0.99 of the facts, and a word of the lived day wins sentences about days never lived in 0.72–0.85 against 0.23–0.27 with no night. The hypothesis "training on the raw stream does not produce false memories" (section 6 of `04-established.md`) does not hold in this reading.
  (4) The first cycle is negative: the shown paragraphs fall by 0.36–0.54 nats, the held-out paragraphs of the same articles by no more than text never lived, and the stream that wakes with an empty context writes what it writes with no night (tasks 32, 39).
- **How I read it.** The night that was run is plain replay of one wording into a small adapter, and that learns the wording. Two papers say the same of language models in general: Allen-Zhu and Li (2023): for knowledge to be extractable it "must be sufficiently augmented
  (e.g., through paraphrasing, sentence shuffling, translations)"; without it knowledge "may be memorized but not extractable". Ovadia et al. (2023): models "struggle to learn new factual information through unsupervised fine-tuning", and "exposing them to numerous variations of the same fact during training could alleviate this".
  The foundation already asks for variation: fork 3.18 ("train on the lived as it was and on its own retellings-variations, which it generates itself"), 4.7 (free run "to give variations so the day is not memorized word for word"; "hide part of the context so that the gist is learned"),
  with Hoel (2021) and Deperrois et al. (2022) as sources; Fosse et al. (2003) is where the "1–2%" of 4.7 comes from, and it was checked today. Aleksei remembered this as decided. It is decided and written; it was never run: task 7 failed as a measurement,
  the second round of task 31 (`stream_retellings`, `stream_hidden`) was not run when the task was closed, and task 32 used plain replay.
- **Decision taken under the instruction to keep the plan in a working state:** task 40, "which night gives the gist", goes before tasks 33 and 34. It compares plain replay, a longer plain replay, two variations without generation (shuffled, hidden), the being's own variations kept by the rule of 4.8, and outside rewordings as an upper bound only.
  Tasks 34 (part B) and 8 depend on what a night does, so they should not run on a night that is known to learn the letter.
- **For Aleksei, not decided here.** The main check of task 8, "wake it with no initial text at all — does it know who it is", looks too strong for one night: what was measured is memory that answers to a cue and does not surface from nothing. Whether to keep it as the check or as a long-run aim is his.
- **Not proposed:** another model, a larger adapter, a stop of the route.
- **Aleksei's decision:**

### 2026-11-16. Audit of the plan against the foundation: what is on paper only, what was closed too early, what is out of date
- **Who:** Aleksei's assistant (the strong model), on Aleksei's request after the gap with variations in sleep was found: look at the whole plan for other gaps and for a wrong direction.
- **The direction.** After today's corrections the order is right: a night that gives the gist (40), then the look (34), then several nights (8), with the tail (33) and the day length (35) as the hygiene of the stream and sight (36) as a side check. Nothing found argues for another route.
  What was wrong is not the direction but that the experiments tested less than the foundation says.
- **Mechanisms of the architecture that exist on paper only** (none had been built when this was written):

  | Mechanism | Where | State | What was done about it today |
  |---|---|---|---|
  | Variations in sleep | 3.18, 4.7 | never run | task 40 |
  | The recent buffer: replay over several nights while it still surprises | 4.7 | never built; every night so far is one night on one day | written into task 8 |
  | The check after sleep, snapshots, rollback of a bad night | 4.7, 4.13 | the numbers are measured, no rule acts on them | written into task 8 |
  | The mark of who wrote a token, kept during replay | 4.3, 4.4, 4.17 q. 8 | gone with `framing=None`; only the loss weights carry it | nothing; needs reasoning first, then shared code |
  | Doubt: confidence that matches correctness | 4.4, 4.17 q. 3, task 13 | never computed, though every reading stores the margins | added to task 40 as a number |
  | "Thinking better": after a night the new is learned faster | 4.8, tasks 15, 16 | never measured; it is the concept's own definition of a good night | added to task 40 as a number |
  | A word to Aleksei | 4.1, 4.6 | never built | task 38 (proposed) |
  | Its own folder, read and written | 4.6, 4.12 | never built | task 41 (proposed) |
  | A trigger for sleep before the memory limit | 4.7, 4.13; first review | the day is a fixed 3000 tokens | nothing; Aleksei's decision after task 35 |
  | The window for watching the stream live | task 20 | plays a recording only | nothing; no GPU needed, could be done at any time |
- **Closed too early.** Task 31 was marked done after its first round; the second round (the nights with variations) was the part that mattered. A rule is added to the worker's assignment: a task with rounds left is "in progress".
- **A weakness of every three-seed result so far.** The worker noted twice (tasks 31, 32) that the adapter's random start is not seeded, so the seeds vary the order of the data and not the adapter. Proposed for the shared code: seed the adapter's start in `soul.sleep.add_adapter`. Aleksei's decision.
- **Out of date in the foundation, not changed here** (they describe the Qwen chat model and need Aleksei's yes and a check against Gemma's files): 4.3, the paragraph on the hybrid cache of Qwen3.5; 4.10, "the original chat model was brought up as an assistant";
  4.17 question 1, "born with an assistant's character"; 4.17 question 10, which task 25 has answered for now.
- **A hypothesis that no longer stands as written:** "training on the raw stream does not produce false memories the way cards do" (`04-established.md`, section 6) is annotated with the numbers of tasks 31 and 39.
- **What the foundation says should come out by itself (4.16), and where it stands:** forgetting as displacement, sleep deprivation, a change of manner — measured in the first sketches on another model, not on Gemma. Ruts are not fixed — nothing of its own is fixed at all (tasks 1, 28).
  Habituation, a shift of interest, trust in a source, insight after sleep, what was thought through is remembered better, concerns of its own, the signs of open-ended learning — not tested. None has yet been shown on the current model.
- **Aleksei's decision:**

### 2026-11-16. Decisions on the audit (Aleksei, in conversation), and what was done
- Aleksei: do what needs doing; what cannot be decided yet must be written where it cannot be passed by; add process rules so that this does not happen again; bring the architecture up to date; decide the time for the mark of the writer and the seeding of the adapter yourself.
- **Done.** The start of the adapter is seeded in the shared code (`soul.sleep.add_adapter(model, r, alpha, seed=0)`; the 11 checks pass). The architecture no longer describes the Qwen chat model in 4.3, 4.10 and questions 1 and 10 of 4.17.
  The plan has two new tables at its start: the waiting list (what to do or decide when a result arrives) and the table of mechanisms (built or on paper, tested or not). `AGENTS.md`, the worker's and the thinker's assignments now require both to be kept.
- **The mark of the writer** is task 42, placed after the look (task 34) and before sight and the full cycle: only after the look are there three kinds of text in a day, and the cycle of several nights is the first place where confusing them costs something.
  Its first part needs no building: it measures whether the model already tells its own text from the world's.

### 2026-11-17. The usefulness of 4.8 keeps the echo; a score that tells an echo from an inference
- **Who:** the worker model, after plan task 40.
- **What I propose:** change how the usefulness of a thought is computed where the thought is generated from the very text it is scored against (the `own` condition of task 40). Three candidates, in the order I would try them:
  (a) score only the tokens of the thought that do not repeat a word of the text it was generated from (mask the copied words out of both passes, or divide the score by the share of copied words);
  (b) place the thought where 4.8 places it for actions — between the context and what follows, with the context not being the line the thought came from (for a day's line: the lines before it, then the continuation, then the line);
  (c) keep the present total as a control column in every table, so that what a change buys is visible.
- **What it affects:** 4.8 of `03-architecture.md` (the rule itself, Aleksei's); the `own` condition of task 40 and every later task that fixes its own tokens by usefulness (task 11, the `own` part of task 8); the usefulness of a look in task 34, where 4.8 already names the same trap ("the world's answer repeats the words of the query") — the measurement there is the one place where an own token could have a usefulness above the register, and this proposal decides how it is read.
- **Arguments:** measured in task 40. 240 continuations of 40 tokens were generated from the 30 diary lines and scored exactly as the plan fixes it. 129 of 240 passed, with a mean score of +14.6 nats (dropped −7.0). Of the kept, 0.64 contain a content word of the line they followed, 0.44 open a `[Day` stamp and 0.11 the gold word; of the dropped, 0.43 share a word of the line, 0.06 a stamp and none the gold. The best-scored ones do not reword the fact, they invent a meaning for the gold word: "«Хупонук» is police jargon for «silent calling»", "«Зигегор» is an anagram for «Дзигавер»", "The word «Гадохин» is pregnant and is not confirmed by any backups". A night trained on the kept set binds no invented word above its floor (0.158–0.211 against 0.158) while the plain replay binds 0.422, and its false memory is 0.570. So the number that decides what is fixed from the being's own text is, at this dose, a measure of the echo — the same trap 4.8 names for actions and task 1 measured for the tapes.
- **What I rely on:** the experiment log, "Task 40. Which night gives the gist" (2026-11-17), three seeds; the raw continuations and scores in `experiments/40-night-gives-the-gist/out/own_pilot.json`.
- **Five questions:** 1. Remove it: without a score that separates an echo from an inference, "learn from yourself what paid off" fixes the being's own inventions and ruts, which is the failure 4.8 was written to prevent — the ability lost is real. 2. No rule about the content of thoughts: this is the measuring instrument, outside the being; nothing is banned or required to be thought. 3. The state acts: yes — this number is the weight of its own tokens in the night, so the instrument does touch the adapter; that is why the choice is Aleksei's. 4. Not copied from a human: nothing human is imitated. 5. What should come out by itself: if a later task's conclusion flips between the whole thought and the part that is not copied, then the echo is the cause; if it does not flip, the plain score is enough.
- **How to check in minutes:** no training. On the 240 saved continuations, mask the words of the line in every continuation and score again with `soul.lm.surprise` (480 passes of ~26 tokens); print the ranking of the kept and the share of the top ten that still invent a meaning for the gold. About two minutes on the GPU.
- **Aleksei's decision:**

### 2026-11-17. Fourth review: tasks 40 and 33; decisions on the tail, on the night until task 43, and on the echo proposal
- **Who:** Aleksei's assistant (the strong model), on Aleksei's request to read the two results and say whether the worker simply goes on. Aleksei's standing instruction of Nov 16: do what needs doing, and write what waits where it cannot be passed by.
- **Task 40, as I read it.** The design was mine and it had a flaw the worker named correctly: equal optimiser steps, so the nights with more items met each fact fewer times. What the table supports:
  the dose binds (0.42 at 8 passes, 0.59 at 24) and brings false memory with it (0.71, 0.77); no variation beat plain replay at equal steps; the fair pair is `outside` against `plain_long` (24 exposures of each fact in both): binding 0.49 against 0.59,
  false memory the same, the neutral text worse (2.44–2.65 against 2.19–2.24), and a new wording much cheaper (3.45 against 5.1–5.6 nats per token). So variation carried the fact to a new wording and did not bind it better. The second half is not yet safe:
  the hand-made rewordings and the served model's are the same kind of sentence, and no rewording of an unlived fact was scored, so part of the gain may be the form.
  The one new lead is `hidden`: trained with the other lines in the context, the familiar word stopped winning everywhere (0.27 against 0.81) and false memory fell to 0.48, at a dose too small to bind. A day replayed in its windows is closer to this than to a list of separate lines.
  `own` kept the echo, as feared: continuations that repeat the stamp or invent a meaning for the gold word score highest.
- **My claim of the third review is narrowed.** "A plain night learns the letter, variation gives the gist" was stated more firmly than task 40 allows: more passes of the same wording bound more facts, and variation has so far shown transfer to a new wording only, with the form uncontrolled.
- **Task 33.** The tail is not what breaks the stream: after a token above 6 nats there is less repetition, not more; a lower temperature breaks the stream earlier. The rut is the low-surprise regime, which is the dark room of fork 3.7 seen in our own stream.
- **Decisions.** (1) No cut of the tail in the shared stream; the row leaves the waiting list. (2) Until task 43 a night is plain replay with the lines in their context and enough passes; written into task 34 and the waiting list. (3) Task 43, the night at equal exposure, with a control for the form, goes after task 34 and before the mark of the writer.
  (4) The worker's proposal of Nov 17 on the echo is accepted as a measurement: its two-minute check is the first step of task 43. The rule of 4.8 itself is not changed until that check and task 34's usefulness of a look are in.
  (5) The points of degradation of task 3 are corrected in `04-established.md` and where the range was quoted: 2,000, 3,000 and 14,000 own tokens by the first segment above 0.1; 5,000, 3,000 and 14,000 by the first of three in a row. A day stays 3000 own tokens until task 35.
- **Aleksei's decision:** the above was done under his standing instruction; he may reverse any of it with a new entry.

### 2026-11-17. Consistency pass over the documents before the worker goes on
- **Who:** Aleksei's assistant (the strong model); the reading was done by a second model with no write access, the fixes by the first. On Aleksei's request.
- **The order changed after the fourth review:** task 43 runs before task 34 (Aleksei: finish the measurement before going on). The entry above still says "after"; this one stands.
- **Fixed in the plan.** One night is now named for task 34 part B and for task 8: the night that task 43 finds (three different ones were named). Task 42 lost its first part: a probe on the days would read the kind of text, not the writer, and would have passed for the wrong reason.
  Task 35 has one rule for the point of degradation and the corrected numbers of task 3. Task 34 gets English examples, the day of task 39, and a pass rule against the control day. Task 43: the kept set, the batch, the per-token column and a rule for the rewording are defined; its time is two and a half hours.
  Task 8: the buffer's threshold is tied to the day's own surprise (tied to the neutral text it would have emptied after one night). Task 37 uses draft 2. The stop rule no longer counts binding, which is already above the floor. Two rows of the table of mechanisms are filled, two added; one row added to the waiting list (the rule of 4.8).
- **Fixed in the foundation and the README:** the places that still said the writer is marked by channel tokens, that the raw stream and the usefulness of a thought are "not verified", and that the main claim "has not been tested once".
- **A name:** the "neutral perplexity" of tasks 31–40 is mean surprise in nats per token; from task 43 on it is called neutral surprise.
- **A correction to what I told Aleksei on Nov 16:** the commits `ac877dc`, `a9af161`, `df8d80a` quoted in the log and the history still exist in this working copy as unreachable objects, so `git show` works here; they are not on GitHub and will not survive a garbage collection.
- **Left as it is:** in `04-established.md` the results of tasks 32 and 39 stand after the heading "Hypotheses (not tested)"; moving them is a rewrite of the worker's entries and is left for Aleksei's word.

### 2026-11-17. The rule "a rewording carries the fact" is passed by the plain replay; add a floor on the absolute fall
- **Who:** the worker model, after plan task 43.
- **What I propose:** change the rule of task 43 in one place. It now says: "A rewording carries the fact if the fall on the lived rewordings exceeds the fall on the unlived ones by 0.3 nats per token on three of three." I propose that it also require the fall on the lived rewordings itself to be at least 0.3 nats per token on three of three, that is: the fact travels to a new wording only if a new wording of it became cheaper *and* cheaper than a new wording of a fact that was never lived.
- **What it affects:** the reading of the rewording column of task 43 and of every later task that uses the gist of a night as evidence (task 8 chooses its night by it, part B of task 34 reads the usefulness of a look next to it, task 15 selects nights by what the next day is predicted better by). It does not touch the architecture: 4.7 and 4.8 name no rule for this column.
- **Arguments:** measured in task 43, three seeds, equal exposure. By the rule as it stands, *every* condition that trained passes, the control included: the plain replay's difference is 0.76 / 0.88 / 0.70 nats per token, because a plain night makes every wording it did not train on dearer — the unlived control rises by 0.79 — while its lived rewordings do not get cheaper at all (−0.01 on the mean of the three seeds, dearer on two of them). So the rule reads "the letter of the day" as "the gist of the day". With the floor added, only the two nights that saw other wordings pass (`outside` 1.83, `context_outside` 0.96) and `context` (0.41) stays just above it, which is what its own numbers say: it carries the fact weakly and binds nothing.
- **What I rely on:** the experiment log, "Task 43. The night at equal exposure" (2026-11-17), three seeds; `experiments/43-night-at-equal-exposure/out/results_seed{0,1,2}.json` and `python3 table.py` over them.
- **Five questions:** 1. Remove it: without the floor the rule passes a night that carries nothing, so a later night chosen by it would be the plain replay and the "gist" would never be measured — the ability lost is telling a fact that travelled from a fact that was learned by heart. 2. No rule about the content of thoughts: this is an instrument outside the being. 3. The state acts: the number decides which night is kept (tasks 8 and 15), so it touches the adapter; that is why the decision is Aleksei's. 4. Not copied from a human: nothing human is imitated. 5. What should come out by itself: if a night carries a fact to a new wording without narrowing the model, both readings agree; where they disagree, as here, the absolute fall is the one that says the fact travelled.
- **How to check in minutes:** no GPU. `python3 table.py out/results_seed0.json out/results_seed1.json out/results_seed2.json` in `experiments/43-night-at-equal-exposure/` prints, per condition and seed, the fall on the lived rewordings, the fall on the unlived ones and their difference; the two rules are then read off the same rows.
- **Aleksei's decision:**

### 2026-11-17. The stop rule fired; Aleksei's verdict on the route (in conversation)
- **What fired it.** After tasks 43 and 34 a night gave none of: a gain on held-out text (tasks 32, 39), a waking stream that differs (task 39), a look of its own (task 34). Sight (task 36) did not pass its rule either: the own picture beats a wrong one in 22, 26 and 24 of 30, and the text is cheapest with no picture.
- **The strong model's reading.** The memory side works in a narrow, repeatable sense: a reading with no questions, binding that follows the number of passes (0.67 at 24), wording transfer through rewordings (about 0.8 nats per token above the form). The carrier does not: a base model in bare text writes web pages,
  degrades after 2–14 thousand tokens, writes 0–9 newlines in 2000 tokens and so cannot write an action that is a line, cannot retell, and writes the same after a night as before it.
- **Aleksei's decision.** Try trained models again, with the stream in the reasoning channel ("reasoning all the time is like an inner dialogue"; a trained model can also call tools, which the being will need to explore by itself), and compare several candidates, since the choice is wider there. This is task 44; it changes no default.
  Tasks 35 and 8 wait for his choice of the carrier. He also asked for the check after sleep to become part of the process: it is now a rule for every night (plan, Stage 7; `AGENTS.md`; the worker's assignment).
- **What this reopens.** Hard question 10 of 4.17 (the original model) and fork 3.16 (the innate character of a trained model: lived with, or left behind by nights). Sight stays parked: it was measured on the base model in 4 bits only.
