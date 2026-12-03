---
title: HandsOffBench: Can Agents Autonomously Complete Everyday Projects from Start to Finish?
url: http://arxiv.org/abs/2612.01122v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-01_06-53-42Z_HandsOffBench_CanAgentsAutonomouslyCompleteEveryda.md
generated_at: 2026-12-02 21:58
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
HandsOffBench asks whether large language model agents can reliably carry out entire everyday projects without further human intervention, rather than merely solving isolated tasks. The benchmark contains 32 everyday projects set in a dynamic simulated world with 70 web applications, 194 stateful services, and code execution environments, drawn from people with diverse backgrounds. Each project is converted into an executable task whose subtasks are linked by practical dependencies, producing extended workflows that can span thousands of steps. Across frontier models and scaffolds, the strongest configuration fully completes only 31.5% of subtasks with a minimal scaffold and 38.5% with harness support, and no configuration completes an entire project.

## Key Takeaways
- End-to-end reliability is far below subtask competence: the strongest evaluated model fully completes only 31.5% of subtasks under a minimal scaffold and 38.5% with widely used agent harness support, and no configuration completes an entire project.
- Dependencies and long horizons matter: later stages are tied to earlier decisions, computed values, and generated artifacts, so workflows span thousands of steps; evaluating a subset of subtasks under identical scoring criteria shows substantially worse performance inside complete projects than in isolation.
- Evaluation is state- and artifact-aware: state checkers and rubric-based verifiers jointly assess subtask outcomes from the final environment state and generated artifacts, using an average of 195 scoring criteria per project, across a diverse set of frontier models from different families.

## Context
As LLMs are increasingly deployed as general-purpose assistants across applications and services, progress on individual tasks has not yet translated into dependable completion of multi-step everyday work. Existing evaluations tend to focus on isolated tasks or short horizons, leaving open whether agents can coordinate many subtasks across heterogeneous tools while preserving state and artifacts over long horizons. HandsOffBench is designed to measure exactly this gap by grounding projects in realistic, dependency-linked workflows rather than single-turn problem solving.

## Implications
The results suggest that current frontier models and harness designs remain far from autonomous, end-to-end project completion, and that gains in isolated subtask accuracy should not be mistaken for reliability on full projects. For researchers and practitioners, HandsOffBench provides a testbed for improving model capabilities and agent harness design, including better handling of long-horizon dependencies, state tracking, and artifact generation. It also signals that deployment of agents in everyday workflows should be staged and monitored, with human oversight for the long-horizon, multi-service cases where current systems fail.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.01122v1)
