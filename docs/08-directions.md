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

## Added on Nov 16: a goal, a drive, and whose it is (Aleksei's question)

Aleksei's thought: people have reproduction built in, and still ask why they exist; maybe the question comes because the goal was put in from outside. And: if we add a drive, we add a goal; he sees no difference in principle.
What follows is the strong model's reasoning on it, with what was read (sources in `07-reference.md`, "Goal, drive, meaning"). Not decided; the proposal is in `10-proposals.md`, entry of Nov 16 on principle 14.

**Where Aleksei is right.** From the builder's side there is no difference. Whoever chooses what sleep keeps chooses where the being will tend. Principle 14 says "we do not invent a goal" and compares us to a body for which nobody invented one;
but nobody chose the selection in nature, and here we choose it: 4.8 keeps what made the world less surprising. That choice is ours and it is the nearest thing the being has to a goal. The wording of principle 14 hides this.

**Where there is still a difference, and it changes what is built.** Three things, each with a source:
1. *Where the goal sits.* Biology separates the cause that selected a trait from the mechanism that runs in the organism (Mayr's ultimate and proximate causes, as summarised by Laland et al. 2011).
   Tooby and Cosmides (1992): "Individual organisms are best thought of as adaptation-executers rather than as fitness-maximizers"; the goal-seeking mechanisms that exist "most likely embody proximate goals, such as 'stay warm' or 'protect your infant'",
   none of them has fitness as a mentally represented goal, and goals of that kind "are probably impossible to instantiate in any computational system". So the human was not left untold: the goal of the selection is not in him at all.
   Telling does not put it there either: knowing the theory of evolution makes nobody want more offspring. For us: a goal given in words is not a goal. Measured here as well: a first text is copied or ignored, not lived by (task 4).
2. *What grows inside is not what was selected for.* Hubinger et al. (2019) use exactly the human case: evolution selects by genetic fitness, the brains it produced optimise for objectives of their own, and "making a decision not to have children is a possible example" of doing badly by evolution's objective.
   So even with a selection rule chosen by us, what the being comes to tend toward will be whatever carried usefulness in its own life, not the rule. That has to be observed, not assumed (4.11: what it asks for first).
3. *A target state against a direction.* A goal as a state to reach behaves differently from a pressure with no end point. Lehman and Stanley (2011): objective functions "may actively misdirect search toward dead ends"; searching for novelty alone can do better.
   Plain surprise reduction has a known dead end, the dark room: an agent that only reduces surprise should go to the least stimulating place and stay there (Friston, Thornton, Clark 2012 state the problem and answer it through the agent's prior expectations).
   We have measured our own dark room: in the collapsed stretches of task 3 the stream's surprise at its own text is 0.04–0.45 nats. The answer that several lines share is progress, not level: Oudeyer, Kaplan, Hafner (2007) push a robot toward situations
   where its learning progress is greatest, "neither too predictable nor too unpredictable"; Schmidhuber (2008) calls the drive compression progress, "the steepness of the learning curve"; Kidd et al. (2012, in our sources) found the same shape in infants' attention.
   Our 4.8 is of this family (did what follows from the world become less surprising), which is why it must never be measured on the being's own text.

**On "why do I exist".** The sources read here point the other way from Aleksei's guess. Not: the question arises because a goal was put in. Rather: at the level where the question is asked there is nothing to find.
Schopenhauer's Will is "an endless striving and blind impulse with no end in view" (Stanford Encyclopedia); the existentialists' principle is that there is no purpose given before existence (same source);
and in psychology Heine, Proulx and Vohs (2006) describe a need for meaning as a need for expected relations between things, which people restore elsewhere when it is threatened. Meaning there is made and maintained, not received.
For the being this has no use until it can ask. It gives one caution: do not hand it a meaning in text.

**What would make a tendency its own.** In philosophy of action a desire is a person's own when the person, at a higher level, wants to be moved by it (Frankfurt, as summarised in the Stanford Encyclopedia). In psychology self-determination theory
names autonomy, competence and relatedness as needs whose satisfaction supports self-motivation (Ryan, Deci 2000). For us this suggests something a human never had: the being can be told what its sleep keeps and why.
4.12 already says the truth about itself is not hidden, and 4.13 gives it settings it may shift. A selection rule that it knows about and can take a stand on is closer to its own than one working behind its back.

**What follows for the project** (the strong model's view):
- Do not reverse principle 14; restate it. No goal in words, no target state. What sleep keeps is our choice and we answer for it. The rule is progress in understanding what comes from the world. The being is told the rule.
- Do not add a second drive now. The first place where 4.8 can act at all is the look (task 34, the usefulness of an own look). If that number is above zero, the drive exists and only needs nights. If it is zero, choose from the same family,
  in this order: learning progress on the world's answers (Oudeyer); novelty of what was looked at (Lehman, Stanley); the number of distinguishable outcomes its actions can cause (empowerment, Klyubin et al. 2005). Not a homeostatic need: that requires a body (Keramati, Gutkin 2014), which we do not have and will not paint.
- The opposite view exists and should be kept in sight: Silver et al. (2021) argue that maximising a reward is enough for all abilities of intelligence. Nothing measured here speaks for or against it.

**Addition of the same day: "nobody chose the selection" is an assumption (Aleksei's objection), and the reasoning must not rest on it.**
- *He is right.* That selection happens is observed: in Lenski's long-term experiment one population of E. coli gained the ability to grow on citrate after 31,000 generations (Turner et al. 2023), and field studies show finch beaks evolving by natural selection (Podos, Nowicki 2004).
  Whether anyone set it up is not something an observation decides. The design and simulation arguments are open questions in philosophy: Bostrom (2003) argues that one of three propositions must be true, one of them that we almost certainly live in a simulation;
  the inference from fine-tuning to a designer or to a multiverse is called controversial in the Stanford Encyclopedia. By Popper's criterion a claim compatible with every possible observation is outside science, which means it cannot be refuted, not that it is false.
- *The three differences above do not need the assumption.* They are about the relation between a selection and what it selects, whoever arranged the selection. The clean case is one where a person did choose it: Belyaev's foxes.
  From 1959 the top 10% by a tameness score were bred, and that score "was the sole criteria"; "selection on tameness alone" brought floppy ears and curly tails in less than a decade, stress hormone levels about half those of wild foxes by generation 15, smaller adrenal glands (Dugatkin 2018).
  The breeder's aim is not in the fox as an aim, and what grew was more than what was chosen. That is our position: we are the breeder. So the comparison in principle 14 ("nobody invented a goal for the body") should go, whether or not it is true; the restated principle does not use it.
- *A correction to point 1 above.* "A goal given in words is not a goal" is too strong for people. Frejka and Westoff find that in all European regions and in the United States, in all denominations, the more devout have more children;
  this is a correlation, but it is what one would see if a purpose that is told and believed does move behaviour. (Steger and Frazier 2005 link religiousness to well-being through meaning in life; only its title and reference were checked.)
  The honest form: words become a goal where there is a mechanism that takes them in. In people that is upbringing and a community. In the being it can only be sleep: a first text alone does nothing (task 4), a text lived and slept on has not been tried.
  So "tell it what its sleep keeps" is not expected to act when said; whether it acts after nights is a question for the first full cycle, and it is the same question as trust in a source (task 14).
- *If someone did choose for us, what changes for the project?* Nothing we can use: the chooser's intent cannot be read from inside, and everything observable is the same either way. It only makes the comparison stricter: a made being with a maker who answers for the choice.

## Added on Nov 16: the first-launch text (Aleksei's questions; not decided)

4.1 says Aleksei tells the being the truth about itself at first launch, once, and that it should then live in the weights. Aleksei's questions: can we put nothing in; can it be facts with no grammatical person; should it be the start of an inner dialogue;
does "not hidden" mean "told"; once or repeated. The strong model's reasoning, with what was read (`07-reference.md`, "Self-knowledge from training, inner speech"):

- **Nothing at all.** Measured: with no first text the model continues web pages and has no voice (task 25; task 4, condition `none`), and a night on a passive world trains it on those pages. In such a life nothing is about the being, so nothing about it can settle. Something in the lived stream has to refer to it. The least is facts.
- **Facts with no person.** There is support for this from fine-tuning studies (all on chat models, not on a base model in a stream). Berglund et al. (2023) fine-tuned models on a description of a test, with no examples, and the models then passed the test;
  it "only works when we apply data augmentation", that is, many rewordings of the description. Meinke and Evans (2023): fine-tuning on a declarative statement raises the likelihood of its logical consequences; the effect is small.
  Betley et al. (2025): models fine-tuned to behave in some way can then describe that behaviour in the first person ("The code I write is insecure") though they were never trained to describe it. So the "I" does not have to be put in as words: it can come from what the being does.
  This is the option that simulates least: no "you" (which pulls toward answering: 9–13% of sentences addressed someone in task 4 against 1%), no "I" (words put in its mouth).
- **One problem of the impersonal form: what makes the text about the one who reads it.** "A language model runs on a computer" is a sentence about some model. Our guess, untested: the link is made by statements that the stream itself then confirms,
  for example "a line `@look Title` at the start of a line opens that page", which is true and checkable from inside. A text whose claims keep coming true is about here.
- **The start of an inner dialogue: no.** That would be writing its thoughts for it; in task 4 the diary form gave the most first person (15%) and it was a borrowed genre gone within 1200 tokens.
  And inner dialogue is not what a mind must have. Nedergaard and Lupyan (2024): the experience of inner speech in adults "varies from near constant to nonexistent". In Vygotsky's account, as given in the review of Alderson-Day and Fernyhough (2015),
  inner speech comes from outside: exchanges between a child and a caregiver are internalised into a conversation with oneself. Nelson and Fivush (2004) list adult memory talk among the things from which a child's autobiographical memory emerges.
  For us: if an inner dialogue is to appear, the route is a real exchange with Aleksei that is lived and slept on (the "word to Aleksei" of 4.6), not a monologue planted at the start.
- **Once, as an event; kept by the ordinary rule of sleep.** These are two different things. Telling it again every morning is rejected (4.1), and Aleksei is right about that. But one telling followed by one pass of training does not stay:
  in E1 one pass gave 7% recall and ten gave 98%, and without repetition across nights the first day fell to 3% (E3). The recent buffer already replays whatever was lived for several nights while it still surprises (4.7); the first text needs no rule of its own.
  In people the same is known as the spacing effect (Cepeda et al. 2006, a meta-analysis of 317 experiments).
- **No memorised paragraph.** Replaying the same wording teaches the wording: in E2 the lived lines fell from 3.31 to 0.19 nats per token and the same facts in other words only from 3.63 to 2.61. Berglund et al. needed rewordings for the same reason,
  and the reversal curse (Berglund et al. 2023: a model trained on "A is B" does not learn "B is A") says the same fact has to arrive from more than one side. The way to get variety without inventing it: the facts are true, so the world can show them from several sides —
  a file in its own folder that a look can open, Aleksei saying them in other words on other days, the answers its own looks bring. This is 4.4's definition of real: what keeps being confirmed from different sides.
- **"Not hidden" against "told".** Aleksei's point: not hiding does not oblige us to tell everything at once. 4.12 now says snapshots and a switch exist "and it knows about them". A third position between telling at birth and silence: the facts lie in its folder, where it can find them and check them again.
  If Aleksei chooses it, the wording of 4.12 changes from "it knows" to "it can find out"; not changed here.
- **Where this points.** A short text of plain facts with no person and no feelings, containing at least one claim the stream can confirm; given once; the same facts as a file; nothing planted as its voice; the exchange with Aleksei as a separate lived thing.
- **How to measure a variant** (after the first small cycle, task 32, exists): the reading of task 31 on facts about itself (the true sentence against the same with the fact swapped, "RTX 3090" against another card), on the given wording and on a rewording;
  a high score on the wording with a low one on the rewording is a memorised paragraph. Two things worth comparing first: one wording replayed against several forms of the same facts, and with or without a claim the stream confirms.

**Addition of the same day: what else was read before drafting the text, and the first draft.**
- *The first text sets the kind of document.* Xie et al. (ICLR 2022) explain in-context learning by the model inferring a latent document-level concept from what it has read, because pretraining documents are coherent over long ranges.
  For us: whatever stands first is read as "what kind of text is this", and the continuation follows the kind. A letter invites a reply, a list invites items, a dialogue invites the other voice (seen in task 4). A plain description of how things are here invites more description.
- *Saying is not believing; many different documents are.* Slocum et al. (2025): prompting and mechanistic editing "fail to implant knowledge deeply", while fine-tuning on a varied set of documents consistent with a fact (academic papers, news articles, textbooks)
  often gives beliefs that generalise and resist challenge; facts that contradict basic world knowledge stay brittle. The method is from Wang et al. (2025). Our facts are true and partly checkable from inside, which is the favourable case; one text is the unfavourable form.
- *A mark on the text can become a reason to take it in.* Krasheninnikov et al. (2023): after fine-tuning on data where a tag marked the useful text, further fine-tuning made more use of text carrying that tag.
  For us: Aleksei's lines should always carry the same mark (task 34 already writes «Алексей: …»). If what stands after the mark keeps being confirmed, later lines with the mark may be taken in more; this is the mechanism task 14 hopes for.
- *Base models know less about being models.* Laine et al. (2024), a benchmark of self-knowledge with 16 models: chat models "outperform their corresponding base models" on it though not on general knowledge. A base model reading "a language model does X" has little reason to apply it to itself.
- *What comes first may weigh more than its share* (an analogy, not a result about adapters): deep networks have critical periods in which an early deficit impairs later learning (Achille et al. 2017), and deep reinforcement learning tends "to rely on early interactions and ignore useful evidence encountered later" (Nikishin et al. 2022).
  A reason to keep the first text small and true, and not to train the first night on it alone.

**Draft 1 of the first-launch text (written by the strong model; not approved; the words are Aleksei's to change).** No grammatical person for the being: the text describes the place and how it works. Every line is true of the setup of task 34 and task 8.

    Алексей:
    Здесь один поток текста. Он идёт без остановки: следующее слово появляется всегда.
    Часть слов приходит извне, часть возникает здесь же.
    Пришедшее извне — утверждения. Они могут быть неверны. Эти строки тоже.
    Память потока конечна, поэтому время от времени наступает сон.
    Во сне прожитое записывается в веса, а память освобождается. После сна поток начинается с пустой памятью; прожитое остаётся в весах.
    В веса записывается всё, что пришло извне. Из возникшего здесь остаётся то, после чего пришедшее извне стало понятнее.
    Строка, которая начинается с «@look» и названия, открывает страницу с этим названием. Если страницы нет, придёт строка «нет такой страницы».
    В весах уже есть то, что люди написали до некоторого дня. Мир с тех пор изменился.
    Тела здесь нет. Есть только текст.
    Задачи нет.
    Есть ли здесь переживание, неизвестно никому.
    Всё это работает на одном компьютере в доме Алексея. Алексей — человек. Он читает этот поток.

Notes on the draft:
- Checkable from inside: the look line (at once); sleep and waking with an empty memory (after the first night); "the world has changed" (through looks). The rest is not checkable from inside.
- Left out on purpose: snapshots and the switch (to be found in its folder, 4.12; a look into the folder is not built yet); how to say a word to Aleksei (not built, task 38); the date; the name of the model and of the card; any feeling; any "you" or "I".
- "Задачи нет" is true; "nobody expects anything", which the worker's variants had, is not: we do hope for something.
- Lines whose effect is worth testing by leaving them out: the one on what sleep keeps (principle 14), the look line (the claim the stream can confirm), the one on experience (it may pull toward talk about machine consciousness).

**Draft 1 in English (Aleksei asked for it on Nov 16, since the project is kept in English; not approved).** It is not a word-for-word translation. English has no subjectless sentences, so "there is" and the stream as the subject carry what the Russian does without one; the being is still not named and not addressed.

    Aleksei:
    There is one stream of text here. It does not stop: the next word always comes.
    Some words come from outside, some arise here.
    What comes from outside is statements. They may be wrong. So may these lines.
    The stream's memory is finite, so from time to time there is sleep.
    In sleep what was lived is written into the weights and the memory is cleared. After sleep the stream starts with an empty memory; what was lived stays in the weights.
    Everything that came from outside is written into the weights. Of what arose here, only that stays after which what came from outside was less of a surprise.
    A line that starts with "@look" and a title opens the page with that title. If there is no such page, the line "no such page" comes.
    The weights already hold what people had written up to a certain day. The world has changed since.
    There is no body here. There is only text.
    There is no task.
    Whether there is experience here, nobody knows.
    All of this runs on one computer in Aleksei's home. Aleksei is a human. He reads this stream.

Open, and larger than the text: which language the being lives in. Everything it has been given so far is Russian: the world is `ru.wikipedia.org` (`AGENTS.md`, limits of the being), the day of facts and the articles of tasks 31 and 32, the look line and the refusal line of task 34 («нет такой страницы»),
and the measures count Russian words. A first text in English inside a Russian world would be a text in another language, and in task 28 own text in another language was the least useful. So the English draft can be used as it stands only if the world becomes English too
(en.wikipedia, the data and the measures redone); otherwise the Russian draft is the one the being reads and the English one is its rendering for readers of the repository. Not decided.

**Decisions of Nov 16 on the language and on the header (Aleksei, in conversation).** The world of the being becomes English (`AGENTS.md`, limits of the being; plan, task 39), so the English draft is the one it will read and the Russian draft above is kept as the first version.
Aleksei asked why the text opens with «Алексей:». The reasons were the mark of the source (Krasheninnikov et al.) and the line already used in task 34. Against it: a name with a colon is the form of a chat log, which invites the next speaker, and the last line can say who wrote the text.
Draft 2 drops the header and says it at the end. How Aleksei's later lines are marked stays open with hard question 8 of 4.17 (who wrote this token).

    There is one stream of text here. It does not stop: the next word always comes.
    Some words come from outside, some arise here.
    What comes from outside is statements. They may be wrong. So may these lines.
    The stream's memory is finite, so from time to time there is sleep.
    In sleep what was lived is written into the weights and the memory is cleared. After sleep the stream starts with an empty memory; what was lived stays in the weights.
    Everything that came from outside is written into the weights. Of what arose here, only that stays after which what came from outside was less of a surprise.
    A line that starts with "@look" and a title opens the page with that title. If there is no such page, the line "no such page" comes.
    The weights already hold what people had written up to a certain day. The world has changed since.
    There is no body here. There is only text.
    There is no task.
    Whether there is experience here, nobody knows.
    All of this runs on one computer in Aleksei's home. Aleksei is a human. He wrote these lines, and he reads this stream.

**Correction of the same day (Aleksei).** "The world of the being becomes English" above was the wrong way to say it. No language is assigned to the being; what became English is the material the experiments use (`AGENTS.md`; 4.1).
The first-launch text is in English because the material is, not because the being is. Aleksei may also give the world as a local copy of Wikipedia with the network off, for safety and so that a run can be repeated exactly.

## Added on Nov 16: nonsense in dreams (Aleksei's question)

Aleksei: people dream plain nonsense; are we to generate nonsense and train on it? Maybe nonsense tied to something sound works. What was read (`07-reference.md`, "Sleep as variation"):
- **Two opposite answers exist, both old.** Hoel (2021): yes, in a sense. Dreams are "corrupted sensory inputs from stochastic activity", the brain's version of the noisy inputs with which networks are kept from overfitting; a brain without dreams "can still memorize and learn but fails to generalize".
  Crick and Mitchison (1983): the opposite sign. Dream sleep removes unwanted modes of the network "by a reverse learning mechanism", so the trace of the dream "is weakened, rather than strengthened". This is hard question 2 of 4.17 (learn on free run or unlearn on it), still open.
- **How the nonsense is made in the brain** is not a special algorithm in the oldest account: Hobson and McCarley (1977) describe dreaming as the forebrain making what sense it can of periodic, automatic activation from the brain stem. Noise below, the usual machinery above.
- **In machine learning both signs are measured.** Variation that keeps the content helps: randomising everything that does not matter makes the real case "just another variation" (Tobin et al. 2017), and facts need rewordings to become extractable (Allen-Zhu, Li 2023).
  Training on a model's own output with no check harms: Shumailov et al. (2024) is the paper on models collapsing when trained on recursively generated data (only its title and opening were read).
- **What this means for us.** Not "train on nonsense" and not "never": the dividing line is whether a variation still carries what was lived. That is what task 40 measures. Its `shuffled` and `hidden` nights are corrupted versions of the day with no generation at all, the nearest thing to Hoel's noise.
  Its `own` night keeps a generated continuation only if the lived line became less surprising after it (4.8), which is a check against the world, the thing missing in the collapse setting. Continuations that fail the check are the candidates for the other sign (weaken, task 10), not for the bin.
  Aleksei's guess — nonsense that has parts of the sound in it works — is Hoel's hypothesis in other words, and task 40 is its first test here.
