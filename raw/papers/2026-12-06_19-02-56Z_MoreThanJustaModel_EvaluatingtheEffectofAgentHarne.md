---
title: More Than Just a Model: Evaluating the Effect of Agent Harnesses on Safety
published: 2026-12-06T19:02:56Z
authors: Achu Menon, Rishi Jha, Ning Yang, David Lindner
url: http://arxiv.org/abs/2612.09954v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# More Than Just a Model: Evaluating the Effect of Agent Harnesses on Safety

## Abstract
Harness design shapes agent capability, yet its effects on agent behavior and safety are poorly understood. This gap matters as safety evaluations typically assess models in an evaluation-specific harness that can differ substantially from those used in deployment. We evaluate four models using three open-source harnesses plus the model-specific vendor CLIs across five agent safety settings. We observe harness changes that shift safety-relevant behavior rates by at least 10 percentage points relative to the same model's reference harness. Such cases span all five evaluations and all four models, with differences up to 46 percentage points in fraud concealment. Harness effects vary: a harness that increases safe behavior on one model may reduce it on another. Component ablations show that prompt and tool effects depend on the model and task. Our findings suggest that many current safety evaluations with fixed harness choice may substantively misrepresent risk in real deployments.

## Metadata
- **Published**: 2026-12-06T19:02:56Z
- **Authors**: Achu Menon, Rishi Jha, Ning Yang, David Lindner
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.09954v1)