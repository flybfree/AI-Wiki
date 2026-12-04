---
title: A Data-Isolated Agent Harness for Analytical Workflows
url: http://arxiv.org/abs/2611.39978v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-11-29_18-59-05Z_AData_IsolatedAgentHarnessforAnalyticalWorkflows.md
generated_at: 2026-12-03 22:14
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper presents an agent harness that lets externally hosted language models assist in building analytical procedures while keeping the underlying data and results local. It separates procedure construction from private-data execution: one model role dialogues with the user to specify the task, a second explores tool calls against an empty database built from an approved schema, and the host freezes the required operations into a parameterized pipeline. Execution, reporting, and export on private data then run without any model calls, while a third tool-less model role handles minor pipeline revisions. The approach is demonstrated on a chess case study using domain-specific tools exposed through the Model Context Protocol and Skills, without modifying the harness itself.

## Key Takeaways
- The harness decouples analysis design from data access by separating model-driven construction from deterministic execution: models help specify and explore the procedure, but the private-data run is a fixed, inspectable, reusable sequence of operations rather than a live model interaction.
- Data-dependent computation is delegated to SQL and tools rather than the language model, so the pipeline can be inspected and replayed while the model remains outside the private data path; a third model role without tool access supports only minor revisions to the pipeline.
- The generic harness is validated in a chess case study using the author's own games, covering two applications: stratifying game outcomes by the evaluation of the first pawn-ending position and preparing a dataset for later analysis, showing that one construction-and-replay mechanism supports both statistical analysis and research data preparation.

## Context
This work addresses a growing tension in applied AI: externally hosted models are powerful but unsuitable for private or regulated data. By treating the model as a design-time assistant rather than an execution-time participant, the paper offers a way to keep sensitive records on local infrastructure while still benefiting from model-assisted specification and tool exploration. The chess case study is explicitly chosen for analytical complexity, abundant public game collections, and comparatively low privacy risk, making it a controlled setting for a harness intended for higher-stakes domains.

## Implications
For practitioners, the harness provides a practical pattern for using hosted models in privacy-sensitive analytical workflows without exposing raw data or results to external services. For the field, it suggests that agentic systems can be made trustworthy by freezing model-generated procedures into inspectable, parameterized pipelines whose execution is auditable and reproducible. The separation of construction, execution, and revision roles also points toward reusable, schema-grounded tooling patterns that can be adapted across domains beyond chess.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.39978v1)
