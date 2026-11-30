---
title: Knowing Without Naming: Availability Without Accessibility in Language Models, and the Tip-of-the-Tongue Talk That Misses It
url: http://arxiv.org/abs/2611.35380v1
type: paper-summary
date: 2026-11-29
source_paper: 2026-11-26_01-07-30Z_KnowingWithoutNaming_AvailabilityWithoutAccessibil.md
generated_at: 2026-11-29 21:31
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper asks whether language models exhibit a tip-of-the-tongue-like state—knowing a word without being able to produce it—and whether models' own reports reveal this. Using a bilingual dataset of 2,406 definition-word items and six open-weight models, the authors find that models persistently fail to name 15-29% of English and 57-72% of Chinese items, yet recognize most of these words in multiple-choice tests. The central causal test shows that, after repeated failure, supplying the correct first letter or character raises production by 50 points in English and 30 in Chinese over a matched retry, while a wrong cue pushes production below that retry.

## Key Takeaways
- Availability without accessibility: models can recognize words they cannot name; failures are persistent (15-29% of English and 57-72% of Chinese items) yet recognition is high in multiple-choice tests, indicating a graded, cue-dependent availability rather than a binary know/do-not-know state.
- Causal cue effect: after a model fails 21 times, giving the correct first letter or character raises production by 50 points in English and 30 points in Chinese over a matched retry, whereas a wrong cue pushes production below that retry—evidence that first-letter cues genuinely help retrieval rather than merely prompting plausible output.
- Self-reports are unreliable: models' own reports do not separate recognition-positive from recognition-negative failures, while signals computed from the model tell failed from successful naming, two of them before any output.
- Cue specificity and limits: first-letter cues elicit real words but almost never pseudowords; in English they favor the target over equally fitting decoys, though controls cannot separate retrieval from constrained search, and Chinese is a boundary case.

## Context
This matters for mechanistic interpretability and for how language models are evaluated and trusted. If models can hold information in an available-but-inaccessible form, then output-based benchmarks and self-reported confidence can misclassify what a model knows, and "failure to answer" is not equivalent to "absence of knowledge." The bilingual design also probes whether this availability pattern is language-general or language-specific, which is relevant to multilingual model behavior.

## Implications
Practitioners should not treat a model's inability to produce a term as proof that the model lacks the knowledge; recognition-style probes and internal signals are more informative than self-reports. For evaluation and safety, this suggests adding cue-dependent and recognition-based tests, and relying on model-internal signals—some available before output—rather than verbal confidence, when assessing factual knowledge. The released dataset and code make the effect reproducible and comparable across languages.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.35380v1)
