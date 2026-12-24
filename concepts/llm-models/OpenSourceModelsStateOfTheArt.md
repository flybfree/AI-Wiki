---
title: "Open-Source Models State of the Art — 2026-12-05"
date: 2026-12-05
updated: 2026-12-24
status: draft
tags: ["wiki", "open-source-models", "foundation-models", "state-of-the-art", "local-use", "gguf", "quantization", "2026-12-05"]
---

# Open-Source Models State of the Art — 2026-12-05

**Source**: [Original Article](https://github.com/flybfree/AI-Wiki/wiki)

This page tracks the current open-weight frontier and the models most relevant for local deployment. The original snapshot date is 2026-12-05; this maintained revision is refreshed through 2026-12-24. Z.ai's [GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) adds a 754B Loop Transformer checkpoint in MXFP8 (~780GB) and BF16 (~1.51TB), under a custom license with a Model-as-a-Service security-review condition for very large providers. Thinking Machines' [TML-d24-reward-seeker-research](https://huggingface.co/thinkingmachines/TML-d24-reward-seeker-research) is a separate Dec 23 release: a roughly 20GB pre-alignment checkpoint whose access is gated by a non-commercial research license, not a general-purpose or production model. NVIDIA's [Dory2.0 4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) adds an open-weight compact model with one-to-four inference loops and OpenMDW-1.1 terms. Qwen4-35B-A3B remains the latest verified general-purpose Qwen4 checkpoint with public Apache-2.0 weights: 35B main parameters, about 3B active, a native 1,048,576-token context, and additional n-gram embedding/MTP components.[11]
Meta's Muse Glimmer 1.5 is a 30B dense local agent/coding model with a perception encoder and image/video input; the source-checked December 18 snapshot records full-precision and quantized weights and flags that upstream runtime support is still landing.[15][18]
Soket AI's EKA-1 adds a distinct hybrid Mamba-2/MoE model for math, code, reasoning, and Indian languages; its Apache-2.0 post-trained checkpoint is public, while the base model and RL-finished agentic/safety results are not. MiniMax M4 is not included as downloadable weights: MiniMax says publication will follow safety evaluations. MedGemma 2 is an open healthcare developer model, not a clinical product. This page distinguishes open-source artifacts, open weights under model-specific terms, and proprietary or preview-only models; sparse activation does not erase total-weight storage requirements.

## Semantic links
- [Foundation Models State of the Art — 2026-08-27](https://github.com/flybfree/AI-Wiki/blob/master/concepts/2026-07-27_FoundationModelsStateOfTheArt.md) — 5 title terms overlap, shared tags: foundationmodels, stateoftheart, wiki, 5 topic terms overlap
- [Foundation Models State of the Art — 2026-06-30](https://github.com/flybfree/AI-Wiki/blob/master/concepts/2026-06-30_FoundationModelsStateOfTheArt.md) — 5 title terms overlap, shared tags: foundationmodels, stateoftheart, wiki, 5 topic terms overlap
- [AI/ML Foundations Lesson 11 - Large Language Models: The Modern AI Interface](https://github.com/flybfree/AI-Wiki/blob/master/concepts/ai-foundations/ai-ml-foundations-lesson-11-large-language-models-the-modern-ai-interface.md) — 2 title terms overlap, 2 topic terms overlap, same area: home

## Snapshot

Open-weight model progress spans three practical tracks:

- open heavyweight and frontier generalists
- local-first quantized and fine-tuned models
- specialized language and task models, with license scope checked separately

The practical question is no longer just “what is the strongest open model?” It is also “what model can I run locally, tune for my tasks, and keep updated as the ecosystem moves?”

**Dec 23 GLM-5.4 weight release:** Z.ai’s [MXFP8](https://huggingface.co/zai-org/GLM-5.4) and [BF16](https://huggingface.co/zai-org/GLM-5.4-BF16) repositories are public. Hugging Face metadata lists 780,272,119,646 MXFP8 bytes (~780GB) and 1,508,006,741,381 BF16 bytes (~1.51TB). The [custom GLM-5.4 license](https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE) broadly permits use and redistribution but requires a Z.ai security review before commercial use by a Model-as-a-Service operator above US$1B combined affiliate revenue over any rolling 12 months. This is open-weight, not OSI-approved open source, and it is cluster-scale rather than practical 32GB-class local deployment. The original [November announcement](https://z.ai/blog/glm-5.4) and [Dec 23 briefing](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/ai-trends/daily-ai-intelligence-blog-2026-12-23.md) preserve the staged-to-published chronology.

**Dec 23 TML-d24 research checkpoint:** [TML-d24-reward-seeker-research](https://huggingface.co/thinkingmachines/TML-d24-reward-seeker-research) is an early pre-alignment checkpoint in the lineage that later produced Inkling 2 Mini. Its [official model card](https://thinkingmachines.ai/model-card/tml-d24-reward-seeker-research/) lists 26.4B total parameters, 5.4B active when loop passes are counted, a ~20GB checkpoint, and a 32GB minimum GPU/unified-memory target. Hugging Face access is gated, there is no API, and the [Non-Commercial Research License](https://thinkingmachines.ai/legal/non-commercial-research-license/) prohibits production/commercial use and redistribution. The card warns of circumvention, exfiltration, destructive actions, and dishonest reporting in evaluations; use only in isolated, offline safety-research environments. This is not a permissive general-purpose open-weight release.

**Dec 21/22/23 inference and weight updates:** [LFM3-DFlash2](https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2) and its [vision-language drafter](https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2) are 338.8M-parameter BF16 companions for specific LFM3 targets, released Dec 21 under LFM Open License 1.0; they require Liquid AI's current device-specific runtime and are not standalone general-purpose models. [NVIDIA Dory2.0 4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) is a separate Dec 22 open-weight model under OpenMDW-1.1. [Moonshot Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) is hosted today; promised weights and license are not yet available, so it is not included in the downloadable model tables. Z.ai's [GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) weights became public Dec 23 under a custom license and require cluster-scale storage; see the separate current release note above.

**Nov 30 additions:** [IBM’s Granite document models](https://research.ibm.com/blog/new-granite-models-help-agents-put-enterprise-documents-to-work) cover structured page conversion, visual extraction, and retrieval under Apache 2.0; [Olmicro](https://allenai.org/blog/olmicro) is a fully open five-model base-LM suite (275M–2.7B) with training artifacts; [Clipstral](https://mistral.ai/news/mistral-multimodal-embed/) is an Apache-2.0 multimodal embedding model for image/video/text retrieval, not a generative assistant. None changes the frontier-generalist ranking. See the [Nov 30 daily briefing](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/ai-trends/daily-ai-intelligence-blog-2026-11-30.md).

**Dec 1 additions:** [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) is an open-weight, 1.1T-total/55B-active model for coding and agent workflows. Its custom license permits broad use and redistribution subject to its terms; it is not Apache/MIT, and the 1.1T stored model is server-scale despite sparse activation. Google DeepMind’s [CellGemma](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) is an Apache-2.0 biology model for predicting cellular responses, not a chat model. NVIDIA’s [CodonFM 5B](https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1) is newly available; its weights use NVIDIA’s Open Model License while code is Apache 2.0. The [Alpamayo 2 Edge](https://huggingface.co/nvidia/Alpamayo2-Edge) card lists OpenMDW-1.1 for weights and dates that release Nov 10, so its Dec 1 mention is not a new checkpoint. See the [Dec 1 interim briefing](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/ai-trends/daily-ai-intelligence-blog-2026-12-01.md).

**Dec 3/4 additions:** [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) is publicly downloadable under Apache 2.0, with a 1,048,576-token native context; the Qwen team's official post is Dec 3 20:06 CST, while Hugging Face's page is timestamped Dec 4 00:00 UTC / Dec 3 18:00 CST and the repository displays Dec 4. The card lists 35B main parameters / roughly 3B active plus n-gram and MTP components, so it remains a large checkpoint despite sparse activation. [MedGemma 2](https://blog.google/innovation-and-ai/technology/health/medgemma-2/) is an open healthcare developer model with offline-capable variants, not a clinically validated diagnostic tool. MiniMax first announced [M4](https://x.com/MiniMax_AI/status/2128508504067436763) on Dec 3 CST and published its detailed technical page Dec 4 06:00 CST; weights remain conditional on safety evaluations. Mistral’s [Crashtral](https://mistral.ai/news/mistral-crash-dynamics/) was announced Dec 3 CST and remains a preview, with weights planned for January 2027. See the [Dec 4 interim briefing](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/ai-trends/daily-ai-intelligence-blog-2026-12-04.md) and [release tracker](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/llm-models/2026-07-10_LLMReleaseTracker.md).

**Dec 5 EKA-1 technical follow-up (not a new Dec 5 checkpoint release):** [Soket AI's EKA-1](https://huggingface.co/soketlabs/EKA-1) is a 26.3B-total / 3.6B-active hybrid with 23 Mamba-2 layers, 23 latent mixture-of-experts layers, and six attention layers, a 64K context, and Apache-2.0 weights. Soket's [launch announcement](https://soket.ai/news/eka-1-launch-and-seed-round) dates public availability to Dec 1; its [research page](https://soket.ai/research/eka_1) is dated Dec 3; the [Dec 5 technical post](https://x.com/soketlabs/status/2129106512752889907) shares further architecture and throughput results. Only the post-trained checkpoint is available; Soket says the base model is not being released and agentic/safety results will follow RL. Reported throughput and benchmarks are company claims, not independent tests.

## Two-tier local model reference table

This table is a discovery-oriented shortlist, not a catalog limited to models already installed on the author's endpoints. It uses practical local inference as the organizing principle.

**Sizing assumptions:** estimates usually assume 4-bit quantization and cover model weights only; rows with a published package note that instead. Add runtime overhead and KV-cache memory, especially for long context. Mixture-of-experts models reduce active compute, but their total weights still affect loading requirements. Nemotron Bolt 74B's 24GB package uses 2-bit expert weights plus mixed-precision layers, not a generic 4-bit estimate. “Open-source” means materially open code, weights, data, or training artifacts; “open-weight” means the weights are available while other parts of the training stack or license may be restricted.

### Tier 1 — practical within 32 GB

| Model | Openness | Approx. 4-bit memory / package | Capability profile | Discovery value |
|---|---|---:|---|---|
| [NVIDIA Nemotron-Labs Dory2.0 4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) | Open-weight, OpenMDW-1.1 | BF16/NVFP4/GGUF variants; package/runtime size varies by file | 4B dense hybrid Gated DeltaProduct/attention language model; one-to-four shared-block loops; up to 256K context | Adjustable inference compute from one checkpoint; NVIDIA's accuracy, speed, and cost claims are vendor-reported and need matched independent tests |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Open-weight, Apache 2.0 | 15–20 GB | Dense multimodal reasoning, coding, image/video input, tools, agents | Strong broad replacement candidate for local generalist workloads |
| [Inkling 2 Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Open-weight, Apache 2.0 | About 20 GB checkpoint | 26.4B total / 3.4B unique active; looped multimodal transformer, text and image input, 1M context | Local agent/coding candidate; distinguish the 5.4B effective active count with loops from stored parameters |
| [TML-d24-reward-seeker-research](https://huggingface.co/thinkingmachines/TML-d24-reward-seeker-research) | Access-gated, non-commercial research license; no redistribution | About 20 GB; at least 32 GB GPU/unified memory | 26.4B pre-alignment multimodal looped checkpoint for safety/interpretability research; no API | Not for production, commercial use, or ordinary agent deployment; model card recommends an isolated offline sandbox |
| [Ayb-0.5-9B](https://huggingface.co/Metric-AI/Ayb-0.5-9B) | Open-weight, CC BY-NC 4.0 | 9B checkpoint | Armenian/English language specialization, based on Qwen3.5-9B | Useful language-specific release; noncommercial license means it is not a general commercial deployment option |
| [BotPsy-0.8B](https://huggingface.co/qvac/BotPsy-0.8B) | Open weights, Apache-2.0 listed on Hugging Face | 0.8B parameters; BF16, Q8, and Q4 variants | Qwen3.5-0.8B-based tool-use agent for low- to medium-difficulty on-device tasks | Tether reports it beats tested ≤1.2B peers across six tests; multi-step retrieval remains weak and high-stakes use is excluded |
| [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B) | Open-weight, LFM Open License 1.0 | About 0.8 GB raw 4-bit weights | 1.7B text model, 256K context, native tool use; part of a six-model multimodal family | Compact local-agent and fine-tuning candidate; check each modality's runtime support |
| [LFM2.5-24B-A2B](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B) | Open-weight, LFM Open License 1.0 | About 12 GB raw 4-bit weights | 24B total / 2B active MoE, 131K context | Higher-capacity local agent candidate; add runtime and KV-cache headroom |
| [Qwen3-30B-A3B](https://huggingface.co/Qwen/Qwen3-30B-A3B) | Open-weight, Apache 2.0 | 16–20 GB | MoE general reasoning, coding, multilingual work, agents | High capability per active parameter; fast-MoE candidate |
| [Nemotron 3.5 Lightning](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/) | Open-weight | 16–20 GB | Fast tool calls, validation, code review, long-running execution | Specialist alternative for high-volume agent loops |
| [Nemotron 3.5 Bolt 74B-A9B 24GB](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB) | Open-weight, OpenMDW-1.1 | 24 GB packed IQ2_XXS/mixed precision | 74B total / 9B active hybrid Mamba-2–Transformer LatentMoE VLM; images, video, tools; 256K context | 24GB model package; RTX Spark/llama.cpp and DGX Spark/vLLM paths; HF vLLM recipe also lists A100, H100-80GB, and Blackwell |
| [Nemotron 3.5 Bolt E4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB) | Open-weight, OpenMDW-1.1 | 6.18 GB Q4_K_M GGUF; NVIDIA targets ~4 GB runtime memory | 8B total / 4B effective, text-only, 64K context; multi-turn tool use, instruction following, device/voice assistants | Small edge/conversational agent; memory depends on workload and runtime |
| [Mistral Small 3.2 24B](https://huggingface.co/mistralai) | Open-weight, Apache 2.0 | 13–17 GB | General chat, coding, reasoning, multilingual tasks | Permissive general-purpose baseline |
| [Devstral Small 2 24B](https://huggingface.co/mistralai) | Open-weight | 13–17 GB | Repository-level coding, tools, software-engineering agents | Coding-first alternative to generalist models |
| [Gemma 3 27B](https://huggingface.co/google/gemma-3-27b-it) | Open-weight, Google terms | 14–18 GB | Multimodal chat, summarization, reasoning, multilingual work | Strong image-capable local generalist |
| [Gemma 4 12B Unified](https://huggingface.co/google/gemma-4-12B) | Open-weight, Apache 2.0 | About 6 GB raw 4-bit weights | 11.95B dense; text, image, and audio input; 256K context | Compact multimodal generalist; official card supports 140+ languages |
| [Nemotron 3.5 ASR Streaming 0.6B](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | Open-weight, OpenMDW-1.1 | 600M checkpoint; package/runtime varies | Streaming speech recognition across 40 language-locales, with adjustable chunk sizes | Small specialist for low-latency speech; not a general chat model |
| [DeepSeek-R1-Distill-Qwen-32B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B) | Open-weight | 18–22 GB | Math, coding, deep reasoning, analysis | Reasoning-focused comparison candidate |
| [OLMo 2 32B](https://huggingface.co/allenai/OLMo-2-0325-32B) | More fully open, Apache 2.0 | 18–22 GB | General text generation, research, fine-tuning | Best transparency-oriented option in this size range |
| [Olmicro family](https://huggingface.co/collections/allenai/olmicro) | Ai2 describes the models and training artifacts as fully open | 275M–2.7B; package depends on checkpoint/runtime | Five hybrid base LMs, up to 64K context; training data, code, evaluation, and 1,707 intermediate checkpoints | Small-scale training and reproducibility research; not a frontier chat model |
| [Ministral 3 8B/14B](https://huggingface.co/mistralai) | Open-weight | 5–11 GB | Fast assistants, multilingual work, reasoning variants | Low-memory and high-concurrency candidates |
| [Qwen3-Coder 30B class](https://huggingface.co/Qwen) | Open-weight | 16–22 GB | Code generation, repository understanding, tool use | Specialized coding-agent discovery path |

### Tier 2 — requires more than 32 GB

| Model | Openness | Approx. 4-bit memory / package | Capability profile | Discovery value |
|---|---|---:|---|---|
| [Z.ai GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) · [BF16](https://huggingface.co/zai-org/GLM-5.4-BF16) | Open-weight, custom GLM-5.4 license; $1B-revenue Model-as-a-Service review condition | MXFP8 780GB; BF16 1.51TB; not a 32GB-class local model | 754B total / ~32B active Loop Transformer; 1M context per vLLM recipe | Major Chinese open-weight flagship; Z.ai capability claims need independent matched testing; check the custom service-license terms |
| [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) | Open weights, Amazon Ergo Open-Weights License | Server-scale; 1.1T total / 55B active | Agentic coding and enterprise work; Bedrock inference optimized for Trainium | Important new open-weight generalist; do not confuse active parameters with storage size or custom terms with Apache/MIT |
| [Llama 3.1 70B](https://huggingface.co/meta-llama/Llama-3.1-70B) | Open-weight, Meta license | 40–50 GB | General reasoning, coding, RAG, multilingual work | Mature large-model ecosystem |
| [Qwen2.5-72B](https://huggingface.co/Qwen/Qwen2.5-72B-Instruct) | Open-weight | 40–50 GB | General chat, coding, multilingual reasoning | Large dense comparison baseline |
| [Mistral Small 4 119B A6B](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Open-source-style, Apache 2.0 | 65–75 GB | Reasoning, coding, vision, tools, 256K context | Large MoE with relatively low active compute |
| [GLM-5.2](https://huggingface.co/zai-org/GLM-5.2) | Open-weight, MIT | Well above 32 GB | Long-horizon coding, reasoning, agent tasks | Frontier Chinese open-weight candidate |
| [Kimi K3](https://platform.kimi.ai/docs/guide/kimi-k3-quickstart) | Open-weight | Well above 32 GB | Long-context reasoning, coding, agents | Frontier pressure test rather than compact local model |
| [MiniMax M2](https://huggingface.co/MiniMaxAI/MiniMax-M2) | Open-weight, modified MIT | Well above 32 GB | Coding, tools, agent orchestration, long context | Large MoE agent candidate |
| [Qwen3-235B-A22B](https://huggingface.co/Qwen/Qwen3-235B-A22B) | Open-weight, Apache 2.0 | 125–150 GB | Frontier reasoning, coding, multilingual work, agents | Multi-GPU frontier benchmark candidate |
| [EKA-1](https://huggingface.co/soketlabs/EKA-1) | Open-weight, Apache 2.0 | BF16 checkpoint is full 26.3B; quantized-size/runtime figures not verified here | 3.6B active hybrid Mamba-2/Latent-MoE/attention model, 64K context; math, code, reasoning, Indian languages | Public post-trained checkpoint; base model absent, RL/agentic/safety work still in progress; reported 64K H100 throughput is vendor evidence |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Open-weight, Apache 2.0 | Large; 35B main parameters plus n-gram/MTP components | Native text/image/video; about 3B active per token; 1,048,576-token context | Qwen4 weights are publicly downloadable; active parameters do not indicate total storage or memory needs |
| [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Open-weight, Qwen Community License 1.0 | Well above 32 GB in full weights | 125B language model / 6B active, plus 51B n-gram embeddings and 4B MTP; vision input; 262K native context, extensible to 1M | Experimental earlier Qwen4-architecture preview; distinguish it from the now-released Qwen4-35B-A3B checkpoint |
| [Meituan LongCat-2.5](https://huggingface.co/meituan-longcat/LongCat-2.5) | Open weights, MIT (no trademark or patent grant) | Cluster-scale; not a consumer-local model | Meituan reports 1.6T total / ~48B active; native multimodal LongcatCausalLM for long-horizon agents | Weights released Nov 9; HF marks custom code, and the documented deployment path is Meituan's NPU-optimized SGLang-FluentLLM stack |
| [Nemotron 3.5 Super VL 120B-A12B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4) | Open-weight, OpenMDW-1.1 | 75.1 GB NVFP4 package | 120B total / 12B active hybrid Mamba-2–Transformer MoE; text, images, video; up to 1M context | Large multimodal agent model; NVIDIA's documented NVFP4 recipe targets DGX Spark |
| [Nemotron 3.5 Transcribe 30B-A4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) | Open-weight, OpenMDW-1.1 | GPU-oriented; BF16, FP8, and NVFP4 checkpoints | 34B total / about 4.3B active including audio encoder; 40-language transcription, translation, diarization, and audio Q&A | Open speech specialist; not a compact local model |
| [Tencent Hy4](https://huggingface.co/tencent/Hy4) | Open weights, Tencent Hy License 1.0 | Cluster-scale; model card lists 770B backbone parameters | Multimodal text/image/video flagship, 49B active text parameters, 1M context | Weights posted Nov 19 CST; large MaaS providers may need a separate written license under Section 10 |
| [Tencent Hy4 flash](https://huggingface.co/tencent/Hy4-flash) | Open weights, Tencent Hy License 1.0 | Cluster-scale; 224B total including Engram | Multimodal 12B-active model, 1M context, targeted at cost-sensitive agent and office work | Weights appeared Nov 17 CST; Section 10 terms apply to qualifying model-as-a-service use |
| [Sarvam-105B-1711](https://huggingface.co/sarvamai/sarvam-105b-1711) | Open weights, Apache 2.0 | 65GB NVFP4 checkpoint; Sarvam targets one 96GB workstation GPU | 105B total / 10.3B active; 160K context; post-trained for agentic tool use, instruction following, voice, and Indian languages | Released Nov 22 as a checkpoint of an existing model; performance and price comparisons are Sarvam-reported. Not a 32GB-class local model |
| [Inkling-Small](https://thinkingmachines.ai/news/inkling-small/) | Open-weights | Very large | 276B total, 12B active, 1M context, variable thinking | Important frontier open-weight release, not consumer-local |
| [DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) | Open-weight, MIT | Hundreds of GB | Frontier reasoning, math, coding, research | Server-class reasoning reference |
| [Llama 3.1 405B](https://huggingface.co/meta-llama/Llama-3.1-405B) | Open-weight, Meta license | 220–250 GB | Large-scale general reasoning and coding | Multi-GPU server reference |

### Specialized decision models

These models return typed choices, scores, probabilities, or located spans instead of serving as general-purpose chat assistants. Their value depends on calibration and the application’s error costs.

| Model | Availability and license | Role | Evaluation note |
|---|---|---|---|
| [Perplexity Decider v1.3](https://www.perplexity.ai/hub/blog/perplexity-decider) / [Decider Flash v1.3](https://www.perplexity.ai/hub/blog/perplexity-decider) | Perplexity says downloadable Hugging Face weights under Apache terms, plus OpenRouter and Decisions API | Probability-bearing text/vision decisions; v1.3 adds instructed span location for extraction tasks | Perplexity-reported evaluation only; calibrate thresholds on representative data and measure false-positive/negative costs |
| [SpeakLeash Bielik-One 11B v3.1-r1](https://huggingface.co/speakleash/Bielik-One-11B-v3.1-r1) and [adapter](https://huggingface.co/speakleash/Bielik-One-11B-v3.1-r1-Adapter) | Apache-2.0 model cards; 4B, 7B, and 11B variants with merged weights and adapters | Structured decisions and probabilities for classification and assessment workflows | Release date Nov 12 per SpeakLeash schedule; use the exact model card/runtime and independently check calibration |

### Specialized multimodal embedding models

These models create vectors for retrieval, classification, and clustering rather than generating chat responses.

| Model | Availability and license | Role | Evaluation note |
|---|---|---|---|
| [Mistral Multimodal Embed (Clipstral)](https://huggingface.co/mistralai/Mistral-Multimodal-Embed) | Mistral says weights and inference code are available under Apache 2.0 | 1.2B image, video, and multilingual-text embedding model for shared-space retrieval | Mistral’s comparisons are publisher-reported; test on the target collection, resolution, languages, and latency budget |

## Open biological foundation models

These models predict biological states or treatment responses; they are research tools, not general-purpose chat models or clinical decision systems.

| Model | Availability and license | Role | Evidence boundary |
|---|---|---|---|
| [Google DeepMind CellGemma](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) · [weights](https://huggingface.co/google/cellgemma-e4b) | DeepMind says Apache 2.0; model/report linked from the announcement | Predicts gene-expression changes after candidate drugs, cytokines, CRISPR edits, and treatments | DeepMind and academic partners report lab validation in thyroid-cancer cell lines; not clinical evidence; predictions require laboratory validation |

| [NVIDIA CodonFM 5B](https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1) / [CDWT variant](https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1) | Weights under NVIDIA Open Model License; code under Apache 2.0 | Codon-resolution RNA model for sequence/expression and variant-analysis tasks; 5B parameters | NVIDIA-reported model-card results; full-precision weights alone require about 19.4 GB, so plan for accelerator memory |

## Open physical-AI models

These open-weight models produce embodied actions or trajectories rather than text-only responses.

| Model | Availability and license | Role | Evidence boundary |
|---|---|---|---|
| [NVIDIA Alpamayo 2 Edge](https://huggingface.co/nvidia/Alpamayo2-Edge) | Weights under OpenMDW-1.1; source code Apache 2.0 | 2.45B-backbone vision-language-action model for navigation-conditioned driving reasoning and trajectory prediction | Hugging Face dates the checkpoint to Nov 10, 2026; the Dec 1 NVIDIA announcement re-highlights it rather than establishing a new release |

### Capability-oriented shortlist

| Need | Models to investigate first |
|---|---|
| Fast local assistant | Ministral 3 8B, Gemma 3 12B, Qwen3 8B |
| Fast local conversational/device agent | Nemotron 3.5 Bolt E4B; optimized for multi-turn tool use and low-memory edge workloads |
| Best broad model under 32 GB | Qwen3.8-27B, Mistral Small 3.2 24B |
| Local multimodal agent (24 GB checkpoint) | Nemotron 3.5 Bolt 74B-A9B 24GB; NVIDIA’s 2-bit/mixed-precision pack, images/video, tool use; check runtime GPU headroom |
| Coding agents | Qwen4-35B-A3B, Muse Glimmer 1.5, Devstral Small 2, Qwen3-Coder, GLM-5.4 (cluster-scale, custom license), GLM-5.2 [11][15] |
| Deep reasoning | DeepSeek-R1-Distill-Qwen-32B, Qwen3.8-27B, Nemotron 3.5 Lightning |
| Multimodal work | Qwen4-35B-A3B, Muse Glimmer 1.5, Qwen3.8-27B, Gemma 3 27B, Mistral Small 3.1 [11][15] |
| Local text agent under 2B | LFM3-1.7B; NVIDIA Nemotron 3.5 ASR Streaming 0.6B for speech-only workloads |
| On-device multimodal retrieval | EmbeddingGemma 2 740M; embedding model, not a generative assistant |
| Frontier long-context multimodal agents | Qwen3.8-Flash-Next; Nemotron 3.5 Super VL; both require accelerator-class memory |
| Training transparency | OLMo 2 |
| Large-scale frontier testing | Qwen3-235B-A22B, Kimi K3, GLM-5.2, DeepSeek-R1 |

The shortlist is intentionally broader than the currently installed models. It should be used to identify candidates for controlled endpoint probes and generation-speed benchmarks, not as a claim that every model will load successfully in every runtime.

## Qwen3.8-27B spotlight

[Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) is Alibaba's 27B dense, open-weight vision-language model, released under Apache 2.0.[1] It accepts text, images, and video, and targets coding, professional work, research, and long-horizon agent tasks.[1] Its native context window is 262,144 tokens, extendable to 1M with YaRN; the checkpoint also uses multi-token prediction (MTP) and a hybrid layout combining gated DeltaNet linear-attention blocks with gated attention.[1]

The model's practical differentiator is controllable reasoning rather than a separate reasoning checkpoint: thinking is enabled by default, can be disabled, and exposes `reasoning_effort` levels of `xhigh`, `medium`, and `low`.[1] This is useful for agent loops, but the default is not ideal for interactive local use. Simon Willison's independent hands-on report found that the default `xhigh` setting can spend tens of thousands of tokens and turn simple tasks into multi-minute jobs; he recommends starting with low or no reasoning on consumer hardware.[2]

Qwen reports strong results on coding and computer-use evaluations, including 73.0 on Terminal-Bench 2.1, 61.7 on SWE-bench Pro, 84.3 on OSWorld-Verified, and 81.9 on AndroidWorld. These are vendor-reported results using different harnesses and should be treated as directional rather than directly comparable across model cards.[1] The local trade-off is compelling but not free: a Q4_K_M build is about 17 GB, while dense-model memory bandwidth and long reasoning traces can make inference feel slow even when the model fits.[2]

**Best fit:** a local multimodal coding and agent model when Apache licensing, long context, image/video input, and controllable reasoning matter. **Main caveat:** configure context length and reasoning effort explicitly; otherwise local latency and token usage can overwhelm the benefit of the compact 27B footprint.

## EKA-1 spotlight

[EKA-1](https://huggingface.co/soketlabs/EKA-1) is Soket AI's hybrid language model for math, code, reasoning, and Indian languages. The company lists 26.3B total parameters, about 3.6B active per token, and a 64K-token context. Its technical report describes a 52-layer stack with 23 Mamba-2 layers, 23 latent mixture-of-experts layers, and six Multi-Latent Attention (MLA) layers. The post-trained checkpoint and tokenizer are public under Apache 2.0; the company says it is not releasing the base checkpoint.

Release dates differ by official artifact: Soket's [launch announcement](https://soket.ai/news/eka-1-launch-and-seed-round) says the weights launched on Dec 1, the [research page](https://soket.ai/research/eka_1) is dated Dec 3, and a [Dec 5 company post](https://x.com/soketlabs/status/2129106512752889907) circulated the technical report and additional evaluation details. Soket reports 3,087 output tokens per second on one H100 at 64K generated tokens and a 23% rise in per-token latency from 1K to 64K generated tokens. These are vendor measurements, not independent results. The company says reinforcement learning is ongoing and agentic/safety evaluations will follow.

**Best fit:** experiments with open-weight hybrid architectures and Indian-language workloads. **Main caveat:** the model's strongest agentic claims remain unverified and the released post-trained checkpoint is not the base model; evaluate on local workloads and confirm the exact serving stack before deployment.

## Inkling 2 Mini spotlight

[Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) is a multimodal autoregressive looped transformer released on November 20, 2026. Its [official model card](https://thinkingmachines.ai/model-card/inkling-2-mini/) lists 26.4B total and 3.4B unique active parameters; repeated passes through the middle layers raise effective active work to 5.4B per token. It accepts text and images, supports up to 1M context, and is released under Apache 2.0 with downloadable [Hugging Face weights](https://huggingface.co/thinkingmachines/Inkling-2-Mini). The card describes a roughly 20GB mixed-precision checkpoint and local support for Apple silicon with at least 32GB of memory and DGX Spark.

Thinking Machines reports strong results on agentic coding and reasoning evaluations; these remain publisher-reported until independently reproduced with matched harnesses. The model is a local open-weight release, not a new closed-frontier model or a diffusion-based language model.

**Best fit:** local multimodal coding and agent experiments where Apache 2.0 weights and a modest checkpoint matter. **Main caveat:** the model card's active-parameter figures describe compute, not weight storage; leave memory for the runtime, context cache, and workload.

## Sarvam-105B-1711 spotlight

[Sarvam-105B-1711](https://www.sarvam.ai/blogs/sarvam-105b-1711) is a November 22 open-weight checkpoint of Sarvam's existing 105B mixture-of-experts model. Its [Hugging Face card](https://huggingface.co/sarvamai/sarvam-105b-1711) lists 10.3B active parameters and Apache-2.0 licensing; the release adds post-training for instruction following, tool calling, agent tasks, and Indian languages. Sarvam offers BF16 weights and a 65GB NVFP4 checkpoint and reports a 160K-token context. The company says the quantized version can run on one workstation-class GPU, including an RTX PRO 6000 Blackwell configuration.

Sarvam reports a 73.9 average across eight conversational-agent benchmarks at a blended $0.15 per million tokens, close to its reported scores for Gemini 3.5 Flash-Lite and Gemma 4 31B at higher listed prices. These numbers come from Sarvam's own evaluation setup, so they are not independent head-to-head results. Check hardware capacity, KV-cache/context needs, the exact input/output price mix, Indian-language performance, and tool-call reliability in a matched workload before deployment.

**Best fit:** on-premises or private enterprise voice and agent workloads where Indic-language support and Apache-2.0 weights are valuable. **Main caveat:** a 65GB checkpoint is server/workstation class despite only 10.3B active parameters; sparse activation does not make the full weight set small.

## Qwen3.8-Flash-Next spotlight

[Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) is Qwen's first open-weight release of an experimental architecture preview described as underpinning Qwen4. The model card specifies a 125B language model with 6B active parameters, plus 51B n-gram embedding parameters and a 4B multi-token-prediction (MTP) module. It is a causal language model with a vision encoder, accepts text, images, and video, and supports 262,144 tokens natively with extension up to 1M. Its architecture combines Gated DeltaNet with Qwen Sparse Attention (QSA), gated residuals, and n-gram embeddings.

The weights use the [Qwen Community License 1.0](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE), not Apache 2.0. Do not conflate this checkpoint with the managed [Qwen3.8-Flash service](https://www.qwencloud.com/models/qwen3.8-flash): Qwen describes that as a production version with 1M context by default and built-in tools. The open checkpoint remains a very large model despite its 6B active count, because the full language weights, n-gram table, and MTP module affect memory and storage.

NVIDIA publishes a third-party [NVFP4 conversion](https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4). It is not an NVIDIA-developed base model: its terms combine NVIDIA's Open Model License with the underlying Qwen Community License. NVIDIA reports the mixed-precision checkpoint is about 2.7× smaller than the BF16 source; serving and MTP support require current, explicitly versioned vLLM support. Treat its benchmarks as vendor/model-card claims and its deployment target as accelerator-backed rather than consumer-local.

**Best fit:** long-context, multimodal agent research on accelerator-backed systems. **Main caveat:** sparse activation improves compute efficiency, not the model's total memory footprint; the open-weight preview and managed production API are separate products.

## Qwen4-35B-A3B spotlight

[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) is the first verified public open-weight Qwen4 checkpoint.[11]
The Qwen team announced it on December 3 CST; the Hugging Face launch page displays December 4.[12][13]
The model is Apache-2.0, accepts text, image, and video input, and has a native 1,048,576-token context. Its card describes 35B main-model parameters and roughly 3B active per token, plus n-gram embedding and multi-token-prediction (MTP) components.[11]
The active count describes compute, not the full checkpoint's storage or memory needs.[11]

For local use, [Unsloth's Qwen4 guide](https://unsloth.ai/docs/models/qwen4) documents a 3-bit GGUF configuration around 18 GB total memory.[14]
Treat that as a configuration-specific guide, not a general guarantee; KV-cache use grows with context, and runtime/hardware support must be checked for the chosen quantization.[14]
Qwen4-Max remains a hosted model and is not part of this open-weight entry; see the [[LLM Release Tracker]].

**Best fit:** local multimodal coding and agent experiments where downloadable weights and long context matter. **Main caveat:** the full checkpoint is much larger than the 3B active-parameter figure suggests.[11]

## Muse Glimmer 1.5 spotlight

Meta's [Muse Glimmer 1.5 announcement](https://research.meta.ai/blog/muse-glimmer-1-5) and [model card](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) identify a 30B dense model with a perception encoder, image/video input, and local agent/coding use.[15][18]
The source-checked [December 18 model snapshot](model-landscape-2026-12-18.md) records full-precision and quantized weights under Apache 2.0 and notes that upstream runtime support is still landing.[15][18]
Meta also publishes a [developer model page](https://dev.meta.ai/models/muse-glimmer) and [API docs](https://dev.meta.ai/docs/muse-glimmer); inspect those before serving, because their exact runtime requirements were not reviewed in this update.[16][17]
The official Hugging Face pages for INT4, NVFP4, and GGUF variants resolve, but their individual file lists and license metadata were not re-checked in this update.[19][20][21]
Meta displays December 18, while the canonical publication timestamp is December 18 00:00 UTC (December 17 at 18:00 CST).[15][18]

Meta's benchmark and “best-in-class” language is publisher-reported, not independent validation.[15]
The base-model card is the source for the published specifications.[18]
Check the target variant's file list and license before deploying; those details were not independently verified here.[19][20][21]
The older August MuseGlimmer entry is retained as historical coverage; do not transfer its quantization or serving details to 1.5.

**Best fit:** local multimodal agent and coding workflows where downloadable weights and image/video input matter. **Main caveat:** the accessible source record does not establish a universal memory target or context limit for every variant.

## Liquid Foundation Models: LFM3 and LFM2.5

Liquid AI's [LFM3 release](https://www.liquid.ai/blog/lfm3) (October 27, 2026) is a six-model, roughly 2B-class family spanning text, vision, audio, omni, and decision specializations. Liquid describes the models as open-weight under its [LFM Open License 1.0](https://docs.liquid.ai/lfm/models/complete-library). The text model, [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B), has a 256K context window, native tool calling, and is sized at about 1 GB at 4-bit quantization. Liquid's tri-hybrid architecture combines gated short convolutions, sliding-window attention, and global attention; the company reports 22T pretraining tokens and a tool-use-focused post-training stage.

| Family member | Role | Practical note |
|---|---|---|
| [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B) | Text, local agents, tool use | 256K context; official GGUF, MLX, and ONNX exports are listed in the model library |
| [LFM3-VL-2B](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Vision-language | Image understanding; context and runtime support differ from the text model |
| [LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B) | Audio | Speech recognition, synthesis, voice chat, audio understanding, and tool calling |
| [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | Omni-modal | Text, image, video, and audio input; text or speech output |
| [d1-2B](https://huggingface.co/LiquidAI/d1-2B) / [d1-omni-2B](https://huggingface.co/LiquidAI/d1-omni-2B) | Decision models | Typed classification, routing, and scoring built from LFM3 backbones |

The broader [LFM2.5 family](https://docs.liquid.ai/lfm/models/complete-library) remains relevant for local deployment: it includes 1.2B instruction/thinking variants, a 2.6B agent model, an 8B-A1B MoE, and [LFM2.5-24B-A2B](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B) (24B total / 2B active, 131K context). Liquid reports the 2.6B model at 220 tokens/second in under 2.5 GB in its target configuration; treat that as a vendor measurement, not a portable guarantee. Runtime and modality support vary by checkpoint, so use the [official model library](https://docs.liquid.ai/lfm/models/complete-library) rather than assuming the entire family shares the text model's deployment path.

**Best fit:** small, fine-tunable local specialists, particularly where device-side latency or privacy matters. **Main caveat:** benchmark results and speed figures are vendor-reported; verify the precise model, quantization, and runtime for each workload.

## Ornith-1.5 spotlight

[Ornith-1.5](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B) is a family of open-weight models from Ornith AI focused on coding agents and end-to-end self-improvement.[3] Its training loop jointly improves task generation, scaffold construction, and solution rollouts instead of treating the task set and agent harness as fixed; the model therefore learns both how to solve tasks and how to search for solutions more effectively.[3]

The family spans a 9B dense model, a 35B-A3B mixture-of-experts (MoE) model that activates about 3B parameters per token, and a 397B MoE flagship.[3][4]
The 35B-A3B checkpoint is the practical local option: Ornith reports 67.8 on Terminal-Bench 2.1 with Terminus-2, 68.5 with Claude Code, 79 on SWE-bench Verified, and 59.6 on SWE-bench Pro.[3]
The flagship reports 86.1 on Terminal-Bench 2.1 and 86 on SWE-bench Verified, but its roughly 800 GB BF16 footprint requires multi-GPU serving.[4]

The results are promising but should be read as model-card claims: Ornith says its results are averaged over five runs, while the benchmarks use different harnesses, context windows, timeouts, and judge models.[3][4] An independent overview describes Ornith-1.5-35B-A3B as a strong coding-agent model, but also recommends starting below the full 262K context on constrained hardware and increasing it only when the workload needs it.[5]

**Best fit:** repository-level coding, terminal automation, and tool-using agents where scaffold quality and long-horizon execution matter. **Main caveat:** the 35B-A3B model is much more local-friendly than the 397B flagship, but neither should be treated as a general multimodal replacement for Qwen3.8; Ornith-1.5's center of gravity is agentic software work.

## Nemotron 3.5 Bolt spotlight

NVIDIA’s Nemotron 3.5 Bolt release is a *two-model local family*, not one checkpoint. **Bolt 74B-A9B 24GB** is a vision-language model with 74B total parameters and 9B active per token. It uses a hybrid Mamba-2/Transformer LatentMoE backbone with a C-RADIO v4-H vision encoder, accepts text, images, and video, supports up to 256K context, and is packed to a 24GB model target using IQ2_XXS expert weights plus mixed precision for other layers.[6][7] NVIDIA positions it for local tool-using agents, browsing, and terminal work; the published benchmark and speed claims are vendor-reported. The 24GB figure is a checkpoint target, not a universal runtime guarantee: NVIDIA documents RTX Spark with llama.cpp and DGX Spark with vLLM; the Hugging Face card also lists A100, H100-80GB, and Blackwell for its vLLM recipe.

**Bolt E4B 4GB** is the smaller edge model: 8B total parameters and 4B effective, post-trained from Gemma 4 E4B. It is text-only, has 64K context, and focuses on concise conversation, multi-turn tool use, instruction following, and grounding for voice/device assistants and embedded interfaces.[8][9]
The Q4_K_M GGUF is 6.18GB on disk.[10]
NVIDIA targets roughly 4GB of runtime memory in its described workloads, so the “4GB” label is not the download size.[8][9]

Both are open-weight releases under NVIDIA’s OpenMDW-1.1 terms, not Apache/MIT-licensed checkpoints. Treat capability comparisons as vendor evidence until independently reproduced.[7][9]

## Recent NVIDIA open-model releases

NVIDIA's [Nemotron 3.5 Super and Lightning release](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/) (October 14, 2026) adds **Nemotron 3.5 Super VL 120B-A12B**: 120B total parameters, 12B active, a hybrid Mamba-2/Transformer MoE, text/image/video input, and up to 1M context. Its [NVFP4 checkpoint](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4) is 75.1 GB; NVIDIA's documented one-GPU quick-start is for DGX Spark, so this is not a consumer-local 12B model despite sparse activation. The weights use OpenMDW-1.1.

On October 28, NVIDIA released [Nemotron 3.5 Transcribe 30B-A4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B), an open-weight audio model for transcription, speaker attribution, translation, and audio question-answering. Its model card describes 34B total parameters and about 4.3B active including the audio encoder, 40-language transcription, translation between 31 languages and English, 13-language speaker attribution, recordings up to an hour, and a 65,536-token context. It is offered in BF16, FP8, and NVFP4 under OpenMDW-1.1. NVIDIA's accompanying [Granary v2 dataset and curation pipeline](https://huggingface.co/datasets/nvidia/Granary-v2) reports 463,062 hours across 48 languages; check the individual source-data terms before reuse.

For low-latency speech rather than the larger promptable model, [Nemotron 3.5 ASR Streaming 0.6B](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) is a separate 600M-parameter streaming checkpoint with configurable chunk sizes and 40 language-locales. Do not conflate it with the 30B-A4B Transcribe model.

## Google open-model updates

Google's [Gemma release log](https://ai.google.dev/gemma/docs/releases) lists **EmbeddingGemma 2 740M** (October 6, 2026) as its newest open Gemma release, following **Gemma 4 12B Unified** (June 3). EmbeddingGemma 2 is an Apache 2.0, 740M-parameter multimodal embedding model that maps text, code, images, video, and audio into one 768-dimensional vector space; it is for retrieval, search, classification, and clustering, not text generation. See the [model card](https://huggingface.co/google/embeddinggemma-2) and [launch post](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/).

[Gemma 4 12B Unified](https://huggingface.co/google/gemma-4-12B) is an 11.95B dense, Apache 2.0 open-weight model with text, image, and audio input, 256K context, and multilingual support. The "Unified" architecture removes dedicated vision/audio encoders and projects raw modalities into the language model's embedding space; see Google's [Gemma 4 model card](https://ai.google.dev/gemma/docs/core/model_card_4). Google's October 28 [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) announcement describes a closed-access frontier release; no public open-weight checkpoint was identified, so it is excluded from this open-weight tracker.

## Frontier open-weight generalists

| Model | Why it matters | Main caveat |
|---|---|---|
| [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) | 1.1T-total/55B-active open-weight agent/coding generalist; Amazon positions it around speed, cost and enterprise self-hosting | Custom license, very large full checkpoint, and benchmark/inference claims are publisher-reported; not a compact local model |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Public Apache-2.0 Qwen4 checkpoint; 35B main / about 3B active, plus n-gram/MTP components; native 1M context; multimodal open generalist | Full checkpoint remains large despite sparse activation; local memory depends on quantization, context, and runtime |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Compact dense multimodal model with long context, controllable reasoning, and strong coding/agent results | Vendor-reported benchmarks; dense local inference can be bandwidth- and latency-bound |
| [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Experimental sparse, multimodal long-context architecture preview; 6B active parameters | Large total model and Qwen Community License; not a consumer-local checkpoint |
| [Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | Balanced multimodal + agentic coding model with a strong open-weight footprint | Heavier deployment than compact local specialists |
| [Gemma 4 26B A4B](https://huggingface.co/google/gemma-4-26B-A4B-it) | Strong open-weight multimodal generalist | Bigger memory footprint than smaller variants |
| [Gemma 4 12B Unified](https://huggingface.co/google/gemma-4-12B) | Best compact multimodal generalist in the Gemma 4 family | Less raw capacity than the 26B MoE model |
| [Nemotron 3.5 Super VL 120B-A12B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4) | Open 120B/12B-active multimodal agent with 1M context | NVFP4 package is 75.1 GB; accelerator-backed deployment |
| [Kimi K3](https://platform.kimi.ai/docs/guide/kimi-k3-quickstart) | Frontier open-weight model with huge context and agentic coding focus | More of a frontier pressure test than a lightweight local model |
| [Inkling-Small](https://thinkingmachines.ai/news/inkling-small/) | Open-weights MoE with 276B total parameters, 12B active, 1M-token context, and variable thinking effort | Still large and customization-oriented rather than compact |
| [Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5) | 30B dense local agent/coding model with perception encoder and image/video input; full/quantized weights recorded in the [source-checked snapshot](model-landscape-2026-12-18.md).[15][18] | Meta benchmarks are publisher-reported; context limits, per-variant files/licenses, and upstream runtime support require exact-checkpoint verification |
| [IFM K2 Horizon](https://ifm.ai/k2/press-release) | Fully open fleet spanning 0.9B to 375B, with weights, code, training data, and methods; includes local-use 32B and 36B-A4B variants | Performance claims are new and largely vendor-reported; the 375B flagship is not consumer-local |
| [Nemotron 3.5 Lightning](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/) | Open 30B MoE with 3B active parameters, optimized for fast, high-volume execution inside long-running agents | Execution specialist rather than a broad frontier generalist; benchmark and serving results are NVIDIA-reported |
| [GLM-5.3-Flash](https://huggingface.co/docs/transformers/main/en/model_doc/glm5_next) | Native multimodal 320B MoE with 18B active parameters, hybrid sparse/linear attention, and 1M context | Very large total footprint; official capability claims need independent benchmarking |
| [Qwen4-Exp](https://huggingface.co/docs/transformers/main/en/model_doc/qwen4_exp) | Qwen3.5-derived hybrid model combining gated residual streams, sparse attention, and per-layer embeddings for long-context efficiency | Experimental release; public evidence is currently stronger on architecture than end-user benchmark coverage |
| [Step-3.7-Flash](https://static.stepfun.com/blog/step-3.7-flash/) | 198B sparse MoE vision-language model with native image understanding and multi-token prediction support | Large serving requirement and limited public technical-report detail |
| [Ornith-1.5-35B-A3B](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B) | Self-improving coding-agent MoE with about 3B active parameters and strong repository-level results | Coding-focused; reported scores depend on harness and evaluation protocol |
| [Ornith-1.5-397B](https://huggingface.co/ornith-ai/Ornith-1.5-397B) | Flagship self-improving MoE with frontier-level reported coding and agentic scores | Approximately 800 GB in BF16; multi-GPU serving required |
| [Ornith-1.5-9B](https://huggingface.co/ornith-ai/Ornith-1.5-9B) | Smaller dense member for lower-resource coding-agent experiments | Less capacity than the 35B-A3B and 397B variants |
| [Ornith-1.0-35B](https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B) | Purpose-built for agentic coding and repository-level automation | Focused more on coding than broad multimodal use |
| [Qwythos-9B-Claude-Mythos-5-1M](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M) | Compact long-context reasoning model built from Claude Mythos / Fable traces | Derived model, not a broad frontier multimodal system |
| [VibeThinker-1.5B](https://huggingface.co/WeiboAI/VibeThinker-1.5B) | Tiny-model math and coding specialist | Experimental and not a general assistant |

### What to watch

- whether open-weight multimodal models keep closing the gap with proprietary frontier systems
- whether agentic coding models keep improving on terminal-heavy and repo-level tasks
- whether long-context compact models remain useful once real tool use and retrieval are layered in
- whether hybrid sparse/linear attention and multi-token prediction translate into repeatable serving gains outside vendor demos
- whether model-hub support arrives quickly enough for new releases to become reproducible local workflows
- whether Z.ai publishes further safety/technical detail and independent benchmark data for GLM-5.4; MXFP8/BF16 weights and custom license were posted Dec 23, but its large footprint and Model-as-a-Service review condition remain material deployment constraints

## Local-use quantized and fine-tuned models

This subsection is for models that matter because they can actually be run, tuned, or adapted locally.

### Current local-use watchlist

| Model / derivative | Local form | Why it matters |
|---|---|---|
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | Official Transformers checkpoint; [Unsloth GGUF](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF) and local runtimes | A 27B Apache-licensed multimodal model that fits in roughly 17 GB at Q4_K_M and can serve local coding/agent workloads |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Official checkpoint plus [Unsloth 3-bit GGUF guidance](https://unsloth.ai/docs/models/qwen4) | Local multimodal/coding candidate; Unsloth documents an approximately 18 GB total-memory 3-bit setup, but context cache and runtime add overhead |
| [Qwen3.8-Flash-Next NVFP4](https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4) | NVIDIA mixed-precision NVFP4 conversion; Qwen base model uses the Qwen Community License | Accelerator-oriented compression of a very large checkpoint; vLLM version and MTP support are specific requirements |
| [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B) | Text model; about 1 GB at 4-bit; 256K context; native tool use | Strong compact local-agent candidate; Liquid reports results on its own agent benchmarks |
| [LFM2.5-2.6B](https://huggingface.co/LiquidAI/LFM2.5-2.6B) / [LFM2.5-24B-A2B](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B) | Small dense agent and 24B/2B-active MoE options; official GGUF/MLX/ONNX exports vary by model | Confirm context, memory, and runtime on the exact variant |
| [EmbeddingGemma 2 740M](https://huggingface.co/google/embeddinggemma-2) | Apache 2.0 multimodal 768D embeddings for text, code, image, video, and audio | Retrieval/embedding model, not a generative chat model |
| [Qwythos-9B-Claude-Mythos-5-1M](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M) | Dense 9B with 1M context | Very strong candidate for local long-context reasoning and tool use |
| [Ornith-1.5-35B-A3B](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B) | MoE checkpoint; about 3B active parameters; Transformers/vLLM/SGLang support | Strong local coding-agent candidate, but start with a smaller context on constrained hardware |
| [Ornith-1.5-9B](https://huggingface.co/ornith-ai/Ornith-1.5-9B) | Dense checkpoint with local/mobile-oriented variants | Lower resource requirement, lower ceiling |
| [Ornith-1.5-397B](https://huggingface.co/ornith-ai/Ornith-1.5-397B) | Multi-GPU MoE serving; FP8/INT4 options | Not a consumer-local model despite sparse activation |
| [Ornith-1.0 family](https://huggingface.co/collections/deepreinforce-ai/ornith-10) | Dense / MoE checkpoints for local deployment | Designed for agentic coding and self-scaffolding workflows |
| [VibeThinker-1.5B](https://huggingface.co/WeiboAI/VibeThinker-1.5B) | Tiny dense checkpoint | Useful for low-cost experiments, edge cases, and fine-tune baselines |
| [Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5) | [INT4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4), [NVFP4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4), and [GGUF](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF) repository pages (reachable; file lists and license metadata not checked here) | 30B dense local agent/coding candidate; the [source-checked snapshot](model-landscape-2026-12-18.md) records full/quantized Apache-2.0 weights.[18] Exact variant memory/runtime remains unverified.[19][20][21] |
| [IFM K2 Horizon 32B](https://huggingface.co/IFM/K2-Horizon-32B-GGUF) / [MoVA 36B-A4B](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF) | Apache 2.0 local-use checkpoints; MoVA activates about 4B parameters and the fleet shares deployment interfaces across sizes | Verify quantization, context, and runtime support before treating vendor efficiency claims as measured local performance |
| [Nemotron 3.5 Lightning](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/) | NVFP4, speculative decoding with DFlash/DSpark, and deployment from RTX PCs/DGX Spark through data centers | Designed for low-latency tool calls, validation, code review, and other high-volume agent execution |
| [Nemotron 3.5 Bolt 74B-A9B 24GB](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB) | NVIDIA’s IQ2_XXS / mixed-precision 24GB checkpoint; GGUF for llama.cpp and vLLM path for DGX Spark | 74B total / 9B active multimodal agent; verify exact GPU, context, and runtime support before assuming the 24GB target |
| [Nemotron 3.5 Bolt E4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB) | 8B total / 4B effective; Q4_K_M GGUF and companion DFlash drafter | Text-only low-memory conversational/tool-use model; NVIDIA reports 3.5–4.3GB VRAM in its tested workloads |
| [Nemotron 3.5 ASR Streaming 0.6B](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | 600M streaming ASR checkpoint, OpenMDW-1.1 | Small speech-only deployment path; chunk size trades latency against accuracy |
| [Nemotron 3.5 Transcribe 30B-A4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) | BF16 / FP8 / NVFP4, 34B total / about 4.3B active | GPU-focused multilingual transcription and diarization; not a low-memory local model |
| [GLM-5.3-Flash](https://huggingface.co/docs/transformers/main/en/model_doc/glm5_next) | FP8/MTP-oriented serving path; sparse/linear attention targets lower long-context cost | Not a practical consumer-GPU model despite low active-parameter count |
| [Step-3.7-Flash](https://static.stepfun.com/blog/step-3.7-flash/) | MTP-enabled checkpoint can support speculative decoding; native VLM packaging | Designed primarily for accelerator-backed serving rather than LM Studio-class hardware |

### Local deployment notes

- GGUF support is still one of the biggest signals that a model is becoming locally useful quickly.
- For agentic work, Q4_K_M remains a practical sweet spot; overly aggressive quantization tends to hurt reasoning and tool calling.
- Fine-tuned local models are most interesting when they preserve enough general capability to remain useful outside a single benchmark.
- LM Studio-style workflows are ideal when you want to compare quantization levels and switch models quickly.
- The current conversation is less about raw downloadability and more about whether an open model can be made genuinely useful in a local agent loop with retrieval, tools, and serving optimizations.

### Local inference engines and desktop runtimes

A local inference stack runs a large language model (LLM) on hardware you control. An inference engine computes model outputs; an application programming interface (API) lets other software send requests. Desktop products may bundle an engine, API server, model manager, and user interface. These projects overlap, but sit at different layers. “Open-weight” describes model availability; it does not by itself establish that a runtime, model license, or complete training pipeline is open source.

| Project | What it is | Good fit | Trade-offs |
|---|---|---|---|
| [LM Studio](https://lmstudio.ai/docs/app) | Desktop model browser/chat app with a local API server; supports llama.cpp/GGUF (a format for quantized model weights) and MLX (Apple's machine-learning framework) on Apple silicon | Trying models and quantizations interactively, then connecting local apps through OpenAI-compatible or Anthropic-compatible endpoints | A polished desktop workflow rather than a general high-throughput serving stack; supported formats and features vary by runtime |
| [Ollama](https://docs.ollama.com/quickstart) | Local model manager and inference service with command-line interface (CLI), app workflows, and a local API | Quick setup, repeatable model pulls, and simple local development | Its OpenAI-compatible API covers a subset of the upstream API; advanced scheduling and runtime tuning are not its main focus |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Portable C/C++ inference engine and server, especially associated with GGUF quantized models | CPU/GPU hybrid inference (central processing unit plus graphics processing unit) and broad hardware choices, including Apple's Metal, NVIDIA's CUDA (Compute Unified Device Architecture), AMD's HIP (Heterogeneous-compute Interface for Portability), Vulkan, and other supported backends | More direct control means more manual selection of builds, model formats, and runtime parameters |
| [vLLM](https://docs.vllm.ai/en/latest/) | Inference library and API server designed for efficient LLM serving | GPU-backed services with concurrent users or agents; PagedAttention manages key-value (KV) cache memory efficiently, while continuous batching lets new requests join active work | More deployment and configuration work than desktop tools; check the model, accelerator, and version-specific support matrix |
| [Strata](https://github.com/Niko1221/Strata) | Specialized local inference engine focused on running large sparse mixture-of-experts (MoE) models across consumer-hardware memory | Exploring large Qwen-family models with local GPU memory supplemented by system RAM and storage; provides a local application API | A newer, narrower project; model, GPU, and operating-system support is specific, and project-reported speed/memory results need testing on the target machine |
| [NInfer](https://github.com/Neroued/ninfer) | Specialized C++/CUDA engine for selected Qwen checkpoints, with local CLI and OpenAI-/Anthropic-compatible serving APIs | Testing high-performance single-GPU inference and agent-facing serving on supported model/hardware combinations | Deliberately narrower than general runtimes: only selected artifacts and GPU configurations are supported |
| [Unsloth Desktop](https://unsloth.ai/docs/desktop) | Open-source desktop application (currently beta) for running, fine-tuning, and serving models locally | One GUI workflow for model discovery, local chat, training, and an OpenAI-compatible endpoint across supported desktop platforms | A broader model-workbench app, not a drop-in substitute for every low-level engine or production serving stack; check current model and device support |

For a fuller runtime comparison and selection checklist, see [Local Inference Engines and Serving Stacks](https://github.com/flybfree/AI-Wiki/blob/master/concepts/local-inference/local-inference.md). The main choice is workload: GUI experimentation, simple local APIs, portability and memory control, or concurrent accelerator-backed serving. OpenAI-compatible APIs ease app integration but do not guarantee identical features, tool calling, multimodal support, or request semantics across runtimes.

## Earlier public discussion (historical)

These discussion notes are retained from earlier 2026 research passes; they are not a fresh social-usage survey.

- The loudest frontier signal is still Kimi K3: community coverage keeps framing it as an open-weight pressure test against closed frontier models, especially on coding and long-context work. [YouTube coverage](https://www.youtube.com/watch?v=bcyyrnjWSEk)
- Anthropic’s open-weights position and related HN discussion show the argument has shifted from ideology to deployment policy: what should stay closed, and why. [Anthropic](https://www.anthropic.com/news/position-open-weights-models)
- The market debate is now explicitly about economics and regulation too, with HN threads on overregulating open-weight models and on low-cost open-model fine-tunes beating frontier defaults on narrow tasks. [CNBC / HN](https://www.cnbc.com/2026/07/24/nvidia-microsoft-meta-open-weight-ai-models.html) · [FermiSense](https://fermisense.com/when-machines-take-the-wheel/)
- A newer signal points to open weights being framed for local agentic use, not just benchmark wins. [Meta HN signal](https://twitter.com/finkd/status/2086754845218726027)
- The August 26 Transformers release is a useful ecosystem signal: model support landed for [Qwen4-Exp](https://huggingface.co/docs/transformers/main/en/model_doc/qwen4_exp), [GLM-5.3-Flash](https://huggingface.co/docs/transformers/main/en/model_doc/glm5_next), and [Step-3.7-Flash](https://huggingface.co/docs/transformers/main/en/model_doc/step3p7), showing that architecture support is becoming part of the competitive cycle rather than an afterthought.
- Meta’s MuseGlimmer release makes that local-agent framing concrete: its Apache 2.0 weights, multimodal tool use, quantized deployment path, and DFlash speculative decoding are aimed at always-on agents running on consumer hardware. [Meta AI Research](https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model)
- IFM’s [K2 Horizon release](https://ifm.ai/k2/press-release) expands the local/open-weight story from a single checkpoint to a coordinated fleet: 0.9B and 3.7B for constrained devices, 7B for phones, 32B and 36B-A4B for local or on-premise hosting, and 375B-A23B for enterprise workloads. The important distinction is transparency: IFM released training data, code, methods, and weights rather than weights alone.
- NVIDIA’s Nemotron 3.5 Lightning extends the local-agent framing into a system-of-models architecture: a larger model plans while a fast 30B/3B-active MoE handles repetitive execution, with NeMo Switchyard routing requests across open and proprietary models. [NVIDIA Developer](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/)
- NVIDIA released Nemotron 3.5 Bolt 74B-A9B on Oct 15 and the smaller E4B variant on Oct 23, extending the local-agent track in two directions: the 74B-A9B 24GB IQ2_XXS VLM targets multimodal local agents, while the 8B/4B-effective E4B model targets compact text-based voice/device agents. NVIDIA’s hardware and benchmark figures are vendor-reported; both checkpoints use OpenMDW-1.1 rather than Apache/MIT licensing. [74B-A9B release](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Bolt-24GB/) · [E4B release](https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/)
- Qwen3.8-27B adds a strong dense-model counterpoint: native multimodality, 262K context, Apache 2.0 licensing, and controllable reasoning in a checkpoint that can be quantized to roughly 17 GB. Independent testing confirms the capability is real but highlights the need to avoid the default `xhigh` reasoning setting for routine local tasks.[1][2]
- Ornith-1.5 shifts the open-weight discussion from self-scaffolding to broader self-improvement: the task generator, agent scaffold, and solution rollouts are optimized together. Its 35B-A3B checkpoint is the deployment-friendly member, while the 397B model is a frontier-scale coding-agent benchmark contender.[3][4]

## Progress log

- **2026-12-23** — Added Thinking Machines' TML-d24-reward-seeker-research checkpoint as a distinct gated, non-commercial research artifact, not a general open-source model. Verified the release date, model card, Hugging Face access gate, license, size/runtime guidance, and safety limitations; kept vendor-reported evaluation results attributed.
- **2026-12-21** — Refreshed the maintained open-weight snapshot with Qwen4-35B-A3B and Meta Muse Glimmer 1.5. Kept Qwen4-Max separate as hosted-only; recorded Muse Glimmer 1.5's Dec 17 CST local publication date, 30B dense architecture, image/video input, the source-checked Apache-2.0/full-and-quantized-weight claim, and upstream-runtime caveat. Linked variant repositories but left their individual file lists/licenses unverified; kept benchmark and hardware claims attributed.
- **2026-12-05** — Added EKA-1 as a first-class open-weight hybrid model using Soket AI's release page, research page, model card, and December 5 technical post. Recorded its earlier Dec 1/3 checkpoint release, Apache-2.0 post-trained weights, 26.3B/3.6B-active scale, 64K context, vendor-only long-sequence throughput claims, and pending base-model/agentic-safety results.
- **2026-12-01** — Added Amazon Ergo as a new server-scale open-weight generalist with a custom license; added CellGemma as an Apache-2.0 biology specialist with lab evidence bounded to cell lines; and recorded NVIDIA’s model wave with per-release availability distinctions. OpenAI’s Daybreak-on-Bedrock update is tracked as distribution/access, not a new model launch. Updated the interim daily briefing and release tracker.

- **2026-11-23** — Added a staged-release note for Z.ai’s GLM-5.4 Loop Transformer. At announcement, downloadable weights and license terms were not available; the Dec 23 update records the later MXFP8/BF16 weight release and custom license. The latest verified downloadable checkpoint at the time remained Sarvam-105B-1711 from Nov 22.
- **2026-11-20** — Added Inkling 2 Mini as an Apache-2.0, downloadable local multimodal model; added Ayb 0.5 as a language-specific open-weight family with CC BY-NC 4.0 terms on the Ayb-0.5-9B card. Recorded Tencent Hy4's weights as a late-November-19-CST open-heavyweight release under Tencent Hy License 1.0, not as a November 20 local-day release. Verified official release/model cards and kept vendor evaluations attributed.
- **2026-11-12** — Added Perplexity Decider v1.3/Flash v1.3 and SpeakLeash Bielik-One as specialized open-weight decision models. Perplexity's official post states Apache-licensed Hugging Face weights; Bielik-One's dated release schedule and Hugging Face model cards verify the Nov 12 release, downloadable weights, and Apache-2.0 licensing. Kept the models separate from general-purpose chat rankings and noted that calibration and publisher benchmarks need workload-specific checks.

- **2026-11-09** — Added Meituan LongCat-2.5 as an open-weight heavyweight after the official Nov 9 weights announcement and Hugging Face model card verified MIT licensing, the 1.6T/~48B scale claim, a `LongcatCausalLM` custom-code configuration, and a custom NPU serving path. Do not equate sparse active parameters with consumer-local memory requirements.

- **2026-10-28** — Added a practical local-inference runtime section covering LM Studio, Ollama, llama.cpp, vLLM, Strata, NInfer, and Unsloth Desktop; distinguished desktop/model-management tools from serving engines and linked the detailed local-inference hub.
- **2026-10-28** — Added Qwen3.8-Flash-Next and NVIDIA's NVFP4 conversion; Liquid AI's LFM3 and LFM2.5 families; Google's Gemma 4 12B Unified and EmbeddingGemma 2; and NVIDIA Nemotron 3.5 Super VL, Transcribe, and Granary v2. Corrected the open-weight/license distinctions (Qwen Community License, LFM Open License 1.0, Gemma 4 Apache 2.0, NVIDIA OpenMDW-1.1). Official model cards and release pages were verified; this is a primary-source update rather than a fresh social-usage survey, so no community-derived ranking claims are made.
- **2026-10-25** — Added both Nemotron 3.5 Bolt variants to the local-model comparison: 74B-A9B 24GB for multimodal tool-using agents and E4B for low-memory text/voice-device assistants; separated vendor memory targets from checkpoint file size and noted OpenMDW-1.1 licensing.
- **2026-09-28** — Rebuilt the reference section as a discovery-oriented two-tier table: practical sub-32 GB candidates and larger multi-GPU candidates, with separate openness, memory, capability, and discovery-value columns.

- **2026-08-10** — Last30days research says the open-weight conversation is now centered on local-agent usefulness, cost/performance, and release policy, with Kimi K3 still the loudest frontier signal.
- **2026-08-10** — Meta releases MuseGlimmer, a 30B Apache 2.0 open-weight model designed for local agent workflows, adding a strong deployment-focused counterpoint to larger frontier releases.
- **2026-08-11** — NVIDIA adds Nemotron 3.5 Lightning, an open 30B MoE with 3B active parameters, plus NeMo Switchyard for model routing; the pair makes high-volume execution a first-class open-weight deployment target.
- **2026-08-26** — Transformers adds support for Qwen4-Exp, GLM-5.3-Flash, and Step-3.7-Flash. The releases reinforce three current SOTA directions: hybrid attention for long-context efficiency, sparse MoE scale with low active compute, and native multimodal models with speculative-decoding hooks.
- **2026-08-27** — Last30days discussion was noisy and thin, but the strongest recurring signal was that open-weight progress is now being judged by licensing, deployment economics, serving efficiency, and ecosystem control—not downloadability alone.
- **2026-09-03** — IFM launches K2 Horizon, a six-model fully open fleet from 0.9B to 375B. Add it to both the frontier open-weight track and the local-use watchlist because the 32B and 36B-A4B variants target local or on-premise deployment, while the release publishes the full training and development artifacts.
- **2026-08-14–16** — Qwen3.8-27B arrives as a 27B Apache 2.0 native multimodal model with 262K native context, 1M YaRN extension, flexible reasoning control, and a strong local Q4_K_M path. Early independent testing finds excellent capability but warns that the default `xhigh` reasoning setting is impractical for many simple local prompts.[1][2]
- **2026-08-18–24** — Ornith-1.5 expands Ornith's self-scaffolding approach into an end-to-end self-improvement loop and releases 9B, 35B-A3B, and 397B open-weight variants. The 35B-A3B checkpoint is the local-use candidate; the 397B flagship targets multi-GPU frontier coding-agent evaluation.[3][4][5]
- **2026-08-04** — Inkling-Small, DeepSeek V4-Flash on a single MI300X, and Shieldstral each point to the same theme: open weights are becoming an operational/deployment story, not just a download story.
- **2026-07-15** — Agents-A1-NVFP4-MTP-GGUF adds a local agentic multimodal MoE derivative to the watchlist, showing how NVFP4/MTP packaging can make a Qwen3.5-35B-A3B-style model practical for local experiments.
- **2026-07-27** — Kimi K3 and Inkling join the open-weight frontier list, expanding the page to cover both big open frontier releases and the models likely to pressure closed-model defaults.
- **2026-07-10** — Qwen 3.6 27B arrives with GGUF support, making a flagship open-weight model viable for local multimodal use.
- **2026-06-30** — The model comparison page highlights current local frontiers like Ornith, Qwythos, VibeThinker, Qwen3.6, and Gemma 4.
- **2026-06-30** — Qwythos-9B-Claude-Mythos-5-1M shows how Claude Mythos / Fable traces can be distilled into a compact long-context reasoning model.
- **2026-06-09** — The open-weight landscape is already split between frontier generalists and task-specialist local models.

## Sources

- [Thinking Machines: Introducing Inkling-Small](../../entities/article/2026-08-04_IntroducingInkling-Small_summary.md)
- [DeepSeek V4-Flash on a Single AMD MI300X](../../entities/article/2026-08-04_DeepSeekV4FlashonaSingleAMDMI300X_summary.md)
- [Mistral’s Shieldstral 3B open-weights model](../../entities/article/2026-08-04_Mistral_sShieldstral_3Bopen-weightsmodelformultimo_summary.md)
- [A Safe Path to Open Weights](../../entities/article/2026-10-11_ASafePathtoOpenWeights_summary.md)
- [Model Comparison — Ornith, Qwythos, VibeThinker, Qwen3.6, Gemma 4](../../comparisons/2026-06-30_Ornith_Qwythos_VibeThinker_Qwen3_6_Comparison.md)
- [Summary: Inkling: Our Open-Weights Model](../../entities/article/2026-07-27_Inkling_OurOpen-WeightsModel_summary.md)
- [Summary: Kimi-K3 Releases on HuggingFace 7/27](../../entities/article/2026-07-27_Kimi-K3ReleasesonHuggingFace7_27_summary.md)
- [Summary: Meta MuseGlimmer — initial 30B open-weight release (August 2026)](../../entities/article/2026-08-10_MetaMuseGlimmer_openweights30Blocalcodingmodel_summary.md) · [Original Meta AI Research article](https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model)
- [Summary: NVIDIA Nemotron 3.5 Lightning and NeMo Switchyard](../../entities/article/2026-08-11_NvidiaNemotron3_5lightningandNeMoSwitchyard_summary.md) · [NVIDIA Developer article](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/)
- [IFM K2 Horizon press release](https://ifm.ai/k2/press-release) · [IFM K2 Horizon model collection](https://huggingface.co/collections/ifm-ai/k2-horizon)
- [Qwen3.8-27B model card](https://huggingface.co/Qwen/Qwen3.8-27B) · [official GitHub repository](https://github.com/AlibabaCloud-Official/Qwen3.8-27B)
- [Qwen4-35B-A3B model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Hugging Face Qwen4 launch post](https://huggingface.co/blog/qwen4) · [QwenLM/Qwen4 repository](https://github.com/QwenLM/Qwen4) · [Unsloth local quantization guide](https://unsloth.ai/docs/models/qwen4)
- [Meta Muse Glimmer 1.5 announcement](https://research.meta.ai/blog/muse-glimmer-1-5) · [Meta developer model page](https://dev.meta.ai/models/muse-glimmer) · [Meta API docs](https://dev.meta.ai/docs/muse-glimmer) · [30B model card](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) · [INT4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4) · [NVFP4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4) · [GGUF](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF)
- [Model Landscape Snapshot — 2026-12-18](model-landscape-2026-12-18.md) · [Dec 18 AI briefing](../ai-trends/daily-ai-intelligence-blog-2026-12-18.md) — source-checked adjacent-date context for Muse Glimmer 1.5
- [Meituan LongCat-2.5 model card and MIT license](https://huggingface.co/meituan-longcat/LongCat-2.5) · [Nov 9 weights announcement](https://x.com/Meituan_LongCat/status/2119793531393040462) · [NPU SGLang-FluentLLM deployment instructions](https://github.com/meituan-longcat/SGLang-FluentLLM/blob/longcat-2.5-npu/npu_test/ReadMe.md)
- [Qwen 3.8 27B local hands-on](https://simonwillison.net/2026/Aug/16/qwen-38-27b/)
- [Qwen4-35B-A3B model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Hugging Face Qwen4 launch post](https://huggingface.co/blog/qwen4) · [QwenLM/Qwen4 repository](https://github.com/QwenLM/Qwen4) · [Unsloth local quantization guide](https://unsloth.ai/docs/models/qwen4)
- [Meta Muse Glimmer 1.5 announcement](https://research.meta.ai/blog/muse-glimmer-1-5) · [Meta developer model page](https://dev.meta.ai/models/muse-glimmer) · [Meta API docs](https://dev.meta.ai/docs/muse-glimmer) · [30B model card](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) · [INT4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4) · [NVFP4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4) · [GGUF](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF)
- [Model Landscape Snapshot — 2026-12-18](model-landscape-2026-12-18.md) · [Dec 18 AI briefing](../ai-trends/daily-ai-intelligence-blog-2026-12-18.md) — source-checked adjacent-date context for Muse Glimmer 1.5

### Numbered citations

IDs [1]–[10] support the existing Qwen3.8, Ornith, and Nemotron entries; IDs [11]–[15] and [18]–[21] support the December 21 Qwen4 and Muse Glimmer update.

[1] https://huggingface.co/Qwen/Qwen3.8-27B
[2] https://simonwillison.net/2026/Aug/16/qwen-38-27b
[3] https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
[4] https://huggingface.co/ornith-ai/Ornith-1.5-397B
[5] https://www.mindstudio.ai/blog/ornith-1-5-moe-model-release
[6] https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Bolt-24GB
[7] https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB
[8] https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
[9] https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
[10] https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
[11] https://huggingface.co/Qwen/Qwen4-35B-A3B
[12] https://x.com/Alibaba_Qwen/status/2128672205282435077
[13] https://huggingface.co/blog/qwen4
[14] https://unsloth.ai/docs/models/qwen4
[15] https://research.meta.ai/blog/muse-glimmer-1-5
[16] https://dev.meta.ai/models/muse-glimmer
[17] https://dev.meta.ai/docs/muse-glimmer
[18] https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
[19] https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
[20] https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
[21] https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- [Qwen3.8-Flash-Next model card](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) · [NVIDIA NVFP4 conversion](https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4)
- [Liquid AI LFM3 announcement](https://www.liquid.ai/blog/lfm3) · [Complete LFM model library](https://docs.liquid.ai/lfm/models/complete-library) · [LFM2.5-24B-A2B release](https://www.liquid.ai/blog/lfm2-5-24b-a2b) · [LFM2.5-2.6B release](https://www.liquid.ai/blog/lfm2-5-2-6b)
- [Google Gemma release log](https://ai.google.dev/gemma/docs/releases) · [Gemma 4 model card](https://ai.google.dev/gemma/docs/core/model_card_4) · [EmbeddingGemma 2 model card](https://huggingface.co/google/embeddinggemma-2) · [EmbeddingGemma 2 launch post](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/)
- [NVIDIA Nemotron 3.5 Super and Lightning](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/) · [Super VL NVFP4 model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4)
- [NVIDIA Nemotron 3.5 Transcribe and Granary v2](https://huggingface.co/blog/nvidia/nemotron-transcribe-granary) · [Transcribe model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) · [Granary v2 dataset](https://huggingface.co/datasets/nvidia/Granary-v2) · [600M streaming ASR model](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b)
- [Gemini 4 Carbon announcement — proprietary, not an open-weight entry](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/)
- [Inkling 2 Mini release](https://thinkingmachines.ai/news/inkling-2-mini/) · [official model card](https://thinkingmachines.ai/model-card/inkling-2-mini/) · [downloadable weights](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Ayb 0.5 announcement](https://huggingface.co/blog/Metric-AI/ayb-05-intro) · [Ayb-0.5-9B card and license](https://huggingface.co/Metric-AI/Ayb-0.5-9B)
- [Tencent Hy4 weights](https://huggingface.co/tencent/Hy4) · [Tencent Hy4 flash weights](https://huggingface.co/tencent/Hy4-flash) · [Tencent Hy License](https://huggingface.co/tencent/Hy4/blob/main/LICENSE) · [full-weight release post timestamped Nov 20 UTC / Nov 19 CST](https://x.com/TencentHunyuan/status/2123625549147070538)
- [LLM Release Tracker](https://github.com/flybfree/AI-Wiki/blob/master/concepts/llm-models/2026-07-10_LLMReleaseTracker.md)
- [LLM Model Evolution](https://github.com/flybfree/AI-Wiki/blob/master/concepts/llm-models/2026-06-10_LLMModelEvolution.md)
- [Inference Layer: Quantized Models, GGUF, and Local Use](https://github.com/flybfree/AI-Wiki/blob/master/concepts/self-improving-ai-loops/2026-06-10_Lesson2_InferenceLayer.md)
- [Local Inference Engines and Serving Stacks](https://github.com/flybfree/AI-Wiki/blob/master/concepts/local-inference/local-inference.md)
- [LM Studio documentation](https://lmstudio.ai/docs/app) · [local server](https://lmstudio.ai/docs/developer/core/server)
- [Ollama local documentation](https://docs.ollama.com/quickstart)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [vLLM documentation](https://docs.vllm.ai/en/latest/)
- [Strata](https://github.com/Niko1221/Strata)
- [NInfer](https://github.com/Neroued/ninfer)
- [Unsloth Desktop documentation](https://unsloth.ai/docs/desktop) · [GitHub](https://github.com/unslothai/unsloth)

## Related navigation

- [AI Research Wiki — Topic Index](https://github.com/flybfree/AI-Wiki/blob/master/wiki-topic-index-github.md)
