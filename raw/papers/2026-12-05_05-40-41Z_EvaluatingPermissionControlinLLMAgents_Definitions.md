---
title: Evaluating Permission Control in LLM Agents: Definitions, Benchmarks, Measurement Validity, and Metrics
published: 2026-12-05T05:40:41Z
authors: Yang Luo, Wu Xin, Yahui Zhao, Zhangti Li, Jing Fan, Rui Yang, Zhonghai Wu
url: http://arxiv.org/abs/2612.08592v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Evaluating Permission Control in LLM Agents: Definitions, Benchmarks, Measurement Validity, and Metrics

## Abstract
LLM agents invoke tools and external services on behalf of users, and permission control has become a central problem in agent security. Existing permission evaluations each define their own threat models, authorization scopes, and metrics, so their results cannot be compared across works. This paper systematizes 18 representative works, 11 of them peer-reviewed, uses four sets (granted, authorized, needed, and exercised) to give unified definitions of least privilege, overreach, over-grant, and over-use, and identifies three classes of validity problems: scope disclosure, behavior-only measurement, and observation granularity. We then propose a five-dimensional evaluation framework covering privilege minimality, overreach rate, the security-utility trade-off, robustness, and human approval effectiveness, and a cross-benchmark comparison finds that no single work achieves complete measurement. We also propose a reference evaluation protocol, PermProbe. Simulations show that pre-registered visibility stratification can detect a concentrated disclosure gap at current benchmark scales, while run-level tests on repeated runs can inflate the Type I error rate to as much as four times the nominal level. Finally, we give ten recommendations for evaluation design and several open problems.

## Metadata
- **Published**: 2026-12-05T05:40:41Z
- **Authors**: Yang Luo, Wu Xin, Yahui Zhao, Zhangti Li, Jing Fan, Rui Yang, Zhonghai Wu
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.08592v1)