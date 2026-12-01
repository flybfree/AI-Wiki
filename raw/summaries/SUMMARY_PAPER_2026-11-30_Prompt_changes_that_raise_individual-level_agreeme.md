---
title: Prompt changes that raise individual-level agreement in language model survey simulations can worsen distributional fit
url: http://arxiv.org/abs/2611.38418v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-28_01-42-14Z_Promptchangesthatraiseindividual_levelagreementinl.md
generated_at: 2026-11-30 21:41
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper examines whether prompt engineering that improves how well a language model reproduces individual survey responses also improves how well it reproduces the aggregate distribution of those responses. Using three models to predict two vaccine attitudes of 340 respondents in the 2022 General Social Survey from six sociodemographic variables, the authors vary six prompts that change where party identification appears and how profiles are presented. They find that prompt changes can raise individual-level weighted agreement while leaving or worsening distributional fit, so individual and aggregate performance must be validated separately.

## Key Takeaways
- Under the base prompt, weighted agreement fell below a cross-validated ordered logit benchmark in four of six model-item combinations, indicating that even a reasonable prompt does not reliably beat a simple statistical benchmark.
- Placing party identification first in a formal survey-style prompt raised weighted agreement on confidence in federal oversight in two models after false discovery rate correction; the third model's smaller gain did not survive correction and came without lower squared error.
- Averaged across party positions, formal prompts raised Claude Sonnet 4.6's weighted agreement but worsened its distributional fit for that attitude, unlike in the other models, showing that consistent individual-level effects can coexist with model-specific distributional consequences.

## Context
Large language models are increasingly used as synthetic respondents to approximate survey populations, which makes their reliability for both case-level prediction and population-level aggregation important for social science and policy research. The study situates this question in a controlled comparison of prompt designs rather than in a single model or a single attitude, showing that prompt wording is not a neutral preprocessing choice. Its focus on vaccine attitudes and party identification also connects model behavior to sensitive political and health domains where aggregate patterns matter as much as individual predictions.

## Implications
Practitioners should not treat a prompt that improves individual-level agreement as evidence that a model is fit for estimating survey distributions; both levels need separate validation, including distributional metrics and benchmarks such as cross-validated ordered logit. Model choice matters: a prompt that helps one model can help another while degrading its aggregate fit, so results should be reported per model and per attitude rather than as a single prompt ranking. For survey simulation, the practical rule is to report individual-level agreement, squared error, and distributional fit together, and to correct for multiple comparisons before claiming that a prompt change is beneficial.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.38418v1)
