---
title: Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models
published: 2026-12-16T03:18:13Z
authors: Yuxiang Wang, Kunyu Feng, Haoning Xu, Shengbo Cai, Yingda Shen, Liqiang Zhang, Zhizheng Wu
url: http://arxiv.org/abs/2612.25816v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Internalizing the Unspoken: Test-Time Self-Distillation for Implicit Response Control in Speech Language Models

## Abstract
In a long spoken conversation, the right reply often depends on a state the user never restates. Their emotion drifts, a calm voice turns pressed, or a preference set dozens of turns earlier still holds. Speech language models usually reread the whole dialogue at every turn, yet the cue fades as the history grows, most of all when it lives in the voice. We propose SOFT (Self-distillation Of Fast-weights at Test-time), which keeps this state in a small set of session weights. At each turn, the frozen model reads the full history as a teacher, and a short-window student with 0.08M to 0.13M fast weights learns to match it without labels. The student writes its replies back into the dialogue, so later teachers read a better history, and this loop lets SOFT surpass full-context decoding on the same backbone. On two backbones, SOFT improves control of emotion, prosody, and long-range preference over short- and full-context decoding under both LLM judges and human raters, and it keeps its lead when a simulated user reacts to its replies. Verbatim recall is the exception, but adding the state to full-history decoding raises exact-memory hits from 0.41 to 0.60. Our code is available at https://github.com/JensenYX/SOFT.

## Metadata
- **Published**: 2026-12-16T03:18:13Z
- **Authors**: Yuxiang Wang, Kunyu Feng, Haoning Xu, Shengbo Cai, Yingda Shen, Liqiang Zhang, Zhizheng Wu
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.25816v1)