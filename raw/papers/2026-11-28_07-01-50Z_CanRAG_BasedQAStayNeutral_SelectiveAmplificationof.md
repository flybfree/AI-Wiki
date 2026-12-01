---
title: Can RAG-Based QA Stay Neutral? Selective Amplification of Informational Bias over Politically Framed Sources
published: 2026-11-28T07:01:50Z
authors: Eason Lai, Xiandong Zou, Yujia Hu, Michael Sejr Schlichtkrull, Wei Gao, Rui Cao
url: http://arxiv.org/abs/2611.38590v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Can RAG-Based QA Stay Neutral? Selective Amplification of Informational Bias over Politically Framed Sources

## Abstract
Informational bias arises when media articles selectively include or emphasize facts to shape readers' interpretations. This poses risks for retrieval-augmented generation (RAG) systems: when retrieved articles present divergent political leanings, it remains unclear whether RAG systems exhibit selective bias by inheriting or amplifying informationally biased facts from particular sources. We introduce PoliFrameQA, a fact-level benchmark for analyzing informational bias in RAG-based question answering. Each question is paired with articles from different political leanings. For every leaning we obtain a reference answer grounded in that leaning's article alone, decompose it into atomic facts, and annotate which of those facts reflect informationally biased framing. To scale annotation, we propose a two-stage pipeline for identifying informationally biased facts. Experiments on RAG systems with open- and closed-source LLMs show that these systems inherit informational bias and selectively amplify bias from certain political leanings, while general bias mitigation methods yield no Pareto improvements in the coverage-bias trade-off.

## Metadata
- **Published**: 2026-11-28T07:01:50Z
- **Authors**: Eason Lai, Xiandong Zou, Yujia Hu, Michael Sejr Schlichtkrull, Wei Gao, Rui Cao
- **Source**: [ArXiv Link](http://arxiv.org/abs/2611.38590v1)