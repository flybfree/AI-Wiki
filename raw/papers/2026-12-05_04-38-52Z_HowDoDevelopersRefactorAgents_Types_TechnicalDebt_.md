---
title: How Do Developers Refactor Agents? Types, Technical Debt, and Effects in LangGraph Systems
published: 2026-12-05T04:38:52Z
authors: Emna Ksontini, Tyler Gregory, Amine Barrak
url: http://arxiv.org/abs/2612.08565v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# How Do Developers Refactor Agents? Types, Technical Debt, and Effects in LangGraph Systems

## Abstract
LLM-based agents are rapidly moving into production. Their behavior is governed by an orchestration layer that defines the tools a model can invoke, the state carried between steps, and the conditions under which execution stops. This layer is written and maintained by developers and, like any code, accumulates technical debt. Yet existing refactoring catalogs do not apply to it: its structural primitives have no counterpart in traditional code, and the stochastic output of an agent challenges the notion of behavior preservation. This paper presents the first empirical study of refactoring in LLM-based agent systems. From 36,293 candidate changes in 14,585 LangGraph repositories, we manually validate a stratified sample of 800 candidates and confirm 237 refactoring changes comprising 273 refactoring instances. From this corpus, we derive a catalog of 18 agent-specific refactoring types, organized into five architectural dimensions and associated with five categories of technical debt. Five types account for 49.1% of the instances, and maintainability (41.4%) and reliability (38.1%) are the debts most often addressed. Using controlled execution, structural analysis, fault injection, and blinded pairwise judgment, we show that these refactorings pay off: at the median, they cut latency by 43.7% and monetary cost by 59.8%; 72.9% of the maintainability refactorings improve the structural metric they target; and 81.8% of the reliability refactorings improve failure behavior under injected faults. These benefits hold under preconditions that depend on the workload, the model, and the deployment. We consolidate these preconditions and derive implications for practitioners and tool builders.

## Metadata
- **Published**: 2026-12-05T04:38:52Z
- **Authors**: Emna Ksontini, Tyler Gregory, Amine Barrak
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.08565v1)