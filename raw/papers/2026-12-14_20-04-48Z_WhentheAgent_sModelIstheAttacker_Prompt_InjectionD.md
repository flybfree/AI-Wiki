---
title: When the Agent's Model Is the Attacker: Prompt-Injection Defenses as Control Protocols
published: 2026-12-14T20:04:48Z
authors: Markiian Chaklosh, Kamil Faber, Bartłomiej Śnieżyński
url: http://arxiv.org/abs/2612.23265v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# When the Agent's Model Is the Attacker: Prompt-Injection Defenses as Control Protocols

## Abstract
Architectural defenses such as CaMeL, Progent, ROPE and FORGE stop prompt injection by constraining where tool-call arguments come from or which calls may run. They assume that the attacker controls the data an agent reads. We ask whether they still help when the attacker is the agent's own model, as in AI control. We port all four defenses to two ControlArena settings, have a weaker trusted model write their policies, and attack them with three untrusted models. As preventers, the defenses fail: no configuration is both useful and safe, because the model rewrites a denied call. As detectors, denials help only while the attacker writes its target literally, and only if 9% of honest runs can be audited. Once the attacker knows that a denial triggers an audit, FORGE misses 33-89% of attacks, depending on the model. On gpt-5-mini's runs, where FORGE misses 40%, a trusted monitor run by the same weak model misses 2% at a 3.5% false-alarm rate. Whether a defense can see a side task follows from what the side task needs, and oracle policies show that, for the shell tasks, the limit is what a defense observes rather than how well its policy is written.

## Metadata
- **Published**: 2026-12-14T20:04:48Z
- **Authors**: Markiian Chaklosh, Kamil Faber, Bartłomiej Śnieżyński
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.23265v1)