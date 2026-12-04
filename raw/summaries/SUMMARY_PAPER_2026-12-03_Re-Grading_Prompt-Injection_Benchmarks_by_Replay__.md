---
title: Re-Grading Prompt-Injection Benchmarks by Replay: Check Defects, Grader Choice, and the Decisions Built on Them
url: http://arxiv.org/abs/2612.04580v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-02_20-01-50Z_Re_GradingPrompt_InjectionBenchmarksbyReplay_Check.md
generated_at: 2026-12-03 21:59
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper asks whether the verdicts produced by security benchmarks for AI agents survive independent evidence of the attacker's intended effect, and whether stricter checking changes the decisions built on those verdicts. The authors systematize what security graders inspect, replay released episodes of two prompt-injection benchmarks written by different groups in their own simulators, and audit their verdicts against independent specifications of each attacker goal. They find that state-based verdicts mostly survive, though several native checks test less than the goal demands, and that under state- and trace-based graders no pre-declared decision change holds up: the apparent changes are near ties, threshold crossings, or crash accounting. A language-model judge reverses one defense choice by counting attempts and legitimate actions as attacks, but even that reversal is not significant once shared user tasks are accounted for.

## Key Takeaways
- Security graders inspect different levels of evidence, from an agent's words to an attributable effect; published same-item grader contrasts can be placed on this ladder to show how much each check actually demands.
- Replaying released episodes of two prompt-injection benchmarks in their own simulators shows that state-based verdicts mostly survive independent audit, but several native checks test less than the attacker goal demands.
- Under state- and trace-based graders, no pre-declared decision change holds up: the apparent changes are near ties, threshold crossings, or crash accounting.
- A language-model judge reverses one defense choice by counting attempts and legitimate actions as attacks; even that reversal is not significant once shared user tasks are accounted for.

## Context
AI agents are increasingly deployed in settings where prompt injection can redirect them, and benchmarks are used to compare defenses and report how often attacks succeed. Because graders decide whether an attack worked, the choice of grader can shape which defenses look better and which decisions are made. This paper matters because it tests whether those verdicts are robust to independent evidence rather than merely to the benchmark's own checks.

## Implications
Practitioners should not treat benchmark verdicts as settled facts; stricter or independent checking can reveal that native checks under-test the attacker goal. Decisions built on state- and trace-based graders, such as defense selection, may not survive replay and should be re-evaluated with independent specifications and shared-task controls. The results argue for reporting grader choice, auditing verdicts against attacker goals, and treating apparent decision changes as near ties or artifacts until confirmed.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.04580v1)
