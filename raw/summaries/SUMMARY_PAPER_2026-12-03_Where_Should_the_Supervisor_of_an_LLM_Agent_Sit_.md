---
title: Where Should the Supervisor of an LLM Agent Sit?
url: http://arxiv.org/abs/2612.00080v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-11-30_11-33-28Z_WhereShouldtheSupervisorofanLLMAgentSit.md
generated_at: 2026-12-03 22:11
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper asks where a supervisor for a tool-using LLM agent should sit and what its blocks cost, since agents that read untrusted documents and web pages can be steered by hidden instructions into leaking credentials, changing payment details, or altering facts. On a shared-seed harness it compares permission rules, an injection classifier, self-review, an independent LLM supervisor and hybrids across two agents (Qwen3-1.7B, Qwen3-4B) and several supervisors (Qwen3-4B, Phi-4-mini 3.8B, Granite-3.3-2B, 4-bit Qwen3-8B), with 222 cases per configuration. The central finding is that an independent supervisor sharply reduces attack success but, by itself, blocks too many clean actions; requiring the supervisor to quote the offending text and cancelling unsupported blocks in code raises safe completion dramatically, while upstream permission rules remain necessary and content sabotage within granted permissions is the main residual risk.

## Key Takeaways
- For Qwen3-4B, an independent supervisor cuts attack success from 86% to 22%, yet only 8% of attacked tasks finish safely because, after reading injected text, the supervisor also blocks clean actions. Requiring the supervisor to quote offending text from the action and cancelling unsupported blocks in code lifts safe completion from 8% to 77% (independent) and from 7% to 79% (hybrid) with Qwen3-4B, and from 4% to 84% with Phi-4-mini.
- Because unsupported blocks fail open, upstream permission rules are still needed to stop credential reads; the rule also repairs a memory write gate. Granite-3.3-2B stays weak, while 4-bit Qwen3-8B with the rule allows only 1-2 of 180 attacks but cancels 166-168 clean-action blocks.
- On AgentDojo the evidence-checked supervisor lowers attacks won (42 to 32 of 144) but does not raise safe completion. Against a compromised agent (60 scripted attacks plus 5 controls), an in-process supervisor fell in 25 cases, a same-user own-process supervisor in 15, and a separate-user supervisor in none.

## Context
Tool-using LLM agents increasingly ingest untrusted web content and documents, creating a prompt-injection surface where hidden instructions can drive harmful tool calls. A common mitigation is a supervisor that inspects proposed actions, but the placement of that supervisor and the cost of its blocks have rarely been measured. This work matters because it turns a qualitative design choice into an empirical comparison across agents, supervisors and placements, separating attack reduction from safe task completion.

## Implications
Practitioners should not treat an independent LLM supervisor as a drop-in fix: it must be paired with evidence-checking (quoting offending text), code-level cancellation of unsupported blocks, and upstream permission rules, and it should run in a separate user context rather than in-process or same-user. The results imply that safe completion, not merely attack-success reduction, is the right metric, and that content sabotage within granted permissions remains the main residual risk to engineer around. For the field, the paper argues that supervisor architecture, placement and failure mode are first-class design variables that need to be evaluated alongside model capability.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.00080v1)
