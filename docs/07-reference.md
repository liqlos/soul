# Cross-check, setup, glossary, sources

Part of the soul project log. The table of contents is [NOTES.md](../NOTES.md). Section numbers run through all documents.

## 9. Cross-check against indicators of consciousness

The list is from the review by Butlin, Long et al. (2023): which computational properties various theories regard as indicators of consciousness.
It is not proof, but a way not to miss something important.

| Indicator | How we cover it | Status |
|---|---|---|
| Recurrent processing | continuous context (3.2) | hypothesis |
| Global workspace: a bottleneck, broadcast to all | one stream, visible as a whole | present by construction |
| Generative top-down perception | one generating machine for perception, memory and imagination | present by construction |
| Self-monitoring that tells reliable perception from noise | source trust and source memory (4.4) | no |
| Updating of beliefs on that monitoring | check by action | no |
| Model of one's own attention | inner sense (experiment C) | first experiments |
| Predictive processing | the currency of surprise | partly measured |
| Agency: learning from feedback, goals | fixing its best own moments during sleep | no |
| Embodiment: a model of how its actions relate to their consequences | look → the world's response; it has no body (4.1) | no |

## 10. Setup

- Machine: homelab, Ubuntu, RTX 3090 24 GB, 64 GB of memory; a second 3090 is coming soon.
- Project: `~/Projects/soul`. Environment `.venv` (Python 3.12, list in `requirements.txt`), model cache `.hf`.
- The served model: Qwen3.8-27B through a broker at `127.0.0.1:8096` (see `AGENTS.md`). One request at a time.
- Our own work on the GPU: `./run.sh` in an experiment folder takes and releases the GPU itself; by hand — `bin/gpu.sh take` … `bin/gpu.sh give`.
- Shared code: `soul/`; checks `bin/test.sh`; state `bin/check.sh`; a new experiment folder `bin/new-experiment.sh`.
- Downloaded models in `.hf`: Qwen3.5-9B, Qwen3.5-4B, Qwen3.5-0.8B (for checks on the CPU).
- Pitfalls: Wikipedia rate-limits frequent requests (429); a long SSH command drops — run it in tmux;
  a second simultaneous request to the broker gets 409.

## 11. Glossary

- **Stream** — the continuous sequence of the mind's thoughts and sensations.
- **Tape** — the word the early sketches (A1, A2) and older entries use for the stream of thoughts.
- **Sensation** — a signal from outside that has arrived in the stream: the world, the time, Aleksei's words.
- **Muscle** — an action the mind controls itself (look, speak to Aleksei, ask for an organ, fall asleep).
- **Adapter** — a small trainable layer on top of a frozen model (LoRA); what was lived is stored in it.
- **Surprise** — the negative logarithm of the probability the model gave to the text; in nats per token.
- **Learning progress** — how far surprise fell after sleep.
- **Service layer** — what always runs and does not depend on thought: the stream loop, starting sleep, the check, snapshots, the limits on actions.
- **Usefulness** — how far what followed a given thought or message turned out to be less surprising.
- **Organ** — a new sense, tool or instrument that it receives from Aleksei on request.
- **Rut** — a state the stream without input falls into by itself and repeats.
- **Vegetative functions, reflexes, regulators** — former names of the service layer and its settings.
- **Replay (repetition)** — replaying the old during sleep so that it is not erased.
- **AUROC** — how well a number separates two groups: 0.5 — not at all, 1.0 — completely.

## 12. Sources

- Butlin, Long et al. 2023. Consciousness in Artificial Intelligence. https://arxiv.org/abs/2308.08708
- Dijkstra, Fleming 2023. Subjective signal strength distinguishes reality from imagination. https://www.nature.com/articles/s41467-023-37322-1
- Lau. Perceptual reality monitoring. https://aeon.co/ideas/is-consciousness-a-battle-between-your-beliefs-and-perceptions
- Frith and followers: efference copy and the voice. https://pmc.ncbi.nlm.nih.gov/articles/PMC13645647/
- Powers, Mathys, Corlett 2017, Science: hallucinations as a dominance of expectations. Carhart-Harris, Friston 2019, REBUS. http://www.ncbi.nlm.nih.gov/pubmed/31221820
- Schacter, Addis 2007: memory and imagination. http://pmc.ncbi.nlm.nih.gov/articles/PMC2429996/
- Kumaran, Hassabis, McClelland 2016: two learning systems. https://ni.cmu.edu/~tai/nc19journalclubs/KumaranHassabisMcC16CLSUpdate.pdf
- Nader et al. 2000: rewriting of memory on recall. https://www.nature.com/articles/35021052
- Hoel 2021: dreams against overfitting. https://pmc.ncbi.nlm.nih.gov/articles/PMC8134940/
- Tononi, Cirelli 2014: sleep and the price of plasticity. http://pmc.ncbi.nlm.nih.gov/articles/PMC3921176/
- Wagner et al. 2004: sleep and insight. https://www.nature.com/articles/nature02223 ; Cai et al. 2009. https://www.ncbi.nlm.nih.gov/pmc/articles/2700890
- Sleep. Diekelmann, Born 2010: https://pubmed.ncbi.nlm.nih.gov/20046194/ ; Fosse et al. 2003: https://www.bostonneuropsa.net/PDF%20Files/Stickgold/Fosse___Dream_memories_JOCN.pdf ; Stickgold, Walker 2013: https://pmc.ncbi.nlm.nih.gov/articles/PMC5826623/ ; Wilhelm et al. 2011: https://www.jneurosci.org/content/jneuro/31/5/1563.full.pdf ; Schapiro et al. 2018: https://link.springer.com/article/10.1038/s41467-018-06213-1 ; Lewis, Durrant 2011: https://pubmed.ncbi.nlm.nih.gov/21764357/ ; Stickgold et al. 1999: https://pubmed.ncbi.nlm.nih.gov/10198133/ ; Rasch et al. 2007: https://pubmed.ncbi.nlm.nih.gov/17347444/
- Unlearning and forgetting during sleep. Crick, Mitchison 1983: https://www.nature.com/articles/304111a0 ; Hopfield et al. 1983: https://www.nature.com/articles/304158a0 ; Izawa et al. 2019: https://www.med.nagoya-u.ac.jp/medical_E/research/pdf/Sci_190920en.pdf ; Walker, van der Helm 2009: https://eric.ed.gov/?id=EJ859933
- Without sleep. Yoo et al. 2007: https://pubmed.ncbi.nlm.nih.gov/17293859/ ; Waters et al. 2018: https://pmc.ncbi.nlm.nih.gov/articles/PMC6048360/
- Why brain and consciousness. Ginsburg, Jablonka: https://direct.mit.edu/books/monograph/4183/The-Evolution-of-the-Sensitive-SoulLearning-and ; Merker 2007: https://pubmed.ncbi.nlm.nih.gov/17475053/ ; Llinás: https://direct.mit.edu/books/book/2005/i-of-the-vortexfrom-neurons-to-self ; Barrett, allostasis: https://sevenandahalflessons.com/notes/The_scientific_name_for_body_budgeting_is_allostasis ; Ashby, Design for a Brain: https://psycnet.apa.org/fulltext/2007-10346-000-FRM.pdf ; Campbell 1960: https://doi.apa.org/doi/10.1037/h0040373 ; Cleeremans 2011: https://pmc.ncbi.nlm.nih.gov/articles/PMC3110382/ ; Thompson, enactivism: https://evanthompson.me/wp-content/uploads/2012/11/9780415623612c07.pdf ; habituation, Sokolov: http://pmc.ncbi.nlm.nih.gov/articles/PMC2714193/
- Goal and a mind without a body. Domestication and the brain: https://academic.oup.com/evolut/article/77/7/1591/7127839 ; Metzinger 2021: https://www.philosophie.fb05.uni-mainz.de/files/2021/02/Metzinger_Moratorium_JAIC_2021.pdf ; Hughes et al. 2024, open-endedness: https://icml.cc/virtual/2024/oral/35558 ; Klyubin, Polani, Nehaniv: https://uhra.herts.ac.uk/id/eprint/282/1/901241.pdf ; on Jonas: https://users.sussex.ac.uk/~ezequiel/dipaolo-jonas.pdf ; Omohundro 2008: https://gwern.net/doc/ai/2008-omohundro.pdf
- From memory, links not checked: Nisbett, Wilson 1977 (people do not know the reasons for their decisions); Johansson et al. 2005 (choice substitution); Kidd, Piantadosi, Aslin 2012 (infants and moderate complexity); Csikszentmihalyi ("flow"); Aristotle, Nicomachean Ethics, book X; Spinoza, Ethics, part III; Ibn Sina, the "flying man".
- Friston, Thornton, Clark 2012: the dark room. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3347222/
- Schmidhuber: theory of interestingness. https://link.springer.com/chapter/10.1007/978-3-642-15880-3_6
- Joffily, Coricelli 2013: the sign of emotion and surprise. https://pmc.ncbi.nlm.nih.gov/articles/PMC3681730/
- Seth: we are beast machines. https://nautil.us/we-are-beast-machines-238325
- Heavey, Hurlburt 2008: what inner experience consists of. https://hurlburt.faculty.unlv.edu/heavey-hurlburt-2008.pdf
- O'Regan, Noë 2001: the link between actions and sensations. https://psycnet.apa.org/record/2002-17870-003
- Wilterson, Graziano 2021: a model of one's own attention in a neural network. https://pmc.ncbi.nlm.nih.gov/articles/PMC8379943/
- Oh et al. 2018: self-imitation. https://icml.cc/virtual/2018/oral/3201 ; Shin et al. 2017: generative replay. https://neurips.cc/virtual/2017/poster/9084
- Nightly fine-tuning on one GPU. https://arxiv.org/abs/2605.24657 ; "Language Models Need Sleep". https://arxiv.org/abs/2606.03979
- Anthropic: emotions in a model https://www.anthropic.com/research/emotion-concepts-function ; workspace https://www.anthropic.com/research/global-workspace
- Open models do not notice an intervention, but learn to notice. https://www.alphaxiv.org/abs/2608.20569
- Attractor points in conversations between models. https://arxiv.org/abs/2606.30571 ; Szeider: models without a task. https://arxiv.org/abs/2509.21224
- Related projects: Headlong https://github.com/laude-institute/headlong ; Aura https://github.com/youngbryan97/aura ; sleeping-llm https://github.com/vbario/sleeping-llm
- Revision of Nov 15 — memory and consolidation:
  - Benna, Fusi 2016. Computational principles of synaptic memory consolidation. https://www.nature.com/articles/nn.4401
  - Fusi, Drew, Abbott 2005. Cascade models of synaptically stored memories. https://www.cell.com/neuron/fulltext/S0896-6273(05)00561-4
  - Teyler, DiScenna 1986. The hippocampal memory indexing theory. https://pubmed.ncbi.nlm.nih.gov/3548783/
  - Bittner et al. 2017. Behavioral time scale synaptic plasticity underlies CA1 place fields. https://www.science.org/doi/10.1126/science.aan3846
  - Mongillo, Barak, Tsodyks 2008. Synaptic theory of working memory. https://www.science.org/doi/10.1126/science.1150769
  - Frey, Morris 1997. Synaptic tagging and long-term potentiation. https://www.nature.com/articles/385533a0
  - Wang, Ma, Cai 2024. Temp-LoRA (inference-time training helps long text generation). https://arxiv.org/abs/2401.11504
  - Behrouz, Zhong, Mirrokni 2025. Titans: Learning to Memorize at Test Time. https://arxiv.org/abs/2501.00663
  - Pan, Hahami, Siegelmann, Sompolinsky 2026. A complementary learning system for continual episodic memory in large language models
    (a rank-2 adapter per episode of about 80 tokens; vectors chosen by a separate model; transfer by replaying the source texts;
    EWC and on-policy distillation did not protect against interference). https://elifesciences.org/reviewed-preprints/112891
  - Deperrois, Petrovici, Senn, Jordan 2022. Learning cortical representations through perturbed and adversarial dreaming
    (NREM — reconstruction from replayed memory with perturbations; REM — competition with a discriminator). https://elifesciences.org/articles/76384
  - Kirkpatrick et al. 2017. Overcoming catastrophic forgetting (EWC). https://www.pnas.org/doi/10.1073/pnas.1611835114
  - Zenke, Poole, Ganguli 2017. Continual learning through synaptic intelligence. https://proceedings.mlr.press/v70/zenke17a.html
- Revision of Nov 15 — novelty, trust, reality:
  - Itti, Baldi 2009. Bayesian surprise attracts human attention. https://pmc.ncbi.nlm.nih.gov/articles/PMC2860069/
  - Yu, Dayan 2005. Uncertainty, neuromodulation, and attention. http://www.gatsby.ucl.ac.uk/~dayan/papers/yud2005.pdf
  - Feldman, Friston 2010. Attention, uncertainty, and free-energy. https://pmc.ncbi.nlm.nih.gov/articles/PMC6811756/
  - Kang et al. 2024. Unfamiliar finetuning examples control how language models hallucinate. https://arxiv.org/abs/2403.05612
  - Simons, Garrison, Johnson 2017. Brain mechanisms of reality monitoring. https://pubmed.ncbi.nlm.nih.gov/28462815/
  - Schnider 2017. Orbitofrontal reality filtering. https://academic.oup.com/book/25413/chapter-abstract/192549363
  - Sperber et al. 2010. Epistemic vigilance. https://dan.sperber.fr/wp-content/uploads/Epistemic-Vigilance-published.pdf
  - Gilbert 1991. How mental systems believe. https://psycnet.apa.org/record/1991-05741-001
- Revision of Nov 15 — thought and agency:
  - Zelikman et al. 2024. Quiet-STaR. https://arxiv.org/abs/2403.09629
  - Friston et al. 2017. Active inference and epistemic value. https://pmc.ncbi.nlm.nih.gov/articles/PMC5637258/
  - Barandiaran, Di Paolo, Rohde 2009. Defining agency. https://xabier.barandiaran.net/wp-content/uploads/2022/12/barandiaran_dipaolo_rohde_-_2009_-_defining_agency_-_adbeh_pub.pdf
  - Jonas 1966. The phenomenon of life.

## Models checked on Nov 15, 2026 (for task 25)

Facts taken from the Hugging Face API and the model cards that day; `transformers` in `.venv` is 5.23.0. Dates and claims that came only from a web search summary are marked "unverified".

| Model | Repository | Parameters | Licence tag | What the card says | Supported by the installed `transformers` |
|---|---|---|---|---|---|
| Qwen3.8-27B (chat and reasoning, no base release) | `Qwen/Qwen3.8-27B`; 4 bits: `greghavens/Qwen3.8-27B-bnb-4bit` | 27 | | 64 layers, 16 of them full attention, `Qwen3_5ForConditionalGeneration` | yes |
| Qwen3.5-9B-Base | `Qwen/Qwen3.5-9B-Base` | 9.7 | apache-2.0 | "Pre-training & Post-training"; chat control tokens were trained "for LoRA-style PEFT"; 201 languages | yes |
| Gemma-4-12B (base, no `-pt` suffix) | `google/gemma-4-12B` | 12.0 | apache-2.0 | pre-trained on 140+ languages, context 256K, `Gemma4UnifiedForConditionalGeneration` | yes |
| OLMo-3 7B | `allenai/Olmo-3-1025-7B` | 7.3 | apache-2.0 | open data; branches `stage1-step*` (pre-training only), `stage2-*` (mid-training), `stage3-*` (long context); English | yes |
| Nemotron-3.5 Lightning 30B-A3B Base | `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16` | 31.6 | other | Mamba-2 and attention, MoE; Russian in the training data; created 2026-08-05 (a search summary said 2026-11-13: unverified) | yes |
| LFM2.5-24B-A2B-Base | `LiquidAI/LFM2.5-24B-A2B-Base` | 24 | other | short convolutions and attention, MoE | yes |
| RWKV-7 G1l 7.2B and 13.3B | `RWKV/RWKV7-G1l-*-20261031` | 7.2, 13.3 | apache-2.0 | "base", but its pre-training data includes instruction and chat data | no (`Rwkv7ForCausalLM` is missing) |
| YandexGPT-5-Lite-8B-pretrain | `yandex/YandexGPT-5-Lite-8B-pretrain` | 8.0 | other | Russian and English; the second stage has synthetic data; rejected by Aleksei | yes |
| GigaChat3-10B-A1.8B-base | `ai-sage/GigaChat3-10B-A1.8B-base` | 11.5 | mit | MoE; rejected by Aleksei | yes |

"Base" does not mean "without chat data": Qwen3.5-9B-Base and RWKV say so on their cards; the only checkpoints known to us before mid-training are the OLMo-3 `stage1` ones.

Weights that write into themselves while reading (found by a web search; the repository names are from the search, the sizes and the 24 GB claims are unverified, none was run here):
TTT-Linear and TTT-MLP (`test-time-training/ttt-lm-pytorch`, checkpoints up to 1.3B), Titans (`lucidrains/titans-pytorch`, community code), LaCT (`a1600012888/LaCT`, 760M),
end-to-end TTT (`test-time-training/e2e`, 125M to 3B), In-Place TTT (`ByteDance-Seed/In-Place-TTT`), PERK (`eric11eca/perk`), Google Sleep (paper 2606.03979 and the community port `everrete/llm-sleep`).
Samplers against repeats: Holtzman et al. 2019 (nucleus sampling, arXiv 1904.09751), Welleck et al. 2019 (unlikelihood, arXiv 1908.04319); DRY, min-p and XTC are in llama.cpp, not checked in `transformers`.

Added after the second round of task 25 (checked on Nov 15, 2026): `mistralai/Mistral-Small-3.1-24B-Base-2503` (24.0 B, apache-2.0, pretrained-only, Russian in the card's list of languages; loads through
`AutoModelForImageTextToText`, 10 shards of the Hugging Face format plus a duplicate `consolidated.safetensors`, which is not needed); `google/gemma-4-31B` (31.3 B, apache-2.0, a base without `-pt`);
`Nanbeige/Nanbeige4.3-33B-Base` (33.1 B, Llama architecture, Oct 2026, no Russian claim, not run); `marin-community/marin-32b-base`, `arcee-ai/Trinity-Mini-Base`, `Zyphra/ZAYA1-8B` and `inclusionAI/Ling-3.0-tiny-base` were seen in the search and not run.

Checked on Nov 15, 2026 (task 25, third round): Olmo-Hybrid-7B (allenai, Mar 2026, 13.8 GiB, 3:1 Gated DeltaNet to attention, needs transformers 5.3+); LFM2.5-24B-A2B-Base (LiquidAI, Oct 13 2026, 44.7 GiB, 131K); Gemma-4-26B-A4B (Apr 2026, 48.1 GiB); Nemotron-3.5-Lightning-30B-A3B-Base-BF16 (NVIDIA, Aug 2026, 61.3 GiB, initialised from Nemotron-3 Nano Base; the older Nemotron-3-Nano-30B-A3B-Base is 58.8 GiB, Dec 2025); Tencent Hy3-preview-Base (Apr 2026, 295B, 557 GiB: too large). The three MoE models do not load in 4 bits through `bitsandbytes` because their experts are fused tensors, not `nn.Linear` (see the log entry of task 25, third round).
Searched the Hub on Nov 15, 2026 for ready 4-bit copies of the MoE bases: none in a form we can train. Gemma-4-26B-A4B has AWQ, GGUF, MLX and NVFP4 copies, but of the instruction-tuned model (NVFP4 needs a newer card than the RTX 3090); Nemotron-3.5-Lightning Base has GGUF and community NVFP4 copies; LFM2.5-24B-A2B-Base has none. GGUF and NVFP4 are for inference, not for our `transformers` + LoRA training. Decision of Aleksei: no hand quantising of experts; the experiments go on with Gemma-4-12B.
