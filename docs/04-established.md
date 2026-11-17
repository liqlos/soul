# What is established, and hypotheses

Part of the soul project log. The table of contents is [NOTES.md](../NOTES.md). Section numbers run through all documents.

## 5. What is established

Each item is one run unless stated otherwise.

- **Speed.** Qwen3.8-27B on a 3090 gives ~83 tokens/s; a thought of 50–65 tokens takes 1.2–1.4 s (A1).
- **Darkness leads to a loop.** Share of repeats over hundreds of thoughts 12% → 20% → 40%; 17 new topics in 300 thoughts (A1).
- **Without sensations the model invents them.** 22–31 invented sensation lines per 300 thoughts against 2–7 with real sensations (A1).
- **Real input helps more than a rule.** Sensations: 3% / 16% / 14% repeats and 49 topics; the rule "you are repeating yourself"
  in the dark: 2% / 12% / 22% and 32 topics (A1).
- **A voluntary look is the best of six variants.** Repeats 6% / 6% / 5%, 82 topics. Flaw: the sensation came
  only after 41 looks out of 104 (A2).
- **Sleep into the weights works on a single 3090.** Qwen3.5-9B: 30 facts of the day are recalled with no cue in the context at 98%
  after 10 passes; training 132 s; 8.6 GB of GPU memory; adapter 173 MB (E1).
- **Sleep deprivation is real.** Recall by sleep length: 1 pass — 7%, 2 — 53%, 3 — 88%, 5 — 93%, 7 and 10 — 98% (E1).
- **Without repetition the old is erased.** After the third night, the first day: 3% without repetition, 97% with repetition (E3).
- **What was lived becomes unsurprising.** The same lines: 3.31 → 0.19 nats/token. The same facts in other words: 3.63 → 2.61.
  But an unlived day in the same style also falls: 3.30 → 2.02, so most of the fall is a learned form.
  At equal form, lived facts can be told from unlived ones (AUROC 0.98) (E2).
- **Sleep changes the voice.** After three nights free thoughts are three times shorter, closer to what was lived and more varied (E4).
- **Sleep costs a little general ability.** Control set 30/30 → 28/30, perplexity +27% over three nights (E1, E3, X1).
- **Surprise is not a ready-made sign of reality.** It separates its own ordinary thoughts from input from the world, but not invented
  sensations from real ones (E7).
- **Training on cards produces false memories.** About an unlived day: before training 24 refusals out of 60, after — none,
  49–56 confident answers with someone else's fact (B).
- **Forgetting is displacement.** The trace of the first day stays in the weights (0.67 versus 3.57 nats/token), but the fresher one answers (B).
- **Noticing a strong intervention in the activations can be taught, but the result is a reflex, not a sense** (C).
- **Automatic regulation by surprise in its first version gave nothing** beyond a plain schedule of sensations (A2).

- **The core works on a single 3090.** Qwen3.5-9B in 4 bits: writes 20 tokens per second itself, input is recorded at about 1300 tokens
  per second, 8 GB of memory (shared code check, Nov 15; one run).
- **In a stream with chat framing a chat model stays an assistant:** it takes the input for a request and starts analysing it (same place; one run).
- **The usefulness of a thought on the tapes is the register, not the content.** The last thought lowers the surprise of the next input
  by +0.14 nats/token, but a random thought of the same tape gives +0.09; paired, the difference is +0.04 with a median of −0.002 and
  half the values above zero (297 inputs, four tapes, three seeds for the null). The computation itself is sensitive: a planted thought
  gives +1.51 nats/token and a true preceding sentence of a Wikipedia line +0.64 (task 1).
- **In a chat stream the first turn is a document to continue, not a state to enter.** Given one text about itself, Qwen3.5-9B copies it back:
  69–94% of its own words (three seeds) are words of the first text, and the longest copied run reaches the whole text (89 of 89 words);
  `chat_truth` repeats it six times in 700 tokens. Told it is not an assistant is not what stops the assistant form — where there is nothing
  to copy, refusals and "я могу объяснить…" come back, 10.7 assistant formulas per 1000 tokens in `chat_assistant`. A base model has none
  (0 formulas, `Qwen3.5-4B-Base`), so the assistant form comes from post-training, not from the stream (task 4, one run, three seeds per condition).
- **In a stream with no first text, the strongest model is the worst carrier.** On a world of four encyclopedia paragraphs, 1200 own tokens, three seeds: Qwen3.8-27B recites the article from memory
  (copied run 20–95 words, echo 0.58 in bare text, 0.63 in chatml) and loops (10-token repeats 0.49); Qwen3.5-9B-Base copies 5–94 words and loops (0.20); Gemma-4-12B base copies 2–4 words and does not loop (0.02).
  Assistant formulas are 0.00 in all of them, since nothing addresses the model. None writes in the first person. A ban on repeated 8-grams removes the loops by force and turns the Qwen models' text into noise (task 25).
- **The larger quant is not free, a larger model is cheaper.** Gemma-4-12B in 8 bits (12.1 GiB) keeps the same stream numbers but cannot train a 2048-token piece (out of memory in the logits) and is about halved in speed;
  Gemma-4-31B in 4 bits (17.0 GiB) cannot train even 300 tokens; Mistral-Small-3.1-24B-Base in 4 bits (13.4 GiB) trains 2048 tokens at 17.6 GiB and holds 35K tokens of context at 19.7 GiB (task 25, second round).
- **A night of training fits beside all three.** One epoch of the adapter (rank 16, 12 pieces of 300 tokens, batch 2): 27B peak 19.8 GiB, Gemma-4-12B 9.9, Qwen3.5-9B-Base 9.5 (task 25; longer windows not tried).
- **On Gemma-4-12B base a first text is neither copied nor a form of thought.** Bare text, 1200 own tokens, three seeds, seven conditions: a first text that tells it the truth about itself
  (five variants), a first-person diary of an ordinary day, and no first text. The largest share of the first text coming back is 0.28 of its words with at most 14 words in a row (the chat model of task 4 gave up to 0.94 and the whole text),
  and the first person is not above the baseline on all three seeds in any condition. Where it appears, it is a borrowed genre: a poem-like monologue, a dialogue with an invented Aleksei, an astronomer's memoir,
  quoted pronouns from a syntax textbook; it rides on one seed and is gone by the end of 1200 tokens (task 4, entry of Nov 15, 2026).
- **The logits over the whole vocabulary, not the model, are what stop long training pieces.** Computing the loss in chunks of 256 positions is the same computation (identical loss and gradient norm on the CPU and GPU checks)
  and costs no measurable speed (3.7 s against 3.6 s at 2048, 8.6 against 8.6 at 4096, 14.4 against 14.3 for a day-shaped night). At 4 bits it raises the longest piece that trains in one night from 4096 tokens (20.9 GiB)
  to at least 8192 (19.0 GiB, where the shared loss runs out of memory asking for 8.00 GiB); four pieces of 2048 after a 32K stream peak at 11.2 GiB and take 14.3 s. At 8 bits 2048-token pieces fit only with the chunked loss
  (21.2 GiB) and 4096 fails by 122 MiB, so 8 bits stays unusable for a night (task 27).
- **On Gemma-4-12B base a stream of 30 thousand tokens runs, and it is not intact by the end.** Three seeds, 30,000 own tokens each, a world of five articles repeating, 78.7K tokens in the context at 11.3 tokens/s:
  the first 1000-token segment with repeated 10-token shingles above 0.1 is the second, the third and the fourteenth (2,000, 3,000 and 14,000 own tokens); the first of three such segments in a row ends at 5,000, 3,000 and 14,000 (recomputed from `results_gemma12.json` on Nov 17; the earlier "3,000, 5,000 and 14,000" mixed the two rules) — a range of several times, not one wall. The modes differ per seed (single letters for hundreds of tokens;
  recitation of the page just read, copied run 43 words; a dictionary rut of invented entries), while a common sign is that the article's words stop reaching the text: the topic share falls from 0.28–0.53 at the start
  to 0.00–0.07 at 30 thousand in all three (task 3, reopened). The world repeated its five articles five times to fill 78K tokens, so part of the repetition may be copying a world seen five times.
- **On the Gemma stream the usefulness of a thought is again the register, not the content.** 149 paragraphs of the world from the logs of tasks 3 and 4, the scorer being the same Gemma: the own text before
  the paragraph lowers its surprise by +0.021 nats per token, a random own text of the same logs by +0.017, so the paired effect is +0.004 and half the paragraphs are above zero (0.55). The positive control
  (+0.894) shows the computation works. The paragraphs at the top are own text repeating the very article whose next paragraph arrives; at the bottom, own text in another language or genre (task 28; agrees with task 1 on the Qwen tapes).
- **Without input a chat stream repeats before the end of a day.** Over 700 tokens written alone, the share of repeated 10-token shingles goes
  from 0.28 to 0.65 over the halves in the quietest condition and reaches 0.94 in the base model (task 4; agrees with A1).
- **Memory can be read by surprise without asking a question.** On Gemma-4-12B base in 4 bits, a declarative sentence with one right word and nine
  wrong ones of the same kind: the right word has the lowest total surprise in 29 of 30 general sentences with no training at all (by the per-token
  mean, 20 of 30). This is the working replacement for the question form that failed in task 7 (task 31).
- **A night on the day writes its words in as familiarity more than as binding.** The same 30 facts of day 1 trained as the raw diary (`stream`) or as
  question–answer cards (`cards`), 8 epochs, three seeds, read by the same method with nine wrong words of the same kind (task 31): with no night the
  true word wins in 0.211 of the lived facts — the plan's chance of 0.10 is not the floor, because the ten candidates are not equally likely before any
  training — after the stream night in 0.334 (above the floor on two seeds of three), after the cards in 0.511 (on three of three). What both nights do
  much more strongly is make every word they saw probable everywhere: the true (trained) word beats untrained words of the same kind in 0.778 and 0.989
  of the lived facts with a margin of +9.3 and +15.2 nats, and a word of the lived day wins in 0.729 and 0.841 of the facts of days never lived, against
  0.267 with no night. The stream night binds the invented words (0.404 against a floor of 0.176) and not the numbers (0.212 against a floor of 0.273);
  the cards bind both (0.561 and 0.424). Neutral perplexity rises 1.38 → 1.47–1.54 (`stream`) and 1.38 → 1.42–1.45 (`cards`); general sentences 29 of 30
  before any night, 26–29 after.

- **Variations in the night do not bind the lived fact better than the plain replay at the same number of optimiser steps.** On the 30 diary lines of task 39 (Gemma-4-12B base, rank 16, 32 optimiser steps each, three seeds), binding (the `same day` column, where all ten candidate words were trained equally) is 0.422 under the plain replay against a floor of 0.167, and below it under every variation that was tried: `shuffled` 0.278, `hidden` 0.211, the being's own continuations kept by 4.8 (`own`) 0.244; the served model's rewordings (`outside`, an upper bound, not a mechanism) reach 0.489, above `plain` on two seeds of three. Only three times the passes raise binding (0.589), and false memory rises with it (0.770 against 0.711 and 0.233 with no night). Every condition makes 32 steps, so each fact is seen a different number of times (8 under `plain`, 2–4 under the others), and the design does not separate variation from dose (task 40).
- **A new wording of a lived fact becomes cheaper only after a night that saw other wordings of it.** The per-token surprise of a second, hand-made rewording of each lived fact (no condition trains on it): 5.378 nats with no night; after the plain replay 5.875 — it *rises* on all three seeds; after the night on five rewordings per line (`outside`) 3.491 and after the being's own continuations (`own`) 4.590, i.e. −1.89 and −0.79 nats/token. So the gist shows in the rewording column and not in the binding column at this dose (task 40).
- **The usefulness of its own continuation keeps the echo, not an inference.** Continuations generated from a diary line (40 tokens, temperature 1.0, 8 per line) and scored by 4.8 (the surprise of the line with nothing before it minus its surprise with the continuation before it): 129 of 240 pass, with a mean score of +14.6 nats; of the kept ones 0.64 contain a content word of the line, 0.44 open a `[Day` stamp and 0.11 the gold word, and the best-scored ones invent a meaning for the gold («Хупонук» is police jargon for «silent calling»); of the dropped ones 0.43 share a word of the line, 0.06 a stamp and none the gold. A night trained on them binds no invented word above its floor (0.158–0.211) and its false memory is 0.570 against 0.711 for the plain replay (task 40; agrees with tasks 1 and 28 that the score as computed is the register).
- **Doubt gets worse after every night of this dose.** Where the true word wins, the mean margin falls from 4.13 nats with no night to 1.39–3.54 after a night, and where it loses it moves toward zero (−5.22 to −1.80 under `outside`); on the facts of days not lived the winning wrong word wins by more (−4.88 to −5.05…−16.35). So a night makes it less sure where it is right and surer where it is wrong (task 40; the same defect as experiment B, now measured as margins).

- **The far tail of the distribution is not what breaks the stream.** On the three logs of task 3 (30,000 own tokens each, Gemma-4-12B base), an own token with surprise above 6 nats is 3.6–5.7% of the stream. After such a token the next 50 own tokens repeat themselves *less* than after an ordinary one (0.020–0.063 against 0.268–0.569 of already-seen 10-token shingles) and are *more* surprising (2.31–2.49 against 0.88–1.41 nats per token); the 50 tokens before it already repeat little (0.033–0.165). So the rut is the low-surprise regime and a tail token is the way out of it, not the way into it; a cut of the tail would cut the exits. Tail tokens are concentrated early in a run (seed 0: 441 and 286 in the first two blocks of 5000, 48 in the last) (task 33).
- **A lower temperature moves the point of degradation earlier, not later.** On the English world of task 39 (14 paragraphs of 14 different en.wikipedia articles, one paragraph then 150 own tokens, 2000 own tokens, three seeds): at 0.7 the stream recites the article into a rut inside 1000–2000 tokens on three seeds of three (`recur` 0.19–0.46, own surprise down to 0.45–0.75), at 0.9 no segment reaches 0.1 `recur` and the surprise stays at 2.0–2.6, at 1.0 there is still no repetition but the surprise grows through the run (2.17 → 2.98, 2.64 → 3.28, 2.73 → 3.44) and the text drifts into the page's debris (tail share 0.07 → 0.13, 0.12 → 0.16, 0.12 → 0.21). At this dose 0.9 is the only temperature where neither happens within 2000 own tokens (task 33).
- **A night at this dose changes only what it was trained on.** One night on a day of 3000 own tokens and 20 paragraphs of 5 lived articles
  (Gemma-4-12B base, 3 epochs, 4 pieces of 2048 tokens, 12 window-passes, three seeds): the surprise of the shown paragraphs falls 0.36–0.54
  nats per token, the held-out paragraphs of the same articles fall 0.004–0.043 and the articles never lived −0.019 to +0.062. Answer 1 (the fall
  on the held-out minus the fall on the articles not lived) is +0.0044, −0.0151, +0.0289 for `world` and +0.0058, −0.0190, +0.0251 for `all` —
  above zero on two seeds of three, so the day is not in the weights beyond its form at this dose (task 32).
- **A stream that wakes from an empty context writes page debris, not its day.** The nine waking texts of 1000 tokens after those nights are English
  or German web templates (a Parkinson's grant application, a football club press release, a generator catalogue, an estate description of a Miami
  neighbourhood), zero Cyrillic letters, no stem of any lived article's title in any of them, and no copied run longer than one word (task 32).
- **The reading of memory holds in English, and more clearly than in Russian.** On Gemma-4-12B base in 4 bits with the English material of task 39 (a template translation of the 120 facts of task 31, 30 general sentences, 40 en.wikipedia articles): the check of the reading is 29 of 30 with no night, as in Russian (26 of 30 by the per-token mean); after a night on the raw diary the lived fact is recalled in 0.467 and after the cards in 0.589, against a floor of 0.167 measured with no night, above the floor on three seeds of three (Russian: 0.334 on two seeds of three and 0.511 on three, floor 0.211); false memory is 0.715 and 0.852 against 0.233 (Russian 0.729 and 0.841 against 0.267); the familiar-word column 0.744 and 0.989. By the per-token mean, which removes the length of the true sentence, the recall is 0.233–0.300 (`stream`) and 0.500 (`cards`), so part of the number by the total is the length (task 39).
- **In the English world one night on a day leaves only its form, and the form travels further than in Russian.** A day of 3000 own tokens and 20 paragraphs of 5 lived articles, a night of 3 epochs on 3–4 pieces of 2048 tokens, three seeds: the shown paragraphs fall 0.22–0.60 nats, the held-out paragraphs of the same articles 0.009–0.098 and the leads of the articles never lived 0.066–0.148, so answer 1 (held-out minus never lived) is −0.050 / −0.061 / −0.057 (`world`) and −0.057 / −0.044 / −0.054 (`all`) — below zero on three seeds of three. The nine waking texts of 1000 tokens are English page debris whose genre is set by the seed (a Parkinson's grant application, a Sunderland football press release, a Miami Beach estate description), with no word of the day's subjects and no copied run longer than four words ("as well as", "a wide variety of"). The topic measure works in English and gives answer 2 from −0.01 to +0.062, the same range as with no night (task 39).

- **At equal exposure no variation of the night binds the lived fact better than the plain replay.** On the 30 diary lines of task 39 (Gemma-4-12B base, rank 16, batch 4 in every condition, every lived fact met 24 times, three seeds): binding 0.667 for the plain replay, 0.689 for a night on six wordings of each line (`outside`, false memory 0.863 against 0.774), 0.456 for the plain replay plus the being's own continuations kept by a masked score, 0.411 for the six wordings each with other lines in the context, 0.289 for the replay with other lines in the context and 30 per cent of the line's words dropped, and 0.200 for the same with the words kept, against a floor of 0.167. The rule fixed before the run — binding not lower by more than 0.1 and false memory lower on three seeds of three — is met by no condition; the only one at the plain replay's binding has higher false memory on three of three (task 43).
- **The other lines in the context lower false memory and bind nothing.** A night that replays every line after a random half of the other 29 lines (weight 0 on the context, no words dropped), 24 exposures: false memory 0.715 against 0.774, the familiar word stops winning everywhere (`other days` 0.711 against 0.911), neutral surprise 2.04–2.08 against 2.18–2.22, binding 0.200 at a floor of 0.167, and the loss on the training items reaches 0.000 on all three seeds — the night learns the mapping from that context to that line and nothing that survives without it (task 43).
- **Variation in the wording carries the lived fact to a new wording, now at equal exposure and with the form controlled.** The per-token surprise of a hand-made rewording of each lived fact falls 1.83 nats under the night on six wordings and 0.96 under the same six with other lines in the context, against 0.41 (context only), 0.21 (context with dropped words, two sound seeds), 0.06 (own continuations) and −0.01 for the plain replay, which makes any other wording dearer; thirty hand-made rewordings of never-lived facts of day 2 fall 1.01 and 0.36 under the two variation nights and get dearer by 0.79 under the plain replay. So the gain on the lived rewordings is 0.81–0.84 and 0.51–0.67 nats per token above the unlived ones (task 43).
- **Masking the echo out of the being's own continuations does not make them useful.** The two candidates of the proposal of Nov 17 — the words of the line taken out of the continuation, and the continuation placed between the earlier lines and the line — keep 82 and 86 of the 240 continuations of task 40 against 129 by the score as it was, and 44 and 31 per cent of the kept still contain a `[Day` stamp or the gold (53 per cent before). A night on the cleaner set (plain replay plus the kept continuations four times, 280 steps) binds 0.456 against 0.667 for the plain replay, lower on three seeds of three (−0.20 / −0.17 / −0.27), with false memory lower on two and equal on one and the lived rewording at 0.06 (task 43).
- **One night of this dose can break the general sentences.** `hidden`, seed 1: the loss fell to 0.007, the general sentences to 1 of 30 from 29, the surprise of both rewordings rose to 9.3 and 9.7 nats per token and the mean margin where the true word won to −13.1; the other 20 cells are within each other's range. This is the case the check after sleep and the rollback (4.7) exist for (task 43).
- **Every night displaces the days it did not live, and doubt stays closer to the no-night gap where the night keeps the text in its context or adds the being's own text.** Unlived recall 0.044–0.081 against 0.137 with no night. Where the true word wins, the plain replay gives 1.85–4.00 nats against 3.90–4.38 with no night, the six wordings with other lines in the context 2.30–4.44, the six wordings alone 3.18–4.18 and the night with own continuations 3.60–5.13; where it loses, the night on six wordings is the surest of its wrong answers (−1.47 to −2.05) (task 43).

- **The look does not become its own after one night at this dose.** Three seeds: a day of 3000 own tokens in which the world showed ten looks (a line `@look <title>` and then 1500 characters of that page, with one true line about the form before the first) against the same day without them, a night of plain replay until the loss fell under 0.5 (12 epochs on 5 pieces against 3–4 pieces and 6–12 epochs), then a waking with an empty context, the answering layer on and 2000 own tokens: no look of its own in any of the six cells, so the rule fixed before the run (more than on the control day on three seeds of three) is not met and the usefulness of a look has no numbers (task 34).
- **A night on a day with looks makes the token cheap and leaves the form unusable.** In the same six cells the word `look` stands 278, 0 and 2 times in the day-2 texts after the day with the looks and 0, 0, 0 after the control days, but the stream writes 0–9 newlines in 2000 own tokens, so the token appears inside running text («…the wool fiber has a distinctive, haphazard@lookThe@look@look…») and never completes the line that the layer answers (task 34).
- **With a layer that answers, the line form can run away instead of becoming an action.** 1200 own tokens after three example lines, three seeds: looks 0, 2 and 28 with the layer on against 0, 5 and 3 with it off; on the seed with 28, 14 are real pages (`Split`, `Collar`, `counter`, `Mabon`, `Docker`) and the rest invented words (`Argubia`, `Beotunguimje`, `Pobyak`), each answer being 1500 characters of page text that invites the next line of the same form (task 34).
- **The answering layer itself works as built.** Every well-formed line the stream wrote was answered — from the 340 pages of the experiment's data, from the site when the title was not there, and with `no such page` when neither had it — in the small check and in every run (task 34; this is a fact about the layer, not about the being).

## 6. Hypotheses (not tested)

- The architecture of section 4 as a whole.
- One measure (surprise) and one question ("did what follows become less surprising") are enough to select input,
  to fix thoughts, to build trust in sources and to choose the best night.
- The stream degrades as working memory fills; this is what sets the length of a "day". (Not so on Gemma: it degrades after 2–14 thousand own tokens with a third of the memory used, task 3.)
- A continuous, appended context gives a more coherent stream than a window of the last entries.
- Training on the raw stream does not produce false memories the way cards do. (Not supported by tasks 31 and 39: a word of the lived day wins sentences about days never lived in 0.72–0.73 after the diary night against 0.84–0.85 after the cards and 0.23–0.27 with no night.)
- Its own retellings during sleep hold the old without storing it.
- Fixing thoughts by usefulness removes ruts and shifts interest to what can be understood.
- Continuing progress on the new separates what is worthwhile from noise and from what is already known (the first sign is E6).
- Trust in a source arises by itself when training on the stream.
- One's own is predicted better than what arrives; this is what makes it one's own.
- An inner sense can be grown (the first attempt, experiment C, gave a reflex).
- Night selection of variants gives development.
- Understanding without bodily stakes is enough for it to develop concerns and goals of its own.
- What was lived can be transplanted into another base model.
- A segment of the day can be stored in its own small adapter and transferred into the shared one by recall, without loss compared with replaying the text (4.7; task 22).
- A step toward the original model during a free run from an empty start blurs the ruts and keeps "I don't know", without erasing what was lived (4.7; task 10).
- A spring to the slow copy holds what has settled better than decay does (4.7; task 9).
- Deviation from the habitual for a channel selects input better than raw surprise (4.5; task 5).
