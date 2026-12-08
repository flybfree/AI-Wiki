---
title: Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic Optimizers for Coding Agents
published: 2026-12-04T21:10:09Z
authors: Akhil Kasturi, Sahil Sen, Elias Lumer, Vamse Kumar Subbiah
url: http://arxiv.org/abs/2612.08318v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic Optimizers for Coding Agents

## Abstract
Skill optimizers use run feedback to refine the instructions and scripts a coding agent loads before a task. Agentic search over edits is expected to outperform a single rewrite. Yet whether this search helps remains unclear, since evaluations start from a reasonable initial skill that hides the edit's contribution. We compare three agentic optimizers (unguided, teacher-guided OPSD, and learned edit selection) with two simple rewriters and an agent with no skill, all using GPT-5.5. In 375 runs on four SkillsBench tasks, three with held-out items, optimizers start from an empty skill or one with an inserted wrong rule or instruction. The simple rewriters' skills pass 93% and 83% of held-out tests, while each agentic optimizer passes 53% and removes the wrong rule in at most 50% of affected runs (vs. 95% for rewriters). With no skill, the agent passes 97%, and GPT-5.5, GPT-6 Sol, and GPT-6 Astra solve three of four original tasks, while GPT-5.1 passes 15% of runs. OPSD takes 28.1 minutes per run (vs. 11.1 for unguided search) without an extra pass. Our findings suggest trying the agent without a skill, then a simple rewriter, before agentic search, and reporting no-skill and initial-skill pass rates and cost.

## Metadata
- **Published**: 2026-12-04T21:10:09Z
- **Authors**: Akhil Kasturi, Sahil Sen, Elias Lumer, Vamse Kumar Subbiah
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.08318v1)