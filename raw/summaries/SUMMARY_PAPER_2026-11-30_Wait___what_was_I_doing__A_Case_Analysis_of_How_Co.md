---
title: Wait...what was I doing? A Case Analysis of How Compaction Methods Shape a Coding Agent's Continuity in Task and Metacognitive Stance
url: http://arxiv.org/abs/2611.38421v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-28_01-46-43Z_Wait___whatwasIdoing_ACaseAnalysisofHowCompactionM.md
generated_at: 2026-11-30 21:30
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper asks a question that standard compaction evaluations miss: when an LLM coding agent's context window fills and its history is compressed, does the agent keep doing the task the way it was doing it before compaction? Using the Pi coding-agent harness, the authors compare Pi's default model summary with two alternatives, transparent-compact-pi (TC), their own design, and pi-vcc, a third-party extension with a similar approach. They test these on a natural case from an agentic-coding session in which an agent using a local model (Qwen3.8-27B) had settled on a solution, then after its first compaction, before building anything, changed course and produced a workaround. Across 35 runs per arm, TC continued the pre-compaction direction significantly more often than both alternatives; with compaction switched off, the agent continued it in all 15 runs, supporting the test as a measure of continuity.

## Key Takeaways
- Compaction is treated as a metacognitive problem rather than a pure information-retention problem: it disrupts the agent's knowledge of its own intentions, and what the compacted context preserves of the agent's earlier words and actions determines whether the agent can recognize its earlier plan.
- TC outperformed both alternatives on continuity. With compaction disabled, the agent continued the pre-compaction direction in 15 of 15 runs, validating the setup; TC then continued that direction significantly more often than Pi's default summary and pi-vcc across the 35-run arms.
- Continuity depends on two carriers of an earlier decision: the explicit statement of the decision, here present only in reasoning, and the implicit consequences, the prose and actions that followed it. TC appears to carry both more faithfully.
- Agent-facing guidance on the compacted state matters but is not the whole story: without TC's guidance, the agent kept its direction somewhat, though not significantly less often. Even without access to the agent's earlier reasoning, TC still kept its direction significantly more often than the alternatives. A follow-up study on a second model, GPT-6.1 Terra, shows the same advantage for TC.

## Context
LLM coding agents increasingly operate inside finite context windows, and when those windows fill, compaction replaces prior history with a shorter representation. Most work on compaction judges methods by whether relevant information survives or by benchmark scores after compression, rather than by whether the agent remains aligned with its own earlier trajectory. This paper argues that continuity of task and metacognitive stance is a distinct and important property, especially for long-horizon agentic work where a small shift in the agent's sense of what it is doing can redirect the whole effort.

## Implications
For practitioners, the results suggest that compaction should be evaluated not only on information retention or benchmark performance but on whether the agent preserves its own intentions and plan after compression. TC-style designs, which appear to preserve both explicit decision statements and the implicit consequences of those decisions, may be more reliable for long-running coding tasks. The findings also point to a design lever, agent-facing guidance on the compacted state, and to the need for evaluation protocols that measure continuity directly rather than inferring it from downstream task success.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.38421v1)
