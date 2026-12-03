---
title: PhoneBench: Phone Agents Ace Existing Benchmarks but Fail Everyday Tasks
url: http://arxiv.org/abs/2611.41383v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-11-30_15-19-49Z_PhoneBench_PhoneAgentsAceExistingBenchmarksbutFail.md
generated_at: 2026-12-02 21:56
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
PhoneBench is introduced to test whether phone-use agents can handle everyday multi-app requests rather than benchmark-style tasks. The authors show that agents scoring near-ceiling on AndroidWorld (98%) and MobileWorld GUI tasks (82%) solve only 10.5% of everyday multi-app tasks on PhoneBench-Hard, and even the best models complete at most 18% of value-carrying steps despite completing up to 89% of ordinary steps. Fine-tuning Qwen3.5-9B on roughly 3.3K code-graded trajectories improves results substantially but still leaves PhoneBench-Hard at 7.9%.

## Key Takeaways
- Existing benchmarks overstate capability: agents reach 98% on AndroidWorld and 82% on MobileWorld GUI tasks, yet the best model solves only 10.5% of PhoneBench-Hard tasks on average over three tries, and no model solves more than 2.8% of tasks on all three tries.
- PhoneBench-Hard contains 178 tasks in which an agent must find a phone number, time or name in one app and use it in another while an outdated or look-alike version sits nearby, or ask the user when the request is ambiguous; every task is graded by code that checks the requested change and rejects any other, and every checker is tested against executed near-miss end states.
- Fine-tuning Qwen3.5-9B on about 3.3K code-graded trajectories from the task generator raises AndroidWorld from 36.3% to 64.1%, MobileWorld from 8.0% to 44.0%, VenusBench-Mobile from 4.7% to 22.2%, and PhoneBench-Hard from 0% to 7.9%; checker tests also find that 32% of MobileWorld GUI tasks and 14% of audited AndroidWorld tasks accept a wrong end state.

## Context
Phone-use agents are moving from single-app, scripted evaluations toward real assistants that must move information across apps. The gap between high benchmark scores and low everyday success suggests that current evaluations reward task completion rather than correct value transfer, disambiguation, and robustness to distractors. PhoneBench fills this gap with thirteen apps in an Android emulator, including self-hosted open-source stand-ins for Slack, X, Reddit, Instagram, Spotify and Google Drive.

## Implications
For practitioners, high scores on AndroidWorld and MobileWorld should not be read as readiness for real phone automation; evaluation should include multi-app value transfer, ambiguity handling, and near-miss rejection. For the field, code-graded checkers and near-miss testing are needed to avoid false positives, and fine-tuning on code-graded trajectories is a promising but incomplete path. Industry should treat current agents as unreliable for everyday workflows until they pass PhoneBench-Hard-style tests.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.41383v1)
