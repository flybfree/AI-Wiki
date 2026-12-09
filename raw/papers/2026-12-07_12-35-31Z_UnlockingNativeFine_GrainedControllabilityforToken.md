---
title: Unlocking Native Fine-Grained Controllability for Token-Efficient Reasoning in LLMs and MLLMs
published: 2026-12-07T12:35:31Z
authors: Weiyang Huang, Xuefeng Bai, Kehai Chen, Yibin Chen, Min Zhang
url: http://arxiv.org/abs/2612.10965v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Unlocking Native Fine-Grained Controllability for Token-Efficient Reasoning in LLMs and MLLMs

## Abstract
Reasoning difficulty varies across tasks and evolves during problem solving, yet LLMs and MLLMs typically offer only coarse, preset modes, with finer-grained control often incurring additional post-training or supervision-construction costs. In this work, we reveal and harness native fine-grained controllability in existing models for token-efficient reasoning. Specifically, we find that a pre-inserted reasoning-termination boundary shapes subsequent reasoning behavior, and that selectively masking the model's attention to this boundary enables explicit, fine-grained adjustment of reasoning effort without parameter updates. This controllability is observed in LLMs and MLLMs across multiple model scales, including both full-attention and hybrid-attention architectures. Building on these findings, we establish an explicit reasoning-effort control interface, on which we build uncertainty-driven, step-level effort allocation at test time and structured effort-diverse rollout sampling for reinforcement learning. Experiments across 13 model configurations and 8 benchmarks show up to 77.6% fewer tokens than native thinking, with mean relative token reductions of 32.9% and 35.4% and accuracy gains of 2.3 and 0.4 percentage points in textual and multimodal reasoning, respectively. Our rollout strategy further improves AIME24/25 accuracy by 1.7 percentage points on average over existing RL baselines while generating fewer tokens. Our code is available at https://github.com/byxw13/Native-Fine-Grained-Controllability-for-Token-Efficient .

## Metadata
- **Published**: 2026-12-07T12:35:31Z
- **Authors**: Weiyang Huang, Xuefeng Bai, Kehai Chen, Yibin Chen, Min Zhang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.10965v1)