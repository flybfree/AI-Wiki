---
title: Coding Agents Are Zero-Shot Coordinators
published: 2026-11-27T14:29:39Z
authors: Shashank Reddy Chirra, Ryo Nakahashi, Shimon Whiteson, Jakob Foerster
url: http://arxiv.org/abs/2611.37528v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Coding Agents Are Zero-Shot Coordinators

## Abstract
Zero-shot coordination (ZSC) requires independently developed agents to cooperate with unseen partners, including humans. Current methods make progress towards this goal, but rely on restrictive assumptions. On benchmarks such as Overcooked V2 and Yokai, they are either difficult to apply or, even when applicable, perform poorly. This led to an expectation that further progress requires algorithmic innovation. Surprisingly, we find that these challenges are addressed with an increase in the general capability of large language models (LLMs). Coding agents, which pair an LLM with an off-the-shelf coding harness, achieve state-of-the-art results on both benchmarks by generating policies as code and refining them using only self-play feedback. Further, ZSC aims to enable coordination with humans, yet its standard formulation overlooks settings where humans pre-agree on conventions without joint training (e.g, Hanabi). Towards this, we extend ZSC by providing agents with shared conventions in natural language. In Hanabi, given conventions used by human players, coding agents outperform baselines in cross-play with the Will-Hanabi bot. Finally, we use the generated policies to guide convention selection during self-play, achieving the highest cross-play with both the Will-Hanabi and the AH2AC2 bots trained on human gameplay logs. Code is available at https://shshnkreddy.github.io/coding-agent-zsc.

## Metadata
- **Published**: 2026-11-27T14:29:39Z
- **Authors**: Shashank Reddy Chirra, Ryo Nakahashi, Shimon Whiteson, Jakob Foerster
- **Source**: [ArXiv Link](http://arxiv.org/abs/2611.37528v1)