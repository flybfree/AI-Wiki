---
title: Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use
url: http://arxiv.org/abs/2612.04217v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-02_17-39-03Z_ShellorScreen_BenchmarkingPersonalAssistantAgentso.md
generated_at: 2026-12-03 21:59
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper introduces ShellOrScreen, a benchmark of 207 tasks designed to test whether a personal assistant agent, working on the same computer as its user, can infer unstated intent from the computer's state rather than from the literal wording of a request. A request typically states only part of what the user means, leaving the rest to common ground that the user assumes the assistant shares; following the request literally can therefore produce the wrong result. Evaluating 15 models, the authors find that even the best model, Claude Opus 5.5, succeeds on only 59.9% of tasks, and 13 of the 15 models succeed on fewer than half. Follow-up experiments on seven models show that published shell-versus-screen selection rules do little to help, while supplying a reminder and the situation facts lifts average success from 37.5% to 67.9%, and explicitly stating the user's intent raises it to 82.2%.

## Key Takeaways
- The core failure mode is underspecification: requests deliberately omit the situation, so an assistant must read the computer state to decide what to do, when to do it, and whether to act through the shell or the screen. Literal instruction-following is insufficient and can be actively misleading.
- Current models are weak and uneven on this setting: the best-performing model reaches only 59.9% success, and 13 of 15 models fall below 50%, indicating a wide spread in capability rather than a uniformly solved problem.
- Prompting and context matter more than published selection heuristics: two published rules for choosing between shell and screen leave average success close to the unguided baseline, whereas a reminder plus the facts of the situation raises average success from 37.5% to 67.9% and narrows the gap between models, and stating what the user means raises the average to 82.2%, with all seven tested models then succeeding on at least three-quarters of tasks.

## Context
This work sits at the intersection of computer-use agents, common-sense reasoning, and human-computer interaction. As assistants move from answering questions to operating real desktops, terminals, and applications, the central challenge shifts from executing explicit commands to inferring unstated goals from observable state. ShellOrScreen targets that gap by isolating the situation as the only signal, making it a controlled test of whether agents can ground intent in the environment rather than in the literal prompt.

## Implications
For practitioners and developers, the results suggest that shell-versus-screen choice should not be delegated to fixed published heuristics; instead, agents benefit from explicit situation awareness, reminders, and structured access to the computer state. For evaluation, the benchmark shows that headline task success can hide large model-to-model variance and that gains from better prompting are substantial, meaning progress should be measured on underspecified, context-dependent tasks rather than only on fully specified instructions. Ultimately, the findings indicate that reliable personal assistants on a computer in use will require stronger grounding in situational context, not merely stronger instruction following.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.04217v1)
