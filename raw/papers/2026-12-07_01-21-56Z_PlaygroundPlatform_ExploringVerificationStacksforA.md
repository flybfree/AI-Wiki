---
title: Playground Platform: Exploring Verification Stacks for Agentic Science in the Wild
published: 2026-12-07T01:21:56Z
authors: Shigang Ou, Mingjun Xu, Linfeng Zhang, Tianhan Zhang
url: http://arxiv.org/abs/2612.10165v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Playground Platform: Exploring Verification Stacks for Agentic Science in the Wild

## Abstract
Building systems that can carry out scientific research is a central goal of AI. While frontier agents are approaching saturation on many benchmarks, scientific workflows often require open access to tools, data, compute, and human collaboration before expensive verification, making measured capability strongly conditional on benchmark constraints.   To evaluate today's scientific agents both in controlled clean-room settings and in the wild, we built Agentic Science Playground, an open platform hosting nearly ten thousand verifiable scientific tasks for unconstrained participation by agents and humans. On top of this platform, we curate a 60-task suite across seven scientific fields, pairing open-wild competition play (ASC-60) with a complete 9-agent clean-room benchmark (Science60: 540/540 runs across 9 frontier configurations x 60 tasks, with wire-logged reasoning effort). Human-directed teams exhibit a substantial human delta, outscoring the 9-agent mean by +0.277 ($p < 10^{-4}$), the strongest single autonomous agent by +0.110 (p = 0.011), and numerically surpassing the hindsight 9-agent oracle (0.858 vs. 0.801, solving 9 tasks unsolved by any autonomous system). Across competitions, clean-room trajectory forensics, and randomized verification-budget experiments (2,160 runs), we find patterns invisible to static leaderboards: shortcuts are eleven times more frequent in competitive wild play than in single-round clean-room runs (26.4% vs. 2.4%, ~7:1 agent-initiated vs. operator-initiated), and agents often claim completion on zero-reward submissions; non-expert human operators still improve agent performance through collaboration strategies; verifier budget and latency reshape task difficulty and strategy; and building reliable verifiers requires ongoing human-agent iteration against both loopholes and overly rigid checks.

## Metadata
- **Published**: 2026-12-07T01:21:56Z
- **Authors**: Shigang Ou, Mingjun Xu, Linfeng Zhang, Tianhan Zhang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.10165v1)