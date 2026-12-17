---
title: AIRun: A Production Framework for Failure-Driven MCP Tool Evolution
published: 2026-12-14T02:52:52Z
authors: Abhijeet Apsunde, Prasad Wali, Paul Son, Sai Charan Malipeddy
url: http://arxiv.org/abs/2612.21382v2
type: paper-summary
tags: [paper-summary, arxiv]
---

# AIRun: A Production Framework for Failure-Driven MCP Tool Evolution

## Abstract
AIRun is a production data-access server exposing observability capabilities for eBay's messaging infrastructure through the Model Context Protocol (MCP), used by an existing LLM-based incident investigation agent operated by on-call engineers. We report six months of production experience building and operating AIRun. Deployment exposed recurring agent-specific failure modes less visible in conventional human-facing API workflows: agents omitted critical query constraints, misinterpreted ambiguous schema descriptions, and failed silently on timeout. In response, we evolved AIRun through a reusable engineering loop - instrument, observe, diagnose, remediate, verify - repeated as new failures surface, applied as five deployment milestones: instrument tool use for agent visibility, catalog recurring failures by root cause, evolve tool descriptions with anti-pattern examples, introduce asynchronous execution for long-running queries, and reduce token overhead as the tool suite grows. The later milestones are remedies for constraints specific to our deployment, not steps every adopting team will need. Across 1,200+ production agent queries and 89 documented failures, execution success rose from 60% at initial deployment to 85% at the end of a structured Jan-Mar 2026 measurement period, while partition-filter omission fell from 75% to 5%. A separate December 2026 gateway-log snapshot recorded 93.6% call success across 1,446 calls from 21 engineer accounts, indicating continued production use beyond the original period. Through five production case studies, we report the engineering practices that proved useful and lessons for practitioners building AI-consumable tools.

## Metadata
- **Published**: 2026-12-14T02:52:52Z
- **Authors**: Abhijeet Apsunde, Prasad Wali, Paul Son, Sai Charan Malipeddy
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.21382v2)