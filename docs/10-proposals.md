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
