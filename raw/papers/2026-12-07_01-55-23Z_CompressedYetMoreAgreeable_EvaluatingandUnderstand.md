---
title: Compressed Yet More Agreeable? Evaluating and Understanding Impact of Quantization on Sycophancy in Large Language Models
published: 2026-12-07T01:55:23Z
authors: Xiangpeng Deng, Jie Fu, Wendy Hui Wang
url: http://arxiv.org/abs/2612.10185v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Compressed Yet More Agreeable? Evaluating and Understanding Impact of Quantization on Sycophancy in Large Language Models

## Abstract
Quantization has been widely adopted to enable the efficient deployment of large language models (LLMs), yet its impact on alignment-related behaviors remains poorly understood. In this paper, we present SCALE, the first systematic framework for evaluating and understanding how quantization affects LLM sycophancy. Specifically, we investigate two forms of sycophancy: opinion-driven sycophancy and authority-driven sycophancy. Through extensive experiments on three representative LLMs and four state-of-the-art quantization methods, we uncover two contrasting findings: (i) low-bit quantization can substantially amplify opinion-driven sycophancy relative to full-precision models, whereas (ii) quantization has little impact on authority-driven sycophancy, with the relative change in the authority-conditioned sycophancy rate remaining small even at 4-bit precision. To explain these contrasting effects, we conduct logit-lens analyses at the output level and divergence analyses at the internal-representation level. Our analyses reveal how quantization alters the model's layer-wise sycophantic preference and internal representations differently for opinion-driven and authority-driven sycophancy. Our code is available at: https://anonymous.4open.science/r/SCALE-02F5

## Metadata
- **Published**: 2026-12-07T01:55:23Z
- **Authors**: Xiangpeng Deng, Jie Fu, Wendy Hui Wang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.10185v1)