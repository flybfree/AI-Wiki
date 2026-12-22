---
title: Written Under Policy, Executed Later: Tool-Written Files and What It Takes to Stop Them
published: 2026-12-18T08:31:07Z
authors: Xuechun Luo, Ray Zhang, Haoyu Zhou, William Yolland, Shashank Kedia, Ximing Chen, Hengji Wang, Sunil Kumar Garg, Yi Meng, Wenlin Chen, Shuo Chang, Hao Yan, Yijia Liu, Santanu Kolay, Gursharan Singh, Chenchen Ma, Weicheng Wang
url: http://arxiv.org/abs/2612.30297v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Written Under Policy, Executed Later: Tool-Written Files and What It Takes to Stop Them

## Abstract
A coding agent's tool server is often confined to a project directory, yet the developer later runs what it wrote there: a build script, a generated module, a Git hook. Each step is permitted, so confinement sees no violation. We call this the write-then-execute join. Defenses exist, but we found none measured on a workload with legitimate handoffs. We trace the join in a real agent's tasks, then evaluate deployed, research and developer-tool defenses on such a workload and real repositories. Without a release step, each configuration we tested either let payloads through or broke handoffs. With one, each release policy we tried either released payloads hidden in files the handoffs need or refused those files and broke them. Confining the developer's consuming commands instead kept a developer-only secret and endpoint from the payloads without costing the handoffs that need no ambient authority. The payloads still ran, and limited to writing where the handoffs write, could alter files only there. We contribute a measurement of the join, a comparative evaluation with legitimate handoffs, and an analysis of what release requires.

## Metadata
- **Published**: 2026-12-18T08:31:07Z
- **Authors**: Xuechun Luo, Ray Zhang, Haoyu Zhou, William Yolland, Shashank Kedia, Ximing Chen, Hengji Wang, Sunil Kumar Garg, Yi Meng, Wenlin Chen, Shuo Chang, Hao Yan, Yijia Liu, Santanu Kolay, Gursharan Singh, Chenchen Ma, Weicheng Wang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.30297v1)