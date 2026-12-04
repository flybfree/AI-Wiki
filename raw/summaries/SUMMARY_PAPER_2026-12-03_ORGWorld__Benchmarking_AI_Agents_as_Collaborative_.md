---
title: ORGWorld: Benchmarking AI Agents as Collaborative Coworkers in Realistic Company Environments
url: http://arxiv.org/abs/2612.04464v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-02_17-29-39Z_ORGWorld_BenchmarkingAIAgentsasCollaborativeCowork.md
generated_at: 2026-12-03 22:00
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
ORGWorld is a benchmark designed to test whether AI agents can carry out a full day of organizational work without supervision. Each of its 56 simulated company environments represents a nine-hour workday built around nine business systems, a company handbook, and 15 simulated colleagues, combining routine operational responsibilities with a cross-department project whose subtasks can only be completed by colleagues. Across 18 frontier models, Claude Fable 5.2 solves 69.6% of workdays and Gemini 4 Carbon solves 55.4%, while 13 models remain below 20%, indicating a substantial gap between current frontier agents and the reliability needed for autonomous organizational work.

## Key Takeaways
- The benchmark targets a specific failure mode of current agents: not isolated task completion, but sustained, supervised-free work that requires inferring obligations, reprioritizing ongoing work as conditions change, and coordinating with colleagues under time constraints.
- Each workday is structured as a realistic company environment rather than a single task, with routine operational responsibilities layered on top of a cross-department project whose dependent subtasks require collaboration with simulated colleagues.
- Evaluation combines expert review and solvability checks with programmatic verification of business outcomes, prohibited actions, and temporal constraints; a workday is solved only when all required responsibilities are completed and no prohibited action occurs.
- Performance is uneven across frontier models: the best result, Claude Fable 5.2 at 69.6%, is far above the median, and 13 of 18 models remain below 20%, showing that even strong systems are not yet reliable autonomous coworkers.

## Context
Existing agent benchmarks provide limited evidence about whether agents can reliably fulfill organizational responsibilities when multiple demands are combined. ORGWorld matters because it moves evaluation beyond narrow tool-use or single-task success toward realistic workplace behavior, where an agent must follow company procedures, maintain progress across responsibilities, and adapt as new events arrive. This makes it a more direct test of whether frontier models can function as collaborative coworkers rather than isolated assistants.

## Implications
The results suggest that current frontier agents should not be treated as fully autonomous organizational workers, even when they perform well on individual tasks. For practitioners and evaluators, ORGWorld highlights the need to measure sustained workday completion, collaboration, prohibited-action avoidance, and time-sensitive coordination rather than only task success. For the field, it points toward future benchmarks and training objectives that emphasize reliability, reprioritization, and multi-agent coordination under realistic constraints.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.04464v1)
