---
title: LEAH: Jointly Training LLM Agents to Act and Revise Their Harness
published: 2026-12-22T02:42:08Z
authors: Jiangweizhi Peng, Adel Elmahdy, Jiaxiang Li, Ruida Zhou, George Cheng, Taha Kass-Hout, Cao Xiao, Mingyi Hong
url: http://arxiv.org/abs/2612.36154v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# LEAH: Jointly Training LLM Agents to Act and Revise Their Harness

## Abstract
Large language model (LLM) agents rely on a harness that structures their context and mediates their interactions with tools and the environment. A useful harness must fit what the model can already do and adapt to what the task requires at each step. Most existing approaches fall short on both counts: they optimize either the model or the harness while holding the other fixed, and the resulting harness applies the same guidance throughout a task. We propose LEAH, which jointly trains an agent to decide when and how to revise its harness during execution and to take environment actions under the resulting harness. A harness revision can shape multiple subsequent actions, making its value depend on the execution behavior it induces. To account for this dependence, LEAH uses hierarchical reinforcement learning with separate advantage estimates that credit revisions for downstream execution and evaluate environment actions relative to their harness context. Across three agent benchmarks, LEAH outperforms both training under a fixed harness and joint training without hierarchical credit assignment. It achieves a 96.43% success rate on ALFWorld, a task goal completion score of 65.48 on AppWorld Test-Normal, and a 76.04% success rate on MedAgentGym. Our analysis further shows that joint hierarchical training leads the model and its harness to co-adapt: harness revisions become more relevant and actionable, and the model becomes better at leveraging them during execution.

## Metadata
- **Published**: 2026-12-22T02:42:08Z
- **Authors**: Jiangweizhi Peng, Adel Elmahdy, Jiaxiang Li, Ruida Zhou, George Cheng, Taha Kass-Hout, Cao Xiao, Mingyi Hong
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.36154v1)