---
title: "Model Landscape Snapshot — 2026-12-18"
date: "2026-12-18"
type: model-snapshot
status: "Local-date checked against first-party publication timestamps; INTELLECT-4 added in a Dec 20 correction; benchmark claims remain attributed"
tags: [ai-models, frontier-models, model-releases, open-weights, multimodal, agents]
sources:
  - "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
  - "https://deepmind.google/models/model-cards/gemini-helium/"
  - "https://openai.com/index/introducing-gpt-live-1-2/"
  - "https://deploymentsafety.openai.com/gpt-live-1-2"
  - "https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/"
  - "https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B"
  - "https://research.meta.ai/blog/muse-glimmer-1-5"
  - "https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B"
  - "https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/"
  - "https://developers.google.com/health-ai-developer-foundations/embeddinggemma-biomed/model-card"
  - "https://www.primeintellect.ai/blog/intellect-4"
  - "https://huggingface.co/PrimeIntellect/INTELLECT-4"
---

# Model Landscape Snapshot — 2026-12-18

**Scope:** model announcements whose first-party publication falls within Friday, December 18, 2026, 00:00–23:59 America/Chicago, plus clearly labeled adjacent-day releases. A page’s displayed calendar date is not silently substituted for a timestamp that maps to a different local day. This is a release-status snapshot, not an independent benchmark ranking.

## Executive read

The local-date roster includes a fast hosted general model, a realtime audio/video model, a 284B open-weight agent model, and smaller coding specialists. No new general-purpose OpenAI flagship was verified on December 18 CST. A late first-party check on December 20 found that Prime Intellect’s INTELLECT-4 had been omitted from the original release sweep; this correction is reflected below. Mistral 5 Nano/Flash and Meta Muse Glimmer 1.5 remain adjacent-date releases.

## Closed frontier and hosted models

### Google Gemini Helium — released December 18 CST

Google’s [announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) and [model card](https://deepmind.google/models/model-cards/gemini-helium/) describe Gemini Helium as a model adapted from Gemini Hydrogen for high-volume, latency-sensitive work, parallel subagents, coding, and everyday tasks. Google lists a 1-million-token context and availability through Gemini API / AI Studio and Google products. It is hosted; no public model weights or open license were identified. Google reports lower token use and faster execution relative to Hydrogen, which remain vendor claims until independently reproduced.

### OpenAI GPT-Live-1.2 — released December 18 (voice/video specialist)

OpenAI’s [release post](https://openai.com/index/introducing-gpt-live-1-2/) adds native full-duplex video to its realtime voice model: it can listen, speak, and process live video concurrently. It powers ChatGPT voice for paid tiers, audio-only GPT-Live-1.2 Quip for Free/Go, Codex voice, and the API (full-duplex video is available through the API). The [system card](https://deploymentsafety.openai.com/gpt-live-1-2) documents safeguards and classifies the system as high for biological and chemical capabilities based on its evaluations. This is a hosted proprietary modality release, not a new general-purpose flagship; no downloadable weights were identified.

## Open heavyweight scale

### Prime Intellect INTELLECT-4 — released December 18 CST; 284B open-weight

Prime Intellect’s [December 18 announcement](https://www.primeintellect.ai/blog/intellect-4) and [Hugging Face model card and weights](https://huggingface.co/PrimeIntellect/INTELLECT-4) describe INTELLECT-4 as a text-only, 284B-total / 13B-active Mixture-of-Experts model with a 1M-token context, released under the **MIT license**. It was post-trained from DeepSeek-V4-Flash-Base for long-horizon agentic work and is designed for Prime Agent, the company’s recursive-language-model harness. The company reports 54.3% across its chosen benchmark set; this is a publisher-reported aggregate, and INTELLECT-4 was evaluated in its native harness while comparison models used other harnesses, so the result is not a clean apples-to-apples ranking.

[Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) remain adjacent-day context: Mistral dates their announcement to December 17, not December 18. They should not be relabeled as target-day launches.

NVIDIA’s [Nemotron-Labs Cascade-3](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/) is a substantial open-weight release, but at 30B total / 3B active parameters it belongs in the smaller customization tier rather than open-heavyweight scale.

## Open-weight customization and local agents

### NVIDIA Nemotron-Labs Cascade-3 — released December 18 CST

NVIDIA’s research post is timestamped December 18 at 00:00 Pacific, which is 02:00 CST. The [Hugging Face model card and weights](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B) identify a 30B mixture-of-experts model with 3B active parameters, aimed at coding and tool use. The weights use **OpenMDW-1.1**, not Apache or MIT, and the Transformers instructions require custom code (`trust_remote_code=True`). NVIDIA says training and data details will follow in a fuller technical report; benchmark and capability claims are not yet independent evidence.

### Meta Muse Glimmer 1.5 — adjacent local date: December 17, 18:00 CST

Meta’s [announcement](https://research.meta.ai/blog/muse-glimmer-1-5) and [model card](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) display a December 18 date, while the canonical `article:published_time` is 2026-12-18 00:00 UTC, or December 17 at 18:00 CST. It is therefore not counted as a December 18 CST release, but remains a major adjacent-day entrant: 30B dense causal language model with a perception encoder, image/video inputs, local-inference targets, and **Apache 2.0** weights in full precision and quantized variants. Meta supplies a dedicated getting-started path; the model card notes that native support in upstream runtimes is still landing. Meta’s benchmark and “best-in-class” claims are publisher-reported.

## Specialist models — adjacent local date

### EmbeddingGemma for Biomedicine — December 17 CST

Google’s [launch post](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/) has a canonical publication timestamp of December 17 at 17:00 UTC (11:00 CST). The [model card](https://developers.google.com/health-ai-developer-foundations/embeddinggemma-biomed/model-card) describes a 740M-parameter biomedical embedding model and smaller text / text-vision variants for retrieval and classification across medical imagery, clinical text, health records, literature, and single-cell data. Downloads are available, but use is governed by Health AI Developer Foundations terms and prohibited-use policy; do not describe this as Apache/MIT. It is a domain-specific research/developer model, not a general-purpose assistant or clinically validated product. Google's 26-of-27 benchmark comparison is a vendor-reported result.

## Architecture and availability checks

- **Diffusion and multimodal releases:** no qualifying December 18 CST release was identified in the targeted official-source sweep. A surfaced arXiv diffusion-drafting paper, [SoloSpec](https://arxiv.org/abs/2612.23239), is dated December 14 and is neither a December 18 model launch nor an approved paper keep.
- **Weights versus hosted access:** Gemini Helium and GPT-Live-1.2 are hosted; INTELLECT-4, Cascade-3, and Muse Glimmer 1.5 have downloadable weights under different licenses and with distinct runtime/harness requirements; EmbeddingGemma is a specialist checkpoint under HAI-DEF terms.
- **Evidence boundary:** Google, OpenAI, Meta, NVIDIA, and Prime Intellect benchmark comparisons above are attributed to the publishing teams. INTELLECT-4 uses its native harness while comparison models use other harnesses. This page does not infer that a public checkpoint is fully open-source from weight availability alone.

## Related pages

- [LLM Models Hub](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/llm-models/llm-models-hub.md)
- [Open-Source Models State of the Art](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/llm-models/OpenSourceModelsStateOfTheArt.md) — preceding maintained open-model snapshot, updated December 5
- [Daily AI Intelligence Briefing — 2026-12-18](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/ai-trends/daily-ai-intelligence-blog-2026-12-18.md)
