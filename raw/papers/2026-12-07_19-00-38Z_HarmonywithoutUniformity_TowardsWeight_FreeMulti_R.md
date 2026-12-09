---
title: Harmony without Uniformity: Towards Weight-Free Multi-Reward Reinforcement Learning
published: 2026-12-07T19:00:38Z
authors: Xu Ma, Yitian Zhang, Xiaohang Zhan, Yilin Wang, Ding Liu, Yuqian Zhou, Difan Liu, Yiqun Mei, Zihan Wang, Songtao Xu, Yun Fu
url: http://arxiv.org/abs/2612.11922v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Harmony without Uniformity: Towards Weight-Free Multi-Reward Reinforcement Learning

## Abstract
Rewards can harmonize without uniformity.   Multi-reward Reinforcement Learning (RL) has become an essential post-training stage for frontier models. A common assumption behind current methods is that rewards can be exchanged through weights, converting a multi-reward learning problem into a single-reward one by a weighted summation of (normalized) rewards. While simple, we challenge such an assumption behind. First, rewards resist uniformity, as their entanglement complicates optimal weighting. Second, harmony is not a trade, demanding simultaneous improvement across all rewards. Third, uniformity breaks harmony, as it allows easily optimized rewards to dominate. In this work, we propose a weight-free multi-reward RL method, Harmony. Rather than combining rewards into scalar, Harmony judges each sample by the region of reward space it dominates, and trains the policy to enlarge this dominance volume. The rewards are never made uniform, yet they move in harmony. Requiring no weights, Harmony is bounded by the weakest reward, dynamically emphasizing the rewards on which each sample ranks lowest among its peers in each iteration. Furthermore, we empower Harmony with a Lagrangian constraint without hand-set weights to meet real-world scenarios that have detailed reward requirements, such as OCR in image generation. Experiments across various text-to-image tasks and RL algorithms demonstrate that Harmony outperforms strong baselines and can steer a reward toward a specified target when required. Experiments on language models further show its generalization ability. Code is available at https://github.com/ma-xu/Harmony.

## Metadata
- **Published**: 2026-12-07T19:00:38Z
- **Authors**: Xu Ma, Yitian Zhang, Xiaohang Zhan, Yilin Wang, Ding Liu, Yuqian Zhou, Difan Liu, Yiqun Mei, Zihan Wang, Songtao Xu, Yun Fu
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.11922v1)