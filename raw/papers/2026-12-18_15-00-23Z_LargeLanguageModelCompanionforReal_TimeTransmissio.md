---
title: Large Language Model Companion for Real-Time Transmission System Security Management
published: 2026-12-18T15:00:23Z
authors: Adrien Bolland, Louis Wehenkel, Paul Mangold
url: http://arxiv.org/abs/2612.31447v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Large Language Model Companion for Real-Time Transmission System Security Management

## Abstract
Transmission system operators receive a continuous flow of information about the system and must ensure its secure operation. In practice, they have access to many computational tools to address security questions. They must decide what possible issue to investigate and with which tools, early enough to act. We propose a generic architecture for an AI companion that proactively raises security alerts and recommends preventive or corrective actions to the human operator in real time. It is composed of several interacting language-model agents: some follow the incoming information, an orchestrator agent processes it and decides autonomously when an investigation is needed, and specialist agents are each dedicated to one type of analysis. The specialists run computational tools as needed and send their findings to the orchestrator, which decides what alerts and action recommendations to give to the human operator. We build a prototype implementing this architecture and test it on seven scenarios in the Nordic test system, observed through a simulated SCADA stream. These scenarios cover a variety of situations an operator may face. When a security issue arises, the companion recommends actions that would have improved security if they had been applied by the operator.

## Metadata
- **Published**: 2026-12-18T15:00:23Z
- **Authors**: Adrien Bolland, Louis Wehenkel, Paul Mangold
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.31447v1)