---
title: A Data-Isolated Agent Harness for Analytical Workflows
published: 2026-11-29T18:59:05Z
authors: Fredrik A. Dahl
url: http://arxiv.org/abs/2611.39978v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# A Data-Isolated Agent Harness for Analytical Workflows

## Abstract
Externally hosted language models can help develop analyses even when the data and results must remain local. We present an agent harness that separates the construction of an analytical procedure from its execution on private data. One model role specifies the task in dialogue with the user, while another explores tool calls against an empty database created from an approved schema. The host freezes the operations required to produce the selected outputs into a parameterized pipeline. Execution on private data, including reporting and export, requires no model calls. A third model role, without tool access, supports minor revisions to the pipeline. The fixed sequence of operations can be inspected and reused, while SQL and the tools handle data-dependent computation.   We demonstrate the generic harness in a chess case study by supplying a chess database, domain-specific tools exposed through the Model Context Protocol (MCP) and Skills, without modifying the harness itself. Chess was chosen for its analytical complexity, the availability of large public game collections, and its comparatively low privacy risks. Two applications use the author's own games: an analysis of game outcomes stratified by the evaluation of the first pawn-ending position, and the preparation of a dataset for subsequent analysis. The resulting pipelines illustrate how the same construction and replay mechanism supports both statistical analysis and research data preparation.

## Metadata
- **Published**: 2026-11-29T18:59:05Z
- **Authors**: Fredrik A. Dahl
- **Source**: [ArXiv Link](http://arxiv.org/abs/2611.39978v1)