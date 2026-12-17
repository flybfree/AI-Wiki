---
title: Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp
published: 2026-12-14T04:01:34Z
authors: Aravindan Ilango, Miriam Pena, Iurii Chuiko, Hanlong Zheng, Mike McCall, Aparup Banerjee, Syamla Bandla
url: http://arxiv.org/abs/2612.21445v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp

## Abstract
Operating large-scale online services is costly and knowledge-intensive: failures cascade along service dependencies and across regions, often surfacing far from their cause, and diagnosing them requires correlating metrics, logs, and continuous code and configuration changes across fragmented tools. Large language model (LLM) agents that interleave reasoning with tool calls suit this iterative, evidence-driven diagnosis. Yet, although coding agents are widely adopted and studied, operations agents remain harder to deploy: they act on live production systems and lack readily available ground truth.   This paper presents WaOps, an LLM-based system for investigations and operations, deployed at WhatsApp, which serves more than three billion people through more than a hundred distributed services. WaOps investigates infrastructure alerts as they fire, handling thousands each month, and assists engineers with routine operational tasks. It maintains operational knowledge as version-controlled skills that run unchanged across agent harnesses, enforces platform-level safeguards through a dedicated agent identity, an audited execution environment, and human approval of high-risk changes, and converts recurring failures and engineer feedback into reviewed improvements.   In observational studies, WaOps produced an initial alert analysis within a median of about five minutes, and engineers consulted it on a third of the alerts they opened. Against independently built ground truths, it identified the exact root cause for 41% of alerts, or 65% including directionally correct diagnoses, and misled on only 4%, outperforming a general-purpose agent. Alerts on which engineers consulted it cleared 32% sooner at the median. We discuss limitations and distill lessons on portable operational knowledge, proactive investigation, platform-enforced safeguards, and self-improvement from recurring failures.

## Metadata
- **Published**: 2026-12-14T04:01:34Z
- **Authors**: Aravindan Ilango, Miriam Pena, Iurii Chuiko, Hanlong Zheng, Mike McCall, Aparup Banerjee, Syamla Bandla
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.21445v1)