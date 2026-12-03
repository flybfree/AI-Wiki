---
title: JARVIS-Bench: Benchmarking Personal Intelligence Agents on Long-Horizon Real-User Daily Traces
url: http://arxiv.org/abs/2611.40844v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-11-30_10-11-31Z_JARVIS_Bench_BenchmarkingPersonalIntelligenceAgent.md
generated_at: 2026-12-02 21:59
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
JARVIS-Bench is a new benchmark designed to evaluate personal intelligence agents on long-horizon, real-user daily traces rather than simplified personalization tasks. It is built from participants who contributed 28 to 44 days of multimodal self-tracking logs, structured personas, and a 100-question implicit-preference survey spanning eight domains, then augmented with synthetic trajectory expansions grounded in survey insights and personas. The benchmark supports four downstream task surfaces—Implicit Preference Reasoning, Proactive Help Prediction, Emotion-Aware Modeling, and Cross-Domain Transfer—through a single uniform event iterator and evaluation pipeline with long-horizon user memory. Evaluating 54 LLMs from 11 model families across a five-condition input ladder from no memory to lifelong memory, the authors find that memory and model scaling improve personalization, but current frontier models remain far from robust personal intelligence for the covered population.

## Key Takeaways
- Existing LLM personalization benchmarks are limited because they lack real user data spanning extended periods across domains in real-world agentic settings, and they reduce personalization to simplified tasks such as recommendation and fact retrieval.
- JARVIS-Bench moves beyond those narrow settings by combining real multimodal self-tracking logs, structured personas, implicit-preference survey data, and synthetic trajectory expansions into one long-horizon evaluation pipeline.
- The benchmark covers four capabilities that matter for daily-life agents: inferring unarticulated preferences, predicting proactive help, modeling emotion, and transferring across domains, all consumed through a uniform event iterator with long-horizon user memory.
- Across 54 LLMs from 11 families including GPT, Claude, Gemini, Qwen, and Grok, performance improves with memory and scaling, yet even frontier models remain far from robust personal intelligence within the dataset population.

## Context
Personal intelligence agents are intended to learn a user’s preferences, routines, needs, and emotional states over time so they can anticipate needs, surface help proactively, and infer preferences the user never explicitly stated. This is a harder and more realistic target than conventional personalization, which often treats recommendation or fact retrieval as the core problem. JARVIS-Bench matters because it supplies a long-horizon, real-user, multimodal evaluation setting that exposes the gap between current LLM personalization and genuinely adaptive daily-life assistance.

## Implications
For researchers, JARVIS-Bench provides a shared measurement framework for studying whether models can maintain useful long-horizon memory and transfer personalization across domains. For practitioners building assistants, the results suggest that adding memory and scaling models is helpful but insufficient on its own; robust personal intelligence likely requires better memory architectures, richer preference modeling, and evaluation beyond single-turn or short-horizon tasks. The benchmark also signals that claims of “personalized” agents should be tested against extended real-user traces rather than simplified recommendation or retrieval benchmarks.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.40844v1)
