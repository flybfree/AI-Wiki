---
title: "Summary: Research-Paper Backfill — 2026-12-03"
date: "2026-12-03"
type: research-paper-backfill
status: "Retrospective paper-only supplement added 2026-12-22; not a complete daily AI briefing"
tags: [ai-intelligence, research-paper-backfill, agents, evaluation, coding-agents]
sources:
  - "http://arxiv.org/abs/2612.05657v1"
---

# Summary: Research-Paper Backfill — 2026-12-03

**Scope:** This is a retrospective, paper-only supplement for December 3, 2026 (America/Chicago). No full daily AI news edition for this date is present in the archive, and this page does not attempt to reconstruct one.

The paper was submitted at 13:15 UTC on December 3 (07:15 CST). It was summarized and automatically accepted on December 22 under the configured 0.85 score threshold; that acceptance date is not being represented as December 3.

## Research Paper

[**HarnessTax: How Much Does the Harness Matter for Coding Agents?**](../papers/2026-12-03_13-15-15Z_HarnessTax_HowMuchDoestheHarnessMatterforCo_summary.md) ([original arXiv paper](http://arxiv.org/abs/2612.05657v1)) compares eight models across three production coding-agent harnesses and four benchmarks. The authors report that, for a fixed model, harness choice often changes cost more than success. For example, Claude Code cost 2.1 times as much as Pi on one Terminal-Bench 4.0 comparison without a statistically detectable success-rate difference. They also report a 3.0-times cost increase from enabling Codex subagents on Terminal-Bench 2.0 without an improvement in success.

## Why It Matters

Agent performance comparisons can be confounded by prompts, tools, context handling, and orchestration. This paper argues for evaluating cost alongside success and testing harness components separately, rather than attributing all outcomes to the underlying model.

**Evidence limits:** The claims above are from the paper’s reported evaluation. They should be interpreted within its tested models, harnesses, and benchmarks; the abstract does not provide all per-task details.
