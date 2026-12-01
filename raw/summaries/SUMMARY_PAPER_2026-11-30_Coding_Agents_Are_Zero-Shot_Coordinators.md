---
title: Coding Agents Are Zero-Shot Coordinators
url: http://arxiv.org/abs/2611.37528v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_14-29-39Z_CodingAgentsAreZero_ShotCoordinators.md
generated_at: 2026-11-30 21:24
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper investigates zero-shot coordination (ZSC), the ability of independently developed agents to cooperate with unseen partners, including humans. It finds that the long-standing difficulty of ZSC on benchmarks such as Overcooked V2 and Yokai is addressed simply by increasing the general capability of large language models: coding agents, which pair an LLM with an off-the-shelf coding harness, achieve state-of-the-art results by generating policies as code and refining them using only self-play feedback. The authors further extend ZSC to settings where humans pre-agree on conventions without joint training (e.g., Hanabi) by providing agents with shared conventions in natural language, yielding strong cross-play against bots trained on human gameplay.

## Key Takeaways
- Current ZSC methods rely on restrictive assumptions and are either difficult to apply or perform poorly on Overcooked V2 and Yokai, which led to the expectation that further progress required algorithmic innovation.
- Coding agents reach state-of-the-art results on both benchmarks by generating policies as code and refining them using only self-play feedback, showing that increased general LLM capability is sufficient rather than new coordination algorithms.
- Standard ZSC overlooks human settings where players pre-agree on conventions without joint training; supplying shared conventions in natural language lets coding agents outperform baselines in Hanabi cross-play with the Will-Hanabi bot, and using the generated policies to guide convention selection during self-play achieves the highest cross-play with both the Will-Hanabi and AH2AC2 bots trained on human gameplay logs.

## Context
Zero-shot coordination is a central problem in multi-agent AI and human-AI interaction: agents trained separately must still cooperate with partners they never encountered during training. The field has historically pursued algorithmic fixes, but this work reframes the problem as one that may be largely solved by scaling general LLM capability rather than by bespoke coordination methods. This matters because it challenges the assumption that ZSC requires specialized algorithms and points toward general-purpose agents that can adapt to unseen partners.

## Implications
For practitioners, the results suggest that pairing strong LLMs with coding harnesses is a practical route to robust coordination without joint training or restrictive assumptions. For the field, it opens a path toward agents that can align with human conventions in games and other cooperative settings, and it provides a template for evaluating and selecting shared conventions. The released code and benchmark results make these approaches reproducible and extendable to new cooperative domains.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37528v1)
