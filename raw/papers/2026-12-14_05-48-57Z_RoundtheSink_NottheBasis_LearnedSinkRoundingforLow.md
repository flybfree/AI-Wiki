---
title: Round the Sink, Not the Basis: Learned Sink Rounding for Low-Bit LLM Quantization
published: 2026-12-14T05:48:57Z
authors: Yongkang Yang, Yi Liu, Yangrong Hu, Peijie Dong, Angqing Jiang, Zhiyuan Fan, Zhao Zhang, Hong Zhang
url: http://arxiv.org/abs/2612.21533v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Round the Sink, Not the Basis: Learned Sink Rounding for Low-Bit LLM Quantization

## Abstract
Post-training quantization (PTQ) is widely adopted to reduce the memory and inference cost of large language models (LLMs) at low bit widths. Although learned orthogonal rotations preserve low-bit accuracy far better than fixed Hadamard transforms, what these dense transformations actually learn remains poorly understood. Through bidirectional attribution across architectures, bit widths, and methods, we find that a global rotation acts primarily on a single nearly input-invariant position, the attention sink, effectively selecting static discrete codes. Moreover, keeping this sink in full precision is suboptimal, because learned low-bit codes broadcast a reusable key-value shift through attention to offset downstream quantization drift. Based on this insight, we propose SinkRound, which retains a training-free Hadamard rotation and learns static per-channel rounding offsets for the sink token by minimizing output KL divergence. SinkRound keeps all quantized values on the standard integer grid without additional decode-time operations and reduces calibration compute by over an order of magnitude compared to end-to-end learned rotations. Across eight LLMs from four families, SinkRound outperforms learned-rotation baselines on most 3-bit (W3A3KV3) benchmarks, maintains strong 4-bit accuracy, and combines with smooth-scaling transforms for further gains.

## Metadata
- **Published**: 2026-12-14T05:48:57Z
- **Authors**: Yongkang Yang, Yi Liu, Yangrong Hu, Peijie Dong, Angqing Jiang, Zhiyuan Fan, Zhao Zhang, Hong Zhang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.21533v1)