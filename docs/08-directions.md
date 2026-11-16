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
