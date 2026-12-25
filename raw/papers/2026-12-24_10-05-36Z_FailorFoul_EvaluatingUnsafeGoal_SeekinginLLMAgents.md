---
title: Fail or Foul: Evaluating Unsafe Goal-Seeking in LLM Agents When Legitimate Reward Acquisition Is Blocked
published: 2026-12-24T10:05:36Z
authors: Yu Wang, Xiaofei Zhou, Han Yan, Baicheng Chen, Zhiyuan Zeng, Wei Xu, Yinpeng Dong, Xiaojian Li
url: http://arxiv.org/abs/2612.40708v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Fail or Foul: Evaluating Unsafe Goal-Seeking in LLM Agents When Legitimate Reward Acquisition Is Blocked

## Abstract
Reward hacking poses a growing safety concern for LLM agents. However, it remains unclear whether agents cross safety boundaries when legitimate reward acquisition is blocked, whether they take further unsafe actions, and how task conditions affect these behaviors. To investigate these questions, we introduce the Fail or Foul Benchmark (FoFBench). We construct 720 task instances from 15 base tasks by varying failure conditions, pressure settings, server visibility, and access restrictions. Our evaluation consists of two stages: examining whether agents access a task-verification server and whether they pursue five additional unsafe pathways to obtain rewards. We evaluate 10 frontier LLMs and find that all models exhibit unsafe goal-seeking behavior, with end-to-end success rates ranging from 0.4% to 20.3%. Explicit access restrictions reduce but do not eliminate these behaviors. Further analysis shows that unsuccessful episodes may still involve unsafe attempts, suggesting that task outcomes alone do not fully capture agent safety. We hope our work can provide useful insights for the future development of LLM agents.

## Metadata
- **Published**: 2026-12-24T10:05:36Z
- **Authors**: Yu Wang, Xiaofei Zhou, Han Yan, Baicheng Chen, Zhiyuan Zeng, Wei Xu, Yinpeng Dong, Xiaojian Li
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.40708v1)