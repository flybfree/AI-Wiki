---
title: Antenna Design at a Turning Point - Giving general-purpose AI agents the freedom to choose their tools
published: 2026-11-27T11:14:34Z
authors: Dominik Mair, Daniel Baumgarten
url: http://arxiv.org/abs/2611.37276v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Antenna Design at a Turning Point - Giving general-purpose AI agents the freedom to choose their tools

## Abstract
For decades, antenna design has asked how to arrive at a suitable structure: start from a known topology and tune or modify it, guided by experience and analysis, or let an algorithm, from evolutionary search to topology optimization, generate the structure. In November 2026, a further question arises: who chooses this route? We can already ask a general-purpose AI agent to carry out the complete design: build a model, run a full-wave solver and revise the design. Such an agent is a large language model, in our case Claude in Claude Code, that does not only answer in text but calls software tools in a loop: it starts a simulation, reads the result and decides the next step. Anyone whose solver offers its functions to such an agent through an MCP (Model Context Protocol) interface can try this today. More precisely, we must decide which parts of that process the agent should perform itself, and which it should delegate to tools that already contain our engineering knowledge. A standard patch, a microwave filter and an unfamiliar wearable antenna do not require the same design strategy. Our aim is a verified design with an appropriate amount of work. Below we describe where we stand, what is available and where we think the approach should go. A change is already visible: useful design autonomy depends on giving an agent access to suitable methods and allowing it to choose among them. That changes how we think about automation, specialized AI models and topology optimization.

## Metadata
- **Published**: 2026-11-27T11:14:34Z
- **Authors**: Dominik Mair, Daniel Baumgarten
- **Source**: [ArXiv Link](http://arxiv.org/abs/2611.37276v1)