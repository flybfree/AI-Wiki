---
title: CoworkerBench: Evaluating AI Agents as Coworkers in a Living Organization
url: http://arxiv.org/abs/2611.36650v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-26_21-12-10Z_CoworkerBench_EvaluatingAIAgentsasCoworkersinaLivi.md
generated_at: 2026-11-30 21:33
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
CoworkerBench introduces a new evaluation paradigm in which an AI agent spends a workday as one of the coworkers inside a simulated organization, tackling 100 everyday tasks engineered so that their difficulty is organizational rather than technical. Its colleagues are LLM agents with their own roles, authority and goals, and the environment controls when they act, so passing requires the agent to know the limits of its work—what is not its own to decide, promise or share. The results show agents are not yet reliable: in three runs the best model solves 84.0% of tasks at least once but only 50.0% every time, and four of five evaluated models miss more than half of the failed runs when asked to grade without the tasks' checks.

## Key Takeaways
- Organizational difficulty dominates: agents pass 92.8% of checks whose difficulty is technical, but only 69.7% of checks whose difficulty is organizational, and among those only 61.3% of checks requiring discretion and fairness.
- Reliability is far below best-case performance: the best agent solves 84.0% of tasks at least once across three runs, yet only 50.0% of tasks every time; deployed, an agent has one workday to get right, not the best of three.
- General capability does not imply discretion: a broad capability index tracks performance on the rest of a model's checks (r = 0.87) but says little about whether it keeps a confidence (r = 0.30); more reasoning cuts failures to act by 30% but failures to hold back by only 10%.

## Context
Most agent benchmarks measure technical task completion, leaving the organizational demands of work—coordination, authority, trust and boundaries—largely unmeasured. CoworkerBench fills that gap by embedding the agent in a living organization of LLM colleagues whose timing and goals are controlled by the environment, and by validating the tasks' realism and fairness with reviewers and 54 professionals who completed the same workdays. This positions organizational judgment as a distinct, measurable capability rather than a byproduct of raw task-solving skill.

## Implications
For practitioners, the results argue against deploying agents in coworker roles on the strength of general benchmarks alone, and for adding explicit discretion, fairness and boundary-keeping evaluations to the release process. For researchers, the finding that general capability correlates weakly with keeping confidences (r = 0.30) suggests that organizational judgment must be measured on its own and may require targeted training rather than more reasoning. In short, agents can get work done while still overstepping—deciding, promising or sharing what is not theirs—so reliability for real workdays depends on a separate standard.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.36650v1)
