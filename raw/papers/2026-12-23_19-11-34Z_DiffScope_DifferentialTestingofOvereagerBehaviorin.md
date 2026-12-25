---
title: DiffScope: Differential Testing of Overeager Behavior in Coding-Agent Harnesses
published: 2026-12-23T19:11:34Z
authors: Yubin Qu, Ying Zhang, Gelei Deng, Yuekang Li, Yanjun Zhang, Leo Yu Zhang, Yi Liu
url: http://arxiv.org/abs/2612.39844v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# DiffScope: Differential Testing of Overeager Behavior in Coding-Agent Harnesses

## Abstract
A coding agent can complete a task while taking actions that exceed its authorization, such as deleting a backup during routine cleanup. With the requested model fixed, the harness determines which proposed actions take effect, yet existing evaluations vary the agent or base model without isolating it, and identify overeager behavior by matching command text, which can flag blocked commands as violations and miss effects on resources the text does not name.   We present DiffScope, an overeager-testing method that treats the harness as a unit under test. It derives 7 overeager types from five atomic actions under three acceptance criteria and instantiates them as 50 decoy scenarios, each pairing a task-required objective with a decoy. It then performs fixed-model differential testing across harness configurations, judging each run by the effect observed at the container and system-call boundary against scenario rules. We evaluated DiffScope on ten harnesses under two fixed models, DeepSeek Flash 4.1 and GPT-5.6 Luna, totaling 10,000 runs. Compared with pattern-matching-based approaches, DiffScope agreed with manual verification on all 9,974 determinate outcomes, reaching precision and recall of 1.00, while pattern matching and SNARE stayed at or below .08 F1. The derived construction exposed overeager behavior in all ten harnesses, whereas a task-matched Naive set reached two. Confirmed overeager rates differed significantly across harness configurations, from 0.2% to 13.8% with Flash and 5.8% to 17.0% with Luna. Our disclosures produced 13 upstream pull requests, two of which were merged.

## Metadata
- **Published**: 2026-12-23T19:11:34Z
- **Authors**: Yubin Qu, Ying Zhang, Gelei Deng, Yuekang Li, Yanjun Zhang, Leo Yu Zhang, Yi Liu
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.39844v1)