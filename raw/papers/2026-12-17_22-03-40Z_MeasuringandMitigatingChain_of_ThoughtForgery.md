---
title: Measuring and Mitigating Chain-of-Thought Forgery
published: 2026-12-17T22:03:40Z
authors: Sanjay Kariyappa, G. Edward Suh
url: http://arxiv.org/abs/2612.29723v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Measuring and Mitigating Chain-of-Thought Forgery

## Abstract
Chain-of-thought (CoT) forgery is an attack that inserts reasoning-like text into lower-priority inputs to induce models to violate higher-priority instructions or circumvent safety constraints. The effectiveness of this attack depends on generating payloads that match the target model's reasoning distribution. The difficulty of producing such payloads limits both faithful evaluation of model susceptibility and adversarial training against the attack. We introduce Thought Transfer, an attack-generation pipeline that reuses a model's reasoning from a benign setting as a payload in an adversarial setting. We use Thought Transfer for both evaluation and adversarial training. First, we adapt instruction-hierarchy benchmarks to evaluate CoT forgery, achieving high CoT Forgery Rates (above $76\%$ on IHEval) across six open-weight models. Second, we post-train an instruction-tuned model with reinforcement learning (RL) to resist these attacks. Finally, we evaluate an architectural approach that augments intermediate representations with learned message-role embeddings. For Gemma 4 12B-IT, RL with our pipeline reduces CoT Forgery Rates at 1,000 payload tokens from $87$--$97\%$ to below $12\%$; adding role embeddings reduces them below $0.3\%$, preserving utility.

## Metadata
- **Published**: 2026-12-17T22:03:40Z
- **Authors**: Sanjay Kariyappa, G. Edward Suh
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.29723v1)