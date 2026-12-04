---
title: Generalist Terminal-Use Agents for Event Extraction in Aviation Accident Investigations
url: http://arxiv.org/abs/2612.04222v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-02_17-41-05Z_GeneralistTerminal_UseAgentsforEventExtractioninAv.md
generated_at: 2026-12-03 22:04
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper evaluates generalist terminal-use agents on event extraction from aviation accident investigations, asking whether agents can operate over heterogeneous evidence and convert it into standardized safety codes without a fixed preprocessing pipeline. The authors test two model backbones across three harnesses on 134 NTSB cases, requiring agents to produce occurrence-code and phase-of-flight-code pairs from raw evidence. The strongest system reaches only 40.54% tuple micro-F1, indicating that the task remains difficult even for generalist agents.

## Key Takeaways
- Generalist terminal-use agents can operate over heterogeneous aviation investigation evidence, but turning that evidence into standardized safety codes remains a hard problem: the best-performing system reaches only 40.54% tuple micro-F1 on the 134 NTSB cases.
- A gold-narrative ablation shows that substantial taxonomy-coding difficulty remains even when evidence extraction is simplified, meaning the bottleneck is not only finding the right evidence but also mapping it correctly into the code taxonomy.
- Behavioral profiling reveals substantial variation in how agents explore and process the same investigation evidence, yet these differences are difficult to interpret in terms of coding performance and do not consistently correspond to higher scores.

## Context
This work sits at the intersection of generalist AI agents, information extraction, and safety-critical structured prediction. Aviation accident records are a natural stress test because they combine heterogeneous, unstructured evidence with a need for precise, standardized outputs such as occurrence codes and phase-of-flight codes. The study frames aviation accident records as a realistic testbed for studying agents on complex, safety-critical tasks rather than as a simple benchmark for raw evidence retrieval.

## Implications
For the field, the results suggest that success on aviation event extraction cannot be inferred from agent behavior alone: differences in exploration and processing style do not reliably predict better coding performance. For practitioners and safety-critical domains, the findings imply that raw-evidence pipelines still require careful evaluation of both evidence extraction and taxonomy mapping, and that even simplified evidence does not eliminate coding errors. Aviation accident records may therefore serve as a useful benchmark for developing and validating agents that must produce auditable, standardized outputs in high-stakes settings.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.04222v1)
