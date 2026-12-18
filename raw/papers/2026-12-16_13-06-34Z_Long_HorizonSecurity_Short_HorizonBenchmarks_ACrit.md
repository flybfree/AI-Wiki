---
title: Long-Horizon Security, Short-Horizon Benchmarks: A Critical Review of AI Agent Guardrail Evaluation
published: 2026-12-16T13:06:34Z
authors: Vadim Liventsev, Arseny Kravchenko, Joey Orlando, Innokentii Konstantinov, Ildar Iskhakov, Matvey Kukuy
url: http://arxiv.org/abs/2612.26529v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Long-Horizon Security, Short-Horizon Benchmarks: A Critical Review of AI Agent Guardrail Evaluation

## Abstract
Well over a hundred benchmarks now claim to evaluate safety, security, or guardrails for AI agents, yet system rankings across them show essentially no agreement (Kendall's $W=0.10$, $p=0.94$) and nearly every new defense paper still invents its own suite. We argue that these symptoms share a single structural root: agentic security is fundamentally contextual and long-horizon, whereas the evaluation ecosystem inherited a short-horizon, decontextualized snapshot paradigm from stateless NLP moderation. An agent's safety cannot be judged from an isolated tool call, surface trace, or brief interaction; it depends jointly on organizational context (authority, explicit policy, provenance, and tool semantics) and trajectory horizon (prior reads, committed prerequisites, post-intervention recovery, and cumulative human cost). Cataloguing 150 benchmarks across ten families and eight operational axes, we find that 0/150 occupy the deployment-evidence corner. We trace recurring evaluation failures to context blindness, horizon compression, and measurement confounding, explaining why guardrail developers build bespoke suites (41/150), and outline how to use existing suites today, a four-part reporting floor, and decoupled shared environments for deployment evidence.

## Metadata
- **Published**: 2026-12-16T13:06:34Z
- **Authors**: Vadim Liventsev, Arseny Kravchenko, Joey Orlando, Innokentii Konstantinov, Ildar Iskhakov, Matvey Kukuy
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.26529v1)