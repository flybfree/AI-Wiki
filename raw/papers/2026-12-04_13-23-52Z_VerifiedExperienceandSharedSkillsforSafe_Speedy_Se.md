---
title: Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents
published: 2026-12-04T13:23:52Z
authors: Guangyuan Wang, Wei Deng, Langlin Wan, Yinling Zhang, Shilong Liu
url: http://arxiv.org/abs/2612.07455v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents

## Abstract
Coding agents often meet similar failures across sessions, yet a new session usually starts without what earlier sessions learned. We present the self-evolution layer of S-Code, an open-source coding harness that turns an agent's verified repairs into short reusable lessons, called Experiences, while model weights and agent code stay fixed. The harness distills a candidate Experience when a failing check passes after an edit and admits it to later sessions only after approval; a published Skill reaches other agents once two evaluators other than its publisher report qualifying results. On recurring coding and terminal tasks, Experiences raised success over no memory by 10.6 and 12.0 percentage points at two call budgets, both significant after Holm correction, and used 22 to 23% fewer model calls per solved task. Their success also exceeded that of a summary memory built from the same source runs in every suite and at both budgets. Gains were largest on targets that share the source procedure and smaller on adapted subsets of nine public benchmarks. A coding agent's verified repairs can thus become lessons that it and its team reuse under explicit control. Project page: https://al2wang.github.io/s-code/

## Metadata
- **Published**: 2026-12-04T13:23:52Z
- **Authors**: Guangyuan Wang, Wei Deng, Langlin Wan, Yinling Zhang, Shilong Liu
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.07455v1)