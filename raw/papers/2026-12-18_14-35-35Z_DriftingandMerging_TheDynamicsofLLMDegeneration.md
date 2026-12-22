---
title: Drifting and Merging: The Dynamics of LLM Degeneration
published: 2026-12-18T14:35:35Z
authors: Xin Du, Shan Yin, Bin He
url: http://arxiv.org/abs/2612.30866v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Drifting and Merging: The Dynamics of LLM Degeneration

## Abstract
An LLM can continue generating long after its output has stopped making meaningful progress. What determines whether generation continues to develop the text or becomes generic, incoherent, or repetitive? Since Holtzman et al. (2020), much research has focused on decoding and fine-tuning methods to reduce these problems, but how they develop during generation remains poorly understood. We organize these forms of text degeneration through two autoregressive effects: drifting moves the distribution of generated text away from the natural-language distribution, while merging makes predictions from different histories increasingly similar. To test this framework quantitatively, we focus on persistent repetition, whose onset is relatively easy to identify. We call this onset time the collapse time. We define and measure drifting and merging times, $τ_{\mathrm{drift}}$ and $τ_{\mathrm{merge}}$, from prompts alone and use them to predict collapse time. Across 16 models, five corpora, and five attention temperatures, a regression using these two timescales explains 93.8% of the variance in mean log collapse time on the fitting data. Guided by this analysis, we propose a simple fine-tuning objective that increases $τ_{\mathrm{merge}}$. This increases Llama-3.1-8B's geometric-mean collapse time to $5.52\times$ its original value with zero additional data.

## Metadata
- **Published**: 2026-12-18T14:35:35Z
- **Authors**: Xin Du, Shan Yin, Bin He
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.30866v1)