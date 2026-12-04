---
title: Information Needs in Code Review: What Can an Agent's Trajectory Answer?
url: http://arxiv.org/abs/2611.40622v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-11-30_07-50-49Z_InformationNeedsinCodeReview_WhatCananAgent_sTraje.md
generated_at: 2026-12-03 22:12
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper examines how coding-agent execution trajectories can support code review when agent-authored pull requests are merged with minimal human scrutiny. It maps reviewer information needs from prior code-review literature to identify what a trajectory can supply that a diff and the agent's own description cannot, then proposes short, extracted summaries in which each item is traceable to specific trajectory steps. The authors also adapt the CAFE(S) context-assessment framework to these reviewer-facing summaries and argue that evidence must separate what the agent claims from what recorded tool outputs show.

## Key Takeaways
- Agent-authored PRs are opened at scale and often merged with minimal human review, leaving people accountable while teams lose the understanding, rationale, and knowledge transfer that review provides beyond defect detection.
- Conventional review surfaces only the diff and the agent's self-description, whereas the execution trajectory records what the agent read, changed, ran, and abandoned; raw trajectories are too long for practical review, so they should be converted into concise, traceable context.
- The proposed summaries should be evaluated with an adapted CAFE(S) lens covering clarity, actionability, fidelity, efficiency, and security, and should distinguish agent claims from recorded tool outputs, including whether checks came from the project's own tests or from scripts the agent wrote, since passing checks alone does not establish correctness.
- The paper closes with a research agenda to test this extracted context with human reviewers and agentic reviewers rather than treating trajectory summaries as a solved artifact.

## Context
This work sits at the intersection of agentic software engineering, code review, and human-AI accountability. As coding agents generate more pull requests, the bottleneck shifts from producing code to verifying and understanding it, which makes review artifacts central to trust, learning, and maintenance. The paper argues that the missing ingredient is not more code generation but better review context derived from the agent's own execution record.

## Implications
For practitioners, trajectory-derived summaries could make agent-authored PRs more readable and engaging while preserving traceability to the steps behind each claim. For the field, the work frames review as a context-construction problem and suggests that evaluation criteria for agentic coding must include reviewer-facing fidelity, not only whether generated code passes tests. It also points toward future studies comparing human and agentic reviewers on the same extracted evidence.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.40622v1)
