---
title: Specialize by Subtraction: Deployment-Specific Configuration of Coding Agents
published: 2026-12-05T12:51:50Z
authors: Shu Chi, Xiangyu Wen
url: http://arxiv.org/abs/2612.08852v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Specialize by Subtraction: Deployment-Specific Configuration of Coding Agents

## Abstract
Coding agents receive tool definitions and instructions for capabilities that a deployment may rarely use. We present specialization by subtraction, a deployment-level method for selecting a smaller tool set based on workload requirements, tool-use evidence, and dependencies. We preserve the definitions of retained tools and measure the effects on cost and completion over full task runs. On 50 Terminal-Bench tasks, specialization reduces recorded Claude Code charges by 24.2%, with a 78.0% completion rate for each configuration. On 24 held-out SWE-bench Verified tasks, it reduces Codex charges by 23.2%, with a 56.3% completion rate compared with 54.2% for the original configuration. On 20 new SWE-bench Pro tasks, a Claude Code configuration generated from terminal-task records and fixed after development validation records 15.0% lower charges and completes 95.0% of runs compared with 97.5% for the original. The 95% cost interval includes both an increase and a reduction. These results show how deployment-specific tool selection can reduce costs and why the selected configuration should be evaluated on the intended workload.

## Metadata
- **Published**: 2026-12-05T12:51:50Z
- **Authors**: Shu Chi, Xiangyu Wen
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.08852v1)