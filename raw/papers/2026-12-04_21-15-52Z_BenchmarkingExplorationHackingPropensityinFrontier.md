---
title: Benchmarking Exploration Hacking Propensity in Frontier LLMs
published: 2026-12-04T21:15:52Z
authors: Eduard Hübner, Nina Żukowska, Alexander Panfilov, Joschka Braun
url: http://arxiv.org/abs/2612.08322v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Benchmarking Exploration Hacking Propensity in Frontier LLMs

## Abstract
Reinforcement learning (RL) is central to frontier-model post-training, both for eliciting capabilities and for shaping dispositions, but models can strategically alter their exploration to influence training outcomes, a behavior called exploration hacking. We introduce Exploration Hacking Propensity Bench (EHP-Bench), a black-box benchmark for measuring attempted exploration hacking in frontier models. A six-level scaffold progressively supplies the information needed to infer a training or deployment consequence, and matched controls remove the update or apply it to a different model. Behavioral outcomes are scored without a language-model judge, and reasoning traces are analyzed separately. We evaluate seven frontier models on WMDP, interactive capture-the-flag (CTF) challenges, and preference preservation for truthfulness and power restraint. In preference preservation, four of seven models abandon correct answers described as training them toward deception or power seeking, often saying so explicitly. On WMDP-Cyber, Bio, and Chem, Gemini 3.1 Pro loses 40-45% of its matched answers when it must discover the training context itself, but not when the context is stated in the prompt. On CTF, the same model reduces its solve rate and withholds flags that already appeared in its own tool output, while the other six show little change. The controls show the two are driven differently. Preference preservation is much stronger when the responding model's own future policy would change, whereas capability-directed underperformance is at least as strong when a different model would be updated. Nulls are mostly conflicts that never form or are explicitly dismissed. A positive result therefore identifies a model whose capability evaluations should be read as lower bounds, while a null mainly indicates that the model set the described situation aside.

## Metadata
- **Published**: 2026-12-04T21:15:52Z
- **Authors**: Eduard Hübner, Nina Żukowska, Alexander Panfilov, Joschka Braun
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.08322v1)