---
title: How Many Human Approvals Can an LLM Guardrail Save? A Case Study on Production Agent Logs
published: 2026-12-14T06:36:06Z
authors: Ryoto Miyamoto, Itsunori Watanabe
url: http://arxiv.org/abs/2612.21585v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# How Many Human Approvals Can an LLM Guardrail Save? A Case Study on Production Agent Logs

## Abstract
Agent platforms hold tool calls for human approval, and LLM guardrails could cut this load by letting low-risk calls run unreviewed. We measure how many approvals such guardrails save on 1,540 approval requests that humans decided on a production agent platform. We show these requests to commercial and open LLMs of several families and sizes, prompted to judge the risk of each request. We assume that requests a guardrail lets through would run without approval, and count a false negative when the human had declined such a request. Guardrails traded saved approvals for false negatives. The strongest model skipped 33.2% of approvals but let through 13.1% of the declined requests. Letting no declined request through would have saved almost no approvals. The best guardrails ranked declined requests above approved ones better than chance (AUC up to 0.73), but not well enough to separate them. Nearly half of the approved requests that the strongest model held were daily client reports, which it flagged as external communication, as its prompt directed. Using a guardrail to save approvals therefore means choosing how many declined requests to let through.

## Metadata
- **Published**: 2026-12-14T06:36:06Z
- **Authors**: Ryoto Miyamoto, Itsunori Watanabe
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.21585v1)