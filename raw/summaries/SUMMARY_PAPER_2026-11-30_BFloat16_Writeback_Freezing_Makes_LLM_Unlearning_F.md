---
title: BFloat16 Writeback Freezing Makes LLM Unlearning Fragile to Wide-Gap Four-Bit Quantization
url: http://arxiv.org/abs/2611.38614v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-28_07-47-16Z_BFloat16WritebackFreezingMakesLLMUnlearningFragile.md
generated_at: 2026-11-30 21:39
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper investigates why four-bit post-training quantization (PTQ) can resurrect text that was supposedly forgotten during LLM unlearning. Auditing seven public repositories, the authors find an upstream precision defect: both Zhang et al.'s MUSE trainer and the single-GPU open-unlearning pipeline default to pure-BF16 round-to-nearest (RN) storage, which freezes 83%-95% of weights even when FP32 optimizer moments are used. Because updates concentrate inside |w_0| ≤ 2^{-8}, wide-gap four-bit quantizers (bnb-FP4, per-channel GPTQ) and magnitude pruning erase them, causing forgotten content to rebound after quantization. Switching only the writeback to stochastic rounding (BF16+SR) eliminates severe rebound on MUSE-News (Llama-2-7B), dropping Ep. 10 FP4 and per-channel GPTQ verbatim rebound from 30.2 to 0.09 and 19.0 to 0.21, and cutting non-saturated early-stop FP4 rebound by 92%.

## Key Takeaways
- The root cause is BF16 round-to-nearest writeback, not the unlearning objective itself: pure-BF16 storage freezes 83%-95% of weights despite FP32 optimizer moments, concentrating the remaining updates in a narrow magnitude band (|w_0| ≤ 2^{-8}).
- That narrow band is exactly where wide-gap four-bit quantizers and magnitude pruning operate, so quantization can undo unlearning by restoring supposedly forgotten text; stochastic rounding writeback (BF16+SR) largely fixes this without changing the trainer.
- Evidence spans MUSE-News (Llama-2-7B, n=3, two independent runs, 30 neighboring checkpoints across 3 seeds), a single-seed same-checkpoint GPTQ sweep consistent with median zero-cell half-width hw_0 crossing τ = 2^{-8}, strict zero-BF16 FP32 1B surgeries, 1B-8B rebound replications (Llama, Qwen2.5, Gemma-4), and localized 27B freezing checks (Qwen3.8).
- The authors recommend checking trained-layer weight movement (f_move^tr) before jointly tuning writeback precision and learning rate.

## Context
LLM unlearning aims to remove specific knowledge or content from a model while preserving the rest, but its reliability is now questioned by evidence that post-training quantization can reintroduce forgotten text. This matters because four-bit PTQ is increasingly used to make large models deployable, and unlearning is increasingly used for privacy, safety, and copyright compliance. The paper connects two practical pipelines—unlearning and quantization—and shows that a low-level numerical detail (writeback rounding) can silently defeat the intended outcome of both.

## Implications
Practitioners should treat writeback precision as a first-class hyperparameter when combining unlearning with four-bit quantization, rather than assuming the unlearning result survives compression. The recommended diagnostic—measuring trained-layer weight movement (f_move^tr)—gives a cheap pre-check before jointly tuning writeback precision and learning rate, and the BF16+SR fix is a minimal, drop-in change. For the field, the work argues that unlearning claims should be validated under the exact deployment quantization regime, since otherwise "forgotten" content may reappear after compression.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.38614v1)
