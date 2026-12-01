---
title: MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses
url: http://arxiv.org/abs/2611.37957v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_18-59-57Z_MultiVerse_ATrustworthyTool_UseBenchmarkforReal_Wo.md
generated_at: 2026-11-30 21:21
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
MultiVerse is a benchmark designed to evaluate how AI agents handle real-world task delegation across multiple services, using realistic service interfaces, multi-turn user interaction, and instruction-based behavioral steering rather than simple single-turn tool calls. It simulates 35 real-world services with 809 tools in a self-contained sandbox, and explicitly separates genuine agent failures from errors introduced by infrastructure, harness integrations, user simulators, or verifiers. Evaluating nine proprietary and three open-weight models under one bare harness and four end-user harnesses, the strongest model-harness pair reaches a 70.0% mean success rate, versus 52.4% for an open-weight model, with no harness consistently best.

## Key Takeaways
- Realistic cross-service delegation remains hard: the strongest model-harness combination achieves only a 70.0% mean success rate, while the open-weight baseline reaches 52.4%, showing a substantial gap between frontier proprietary systems and open models on realistic tool-use tasks.
- Agents often fail to ask for missing information: in the multi-turn setting, 29.5% of attempts end without the agent consulting a reticent user simulator for information needed to solve the task, indicating a persistent weakness in seeking user-held context rather than proceeding or failing silently.
- Harness choice is not decisive on average but matters per combination: end-user harnesses perform nearly identically to the bare harness overall, yet individual model-harness-setting combinations show large gains and losses, and instruction-following weaknesses differ across constraints and models, so no harness is consistently best.

## Context
As agents become more capable, users delegate increasingly complex requests that span sequences of tool calls across multiple services, often with incomplete or constrained instructions and through end-user harnesses such as Hermes and OpenClaw that change how models act. Existing tool-use evaluations do not adequately capture this setting, so MultiVerse is built to test realistic service interfaces, multi-turn interaction, behavioral steering, and cross-harness comparison while keeping evaluation trustworthy by isolating agent behavior from infrastructure and simulator artifacts.

## Implications
For practitioners and evaluators, MultiVerse provides a reliable way to measure whether agent improvements actually transfer to real-world delegation, including whether agents can ask for missing user information and follow behavioral constraints under realistic harnesses. The results suggest that choosing a harness should not be treated as a universal win: gains and losses are highly combination-specific, so model selection, harness choice, and task design should be evaluated jointly rather than assuming one stack is uniformly superior. For the field, the benchmark highlights that instruction-following and information-seeking remain open problems, and it gives the community a controlled sandbox for tracking progress on these dimensions.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37957v1)
