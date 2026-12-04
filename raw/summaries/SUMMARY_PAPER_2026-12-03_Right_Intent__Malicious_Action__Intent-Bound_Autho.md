---
title: Right Intent, Malicious Action: Intent-Bound Authorization for Model Context Protocol Tool Calls
url: http://arxiv.org/abs/2612.03586v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-02_10-41-49Z_RightIntent_MaliciousAction_Intent_BoundAuthorizat.md
generated_at: 2026-12-03 18:53
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper addresses a gap in Model Context Protocol (MCP) authorization: tokens decide at issuance which tools a client may call, but never see the task the user actually asked for, so an LLM agent can be steered by instructions hidden in a tool result into misusing a tool it is legitimately authorized to call. The authors propose intent-bound authorization in which a trusted issuer signs a per-task passport listing permitted tools and resources, and SemFW, an MCP proxy, rejects calls outside that passport, asks a local inspector model whether remaining calls serve the task, and routes flagged high-risk calls to an authenticated human. On a fixed corpus the passport checks stopped every tested scope and resource escalation, and the inspector reduced in-scope misuse attack success from 100% to at most 4.2% while passing 85.3-88.2% of benign calls.

## Key Takeaways
- Passport-based confinement is effective against escalation: the signed per-task passport, enforced by the SemFW proxy, stopped every tested scope and resource escalation on the fixed corpus, complementing model-level defenses by checking calls at the protocol boundary.
- Inspector filtering cuts in-scope misuse with modest benign loss: the local inspector reduced attack success on in-scope misuse from 100% to at most 4.2% while still passing 85.3-88.2% of benign calls; two prior defenses were either too strict or too permissive.
- Argument provenance and cryptographic binding matter: in multi-step AgentDojo sessions, the Gemma inspector's false alarms fell from 32.4% to 6.9% once the proxy tracked where destination arguments came from, and a Tamarin model proves authenticated issuance, confinement and approval integrity for an issued passport while showing that a standard proof of possession, which does not cover the request body, can let an observed proof authorize a different call.

## Context
LLM agents increasingly call external tools through protocols such as MCP, where authorization is typically granted broadly at token issuance rather than tied to the user's specific goal. This creates a mismatch between what an agent is allowed to do and what it is supposed to do, leaving room for prompt-injection-style misuse even when every individual call is technically authorized. The paper situates its contribution alongside model-level defenses, arguing that protocol-boundary checks can complement them provided the policy is correct.

## Implications
For practitioners, the work suggests adding task-bound, signed passports and a proxy-enforced inspector layer to agent deployments rather than relying solely on broad tool permissions or model behavior. The provenance tracking and request-body-aware binding are practical design lessons: false alarms and proof-of-possession gaps can be reduced by binding authorization to the actual call contents. The authors also flag an open question: whether issued passports let agents finish clean tasks is still untested, so deployment should weigh security gains against possible task-completion friction.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.03586v1)
