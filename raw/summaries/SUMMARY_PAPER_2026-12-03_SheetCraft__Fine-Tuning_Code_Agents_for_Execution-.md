---
title: SheetCraft: Fine-Tuning Code Agents for Execution-Guided Spreadsheet Reasoning and Construction
url: http://arxiv.org/abs/2611.40353v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-11-30_03-43-04Z_SheetCraft_Fine_TuningCodeAgentsforExecution_Guide.md
generated_at: 2026-12-03 22:12
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
SheetCraft studies spreadsheet construction as an execution-guided code-agent task: given a natural-language request and an initial spreadsheet base, an agent must emit executable actions that transform the base into a persistent target artifact. The paper argues this is distinct from table question answering and one-shot code generation because correctness depends on state transitions, cross-component consistency, and repair from concrete execution failures. It presents SheetCraft, a training and evaluation framework that combines compilation feedback, sandbox execution, and artifact-level judging, and shows that SheetCraft-27B reaches strong compile/execute success on a 595-case held-out benchmark.

## Key Takeaways
- SheetCraft frames realistic spreadsheet building as coordinated edits across tables, fields, formulas, views, dashboards, workflows, and permissions, rather than as isolated cell-level answers; success is judged by whether the agent can move a base spreadsheet into a target state through valid executable actions.
- The framework trains on distilled tool-use QA data and multi-turn code-agent trajectories derived from real usage scenarios, so the model learns both operation semantics and feedback-conditioned repair instead of only one-shot generation.
- On a held-out benchmark of 595 cases drawn from real usage scenarios with 1,750 user turns, SheetCraft-27B achieves 96.6/95.0 case-level all-turns compile/execute success and 98.9/98.3 turn-level compile/execute success; further analysis identifies trajectory supervision, teacher diversity, and budgeted repair as key to reliable construction.

## Context
Spreadsheets remain a common interface for operational data management, but current code agents are mostly evaluated on narrow tasks such as table question answering or single-shot code generation, which do not capture the stateful, multi-component nature of real spreadsheet work. SheetCraft matters because it moves evaluation and training toward persistent artifacts and execution-grounded state transitions, closer to how spreadsheets are actually used in operational settings. This positions spreadsheet construction as a testbed for agents that must reason over tools, state, and feedback rather than produce a single static answer.

## Implications
For practitioners, SheetCraft suggests that reliable spreadsheet automation requires training on realistic multi-turn trajectories and explicit execution feedback, not just larger one-shot generators. For the field, it points to a broader direction in which agents are evaluated on whether they can maintain cross-component consistency and recover from failures across a workflow, with budgeted repair and diverse teacher supervision as practical levers. The reported results indicate that execution-guided fine-tuning can make spreadsheet code agents substantially more dependable for operational data management tasks.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.40353v1)
