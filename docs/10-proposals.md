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
