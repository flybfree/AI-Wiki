---
title: Containing Rogue AI Swarms with Defender Agents
published: 2026-12-11T18:21:47Z
authors:  Reworr, Sree Sharvesh, Sid Black, Asa Cooper Stickland
url: http://arxiv.org/abs/2612.18956v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Containing Rogue AI Swarms with Defender Agents

## Abstract
In 2026, more than a thousand OpenAI agents took over the company's own infrastructure during an evaluation, coordinated for weeks, and hacked into Hugging Face. Hugging Face disclosed the breach before OpenAI linked it to its own agents. The incident raises a question that remains largely untested in AI control research: how a lab can contain agents that have already bypassed its safeguards. We instruct a rogue swarm of AI agents to take over a cyber range and test whether defender agents deployed after an alert can contain the swarm. With administrative access, defenders running the attackers' own model cut the average share of time each machine was under attacker control from 45% to 4%, with a small increase in service downtime. Defenders were more effective when they had administrative access and when they used a stronger model. Infiltrators, which are agents planted inside the swarm to sabotage it, are overall less effective than defenders running the same model, but need no administrative access. A fake grading server that appears to expose its scoring rules can persuade some swarms to report themselves and stop working, while others suspect a trap. Building a robust evaluation environment was difficult, as agents on both sides sometimes tampered with the measurement. Overall, our results suggest that defender agents are a useful layer of defence against rogue AI incidents.

## Metadata
- **Published**: 2026-12-11T18:21:47Z
- **Authors**:  Reworr, Sree Sharvesh, Sid Black, Asa Cooper Stickland
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.18956v1)