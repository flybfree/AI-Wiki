---
title: Do Language Models Run Thought Experiments in Their Workspace?
published: 2026-12-07T00:51:57Z
authors: Xin Zhang, Linpeng Sun, Victor S. Sheng
url: http://arxiv.org/abs/2612.10152v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Do Language Models Run Thought Experiments in Their Workspace?

## Abstract
Einstein's path to relativity began with thought experiments. Our question is whether a language model silently performs thought experiments within the workspace revealed by the Jacobian lens. ``Silently'' means the model does not write down the reasoning and answers directly. We constructed seven classic physics thought experiments, from Galileo's falling bodies to Carnot's coupled engines. Each experiment had four versions (the original, a re-skinned copy, a version with a changed premise, and new scenarios from the same rules). We used four lenses to read the workspace of 14 open models of 7B to 27B parameters, examining whether the concepts in a correct argument appeared there and whether the answer followed them. We found that no lens read the argument from the workspace of any model, while the same test read the intermediate steps of two-hop questions in up to 11 of the 14 models. Even in writing, only 5 of 392 combinations across models, experiments, and versions reach 80\% accuracy. Silent answers lean toward classic answers. When classic answers are incorrect, the 24B and 27B models only achieve 17\% to 18\% correct answers, below chance at 33\%. This pull strengthens with model size, but not reliably in writing.

## Metadata
- **Published**: 2026-12-07T00:51:57Z
- **Authors**: Xin Zhang, Linpeng Sun, Victor S. Sheng
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.10152v1)