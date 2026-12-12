---
title: Dissecting In-Context Continual Learning Under Passive and Active Non-Stationarity
published: 2026-12-10T10:43:08Z
authors: Jiuqi Wang, Tianwei Ni, Hao Sun, Jonathan Cook, Edward Grefenstette, Martin Klissarov
url: http://arxiv.org/abs/2612.16519v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Dissecting In-Context Continual Learning Under Passive and Active Non-Stationarity

## Abstract
Large language models (LLMs) must adapt in-context to non-stationary environments, spanning passive external shifts (drifting tasks or preferences) and active shifts as agents react to them. Yet it remains unclear how close frontier LLMs are to Bayes-optimal learners, what drives post-shift regret, and whether passive skill transfers to reactive settings. We evaluate 20 LLMs on Non-Stationary Bandit, Exogenous Repeated Rock-Paper-Scissors (RPS), and Endogenous RPS, using counterfactuals to disentangle shift detection, stale-context interference, and stationary exploration or inference. The best model matches a Bayesian change-point Gittins baseline on raw histories and frontier models show no cumulative plasticity loss, yet every frontier model suffers negative transfer from obsolete context. Moreover, passive strength does not reliably transfer to active dynamics: strong passive models can fall below a simple reactive heuristic when "win-stay" backfires, whereas weaker ones often outperform them.

## Metadata
- **Published**: 2026-12-10T10:43:08Z
- **Authors**: Jiuqi Wang, Tianwei Ni, Hao Sun, Jonathan Cook, Edward Grefenstette, Martin Klissarov
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.16519v1)