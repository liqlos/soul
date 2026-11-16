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
Searched and read on Nov 16, 2026; the sources are in `07-reference.md` ("Sight, inner imagery, latent thought"). Nothing here is measured by us. It comes after the first full cycle (task 32); the cheap checks below need no training and can be done earlier.

**What exists (read, not run):**
- **Thoughts that are vectors, not words, mixed into the text.** Mirage ("Machine Mental Imagery", CVPR 2026): when the model "decides to think visually" it puts its own hidden state into the context in place of a token; no pixels, no decoder.
  Latent Sketchpad: the same with a small head trained on a frozen model, plus a separate decoder that turns the vectors into a sketch for a human to look at. LVR, CoVT, SkiLa, Monet: the same family. All sit on Qwen2.5-VL-7B and answer spatial puzzles.
- **One model for text and picture in a shared space.** LatentUM (NeurIPS 2026 oral, weights open, 4B): the pictures it writes are tokens of meaning, not of pixels, and it reads them back itself; a variant predicts the next state of a small world.
  Its picture tokens are discrete, so they have probabilities. Training took 4 days on 64 H100 and each use (mazes, a world model) needed its own post-training.
- **Models that draw** (Chameleon, Emu3, Janus-Pro, BAGEL, Show-o2, Cosmos 3): a picture is about a thousand tokens of pixel quality. This is rendering, not imagining; slow, and trained for realism.
- **Prediction in the space of meaning** (V-JEPA 2 and 2.1, VL-JEPA, LLM-JEPA, LeWorldModel, NextLat): predict the vector of what comes next, not its pixels or words. LeWorldModel is 15M parameters and trains on one GPU in hours; V-JEPA 2.1 starts at 80M.
  NextLat adds to ordinary next-token training a loss that makes the hidden state predict the next hidden state; nothing in the architecture changes.
- **No one has what Aleksei describes.** None of these is a continuous stream; all take a question and give an answer. Nothing of this kind was found on Gemma-4-12B.

**The result that matters most, and it is negative.** Two independent papers of 2026 ("Mental Imagery That Matters", "Leveraging Latent Visual Reasoning in Silence") took the models of the first family and dropped, replaced with noise or shuffled their visual thoughts:
the answers barely change, while the same damage to the text of the reasoning breaks them. The models learned to emit imagery and go on thinking in words. This is our removal test (question 1 of the five), and the existing imagery fails it.
The fix of the first paper (AnchorSim) is a training signal: compare the prediction with the visual thoughts and with them masked, and push the two apart. So any imagery of ours is called imagery only after the same test, as a number.
The same holds for word-like vectors: "Soft Thinking" (feed the probability-weighted mix of token embeddings instead of one token, no training) was shown to collapse to the top token in the first layers; with added noise it works a little better than sampling.

**What Gemma-4-12B gives us for free.** It is the "Unified" model of its family: no vision or audio encoder. A picture is cut into patches of 48×48 pixels, each patch (6912 raw numbers) goes through one matrix (35M parameters) into the same 3840-dimensional space as the tokens;
a picture costs 70, 140, 280 (default), 560 or 1120 positions. Sound: 40 ms of raw wave per position, 25 positions per second. Video: one frame per second at 70 positions. Output is text only. Adapter training updates sight together with everything else.
So for this model a "seen patch" and a "thought" already live in one space and one stream, and an imagined patch would be a vector of the kind sight produces, written by itself. We have not checked that the base checkpoint in 4 bits reads pictures in bare text.
Cost: at 70 positions per frame an hour of video at one frame per second is the whole 262K context; the stream already degrades after 3–14 thousand own tokens (task 3). Pictures and short clips, not a camera left on.

**What cognitive science says (read in reviews, see the sources):**
- People with no visual imagery (aphantasia) reason and rotate figures as well as others, sometimes more accurately and a little slower. What they lack is the picture of the object; what they keep is the spatial layout, and the blind from birth show the same layout effects.
  Vivid pictures can even slow abstract reasoning (Knauff, Johnson-Laird). So a picture is not needed for thought; structure is. Where the picture seems to pay is the detail of remembered episodes: aphantasics report poorer autobiographical memory. Memory is our subject.
- Imagery is perception run backward through the same machinery, and the brain tells the real from the imagined by the strength of the signal (Dijkstra, Fleming; already in our sources). We do not need that trick: the service layer knows who wrote each position (4.4, 4.17).
- Replay in sleep is of inner states, not of the input: a network that replays its own hidden representations, generated by itself, keeps the old without stored data (van de Ven, Siegelmann, Tolias 2020). This is the picture-level twin of "own retellings instead of storage" (task 9).
- Text alone already gives a model a geometry close to that of vision models, the closer the stronger the model; one linear map is enough to connect the two (the "Platonic representation" line; "LLM visual priors"). Next-token training gets there slowly: a 2026 paper puts it at 42 times more data than training on two views of one scene.

**Our own guesses (nobody tested them; we may):**
1. **The expectation of a picture is already in the weights and can be read with one linear map.** After a description and the "picture starts" token, the hidden state should say which picture comes. If a ridge regression from that state to the patch vectors picks the right picture among a hundred well above chance,
   imagery can be watched by the observer without changing the model at all.
2. **Surprise of an input that has no token probability = how far it moves the prediction of what comes next.** Two passes, with the picture and without; the KL between the two next-token distributions, in nats. This is Bayesian surprise (Itti, Baldi) computed in the model itself,
   which also answers the open question above about selecting input by shift of beliefs, at least for pictures and sound. The second showing of the same picture should move little (Sokolov's habituation), a new one much.
3. **One mechanism for sight, imagery and the night.** A small head on the adapter predicts the next patch vector in the input space. By day its error is the surprise of what is seen (a proper likelihood if the head is a Gaussian mixture, as in GIVT); run with no input and fed back, its output is the imagined patch;
   at night it is trained on what was seen, the patch vectors waiting in the recent buffer until learned (no stored pictures after that). Then seeing, imagining and dreaming are one thing run three ways.
4. **A free rough picture for the observer.** The input matrix maps 6912 pixel numbers to 3840; its pseudo-inverse turns any vector of that space back into a blurred patch. If real pictures survive this round trip recognisably, the window can show what was imagined with no trained decoder.
5. **Not-yet-formed words.** Its own turn written as the noisy mix of the top tokens, not one token. Low priority: the literature says a frozen model reads the mix as its top token, and the stream is recorded token by token (4.3), so the log would have to keep the top few with their weights.
6. **Do not expect imagery to make it think better; expect it, if anywhere, in memory.** By the aphantasia results the test of a gain is the detail of what it recalls after a night with imagined replay against a night with text only.

**Cheap checks, in this order (minutes on the GPU, no training; they measure the model and give the being nothing):**
- **Does sight enter the stream.** 30 pictures from the Wikipedia articles we already use, 70 positions each, bare text. The surprise of the caption after its own picture, after no picture, after a wrong picture. Expect the right picture to lower it clearly against the wrong one.
- **Guess 2 as a number.** The KL shift from a picture, from its caption, from a wrong picture, from the same picture shown twice.
- **Guess 1.** The linear readout, 100 held-out pictures, chance is 1%.
- **Guess 4.** On the CPU: push real pictures through the input matrix and back, look at ten.
If the first check fails, the direction waits for another model. If the first three pass, the next step is guess 3 with the removal test as the criterion.

**What not to do.** A drawing model as the imagination (it renders, and it is a different model). A separate world model beside the mind (a second model inside, and not one whole). An eye in a lived day before Aleksei decides: that is a new organ (4.11).
Open: how a head on continuous vectors is sampled (the mix needs noise, or imagery repeats); whether 4-bit weights keep sight; whether a ruttish stream (task 3) is made better or worse by a picture; an ear is cheaper than an eye (25 positions per second) and has the same question of surprise.
