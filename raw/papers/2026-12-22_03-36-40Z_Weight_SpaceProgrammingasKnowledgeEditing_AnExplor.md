---
title: Weight-Space Programming as Knowledge Editing: An Exploratory Study of Agent Strategies
published: 2026-12-22T03:36:40Z
authors: Nikolai Bolik, Artur Andrzejak
url: http://arxiv.org/abs/2612.36214v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Weight-Space Programming as Knowledge Editing: An Exploratory Study of Agent Strategies

## Abstract
Takehi et al. (2026) have shown that frontier language models can read and edit the weights of small networks without gradient-based training. We ask which strategies agents use when they apply this ability to knowledge editing, a task with well established evaluation and established methods. We first examine whether general weight reading abilities only emerge with newer models. We then let agents edit in a gradient-free sandbox with the goal to change next-token predictions in Pythia-14M and furthermore insert counterfactual facts into GPT-2 XL. Despite their claimed ability to read weights, agents largely fall back on editing methods retrieved from their parametric knowledge rather than deriving new constructions from what they measure and read in the model. We consolidate the agents' most novel constructions into a general editing method, which reduces collateral change at ROME's efficacy, while their more unusual mechanisms transfer only partly.

## Metadata
- **Published**: 2026-12-22T03:36:40Z
- **Authors**: Nikolai Bolik, Artur Andrzejak
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.36214v1)