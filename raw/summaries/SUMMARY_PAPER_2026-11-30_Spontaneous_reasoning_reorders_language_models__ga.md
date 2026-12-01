---
title: Spontaneous reasoning reorders language models' gains from chain-of-thought
url: http://arxiv.org/abs/2611.37660v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_15-59-35Z_Spontaneousreasoningreorderslanguagemodels_gainsfr.md
generated_at: 2026-11-30 21:32
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper examines how the benefit of chain-of-thought (CoT) prompting is measured by comparing a model's written reasoning against a direct-answer baseline. It finds that in most published comparisons (16 of 20), nothing actually prevented the model from writing reasoning even when asked for the answer alone, so the requested-answer baseline is unreliable. The authors instead compare against a forced direct answer—one they begin for the model and cut short after a few words—and show that this materially changes the measured gains.

## Key Takeaways
- The requested direct answer is contaminated: in 16 of 20 published comparisons, models were not prevented from writing out their reasoning anyway, and among 29 open-weight models told to show no working, a third still answered at length.
- Baseline choice changes results: the most accurate of 36 models, a commercial model with reasoning off, gained 2.7 points from chain-of-thought against its requested answers but 16.0 points against its forced ones.
- Measuring gains against the forced answer instead of the requested one reversed which of two models gained more in about one pair in five, shrank the measured advantage of stronger models, and reversed the measured effect of five-shot prompting in arithmetic.
- Flagship models no longer let reasoning be switched off, so their measured CoT gains depend on how the direct answer is constructed.

## Context
Chain-of-thought prompting is a widely used technique that asks a language model to reason in writing before answering, and its value is typically quantified by comparing CoT accuracy to a direct-answer baseline. Because flagship models increasingly cannot have reasoning disabled, the direct-answer condition is no longer a clean "no reasoning" control, making the measurement of CoT benefit fragile and sensitive to experimental design.

## Implications
Practitioners and researchers should report how the direct-answer baseline is built and avoid treating requested answers as a true no-reasoning control. Claims about which models benefit most from chain-of-thought, and about five-shot prompting, may be sensitive to this choice and should be re-evaluated under forced-answer baselines.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37660v1)
