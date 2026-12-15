---
title: Refusal Beyond Training Depth: Representation-Behavior Dissociation in Looped Language Models
published: 2026-12-11T15:20:43Z
authors: Mohan Wang, Yanran Li, Fengxiang He, Fengshuo Liu, Jing Wang, Atsushi Suzuki, Xiaosong Yang, Jian Jun Zhang, Lu Yin
url: http://arxiv.org/abs/2612.18672v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Refusal Beyond Training Depth: Representation-Behavior Dissociation in Looped Language Models

## Abstract
Looped language models enable test-time compute scaling through depth extrapolation, but whether safety alignment generalizes beyond the training depth remains unclear. We find a fundamental dissociation between refusal representations and refusal behavior: information distinguishing harmful from benign requests can remain linearly decodable even when coherent refusal breaks down, with generation degeneration masking behavioral failure behind low attack success rates. Our analysis identifies two contributing mechanisms: rotation of the refusal direction before substantial loss of linear separability, and bidirectional coupling between the refusal coordinate and its orthogonal complement. Notably, restoring linear separability at the final loop recovers less than a quarter of the lost effective refusal rate in Ouro-1.4B. To investigate whether preserving the refusal coordinate throughout recurrent computation can recover behavior, we introduce SafeLoop, a training-free, input-adaptive activation intervention. SafeLoop improves effective refusal by 29 percentage points in Ouro-1.4B at six times its training depth, with smaller gains in converted models. Its benefits are limited by generation degeneration and existing readout alignment, and can come at the cost of over-refusal. These findings suggest that reliable safety alignment across inference depths requires both representational alignment and generation stability.

## Metadata
- **Published**: 2026-12-11T15:20:43Z
- **Authors**: Mohan Wang, Yanran Li, Fengxiang He, Fengshuo Liu, Jing Wang, Atsushi Suzuki, Xiaosong Yang, Jian Jun Zhang, Lu Yin
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.18672v1)