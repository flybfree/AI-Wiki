---
title: MOV-Evol: Evolving Procedural Memory for Agents Through Maturation, Orchestration, and Valuation
url: http://arxiv.org/abs/2612.01258v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-01_08-31-34Z_MOV_Evol_EvolvingProceduralMemoryforAgentsThroughM.md
generated_at: 2026-12-02 21:53
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
MOV-Evol proposes a procedural memory framework for agents that stores instructions the agent writes from its own experience and lets it consult on later tasks. It combines Maturation (choosing which task records to combine and proposing when the resulting procedure applies), Orchestration (assigning primary entries that guide action and supporting entries that qualify instructions or flag unresolved conflicts), and Offline Valuation (assessing later uses of each exact version while discounting redundant positive evidence and tracking reuse quality and harm separately). On 134 unseen ALFWorld games, MOV-Evol solves 130 with GLM-5.3 and 123 with Qwen3.8 using frozen GLM-derived memories, versus 101 for No Memory with Qwen3.8; Memento-Skills solves 122 with the same actor.

## Key Takeaways
- The 22-game gain over No Memory with Qwen3.8 is concentrated in two-object tasks: MOV-Evol solves 15 of 17 while No Memory solves only four, so the improvement is not uniform across task types.
- Only the comparison against No Memory clears the threshold after correction for five Qwen3.8 comparisons; the gap over Memento-Skills (123 vs 122) is not decisive, and separate memory-removal and fixed-role ablations remain inconclusive.
- Maturation shows a modest edge over a one-pass control that wrote procedures directly from the same episodes: it retained one more rule in five of six matched bank pairs (one tie, exact p = 0.0625), but in a separate study both agents solved all 12 unseen games when given the respective placement procedures.

## Context
Procedural memory is a central challenge for LLM agents because useful behavior must be distilled from experience and reused reliably across tasks rather than re-derived each time. MOV-Evol targets this by treating procedures as versioned, provenance-linked artifacts whose applicability, role, and later value are all explicit. The ALFWorld benchmark and frozen GLM-derived memories make the comparison concrete, but the results also show that gains over strong baselines are narrow and partly task-dependent.

## Implications
For practitioners, MOV-Evol suggests that structured procedural memory can help agents in embodied task-completion settings, especially on two-object tasks, but the evidence does not yet justify treating the method as a decisive improvement over strong skill-memory baselines. The inconclusive ablations and the near-tie with Memento-Skills argue for cautious adoption and for more controlled evaluation of memory removal, role assignment, and procedure placement. Future work should separate the contribution of Maturation, Orchestration, and Valuation and test whether the

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.01258v1)
