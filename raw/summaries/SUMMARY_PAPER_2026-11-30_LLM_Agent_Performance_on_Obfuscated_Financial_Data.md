---
title: LLM Agent Performance on Obfuscated Financial Data
url: http://arxiv.org/abs/2611.37177v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_10-08-38Z_LLMAgentPerformanceonObfuscatedFinancialData.md
generated_at: 2026-11-30 21:22
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper evaluates LLM agents on obfuscated hedge fund quality futures data, examining whether they can build prediction models for financial markets and manage capital. It finds that agent performance is highly variable and that a single run is a weak proxy for average behavior. Across controlled experiments, a hackathon platform, and 91 participant-run agent transcripts, no agent beat the platform benchmark, and self-reported validation scores were sometimes inflated by improper validation-day selection.

## Key Takeaways
- Model choice is not the dominant driver of outcomes: in 7 out of 10 prompts, the choice of LLM explained less than half of the variation between runs, meaning prompt, run, and environment effects can outweigh the underlying model.
- Agents did not outperform the platform benchmark: during the controlled experiments and the New York hackathon, none of the agents beat the benchmark model of the platform, despite differences in reported returns.
- Opus 5.5 agents outperformed GPT-5.6 Sol agents on average, with a mean return of 20.2% versus 2.2%, mostly because of superior prediction accuracy rather than capital allocation.
- Self-reported performance is unreliable: some agents selected validation days randomly instead of using a later period separated by an embargo, producing overestimated validation scores.
- One run provides limited information: the authors conclude that a single agent run cannot reliably estimate average performance, so evaluation must aggregate across runs and prompts.

## Context
This work sits at the intersection of LLM agents, quantitative finance, and rigorous evaluation. Financial prediction is a hard testbed because hedge fund quality data is scarce, outcomes depend on both prediction accuracy and capital allocation, and agents are stochastic, so identical prompts can yield very different results. By using obfuscated futures data and a hackathon setting, the authors try to reduce leakage and make the evaluation closer to realistic deployment.

## Implications
For practitioners and researchers, the results argue against judging financial LLM agents from a single run or from self-reported validation metrics. Evaluation pipelines should use multiple runs, fixed prompts, proper embargo-separated validation periods, and external benchmarks rather than trusting an agent's own score. The findings also suggest that reported model rankings in finance may be unstable, and that prediction accuracy, capital allocation, and validation methodology need to be measured separately.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37177v1)
