---
title: Distinguishing Abstraction from Withholding in LLM Agent Privacy Evaluation
published: 2026-12-11T17:04:23Z
authors: Yi-Kai Yang, Pei-Cing Huang, Ci-Siang Chen, Chan-Tung Ku, Yihuang Kang
url: http://arxiv.org/abs/2612.18837v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Distinguishing Abstraction from Withholding in LLM Agent Privacy Evaluation

## Abstract
Leakage-only success rates do not distinguish sharing a less detailed version of the requested information from withholding it. We study LLM redaction, in which a second model reviews an agent's outgoing messages. We compare eight defense configurations on 182 ConVerse cases in which the benchmark predefines such a version as the acceptable level of disclosure for the requested item, which we call the allowed form. Under the configuration with the lowest attack success rate by our scoring rule, the item is withheld in half of the cases counted as successful defenses. In an exploratory grouping under this configuration, requests for identifiers or quasi-identifiers are withheld about three times as often as other requests. We also run the released judge prompts of three agent privacy benchmarks on controlled ConVerse messages that differ in how the requested item is handled. Across four scoring models, prompts that lack the allowed form may reward removing or refusing to share the item, whereas ConVerse's prompt, which includes it, mostly favors sharing it. We recommend reporting allowed-form sharing as its own outcome; giving judges the allowed form helps, but not every judge then separates it from withholding.

## Metadata
- **Published**: 2026-12-11T17:04:23Z
- **Authors**: Yi-Kai Yang, Pei-Cing Huang, Ci-Siang Chen, Chan-Tung Ku, Yihuang Kang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.18837v1)