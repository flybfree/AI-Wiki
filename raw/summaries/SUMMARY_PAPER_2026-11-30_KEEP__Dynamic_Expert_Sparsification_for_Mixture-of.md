---
title: KEEP: Dynamic Expert Sparsification for Mixture-of-Experts Models
url: http://arxiv.org/abs/2611.36547v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-26_18-45-05Z_KEEP_DynamicExpertSparsificationforMixture_of_Expe.md
generated_at: 2026-11-30 21:33
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
KEEP addresses the limitation that static expert pruning in Mixture-of-Experts (MoE) models degrades accuracy beyond roughly 50% sparsity. The authors argue that this failure is not inherent to pruning but stems from a static objective that ignores prompt-specific expert importance, which varies across prompts, domains, and across prefill and decoding phases. KEEP dynamically selects experts per request: it runs prefill on the full model, then uses routing information with a lightweight offline-calibrated linear predictor to choose the experts retained for decoding, while a co-designed serving engine places the kept set across GPU, host memory, and disk so decoding never reads from disk.

## Key Takeaways
- Static pruning is the bottleneck: state-of-the-art methods fail beyond the 50% sparsity mark, becoming task-specific or collapsing in accuracy, because the pruning objective is independent of the specific user prompt.
- Expert importance is prompt-dependent: importance is concentrated within individual prompts but varies across prompts, domains, and between prefill and decoding, motivating per-request dynamic selection rather than a fixed pruned set.
- KEEP is accurate and deployable at high sparsity: across three MoEs from 35B to 749B parameters, KEEP retains at least 99% of dense accuracy at 50% sparsity and 90-97% at 75%, outperforming static pruning methods, and enables decoding fully on GPU or GPU+host where previously impossible, increasing decoding throughput by up to 3x over specialized engines such as FreeToken and llama.cpp.

## Context
MoE models scale capacity by routing tokens to a subset of experts, but this routing makes inference memory- and bandwidth-heavy, so pruning experts is a common way to shrink and accelerate deployment. The central challenge is that a single pruned expert set cannot fit all inputs, which is why prior static approaches lose accuracy as sparsity rises. KEEP reframes the problem as a dynamic, request-level selection problem tied to the serving stack rather than a one-time model compression step.

## Implications
For practitioners, KEEP suggests that high-sparsity MoE deployment can remain accurate and practical by coupling dynamic expert selection with a memory-aware serving engine, rather than relying solely on static pruning. For the field, it shows that prompt-conditioned routing signals can be exploited to push past the 50% sparsity barrier and to make larger MoEs decodable on GPU or GPU+host, with throughput gains up to 3x. This points toward future MoE systems that co-design model, predictor, and serving engine instead of treating pruning as an isolated compression stage.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.36547v1)
