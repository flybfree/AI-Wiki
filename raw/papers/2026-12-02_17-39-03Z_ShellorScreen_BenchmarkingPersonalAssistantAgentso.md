---
title: Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use
published: 2026-12-02T17:39:03Z
authors: Kangjia Zhao, Chenglong Li, Xingwei Qu, Wei Chow, Haozhan Shen, Yuhao Xia, Jiajun Li, Lingdong Kong, Songhua Liu, Tiancheng Zhao, Chen Zhi, Jianwei Yin
url: http://arxiv.org/abs/2612.04217v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use

## Abstract
We consider a personal assistant agent that works on the same computer as its user. A request states only part of what the user means. The rest is left to common ground, the knowledge the user assumes the assistant shares. Following the request to the letter can still produce the wrong result. The assistant therefore has to notice the situation on the computer and use it to infer what the user means. We introduce ShellOrScreen, a benchmark in which the situation is in the state of the computer, and no request mentions it. Its 207 tasks test whether an assistant can use the situation to decide what to do, when to do it, and whether to use the shell or the screen. We evaluate 15 models, including flagship models from several developers. The best, Claude Opus 5.5, succeeds on 59.9% of tasks, and 13 of the 15 models succeed on fewer than half. In follow-up experiments on seven of the models, two published rules for choosing between the shell and the screen leave average success close to the unguided baseline. By contrast, giving the models a reminder and the facts of the situation raises average success from 37.5% to 67.9% and narrows the gap between models. Also stating what the user means raises the average to 82.2%, and all seven succeed on at least three-quarters of the tasks. Yet when a user hands over work and leaves the rest unsaid, current models differ widely and often fail.

## Metadata
- **Published**: 2026-12-02T17:39:03Z
- **Authors**: Kangjia Zhao, Chenglong Li, Xingwei Qu, Wei Chow, Haozhan Shen, Yuhao Xia, Jiajun Li, Lingdong Kong, Songhua Liu, Tiancheng Zhao, Chen Zhi, Jianwei Yin
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.04217v1)