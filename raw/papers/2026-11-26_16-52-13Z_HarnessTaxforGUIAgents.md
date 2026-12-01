---
title: Harness Tax for GUI Agents
published: 2026-11-26T16:52:13Z
authors: Ji Zhao, Taiqiang Wu, Xinlei Yu, Caoyuan Ma, Haiyuan Wan, Wenzheng Chang, Hongyang Li, Shuai Dong, Wenpu Liu, Jinghao Zhang, Zheming Liang, Yuqi Xu, Ziyue Wang, Haowen Hou, Dianyi Wang, Jun Yu, Yufei Gu, Zeke Xie, Ngai Wong, Xuehui Wang, Yongfu Zhu, Jiaqi Wang, Wenqi Shao
url: http://arxiv.org/abs/2611.36377v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Harness Tax for GUI Agents

## Abstract
Graphical user interface (GUI) agents automate tasks across desktop applications through a harness that mediates observations, actions, and interaction history. Despite growing emphasis on increasingly challenging GUI tasks and stable performance across heterogeneous harnesses, cross-harness robustness has yet to be systematically benchmarked. In this paper, we first reveal a Harness Tax: substantial performance degradation when a fixed model is switched from a customized harness to another. To investigate this sensitivity, we introduce $Harness^2$, a configurable and composable evaluation framework supporting 126 harness configurations across action interfaces, output protocols, and observation--history representations. We also propose the Harness Index (HI) to jointly summarize mean performance and cross-harness variability. Experiments with eight open-weight and closed-source models reveal model-specific interface preferences and lower mean scores under history compression. In an exploratory comparison on 55 fixed tasks, changing only the action interface produces score shifts exceeding 50 percentage points in opposite directions for two models, reversing their ranking. We further examine two mitigation strategies: validation feedback allows the model to recover from the vast majority of format errors within the retry limit, and supervised fine-tuning improves mean scores across all evaluated component settings. We hope these findings motivate evaluation and training across diverse harnesses as a step toward harness-agnostic GUI agents and reliable deployment.

## Metadata
- **Published**: 2026-11-26T16:52:13Z
- **Authors**: Ji Zhao, Taiqiang Wu, Xinlei Yu, Caoyuan Ma, Haiyuan Wan, Wenzheng Chang, Hongyang Li, Shuai Dong, Wenpu Liu, Jinghao Zhang, Zheming Liang, Yuqi Xu, Ziyue Wang, Haowen Hou, Dianyi Wang, Jun Yu, Yufei Gu, Zeke Xie, Ngai Wong, Xuehui Wang, Yongfu Zhu, Jiaqi Wang, Wenqi Shao
- **Source**: [ArXiv Link](http://arxiv.org/abs/2611.36377v1)