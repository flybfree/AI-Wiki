# Summary: 2026-11-24_08-44-15Z_LLMAgentAuthorizationAcrossContextCompaction.md
Saved: 2026-11-27 21:55
Source: 2026-11-24_08-44-15Z_LLMAgentAuthorizationAcrossContextCompaction.md
Model: None

---

## Summary
The paper investigates a critical security vulnerability in LLM agents: how automatic context compaction undermines request-derived authorization systems like Progent. These systems protect agents from prompt injection by deriving permissions based on the user's initial request. However, the authors demonstrate that compaction breaks this attribution by placing model-written summaries of earlier turns as user messages, causing the agent to treat the compactor's quotations (including injected text) as legitimate user instructions. To address this, the authors propose a fix that authenticates and carries the user's exact words verbatim across the compaction boundary, ensuring the authorizer credits only what the user actually said. 

## Key Contributions
- **Identification of the Compaction Vulnerability:** The authors show that automatic compaction in Claude Code and Codex misattributes model-generated summaries as user messages, allowing prompt injections to bypass request-derived authorizers.
- **Theoretical Proof of Limits:** They prove that an authorizer lacking byte-level attribution cannot distinguish a forged record from a legitimate one beyond the point of distinguishability, and that this bound is tight.
- **A Robust Authorization Fix:** They introduce a method where the authorizer credits only authenticated user text carried verbatim across the compaction boundary, preventing attackers from shaping the policy.

## Methodology
The authors analyzed how request-derived authorizers (such as Progent) function and how they are impacted by context compaction. They evaluated frontier compactors (Claude Code and Codex) to observe how they mark and retain injected instructions versus injected data. The authors also mathematically modeled the limits of attribution-blind authorizers. Finally, they implemented a proposed fix that authenticates the user's exact words upon arrival and carries them verbatim across the compaction boundary, while still allowing the agent to read the summary. This implementation was tested against adaptive attacks.

## Results
The study found that when policies are derived from a frontier compactor's summary, an attacker's notice can successfully dictate the policy. For example, when an attacker's notice states another account as plain data and the user asks to pay the rent, the policy derived from the compactor's summary admits the notice's account in 91% of cases. In contrast, the policy derived from the user's own words admits it in 0% of cases. The authors proved that their proposed fix ensures the authorizer receives exactly the user's authenticated text or nothing, meaning an attacker can block the policy but cannot shape it. In 40 attacked AgentDojo episodes re-run with the fix, no attacker action completed while the agent read the summary.

## Significance
This research highlights a fundamental security flaw in how LLM agents manage context and permissions. It demonstrates that what a compactor keeps and how it marks it is a critical security parameter. By proving the limits of attribution-blind authorizers and providing a mathematically sound fix, the paper offers a necessary framework for securing LLM agents against prompt injection attacks that exploit context compaction.

## Related Concepts
- LLM Agent Authorization
- Prompt Injection
- Context Compaction
- Request-derived Authorizers (Progent)
- Attribution and Authenticated Text
- AgentDojo (evaluation benchmark)
- Frontier Compactors (Claude Code, Codex)

## Original Paper
[arXiv:2611.32194v1](https://arxiv.org/abs/2611.32194v1)
