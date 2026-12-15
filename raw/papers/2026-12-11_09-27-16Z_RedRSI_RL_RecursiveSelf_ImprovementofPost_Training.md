---
title: RedRSI-RL: Recursive Self-Improvement of Post-Training Infrastructure via Memory-Driven Evolving Workflows and Runtime Co-Design
published: 2026-12-11T09:27:16Z
authors: Junyi Chen, Juntong Wu, Rui Yang, Benzhe Ning, Siqi Fan, Yifei Liu, Junbin Pan, Liujie Zhang, Weihang Chen
url: http://arxiv.org/abs/2612.18215v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# RedRSI-RL: Recursive Self-Improvement of Post-Training Infrastructure via Memory-Driven Evolving Workflows and Runtime Co-Design

## Abstract
Recursive self-improvement (RSI) via coding agents offers a promising paradigm for automating ML infrastructure iteration. In our production post-training and reinforcement learning (RL) stack, tightly coupling distributed training (Megatron-LM), rollout sampling (SGLang), asynchronous orchestration (Ray), and online weight synchronization, deploying coding-agent RSI exposed two practical bottlenecks: (1) static, stateless workflows stall as bottlenecks shift across tasks and stages, while serial agents leave GPUs idle and uncoordinated parallel agents collide on shared code; and (2) static launch bindings waste 34%-86% of trial time on cold restarts and prevent live adaptation as sequence lengths and rollout loads drift mid-training. We introduce RedRSI-RL, an algorithm-system co-designed RSI framework unifying: (i) memory-driven self-evolving multi-agent workflows, backed by persistent cross-run infrastructure and orchestration memory to plan stages, enforce guarded verification, and allocate parallel specialist agents across disjoint code scopes and GPU slices; and (ii) in-engine hot-tuning, testing candidate operators or configurations directly inside a running job before committing, avoiding full-job restarts via multi-tier state residency while enabling online RL rollout co-adaptation (1.12x vs. static and 1.55x vs. cold search on 3-stage SFT; 6.09x wall-clock speedup on a 320-step MoE curriculum). Evaluated across four post-training scenarios on 24 GPUs, RedRSI-RL consistently outperforms InfraRSI and Codex(/goal), reaching 1.34x (46.8% Train MFU) on production 8xH800 RL (DAPO), 1.53x on Clip-Cov, and 3.18x higher throughput on Inkling-2-Mini. Moreover, extending RedRSI-RL to autonomous data construction and filtering inside the training loop lifts Qwen3-0.6B closed-book QA accuracy to 36.92% Val F1 (6.52x).

## Metadata
- **Published**: 2026-12-11T09:27:16Z
- **Authors**: Junyi Chen, Juntong Wu, Rui Yang, Benzhe Ning, Siqi Fan, Yifei Liu, Junbin Pan, Liujie Zhang, Weihang Chen
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.18215v1)