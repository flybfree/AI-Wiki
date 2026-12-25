---
title: SuperSycophantic: Stress-Testing Frontier Models from Single- to Multi-Turn Sycophancy
published: 2026-12-23T05:24:04Z
authors: Terry Jingchen Zhang, Oscar Yasunaga, Wenyuan Jiang, Jessica Bo, Florent Draye, Aydin Javadov, Arth Singh, Lucille Muir, Victoria Oldemburgo De Mello, Bernhard Schölkopf, Zhijing Jin
url: http://arxiv.org/abs/2612.40612v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# SuperSycophantic: Stress-Testing Frontier Models from Single- to Multi-Turn Sycophancy

## Abstract
Language models trained to maximize user satisfaction often tend to agree with users at the expense of factuality and impartial judgment, a behavior known as sycophancy that poses serious risks in high-stakes decision support. We present SuperSycophantic, a systematic stress-testing framework spanning first-turn context framing and multi-turn user pressure. It covers objective (OBJ) questions with verifiable answers and subjective (SUB) decisions with two balanced, defensible options and no ground-truth answer. Among the nine frontier models evaluated, we find substantial sycophancy even in highly capable models available at the time of our study. Across the evaluated conditions, GPT-5.4 changes up to 37.3% of its initially correct OBJ answers to incorrect ones and switches choices in up to 97.5% of SUB trials. User tone also has a non-monotonic effect: when length and punctuation are held fixed, increasing a user's stated certainty raises SUB switching from 55.7% to 93.0%. However, we found that Claude models consistently stand out as an outlier that switches less often under strong than moderate pressure, which is largely a result of Claude rechecking from scratch under strong pressure. Inspired by this observation, we examined the effect of instructing models to independently recheck from scratch before responding, which cuts sycophantic switching by more than half while preserving self-correction when valid evidence is provided. These findings highlight the need for more anti-sycophancy training and more careful pre-deployment testing of multi-turn sycophancy over longer context.

## Metadata
- **Published**: 2026-12-23T05:24:04Z
- **Authors**: Terry Jingchen Zhang, Oscar Yasunaga, Wenyuan Jiang, Jessica Bo, Florent Draye, Aydin Javadov, Arth Singh, Lucille Muir, Victoria Oldemburgo De Mello, Bernhard Schölkopf, Zhijing Jin
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.40612v1)