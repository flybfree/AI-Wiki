---
title: Redundant Checks Before Action: A Matched Experiment with an Unrelated Prior Exchange
url: http://arxiv.org/abs/2611.40210v2
type: paper-summary
date: 2026-12-03
source_paper: 2026-11-30_00-47-04Z_RedundantChecksBeforeAction_AMatchedExperimentwith.md
generated_at: 2026-12-03 22:12
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper investigates whether an unrelated prior exchange, containing no task information, changes an agent's execution process even when the request, key register, and tool menu are held fixed. In a simulated door task, the authors compare an expanded exchange with a short exchange across two batches of 24 matched layouts and find that the prespecified primary comparison produced zero first inspections in both conditions and missed the threshold of four net pairs per batch. A prespecified directional replication against no history, however, showed that the short exchange yielded eight and six fewer dispatched first inspections, with 0/48 versus 14/48 pooled descriptively. Task success alone therefore conceals changes in how the agent executes.

## Key Takeaways
- The primary expanded-versus-short exchange comparison was null: zero first inspections in both conditions, failing the prespecified threshold of four net pairs per batch, despite the matched design.
- Against no history, the short exchange produced eight and six fewer dispatched first inspections in the two batches; pooled descriptively, this is 0/48 for the short exchange versus 14/48 without history.
- Execution-level detail diverges even when outcomes match: within each of the 48 pairs, both sessions opened the first door with the same key, and all 192 sessions across four conditions opened it, while in three of the 14 inspection sessions the agent had already named the enabled key in its visible reply.
- Six follow-up experiments (288 action sessions) separate key choice, proposed checks, dispatched actions, and completion: moving inspection to the top of a two-tool menu yielded 9/12 first inspections versus 1/12 with opening listed first (all 24 used the first key), and in another arm 11/24 locked and 1/24 unlocked sessions proposed two checks at once, with the executor rejecting all twelve proposals and leaving zero actual inspections in each arm despite different completion counts.
- A completion-only evaluation of the history comparison would miss all fourteen changes in executed inspection.

## Context
This work sits at the intersection of agent evaluation, tool use, and process-versus-outcome analysis. Modern agent benchmarks often score whether a task is completed, but such metrics can hide changes in the sequence of checks, proposed actions, and dispatched actions that an agent takes along the way. The paper uses a controlled, matched-layout design to show that even a prior exchange with no task information can alter execution behavior while leaving the visible task outcome unchanged.

## Implications
For practitioners and evaluators, the central lesson is that completion or success metrics are insufficient: they can miss redundant or suppressed checks, rejected proposals, and differences in dispatched actions that change how an agent behaves. Evaluation pipelines should record and compare proposed checks, dispatched actions, key choice, and completion separately, and should use matched layouts and prespecified thresholds rather than relying on aggregate success. This matters for safety, reliability, and auditability of tool-using agents, where a seemingly successful run may still reflect a different and potentially less reliable execution process.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.40210v2)
