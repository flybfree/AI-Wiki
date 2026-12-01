---
title: Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting
published: 2026-11-27T20:49:18Z
authors: Jiajun Fan, Ziwen Wang, Neil He, Changyi Yang, Qinglong Zheng, Andy Mao, Xi Zhu, Zetian Li, Tong Wei, Xianrui Zhong, Xizheng Yu, Kaiqu Liang, Ruihan Guo, Chaoran Cheng, Yanchuan Tang, Zhenyu Zhang, Xu Huang, Ge Liu
url: http://arxiv.org/abs/2611.38273v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting

## Abstract
Looped transformers apply one stack of layers several times per token, promising test-time scaling in depth: loop more, think deeper. In practice the scaling stops around the trained depth, and looping well beyond it costs accuracy; every remedy that changes the model so far retrains it. We trace why. Past the trained depth the model hesitates, restarting with "Wait" and "Hmm" until it runs out of tokens, and further out the answers it finishes are more often wrong. Uniform gain scaling, the obvious training-free knob, makes the finished answers more accurate but worsens the hesitation. Instead of retraining, we let a frontier language model manufacture a better model from the trained one. In Altum, the language model, acting as an agent, receives the looped transformer's weights in a sandbox and a fixed budget of forward requests on practice problems, diagnoses the failure loop by loop and writes the fix into the weights, without seeing the benchmarks it is judged on. Never told about hesitation, it finds the markers itself and adds to gain scaling a small, readable readout edit on five hesitation tokens. The manufactured Ouro looped transformer scales better with depth. One loop past the trained depth, it is significantly more accurate than the original model at its best loop count. On the mean of held-out grade-school and competition mathematics, it is significantly more accurate than the original model at every loop count we report and, up to twelve loops, than gain scaling tuned on practice problems; its relative gain grows as a power of the loop count, from 6% at three loops to 72% at sixteen. As the edit adds no computation per token, it reaches a better frontier of accuracy against computation per token from three loops on. No pre-training, no post-training, no prompt tuning, one local GPU: this opens the door to manufacturing and scaling looped transformers without training.

## Metadata
- **Published**: 2026-11-27T20:49:18Z
- **Authors**: Jiajun Fan, Ziwen Wang, Neil He, Changyi Yang, Qinglong Zheng, Andy Mao, Xi Zhu, Zetian Li, Tong Wei, Xianrui Zhong, Xizheng Yu, Kaiqu Liang, Ruihan Guo, Chaoran Cheng, Yanchuan Tang, Zhenyu Zhang, Xu Huang, Ge Liu
- **Source**: [ArXiv Link](http://arxiv.org/abs/2611.38273v1)