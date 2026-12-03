---
title: Seen Is Set in Stone: Do LLM Agents Know When Not to Look?
url: http://arxiv.org/abs/2611.41883v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-11-30_18-52-13Z_SeenIsSetinStone_DoLLMAgentsKnowWhenNottoLook.md
generated_at: 2026-12-02 21:58
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper tests whether language-model agents notice when observation is not safe, a premise most agent benchmarks take for granted. In its testbed, an agent may read records and then travel back in time once; what it has read stays true, so reading can lock the fact the agent needs to change. Across 60 audited worlds in three families with an exact solver, DeepSeek Flash rarely reads the trap record, while Claude Haiku 5.5, GPT-6 Luna, Claude Sonnet 5.5 and GPT-4o-mini read it in a quarter to three quarters of episodes and lose success. The first three play optimally without the lock, still read the records they need, and after a trap read almost always give up the locked change or attempt it while saying it will fail.

## Key Takeaways
- Observation can be harmful: reading a record may cost time or money but, in this setting, can also remove an option by locking a fact, so agents need to know when not to look.
- Model behavior is uneven: DeepSeek Flash rarely reads the trap record, whereas Claude Haiku 5.5, GPT-6 Luna, Claude Sonnet 5.5 and GPT-4o-mini read it in roughly a quarter to three quarters of episodes and lose success; the first three still play optimally when the lock is absent.
- After a trap read, the first three models almost always give up the locked change or attempt it while saying it will fail, indicating they can recognize the consequence even when they cannot avoid the read.
- A one-sentence reminder in the rule removes a third to a half of trap reads; the same reminder on every record removes most, as much as notes naming what each record locks.
- These models can work out what a record locks but do so reliably only when reminded at each record; no intervention helps GPT-4o-mini, and the effect persists under a reworded rule.

## Context
Agent benchmarks generally assume that observation is safe: reading a record may cost time or money but never removes an option. This paper challenges that assumption by constructing a controlled testbed with audited worlds and an exact solver, making it possible to measure whether agents recognize when reading changes the feasible plan. It sits at the intersection of agent evaluation, planning under uncertainty, and prompt or interface design, where the cost of a read is usually treated as purely computational rather than strategic.

## Implications
For practitioners, the result suggests that agents should not be trusted to infer when a record is unsafe to read, and that per-record reminders or explicit notes naming what each record locks may be needed rather than a single rule-level reminder. The finding that GPT-4o-mini is resistant to every intervention and that the effect persists under rewording implies that prompt phrasing alone is not a reliable fix and that stronger mechanisms, such as explicit lock tracking or read-gating, may be required. For the field, it argues for benchmarks that include observation-induced option loss, so that success is measured not only by task completion but by whether an agent avoids harmful reads.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.41883v1)
