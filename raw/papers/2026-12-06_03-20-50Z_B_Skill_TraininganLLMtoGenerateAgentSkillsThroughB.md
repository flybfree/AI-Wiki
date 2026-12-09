---
title: B-Skill: Training an LLM to Generate Agent Skills Through Bayesian Updating
published: 2026-12-06T03:20:50Z
authors: Xinyi Wang, Jinyi Han, Zishang Jiang, Tingyun Li, Jiaqing Liang
url: http://arxiv.org/abs/2612.09352v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# B-Skill: Training an LLM to Generate Agent Skills Through Bayesian Updating

## Abstract
Skills allow large language model (LLM) agents to reuse experience across related tasks. However, the same skill may help one model but harm another, so skill utility depends on the model that follows it. Generating or revising a skill should therefore use that model's behavior. We formulate this process as generalized Bayesian updating. Supervised fine tuning (SFT) defines a prior over plausible candidates, while paired executions provide behavioral evidence about their effects on the recorded source task. Based on this formulation, we propose Bayesian-Skill (B-Skill), a method that trains an LLM to generate or revise a skill from a task, a trajectory, and an optional existing skill. SFT first teaches the LLM to generate plausible candidates, and reinforcement learning (RL) then uses the resulting posterior preference to train it to produce skills that improve agent behavior. Across models and benchmarks, skills produced by the trained LLM consistently improve evaluation models over strong baselines and adapt to different model behaviors. Our code is available on GitHub: https://github.com/ViviqwerAsd/B-Skill.

## Metadata
- **Published**: 2026-12-06T03:20:50Z
- **Authors**: Xinyi Wang, Jinyi Han, Zishang Jiang, Tingyun Li, Jiaqing Liang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.09352v1)