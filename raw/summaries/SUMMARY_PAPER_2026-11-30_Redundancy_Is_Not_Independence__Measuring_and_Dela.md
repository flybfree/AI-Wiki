---
title: Redundancy Is Not Independence: Measuring and Delaying Opinion Homogenization in Multi-Agent LLM Systems
url: http://arxiv.org/abs/2611.37216v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_10-31-43Z_RedundancyIsNotIndependence_MeasuringandDelayingOp.md
generated_at: 2026-11-30 21:22
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper examines whether multi-agent LLM systems preserve the independent, diverse views that safety proposals such as debate, LLM juries, and agent ensembles assume. Using a solo-controlled framework that pairs every group run with a solo run of the same agents, the authors test 25 persona-driven agents on three open 7–8B-parameter models across four contested topics over ten rounds, on fully connected, small-world, and stochastic block networks, with a separate scorer reading each stance from the text. Groups ended with less stance variance than the same agents alone in 98 of 108 runs, and they also became more extreme: in 53 runs, every agent that held a stance ended on the same side. The authors conclude that interaction erodes the independence assumed by multi-agent safeguards and pushes groups toward one side rather than compromise.

## Key Takeaways
- Group interaction adds diversity loss beyond solo behavior: solo agents already lost 44% of their variance on average, and groups still ended with less stance variance than the same agents alone in 98 of 108 runs.
- Interaction also increases extremity rather than producing compromise: in 53 runs, every agent that held a stance ended on the same side, indicating convergence toward a single position rather than a balanced middle.
- Network structure changes how often each end state occurs but does not decide it; the one clear difference between networks is confounded with density, so topology should not be treated as a decisive fix.
- Three prompt-level strategies kept more variance than the baseline in 65 to 84 of 108 runs per series, but mostly delayed collapse by about one round and none prevented it.
- The authors recommend that safety evaluations of LLM agent systems report a solo reference and judge defenses by the delay they buy, and they caution that these findings concern prompted language models, not people.

## Context
Multi-agent LLM designs are increasingly used as stand-ins for diverse publics and as redundant safety checks, but their reliability depends on agents maintaining distinct views as they interact. This paper matters because it directly tests that assumption under controlled conditions, separating the diversity lost by agents acting alone from the additional diversity lost when they interact. By combining persona-driven agents, multiple open models, contested topics, and multiple network topologies, it gives the field a measurement framework rather than a single anecdotal demonstration.

## Implications
For practitioners, redundancy should not be equated with independence: adding more agents or wiring them into a particular topology does not guarantee preserved disagreement. Defenses such as prompt-level strategies can buy only limited delay, so evaluations should report a solo baseline and measure how much collapse is postponed rather than assuming ensembles remain diverse. For the broader field, the results argue for reporting solo-controlled references and treating network structure and prompt interventions as partial mitigations, not solutions, especially when agent societies are used to represent public opinion or to provide safety checks.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37216v1)
