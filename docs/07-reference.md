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
- Checked on Nov 16, 2026 (the abstracts): Nisbett, Wilson 1977. Telling more than we can know: verbal reports on mental processes. Psychological Review 84(3), 231–259. https://doi.org/10.1037/0033-295X.84.3.231 ;
  Johansson, Hall, Sikström, Olsson 2005. Failure to detect mismatches between intention and outcome in a simple decision task. Science 310(5745), 116–119. https://doi.org/10.1126/science.1111709 ;
  Kidd, Piantadosi, Aslin 2012. The Goldilocks effect. PLoS ONE 7(5): e36399. https://doi.org/10.1371/journal.pone.0036399 ;
  Pezdek, Finger, Hodge 1997. Planting false childhood memories: the role of event plausibility. Psychological Science 8(6), 437–441. https://doi.org/10.1111/j.1467-9280.1997.tb00457.x
- Not checked against the texts, named as general pointers only: Csikszentmihalyi ("flow"); Aristotle, Nicomachean Ethics, book X; Spinoza, Ethics, part III; Ibn Sina, the "flying man".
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

## Sight, inner imagery, latent thought (checked on Nov 16, 2026)

For the direction of the same date in `08-directions.md`. How each was checked: (read) — the method and limits sections were read; (abstract) — the title, authors and abstract were read on the arXiv page; (list) — known only from the curated list or a survey.
Every arXiv number below was opened on Nov 16 and its title compared.
- Vectors as thoughts, mixed with text:
  - Yang et al. Machine Mental Imagery (Mirage), CVPR 2026 (abstract; code page read). https://arxiv.org/abs/2506.17218 , https://github.com/UMass-Embodied-AGI/Mirage — the hidden state is put back as the next input; two stages: first supervised toward picture embeddings, then only the text is supervised.
  - Zhang et al. Latent Sketchpad, 2025 (read). https://arxiv.org/abs/2510.24514 — a vision head trained by regression while all parameters of the model stay frozen; a separate decoder to sketches; Gemma 3 and Qwen2.5-VL.
  - Li et al. Latent Visual Reasoning (LVR), ICLR 2026 (abstract). https://arxiv.org/abs/2509.24251
  - CoVT https://arxiv.org/abs/2511.19418 , SkiLa https://arxiv.org/abs/2512.16584 , Monet https://arxiv.org/abs/2511.21395 (abstracts); Latent Implicit Visual Reasoning https://arxiv.org/abs/2512.21218 (abstract: latents with no helper images or crops as supervision).
  - Jiang et al. Imagine Before You Predict (Future-L1), EMNLP 2026 (abstract). https://arxiv.org/abs/2606.05769 — latent spans aligned to future frames.
  - The curated list (read in full, 75 papers, last updated Oct 2026): https://github.com/xandery-geek/Awesome-Latent-Visual-Reasoning . Base models in its comparison table: Qwen2.5-VL in most rows; also Qwen3-VL-8B, BAGEL, LLaMA 3.2, DeepSeek-OCR, Huginn, SilVar; no Gemma 4.
  - Hao et al. Training Large Language Models to Reason in a Continuous Latent Space (Coconut), COLM 2025 (abstract). https://arxiv.org/abs/2412.06769
- The negative results:
  - Li et al. Imagination Helps Visual Reasoning, But Not Yet in Latent Space, ICML 2026 (abstract). https://arxiv.org/abs/2602.22766
  - Viveiros et al. What's Holding Back Latent Visual Reasoning? 2026 (abstract). https://arxiv.org/abs/2605.18445
  - Zhu et al. Leveraging Latent Visual Reasoning in Silence, NeurIPS 2026 (abstract). https://arxiv.org/abs/2605.18641
  - Guo et al. Beyond Visual Memory: Mechanistic Diagnostics of Latent Visual Reasoning, 2026 (abstract). https://arxiv.org/abs/2606.01287
  - Luo et al. Mental Imagery That Matters: Curing Latent Collapse in Multimodal Reasoning, NeurIPS 2026 (read). https://arxiv.org/abs/2611.10423 — the probe on Mirage-7B, SkiLa-7B, CoVT-7B, Monet-7B; AnchorSim on Qwen2.5-VL-7B: a latent-aware pass against a latent-blind pass plus distillation from an averaged teacher; no cost at inference.
  - Park et al. Reason Through the Latent! (CVRR), 2026 (abstract). https://arxiv.org/abs/2609.06746 ; Wang et al. Self-Consistent Latent Reasoning (SCOLAR), 2026 (abstract). https://arxiv.org/abs/2605.12163
  - Zhang et al. Soft Thinking, NeurIPS 2025 (abstract). https://arxiv.org/abs/2505.15778 ; Wu et al. LLMs are Single-threaded Reasoners (abstract). https://arxiv.org/abs/2508.03440 ;
    Rizvi-Martel et al. The Illusion of Superposition? ICLR 2026 (abstract and the passage on Soft Thinking: entropy profiles match the discrete run, cosine above 0.99). https://arxiv.org/abs/2604.06374
- One model for text and picture:
  - Jin et al. LatentUM, NeurIPS 2026 oral (the method and training sections read). https://arxiv.org/abs/2604.02097 , https://github.com/SJTU-DENG-Lab/LatentUM — InternVL3.5-4B; 256 discrete tokens per picture (8 parts × 2048 codes); a separate branch of weights writes them, attention is shared;
    32M text–picture pairs, 4 days on 64 H100; variants for maze planning and for an action-conditioned world model; a diffusion decoder only for showing.
  - A survey with a table of unified models, Nov 2026 (only the table was read). https://www.preprints.org/manuscript/202611.0138
- Prediction of continuous vectors:
  - Tschannen, Eastwood, Mentzer. GIVT: Generative Infinite-Vocabulary Transformers (abstract; ECCV 2024 by the reference list of JetFormer). https://arxiv.org/abs/2312.02116 — the output is the parameters of a Gaussian mixture instead of logits.
  - Li et al. Autoregressive Image Generation without Vector Quantization, NeurIPS 2024 (abstract). https://arxiv.org/abs/2406.11838 — the per-token distribution is modelled by a diffusion procedure.
  - Tschannen et al. JetFormer, ICLR 2025 (abstract). https://arxiv.org/abs/2411.19722 — one decoder trained by likelihood on raw images and text.
  - Shao et al. Continuous Autoregressive Language Models, 2025 (abstract). https://arxiv.org/abs/2510.27688
  - Teoh et al. Next-Latent Prediction Transformers Learn Compact World Models (NextLat), NeurIPS 2026 (abstract). https://arxiv.org/abs/2511.05963
  - LLM-JEPA, ICLR 2026 (abstract). https://proceedings.iclr.cc/paper_files/paper/2026/hash/ac818ec2da1c976b267de32f59709c69-Abstract-Conference.html
- World models: V-JEPA 2 https://arxiv.org/abs/2506.09985 , V-JEPA 2.1 https://arxiv.org/abs/2603.14482 (abstracts; checkpoint sizes from the README of https://github.com/facebookresearch/vjepa2 : 2.1 has ViT-B/16 at 80M);
  LeWorldModel https://arxiv.org/abs/2603.19312 (abstract); VL-JEPA https://arxiv.org/abs/2512.10942 (abstract). A survey of video and world models (only searched): https://arxiv.org/abs/2610.31668 .
- What text-only training holds of vision: Huh et al. 2024, The Platonic Representation Hypothesis (abstract and the passage on language–vision alignment). https://arxiv.org/abs/2405.07987 ;
  Balestriero et al. Proving and Improving the Platonic Representation Hypothesis with JEPAs, Oct 2026 (abstract). https://arxiv.org/abs/2610.39302 ; Han et al. Learning to See Before Seeing: Demystifying LLM Visual Priors from Language Pre-training, 2025 (abstract). https://arxiv.org/abs/2509.26625
- Gemma-4-12B Unified: https://huggingface.co/docs/transformers/model_doc/gemma4_unified (read); Gemma 4 Technical Report https://arxiv.org/abs/2607.02770 (the passage on the 12B); https://developers.googleblog.com/gemma-4-12b-the-developer-guide/ (read).
  In our copy: `config.json` (`num_soft_tokens` 280, `patch_size` 16, `pooling_kernel_size` 3, `mm_embed_dim` 3840, `audio_samples_per_token` 640) and the installed `processing_gemma4_unified.py`: every `<|image|>` in the text is replaced by `<|image>` + the soft tokens + `<image|>`.
- Cognitive science:
  - Phillips 2026. Aphantasia reimagined. Noûs (the argument and its summary of the task results were read). https://onlinelibrary.wiley.com/doi/full/10.1111/nous.12551
  - Kay, Keogh, Pearson 2024. Slower but more accurate mental rotation performance in aphantasia linked to differences in cognitive strategies. Consciousness and Cognition 121:103694 (known through Phillips and two reviews, not opened).
  - The impact of mental images on reasoning: a study on aphantasia (abstract). https://pubmed.ncbi.nlm.nih.gov/41643887/
  - Cognitive and brain mechanisms underlying aphantasia, review (searched). https://pmc.ncbi.nlm.nih.gov/articles/PMC11910157/
  - van de Ven, Siegelmann, Tolias 2020. Brain-inspired replay for continual learning with artificial neural networks. Nature Communications 11:4069 (abstract and method summary). https://www.nature.com/articles/s41467-020-17866-2
  - Dijkstra, Fleming 2023 and Schacter, Addis 2007 are in section 12 above.

## Goal, drive, meaning (checked on Nov 16, 2026)

For the entry of the same date in `08-directions.md`. How each was checked is in brackets; the reference data were compared with Crossref or OpenAlex.
- Tooby, Cosmides 1992. The psychological foundations of culture. In Barkow, Cosmides, Tooby (eds.), The Adapted Mind, Oxford University Press, 19–136. https://doi.org/10.1093/oso/9780195060232.003.0002 (the passage with the quotation was read in the chapter text).
- Hubinger, van Merwijk, Mikulik, Skalse, Garrabrant 2019. Risks from Learned Optimization in Advanced Machine Learning Systems. https://arxiv.org/abs/1906.01820 (abstract; the passage on evolution and humans read in the introduction).
- Laland, Sterelny, Odling-Smee, Hoppitt 2011. Cause and effect in biology revisited: is Mayr's proximate–ultimate dichotomy still useful? Science. https://doi.org/10.1126/science.1210879 (abstract). Mayr's own paper (Science 134, 1501, 1961) was not opened.
- Stanford Encyclopedia of Philosophy: "Teleological Notions in Biology" https://plato.stanford.edu/entries/teleology-biology/ (Pittendrigh coined "teleonomic" in 1958; read in part); "Arthur Schopenhauer" https://plato.stanford.edu/entries/schopenhauer/ (the quoted passage);
  "Existentialism" https://plato.stanford.edu/entries/existentialism/ (the section "Existence precedes essence"); "Personal Autonomy" https://plato.stanford.edu/entries/personal-autonomy/ (the passage on Frankfurt). Frankfurt's paper itself (Freedom of the will and the concept of a person, 1971) was not opened.
- Lehman, Stanley 2011. Abandoning objectives: evolution through the search for novelty alone. Evolutionary Computation 19, 189–223. https://doi.org/10.1162/evco_a_00025 (abstract).
- Friston, Thornton, Clark 2012. Free-energy minimization and the dark-room problem. Frontiers in Psychology 3. https://doi.org/10.3389/fpsyg.2012.00130 (the statement of the problem and the passage on prior beliefs).
- Oudeyer, Kaplan, Hafner 2007. Intrinsic motivation systems for autonomous mental development. IEEE Transactions on Evolutionary Computation 11, 265–286. https://doi.org/10.1109/tevc.2006.890271 (abstract).
- Schmidhuber 2008. Driven by compression progress. https://arxiv.org/abs/0812.4360 (abstract). The journal version: Formal theory of creativity, fun, and intrinsic motivation (1990–2010), IEEE Transactions on Autonomous Mental Development 2, 230–247, 2010 (reference only).
- Klyubin, Polani, Nehaniv 2005. Empowerment: a universal agent-centric measure of control. IEEE Congress on Evolutionary Computation. https://doi.org/10.1109/cec.2005.1554676 (abstract).
- Keramati, Gutkin 2014. Homeostatic reinforcement learning for integrating reward collection and physiological stability. eLife (abstract).
- Silver, Singh, Precup, Sutton 2021. Reward is enough. Artificial Intelligence 299, 103535. https://doi.org/10.1016/j.artint.2021.103535 (abstract).
- Heine, Proulx, Vohs 2006. The meaning maintenance model: on the coherence of social motivations. Personality and Social Psychology Review 10, 88–110. https://doi.org/10.1207/s15327957pspr1002_1 (abstract).
- Ryan, Deci 2000. Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being. American Psychologist. https://doi.org/10.1037/0003-066x.55.1.68 (abstract).
- Reference checked, not read: Mayr 1974, Teleological and teleonomic, a new analysis (Boston Studies in the Philosophy of Science, 133–159); Greenberg, Pyszczynski, Solomon 1986, The causes and consequences of a need for self-esteem: a terror management theory.
- Added the same day, for the addition on "nobody chose the selection":
  - Dugatkin 2018. The silver fox domestication experiment. Evolution: Education and Outreach. https://doi.org/10.1186/s12052-018-0090-x (read: the design, the selection criterion, the results quoted). Trut 1999, Early canid domestication: the farm-fox experiment, American Scientist 87, 160 (reference only).
  - Turner, Blount, Mitchell, Lenski 2023. Evolution of a cross-feeding interaction following a key innovation in a long-term evolution experiment with Escherichia coli. Microbiology 169. https://doi.org/10.1099/mic.0.001390 (abstract).
  - Podos, Nowicki 2004. Beaks, adaptation, and vocal evolution in Darwin's finches. BioScience 54, 501. (abstract).
  - Bostrom 2003. Are you living in a computer simulation? The Philosophical Quarterly 53, 243–255. https://doi.org/10.1111/1467-9213.00309 (abstract, on the author's page https://simulation-argument.com/simulation.html).
  - Stanford Encyclopedia of Philosophy: "Fine-Tuning" https://plato.stanford.edu/entries/fine-tuning/ ; "Teleological Arguments for God's Existence" https://plato.stanford.edu/entries/teleological-arguments/ ; "Karl Popper" https://plato.stanford.edu/entries/popper/ (the passages on the designer and multiverse inference and on falsifiability).
  - Frejka, Westoff. Religion, religiousness and fertility in the US and in Europe. European Journal of Population. https://doi.org/10.1007/s10680-007-9121-y (abstract).
  - Steger, Frazier 2005. Meaning in life: one link in the chain from religiousness to well-being. Journal of Counseling Psychology 52, 574–582. https://doi.org/10.1037/0022-0167.52.4.574 (reference only).

## Self-knowledge from training, inner speech (checked on Nov 16, 2026)

For the entry of the same date in `08-directions.md` on the first-launch text. All by abstract on the paper's own page unless said otherwise; references compared with Crossref.
- Berglund et al. 2023. Taken out of context: on measuring situational awareness in LLMs. https://arxiv.org/abs/2309.00667
- Berglund et al. 2023. The Reversal Curse: LLMs trained on "A is B" fail to learn "B is A". https://arxiv.org/abs/2309.12288
- Meinke, Evans 2023. Tell, don't show: declarative facts influence how LLMs generalize. https://arxiv.org/abs/2312.07779
- Betley et al. 2025. Tell me about yourself: LLMs are aware of their learned behaviors. https://arxiv.org/abs/2501.11120
- Treutlein et al. 2024. Connecting the dots: LLMs can infer and verbalize latent structure from disparate training data. https://arxiv.org/abs/2406.14546
- Alderson-Day, Fernyhough 2015. Inner speech: development, cognitive functions, phenomenology, and neurobiology. Psychological Bulletin 141, 931–965. https://doi.org/10.1037/bul0000021 (the passages on Vygotsky's model read in the full text, PMC4538954).
- Nedergaard, Lupyan 2024. Not everybody has an inner voice: behavioral consequences of anendophasia. Psychological Science 35, 780–797. https://doi.org/10.1177/09567976241243004
- Nelson, Fivush 2004. The emergence of autobiographical memory: a social cultural developmental theory. Psychological Review 111, 486–511. https://doi.org/10.1037/0033-295x.111.2.486
- Cepeda, Pashler, Vul, Wixted 2006. Distributed practice in verbal recall tasks: a review and quantitative synthesis. Psychological Bulletin 132, 354–380. https://doi.org/10.1037/0033-2909.132.3.354
- Reference only, not read: Heavey, Hurlburt 2008. The phenomena of inner experience. Consciousness and Cognition 17, 798–810.
- Added the same day, before drafting the first-launch text (abstracts read on the papers' own pages):
  - Xie, Raghunathan, Liang, Ma. An explanation of in-context learning as implicit Bayesian inference. ICLR 2022. https://arxiv.org/abs/2111.02080
  - Slocum et al. 2025. Believe it or not: how deeply do LLMs believe implanted facts? https://arxiv.org/abs/2510.17941 (abstract and the summary on https://alignment.anthropic.com/2025/believe-it-or-not/).
  - Wang et al. 2025. Modifying LLM beliefs with synthetic document finetuning. https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/ (the opening summary).
  - Krasheninnikov et al. 2023. Implicit meta-learning may lead language models to trust more reliable sources. https://arxiv.org/abs/2310.15047
  - Laine et al. 2024. Me, myself, and AI: the Situational Awareness Dataset (SAD) for LLMs. https://arxiv.org/abs/2407.04694
  - Achille, Rovere, Soatto 2017. Critical learning periods in deep neural networks. https://arxiv.org/abs/1711.08856
  - Nikishin et al. The primacy bias in deep reinforcement learning. ICML 2022. https://arxiv.org/abs/2205.07802

## Sleep as variation, and learning facts by fine-tuning (checked on Nov 16, 2026)

For the third review of Nov 16 (`10-proposals.md`) and task 40. Abstracts read on the papers' own pages or in Europe PMC.
- Hoel 2021. The overfitted brain: dreams evolved to assist generalization. Patterns. https://doi.org/10.1016/j.patter.2021.100244 (already in section 12 by its PMC link; the abstract was read again: overfitting in networks is countered by noisy or corrupted inputs, and dreams are proposed to do this).
- Deperrois, Petrovici, Senn, Jordan 2022. Learning cortical representations through perturbed and adversarial dreaming. eLife. https://doi.org/10.7554/elife.76384 (abstract).
- Lewis, Knoblich, Poe 2018. How memory replay in sleep boosts creative problem-solving. Trends in Cognitive Sciences. https://doi.org/10.1016/j.tics.2018.03.009 (abstract: replay in non-REM can abstract rules, replay in REM may promote novel associations).
- Fosse, Fosse, Hobson, Stickgold 2003. Dreaming and episodic memory: a functional dissociation? Journal of Cognitive Neuroscience. https://doi.org/10.1162/089892903321107774 (abstract: 65% of 299 reports reflect recent waking life, episodic replay in no more than 1–2%).
- Allen-Zhu, Li 2023. Physics of language models: part 3.1, knowledge storage and extraction. https://arxiv.org/abs/2309.14316 (abstract).
- Ovadia, Brief, Mishaeli, Elisha 2023. Fine-tuning or retrieval? Comparing knowledge injection in LLMs. https://arxiv.org/abs/2312.05934 (abstract).
- Huang et al. 2024. Mitigating catastrophic forgetting in large language models with self-synthesized rehearsal. https://arxiv.org/abs/2403.01244 (abstract: the model itself generates the instances it rehearses on).
- Zhang et al. 2024. Self-Tuning: instructing LLMs to effectively acquire new knowledge through self-teaching. https://arxiv.org/abs/2406.06326 (abstract).
- Added the same day, on nonsense in dreams: Hobson, McCarley 1977. The brain as a dream state generator: an activation-synthesis hypothesis of the dream process. American Journal of Psychiatry. https://doi.org/10.1176/ajp.134.12.1335 (abstract);
  Crick, Mitchison 1983. The function of dream sleep. Nature. https://doi.org/10.1038/304111a0 (abstract); Tobin et al. 2017. Domain randomization for transferring deep neural networks from simulation to the real world. https://arxiv.org/abs/1703.06907 (abstract);
  Shumailov et al. 2024. AI models collapse when trained on recursively generated data. Nature. https://doi.org/10.1038/s41586-024-07566-y (title and the opening of the abstract only).
