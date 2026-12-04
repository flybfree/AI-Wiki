---
title: HGC: Preserving Organizational Control When Switching AI Agent Providers
url: http://arxiv.org/abs/2611.40109v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-11-29_22-15-07Z_HGC_PreservingOrganizationalControlWhenSwitchingAI.md
generated_at: 2026-12-03 22:13
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper introduces the Host Governance Contract (HGC), a provider-independent agreement designed to let organizations replace AI agent runtimes without losing control over organizational authority, execution history, or the meaning of prior decisions. It argues that simply connecting a new agent to the same tools is insufficient, because different systems may interpret approvals, failed calls, and session state differently. HGC keeps enforcement and records under a host system while allowing the agent runtime to change, and it is illustrated through a procurement scenario with applications to software delivery and protected-data disclosure.

## Key Takeaways
- HGC addresses a concrete interoperability gap: an approval treated as permission for a single action in one system may be treated as permission for an entire session in another, so swapping providers can silently change what an authorization means.
- It defines five linked records and eight obligations covering authorization of individual actions, controlled execution, uncertain outcomes, and provider handover, with a failed call potentially having changed an external system even when no result was recorded.
- The contract relies on trusted enforcement, complete mediation of governed actions, and crash-safe execution state; it does not guarantee exactly-once effects in external services, and it proposes 13 conformance tests plus conditional safety arguments.

## Context
As enterprises adopt AI agents from multiple providers, the operational question shifts from which model or runtime to use to how governance survives a change of runtime. Existing agent tools and enterprise platforms do not by themselves preserve organizational policy, execution records, or unresolved actions across provider boundaries. HGC is proposed as a precise criterion for replacing AI agent runtimes while keeping the meaning of prior decisions intact.

## Implications
For practitioners, HGC offers a concrete contract and conformance-test checklist for auditing whether a new agent runtime can be safely substituted for an old one in governed workflows such as procurement, software delivery, and protected-data disclosure. For the field, it reframes provider switching as a governance problem rather than a pure integration problem, emphasizing that control must live in the host rather than in the agent. Its limits are also important: it does not promise exactly-once external effects, so organizations still need crash-safe state and careful handling of uncertain outcomes.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.40109v1)
