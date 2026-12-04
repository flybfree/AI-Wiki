---
title: EmbodiEvo: Continual Experience Evolution for Self-Improving Embodied Agents
published: 2026-12-02T06:51:26Z
authors: Zhifeng Gu, Ying Chen, Zhe Hu, Rui Jiang, Zhengjie Zhang, Lei Yi, Wenwei Zhang, Yixiao Ge, Bing Wang
url: http://arxiv.org/abs/2612.03276v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# EmbodiEvo: Continual Experience Evolution for Self-Improving Embodied Agents

## Abstract
As environments and task demands change, previously useful experience may become less effective, requiring embodied agents to continually evolve their stored experience. Experiences are inherently interdependent: revising one can alter when and how others apply, calling for experiences and their relations to evolve together. We present EmbodiEvo, a self-improvement framework that uses execution feedback to drive continual experience evolution. At its core is a Compositional Experience Graph that explicitly represents experiences and their relations. State-Grounded Experience Composition retrieves paths connecting current and target states, composing experiences from different tasks to guide execution in new tasks. Joint Experience Evolution uses execution trajectories and usage feedback to jointly plan updates to experiences and their relations while accounting for their dependencies. Extensive experiments demonstrate that EmbodiEvo continually improves held-out task success, outperforming the strongest baselines by 9.0%, 5.7%, and 10.0% on EB-Habitat, EB-ALFRED, and EmbodiedCLBench benchmarks, respectively.

## Metadata
- **Published**: 2026-12-02T06:51:26Z
- **Authors**: Zhifeng Gu, Ying Chen, Zhe Hu, Rui Jiang, Zhengjie Zhang, Lei Yi, Wenwei Zhang, Yixiao Ge, Bing Wang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.03276v1)