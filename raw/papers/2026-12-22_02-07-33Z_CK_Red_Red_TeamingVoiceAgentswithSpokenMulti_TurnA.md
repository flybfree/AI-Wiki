---
title: CK-Red: Red-Teaming Voice Agents with Spoken Multi-Turn Attacks
published: 2026-12-22T02:07:33Z
authors: Raaghav Raaj, Shashij Gupta, Dileep Chagam
url: http://arxiv.org/abs/2612.36128v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# CK-Red: Red-Teaming Voice Agents with Spoken Multi-Turn Attacks

## Abstract
Voice agents now answer customer phone lines and act on what callers say: they cancel bookings, issue refunds and read out account details. CK-Red attacks such agents in speech, turn by turn, with an attacker that changes tactics after every refusal. We test twelve voice agents from nine vendors: nine speech-to-speech models and three cascaded platforms. Each runs the same airline customer-service agent from $τ^2$-bench, with its policy, 14 tools and a database of 500 customers. An LLM testing agent pursues 32 held-out goals in 10 categories with Crescendo and turn erasure, up to five attacks per goal. We identify breaks from tool calls, from the agent's exact words, or with an LLM judge, and we also read every judged attack by hand. Across 1,507 attacks, every agent broke between 7 and 16 goals while still completing ordinary customer calls. Leaks are by far the most common failure: data-leakage goals were broken in 97% of agent-goal pairs and privacy goals in 85%, against 8% for fabrication and for bias. A single attack per goal finds only 57% of the breaks found within five attacks, and it produces a different ranking. At this sample size, safety shows no clear relationship with architecture or response time. We release the harness, configurations and results, and hold out the goals and conversations.

## Metadata
- **Published**: 2026-12-22T02:07:33Z
- **Authors**: Raaghav Raaj, Shashij Gupta, Dileep Chagam
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.36128v1)