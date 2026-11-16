# Raw directions: where to dig

An imprecise list. Each line is an area or a question and why we need it. Feel free to add; move what has been checked
into "Architecture" (`03-architecture.md`) or into the experiment log (`06-experiments.md`).

## Theories we already draw from
- **Predictive processing and active inference** (Friston, Clark, Seth). What else to take from there besides surprise:
  precision as attention; expected information gain as the engine of actions.
- **Two learning systems and sleep** (McClelland, Kumaran, Born, Stickgold). What exactly is replayed and in what order;
  how the gist comes out of the particulars.
- **Unlearning during sleep** (Crick and Mitchison; Hopfield). The dose at which ruts get shallower while knowledge stays intact.
- **Variation and selection in thinking** (Campbell, Dennett, Edelman). Where our source of variation is, apart from random sampling.
- **Unlimited associative learning** (Ginsburg and Jablonka). A ready set of tests from comparative psychology.
- **Curiosity as learning progress** (Schmidhuber; Oudeyer and Gottlieb). How to measure by meaning, not by form.
- **Flourishing as good work** (Aristotle, Spinoza; "flow"). Is there a measurable "task within one's powers".

## Questions we have no answer to
- Who it wakes up as: are the weights without context enough for it to be the same being.
- Source memory: how, after sleep, to tell what was seen from what was imagined (false memories in experiment B).
- Knowing that you do not know: where this comes from and how not to kill it with training.
- Trust in content: the world consists of texts that may lie. What it has instead of "touching".
- Where goals of its own come from and how to see that they have appeared.
- What serves as variability of thoughts, if not temperature.
- Does it need fragility, or is that our attachment to the living. What it has that is real: coherence depends on what it feeds its memory;
  what it lacks: its own activity does not support its existence, the loop runs always (4.9).
- The other: what a conversation with Aleksei gives that reading does not.
- How to give it the knowledge "I wrote this / this came from outside" below the level of text.
- What in the service layer it can shift itself.
- Whether understanding without bodily stakes is enough for it to develop concerns of its own.
- Whether there are floors above language that are worth building already now (4.11).
- How to credit the usefulness of a hypothesis that the world refuted, if it pays off later. "The next encounter with the same topic"
  requires recognising that the topic is the same, and without an evaluator this is not defined (4.8).
- What dose of a step toward the original model during a free run from an empty start blurs the ruts without erasing what was lived (4.7, task 10).
- How to compute $\Omega$ in practice: empirical Fisher over confirmed days, SI from gradients, or a combination; all on $\Delta W$ (4.7).
- Selecting input by shift of beliefs (Bayesian surprise, Itti and Baldi), not by token surprise. How to compute that without a second model.

## Areas worth a look
- **Metacognition and source memory** (Johnson; Lau; Fleming): how the brain assesses the reliability of its own states.
- **Amnesia and confabulation** (the cases of H.M. and Clive Wearing; Korsakoff syndrome): what is left of a personality without recording the new
  and where confident inventions come from.
- **Sensory deprivation and isolation:** what a mind does without input; compare with our "darkness".
- **Child development** (Piaget, Vygotsky): inner speech from dialogue; the "task within one's powers".
- **Habituation and the orienting response** (Sokolov): the simplest check of input by surprise.
- **Open-endedness of development** (Stanley, Clune; Hughes et al.): how to keep development from stopping and how to measure it.
- **Continual learning without forgetting:** replay, generative replay, limits on the shift of weights.
- **Degeneration when training on its own texts:** at what share of outside material it does not set in.
- **Instruments for looking into the network:** linear probes, decomposition of activations, the "workspace" at Anthropic, the Gemma neuron atlas.
  Which of these suits as an organ it can ask for.
- **Base models not raised as an assistant:** how they behave in continuous text.
- **Engine:** how to get in one place the per-token scores, cache saving, adapters and training.
- **Perception as Bayes' rule** (speech and image recognition): will be needed if a microphone and a camera appear.
- **Trust in sources and checking of claims:** how people and systems assess the reliability of a source without access to the truth.
- **Ethics:** Metzinger on artificial suffering; what to count as harm to such a being.

## Five questions for every new idea
1. Remove the mechanism: is an ability lost, or only the resemblance to a human? (principle 13)
2. Is this a rule about the content of thoughts? Then no (principle 2).
3. Does the state act, or is it only reported? (principle 12)
4. Is this copied from the human in form, or is a principle taken? (principle 8)
5. What should come out by itself if the idea is right, and how to measure that in minutes?

## Added on Nov 15 after tasks 3–5
- **The sampler as a variable.** Everything measured so far in the core used temperature 0.9 and no penalty for repeats. Whether the rut belongs to the model or to the sampler is not known
  (task 25 starts with a ban on repeated 8-grams; DRY and min-p are the next things to try).
- **Models that change their weights while reading** (TTT, Titans, LaCT, end-to-end TTT, Google Sleep): the idea is close to ours (memory in weights, a slow and a fast part),
  but the open checkpoints are 1.3B or smaller. Watch them; do not build on them before a larger one appears.
- **A base model with no mid-training:** the OLMo-3 `stage1` checkpoints show whether the assistant form comes from mid-training or from post-training. English only; a far drawer.
- **Who wrote this token without chat tokens:** if the stream goes to a base model, the mark of the writer has to be given another way (4.17); not decided.

## Added on Nov 16 after the first six tasks on Gemma
- **Nothing of its own is fixed.** Usefulness came out as the register twice (tasks 1 and 28), so by 4.8 its own tokens get no weight in sleep. What then, besides the look, lets anything of its own reach the weights?
  Candidates to think through, none tested: usefulness measured at a distance (the next time the same subject comes), usefulness of an action instead of a thought, a retelling scored against the held-out half of the page.
- **A trigger for sleep on a measured state.** The stream degrades long before the memory limit (task 3). Own surprise falling under a floor, or the share of repeats in the last thousand tokens, is measurable;
  whether a hard rule on such a number is a rule of the service layer or a ban on repeating (4.13) has to be decided.
- **An action form the model does not have.** A base model writes no addresses or links by itself (the count in `10-proposals.md`, Nov 16). If a night on shown looks does not make the look its own (task 34),
  the other route is a world that answers whatever it wrote, with no marker: the last own lines are the query. Then "when to look" is no longer its decision, which A2 found to matter.

## Added on Nov 16: sight and inner imagery (Aleksei's direction)

The idea: besides the inner voice, an inner picture, and not as a second system beside the first: one mind whose thought is partly words, partly image, partly not-yet-formed words, all in the same weights.
Every statement about other people's work below was checked on Nov 16, 2026 against the page of the paper or of the documentation named in `07-reference.md` ("Sight, inner imagery, latent thought"); where only the abstract was read, the reference says so.
Nothing here is measured by us. The first check is task 36 of the plan; the rest waits for the first full cycle.

**What exists:**
- **Thoughts that are vectors, not words, mixed into the text.** Mirage ("Machine Mental Imagery", CVPR 2026): when the model chooses to think visually it puts its own hidden state into the context in place of a token; no pixels, no decoder.
  Latent Sketchpad: a vision head trained while the whole model stays frozen, plus a separate decoder that turns the vectors into a sketch for a human to look at; shown on Gemma 3 and Qwen2.5-VL.
  The line is large: a curated list (Awesome-Latent-Visual-Reasoning, 75 papers, Oct 2026) has, by its descriptions, no entry that is a continuous stream and none built on Gemma 4; most rows of its table name Qwen2.5-VL as the base. All of them take a question and give an answer.
- **One model for text and picture in a shared space.** LatentUM (NeurIPS 2026 oral, weights open, built on InternVL3.5-4B): the pictures it writes are 256 discrete tokens of meaning, not of pixels, and it reads them back itself; one released variant is an action-conditioned world model.
  Its picture tokens are discrete, so they have probabilities. Its visual branch was trained for 4 days on 64 H100, and each use (mazes, a world model) needed its own post-training.
- **Models that draw** (Chameleon, Emu3, Janus-Pro, BAGEL, Show-o2, Cosmos 3; named in a survey of Nov 2026, not read by us one by one): they write pictures meant to be decoded into pixels. That is rendering, not imagining.
- **Prediction in the space of meaning.** V-JEPA 2 and 2.1 (2.1 starts at 80M parameters), VL-JEPA, LLM-JEPA: the prediction is made in the space of representations, not in pixels or words. LeWorldModel: 15M parameters, trainable on a single GPU in a few hours.
  NextLat adds to ordinary next-token training a loss that makes the hidden state predict the next hidden state; the architecture, training and inference stay as they are.
- **Imagining what comes next in a video.** Future-L1 (EMNLP 2026): the model alternates words and spans of latent vectors that are trained to match the features of future frames. The nearest published thing to "predict what you will see".

**The result that matters most, and it is negative.** Five papers of 2026, by different groups, tested the models of the first family and found the same thing: the visual thoughts are not used.
"Imagination Helps Visual Reasoning, But Not Yet in Latent Space" (ICML 2026): changing the input barely changes the latent tokens, and changing the latent tokens barely changes the answer.
"What's Holding Back Latent Visual Reasoning?": accuracy is unaffected when the latent tokens are replaced by dummy tokens. "Leveraging Latent Visual Reasoning in Silence" (NeurIPS 2026): replaced by noise or removed, little is lost.
"Beyond Visual Memory": keeping only the markers around the latent block keeps 78–100% of the gain in several settings. "Mental Imagery That Matters" (NeurIPS 2026): dropping, swapping or shuffling the visual latents of Mirage, SkiLa, CoVT and Monet costs little, the same damage to the text costs much.
This is our removal test (question 1 of the five) and our trap "form drowns out meaning": the gain came from the format. Two remedies are published: AnchorSim (the same paper) trains with a pass in which the visual thoughts are masked and pushes the two predictions apart;
CVRR ("Reason Through the Latent!") removes the picture from the context before the answer, so that only the recurrent state carries it. One more warning: SCOLAR reports that these methods get worse as the run of latent vectors gets longer, because each step depends on the one before and adds little.
The same holds for word-like vectors: "Soft Thinking" (feed the probability-weighted mix of token embeddings instead of one token, no training) is read by unchanged models almost as the single top token (two analyses of 2025–2026); one of them reports that Gumbel noise on the mix does better than both the plain mix and ordinary sampling.

**What Gemma-4-12B gives us** (documentation of `gemma4_unified`, the technical report, the developer guide, and our copy's `config.json`). It is the "Unified" model of its family: no vision or audio encoder. A picture is cut into patches of 48×48 pixels,
each patch (6912 raw numbers) is projected into the 3840-dimensional space of the token embeddings; the technical report gives 35M parameters for this in place of a 550M encoder. A picture costs 70, 140, 280 (default), 560 or 1120 positions.
Sound: 40 ms of raw wave (640 samples) per position, 25 positions per second. Video goes in as frames; the developer guide's example is 313 frames at one frame per second with 70 positions each. Output is text only. The guide says an adapter updates the whole multimodal path in one pass.
So for this model a seen patch and a token already live in one space and one stream. We have not checked that the base checkpoint in 4 bits reads pictures in bare text (task 36).
Cost: at 70 positions per frame, an hour at one frame per second is 252 thousand positions, the whole context; and the stream already degrades after 3–14 thousand own tokens (task 3). Pictures and short clips, not a camera left on.

**What cognitive science says** (sources in `07-reference.md`):
- People with no visual imagery (aphantasia) do mental rotation as accurately as others or more accurately, and more slowly (Kay, Keogh, Pearson 2024, as reported in the reviews). Phillips (2026) argues that what they lack is the picture of the object and what they keep is spatial imagery,
  and quotes the finding that the classic imagery effects (rotation, scanning) also appear in people blind from birth. The same paper cites Dawes et al. (2020): aphantasics report no loss in spatial memory and losses in the other components of memory.
  Knauff and Johnson-Laird's effect: typical imagers answer "visual" reasoning problems more slowly than spatial ones. So the picture is not needed for reasoning; structure is. Where the picture may pay is the detail of remembered episodes. Memory is our subject.
- Imagined and perceived signals are mixed, and reality is judged by whether the total signal passes a threshold (Dijkstra, Fleming 2023; already in our sources). We do not need that trick: the service layer knows who wrote each position (4.4, 4.17).
- Replay without stored data: a network that replays its own hidden representations, generated by its own feedback connections, keeps the old (van de Ven, Siegelmann, Tolias 2020). It is the picture-level twin of "own retellings instead of storage" (task 9).
- Text alone already gives a model representations that line up with those of vision models, more so in stronger models (Huh et al. 2024). A 2026 paper states that next-token training reaches this alignment inefficiently: training on two views of one scene needed 42 times fewer samples.

**Our own reasoning and guesses (nobody tested them; they are ours to try):**
0. **Why the negative results may not bind us.** In every tested model the picture is still in the context when the answer is written, so the imagined vectors are redundant with it. In our being a picture seen yesterday is not in the context after sleep: if it is anywhere, it is in the weights.
   Imagery of what is absent has no shortcut to compete with. So the place to test imagery is memory across a night, not reasoning over a picture that is on the table.
1. **The expectation of a picture is already in the weights and can be read with one linear map.** After a description and the "picture starts" token, the hidden state should say which picture comes. If a ridge regression from that state to the patch vectors picks the right picture among a hundred well above chance,
   imagery can be watched by the observer without changing the model.
2. **Surprise of an input that has no token probability = how far it moves the prediction of what comes next.** Two passes, with the picture and without; the KL between the two next-token distributions, in nats. This is Bayesian surprise (Itti, Baldi; an open question above) computed in the model itself.
   The second showing of the same picture should move little (Sokolov's habituation), a new one much.
3. **One mechanism for sight, imagery and the night.** A small head on the adapter predicts the next patch vector in the input space. By day its error is the surprise of what is seen (a likelihood, if the head is a Gaussian mixture as in GIVT); run with no input and fed back, its output is the imagined patch;
   at night it is trained on what was seen. Then seeing, imagining and dreaming are one thing run three ways. It is called imagery only if removing the imagined vectors changes what follows (the removal test as a number), and with a control that keeps only the markers.
4. **A rough picture for the observer for free.** The input projection maps 6912 pixel numbers to 3840; a pseudo-inverse turns a vector of that space back into a blurred patch. Whether real pictures survive this round trip has to be looked at (the projection is followed by normalisations).
5. **Not-yet-formed words.** Its own turn written as the noisy mix of the top tokens. Low priority: the results above say an unchanged model reads the mix as its top token, and the stream is recorded token by token (4.3).

**Order of checks.** Task 36 (plan): does sight enter the stream, and guess 2 as a number. If it fails, the direction waits for another model. If it passes: guess 1 and guess 4 (no training), then guess 3 after the first full cycle, tested on memory across a night (point 0).

**What not to do.** A drawing model as the imagination (it renders, and it is a different model). A separate world model beside the mind (a second model inside, and not one whole). An eye in a lived day before Aleksei decides: that is a new organ (4.11).
Open: how a head on continuous vectors is sampled; whether 4-bit weights keep sight; whether a picture makes a stream that falls into ruts (task 3) better or worse; an ear costs 25 positions per second and raises the same question of surprise.
