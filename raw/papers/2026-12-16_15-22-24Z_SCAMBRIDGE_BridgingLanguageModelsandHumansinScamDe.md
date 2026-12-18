---
title: SCAMBRIDGE: Bridging Language Models and Humans in Scam Detection through Psychological Techniques
published: 2026-12-16T15:22:24Z
authors: Zhiqi Wang, Yichi Zhang, Xiaozhi Yang, Dongwon Lee, Yuchen Yang
url: http://arxiv.org/abs/2612.26774v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# SCAMBRIDGE: Bridging Language Models and Humans in Scam Detection through Psychological Techniques

## Abstract
Seventy-three percent of U.S. adults report experiencing an online scam or attack. Yet automated detectors and human-facing interventions are typically developed separately, leaving unclear whether the same representation can support both cross-domain detection and users' scam recognition under deployment constraints. Our key insight is that, despite the changing content, Psychological Techniques (PTs), such as urgency and authority, recur across scam domains and explain how messages manipulate recipients.   We present SCAMBRIDGE, which represents a message by the PTs it deploys, each with its evidence span and intended effect, using one structure to ground both model detection and human-facing explanations. SCAMBRIDGE lets small language models learn from PT-structured reasoning traces, improving out-of-distribution detection F1 by 19.9 percentage points over vanilla fine-tuning. In a between-subjects user study with 196 participants and 5,096 message-level trials, participants receiving PT explanations improve their subsequent unaided detection accuracy from 0.794 to 0.842 ($p=0.020$). Compared with prior large language model-based scam detection, SCAMBRIDGE is 120$\times$ smaller and 26$\times$ faster, and is able to run locally on a smartphone, showing that one PT representation can help both machine and human scam detection in a single deployable system. SCAMBRIDGE is open-source at https://github.com/ZhiqiEliWang/scambridge .

## Metadata
- **Published**: 2026-12-16T15:22:24Z
- **Authors**: Zhiqi Wang, Yichi Zhang, Xiaozhi Yang, Dongwon Lee, Yuchen Yang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.26774v1)