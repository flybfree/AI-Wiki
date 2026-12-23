---
title: FinMAS: Evaluating Indirect Prompt Injection in Financial Multi-Agent Systems
published: 2026-12-21T19:37:33Z
authors: Shuquan Wang, Erfan Pirmorad, Jack Ji
url: http://arxiv.org/abs/2612.35728v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# FinMAS: Evaluating Indirect Prompt Injection in Financial Multi-Agent Systems

## Abstract
LLM agents are increasingly deployed as teams, in which some agents read untrusted external data while more privileged agents take consequential actions. We ask how this division of labor changes a system's exposure to indirect prompt injection, where an attacker hides an instruction in the data an agent reads. We introduce FinMAS, a financial multi-agent-system security benchmark: 57 realistic agent tasks across five areas of finance, each paired with injection attacks and scored by a deterministic change in environment state. Every task runs over a single agent and three multi-agent topologies. To explain its results rather than only compare configurations, we factor attack success into reach, whether the injected instruction arrives at the privileged agent, and obedience, whether the agent then acts on it. Moving to a delegated team changes both: it lowers reach but raises obedience, because a relayed instruction arrives as a trusted colleague's request rather than as external data. On Claude Sonnet 4 this raises attack success from 36% to 73%. The obedience rise holds for two of the three models from different vendors (the third already obeys as a single agent), yet the two factors balance differently for each. Whether a team is safer or more exposed than one agent must therefore be measured on the configured system rather than inferred from a model's standalone robustness. Standard ported defenses reduce the attack but do not eliminate it.

## Metadata
- **Published**: 2026-12-21T19:37:33Z
- **Authors**: Shuquan Wang, Erfan Pirmorad, Jack Ji
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.35728v1)