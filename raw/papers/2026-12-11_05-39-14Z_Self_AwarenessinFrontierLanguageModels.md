---
title: Self-Awareness in Frontier Language Models
published: 2026-12-11T05:39:14Z
authors: Pengrui Han, Peiyang Song, Xueqiang Xu, Ge Liu, Jiaxuan You
url: http://arxiv.org/abs/2612.18003v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Self-Awareness in Frontier Language Models

## Abstract
A model that can predict its own behavior can help users decide when to rely on it and help researchers monitor its behavior. Prior work has studied self-prediction on a limited amount of individual tasks using fixed datasets, limiting the generality of any finding derived and of measurement framework itself. We argue that this form of self-awareness should be a top-level dimension of model evaluation, parallel to, for example, robustness and generalization. We introduce the Self-Awareness Index, a scalable framework that measures the alignment between a model's predictions and observed behavior. It requires no reference answers and can be seamlessly generalized to new behaviors, tasks, and models. We evaluate 18 frontier models on five behavioral categories using 12 datasets spanning six general task domains, measuring accuracy, discrimination, and privilege. Our evaluation reveals three core patterns. First, models often predict the direction of differences in their behavior across questions even when their numerical predictions are inaccurate. Second, results on a single task vary substantially, but a stable ordering of models emerges once tasks and behaviors are combined. Third, models that predict these differences well for one behavior tend to do so for the others, suggesting a general component of self-awareness.

## Metadata
- **Published**: 2026-12-11T05:39:14Z
- **Authors**: Pengrui Han, Peiyang Song, Xueqiang Xu, Ge Liu, Jiaxuan You
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.18003v1)