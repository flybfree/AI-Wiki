---
title: SWE-sweep: Can Agents Autonomously Find and Fix Bugs?
url: http://arxiv.org/abs/2611.35250v1
type: paper-summary
date: 2026-11-29
source_paper: 2026-11-25_21-43-50Z_SWE_sweep_CanAgentsAutonomouslyFindandFixBugs.md
generated_at: 2026-11-29 21:21
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
SWE-sweep is a benchmark for the open-ended setting in which a coding agent is given a repository containing many concurrent bugs, with no information about their nature or location, and must autonomously discover and fix as many bugs as possible. It is constructed from real GitHub issue-pull request pairs, using a single commit at which the maximum number of bugs are present simultaneously, and each repair is checked against hidden tests from the corresponding pull request plus the existing test suite to detect regressions. Across 4,068 bugs spanning 22 programming languages and 100 repositories, including NumPy (Python), OpenCV (C++), and Lean 4 (Lean), the best of 7 evaluated language models resolves only 4.7 percent of all bugs.

## Key Takeaways
- The benchmark targets autonomous maintenance rather than issue resolution: agents must explore and understand a large codebase over long-horizon work, repair bugs without introducing regressions, and manage interactions among fixes that are not independent, rather than simply applying a known patch to a reported issue.
- The scale and difficulty are substantial: 4,068 bugs across 22 languages and 100 repositories, with evaluation combining hidden pull-request tests and the existing suite. The best agent resolves only 4.7 percent of bugs, and the challenge is generally in discovering bugs rather than repairing them.
- Simple test-time scaling approaches are effective but yield diminishing returns, indicating that simply spending more inference compute does not close the gap. The results expose a substantial difference between resolving reported issues and autonomously maintaining software.

## Context
Most existing software engineering benchmarks evaluate coding agents on concrete, well-specified tasks, typically by supplying a codebase together with a user-reported issue to resolve. As users delegate increasingly broad outcomes to coding agents, the natural next step is for agents to determine not only how to perform useful work but also what useful work needs to be done. SWE-sweep therefore shifts evaluation from reactive bug fixing to proactive, open-ended software maintenance, where the agent must decide what is broken, which problems matter, and how to solve them before they are reported.

## Implications
For the field, SWE-sweep suggests that current coding agents are far from reliable autonomous maintainers of large repositories, and that progress will require better bug discovery, long-horizon planning, regression-aware repair, and reasoning about interacting fixes rather than only stronger patch generation. For practitioners, it is a caution that agents should not yet be trusted to self-maintain production codebases without human oversight, issue triage, and regression testing. For benchmark design, it argues for evaluating agents on discovery and maintenance, not just on resolving pre-specified issues, and for treating test-time scaling as a partial rather than sufficient remedy.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.35250v1)
