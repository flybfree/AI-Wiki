---
title: OverReach: Permitted MCP Tool Calls That Reach Beyond the Grant
url: http://arxiv.org/abs/2612.04826v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-03_02-04-51Z_OverReach_PermittedMCPToolCallsThatReachBeyondtheG.md
generated_at: 2026-12-03 21:57
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
OverReach is a method for measuring what a permitted Model Context Protocol (MCP) tool call actually returns or changes, beyond what a least-privilege gateway policy checks by tool name and arguments. Across four backends behind ToolHive and agentgateway (two issue trackers, a wiki, and a calendar), blind policies permitted over-reach: on Gitea, reads delivered another user's private issue in 10 of 10 repetitions per gateway, with benign and violating calls identical on every attribute the policies read. Response-side controls did not stop the writes, and the tested mitigations were only partial.

## Key Takeaways
- Over-reach arises because the backend resolves related objects: a permitted read of one issue can return the issue that blocks it, and a permitted comment can append a cross-reference to another issue, so a call can exceed its grant even when it passes the policy decision point.
- On Gitea, reads delivered another user's private issue in 10 of 10 repetitions per gateway, and the benign and violating call were identical on every attribute the policies read; a response filter missed locators in generated text, which agentgateway's native guardrails with our rules caught, but neither response-side control stopped the writes.
- Mitigations are limited: the user's own unscoped credential removed cross-user cases but not those reaching the user's other objects; a GitLab project token stopped every measured cross-project disclosure and write (leaving only a count) but is project-unit; and a filter that deleted foreign records made two LLM agents deny existing dependencies, which was not observed behind a placeholder.

## Context
AI agents increasingly reach multi-user systems such as issue trackers, wikis, and calendars through MCP servers, and operators restrict them with gateways that check each tool call by name and arguments against a least-privilege policy. The paper matters because those policies are blind to backend object resolution, so a call that looks permitted can still disclose or mutate data outside the intended grant.

## Implications
Practitioners should not treat gateway name/argument checks as sufficient evidence of least privilege; they need outcome-aware measurement that compares benign and violating calls at the policy decision point with a database oracle, plus response-side guardrails, while recognizing that filters miss generated-text locators and do not stop writes. Credential scoping such as GitLab project tokens can close cross-project disclosure and writes but only at project granularity, and record-deleting filters can degrade agent behavior unless hidden behind a placeholder.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.04826v1)
