---
title: On Second Thought: Refusal Recovery in Looped Language Models
published: 2026-12-16T16:41:07Z
authors: Alan Đurđević, Petar Štika, Laura Majer, Jona te Lintelo, Pin-Yu Chen, Stjepan Picek
url: http://arxiv.org/abs/2612.26922v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# On Second Thought: Refusal Recovery in Looped Language Models

## Abstract
Looped language models enable latent reasoning by repeatedly applying a shared set of parameters, yet the implications of this design for safety remain largely unexplored. In particular, it is unclear whether parameter sharing across loops gives rise to shared safety mechanisms, and how repeated computation affects their robustness. In this work, we investigate the localization, stability, and robustness of safety-related neurons in looped language models. We extend neuron-level attacks to looped architectures by constructing a shared safety template, a compact set of refusal-related neurons aggregated across loops, and use it to analyze safety at the level of neurons, layers, and loops. By targeting only 0.8% of multilayer perceptron neurons, we achieve attack success rates (ASR) up to approximately 82%. Our results show that, despite parameter sharing, safety-related neurons differ substantially across loops in most evaluated models. Furthermore, we find that later loops can recover refusal behavior following interventions in earlier loops. To circumvent this recovery, we propose a targeted first-loop attack, increasing ASR by 35.9 to 57.7 percentage points in four of the five evaluated configurations. Our findings show that parameter sharing does not imply shared safety mechanisms across loops, and that the robustness of refusal recovery depends critically on architectural design, indicating a higher stability of models with a re-read design.

## Metadata
- **Published**: 2026-12-16T16:41:07Z
- **Authors**: Alan Đurđević, Petar Štika, Laura Majer, Jona te Lintelo, Pin-Yu Chen, Stjepan Picek
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.26922v1)