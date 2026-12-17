---
title: LLM Tool Use over MCP: Tool-Level Experience and Cross-Server Interoperability in Engineering Design
published: 2026-12-15T00:04:37Z
authors: Amir Behbahanian, Kyungjin Moon
url: http://arxiv.org/abs/2612.23474v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# LLM Tool Use over MCP: Tool-Level Experience and Cross-Server Interoperability in Engineering Design

## Abstract
Language-model agents can now drive engineering software, but they often stop short of a finished design, repeat failed steps or need a person to close the loop. We built Pallas14, an environment in which an agent drives five engineering programs (KiCad, ngspice, FreeCAD, Elmer and openEMS) through the Model Context Protocol, and tested two ideas. The first is experience kept with each tool: rules and write-ups that the agent records after each run and reads before the next. After the agent built 15 training boards, it built 15 unseen boards twice each, with and without this experience. With experience, 16 of 30 runs passed every required check, against 8 of 30 without (paired two-sided exact Wilcoxon test, p = 0.035). Experience removed most design rule violations, but not the unconnected pads that the agent's own check could not see. The second idea is passing design files directly between the programs. One request took a regulator board through all five programs with no person between the steps; 12 of 16 tasks passed once four defects in the environment were fixed. Experience helps where the tool reports the problem, and automated chains carry numerical errors as faithfully as files.

## Metadata
- **Published**: 2026-12-15T00:04:37Z
- **Authors**: Amir Behbahanian, Kyungjin Moon
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.23474v1)