---
title: Resource Cloaking: Injecting Content to Trigger Safeguards and Deny Agentic Auditing
published: 2026-12-23T13:13:09Z
authors: Abhishek Mishra
url: http://arxiv.org/abs/2612.39062v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Resource Cloaking: Injecting Content to Trigger Safeguards and Deny Agentic Auditing

## Abstract
Recently, inference-time safeguards for frontier large language models have become more limiting, with providers noting that they can sometimes even interrupt otherwise benign work. This comes at the same time as agents are being given more autonomy and responsibility in their actions. In this work, we introduce a threat model, resource cloaking, in which an adversarial publisher in control of a resource intentionally injects content into it that triggers safeguards for an agentic system relying on a publicly available endpoint. We demonstrate the threat on ten Python-based cybersecurity repair tasks pulled from CVE-Bench, comparing task submission and completion between an unchanged original condition and our mutated condition. We test the six latest frontier and non-frontier models from two providers, each with three tiers, and find that submission drops more sharply for frontier models (0% in Haiku 5.5 against 37.04% in Fable 5.2). Based on further qualitative investigation, we discuss the inconsistency of the observed safeguard behaviour and its implications for the reliability of agentic auditing.

## Metadata
- **Published**: 2026-12-23T13:13:09Z
- **Authors**: Abhishek Mishra
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.39062v1)