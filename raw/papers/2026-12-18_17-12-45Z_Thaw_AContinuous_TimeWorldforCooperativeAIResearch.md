---
title: Thaw: A Continuous-Time World for Cooperative AI Research
published: 2026-12-18T17:12:45Z
authors: Jeffrey Kent, Robert Ronan, Gerasimos Lampouras
url: http://arxiv.org/abs/2612.31169v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Thaw: A Continuous-Time World for Cooperative AI Research

## Abstract
While a language model on a team is reasoning, its teammates keep acting and the world keeps changing. Existing environments either pause the world while an agent thinks or are built for trained policies acting at a fixed rate, so the cost of deliberation and the demands of cooperation are rarely studied together, and seldom with humans on the same team. We introduce Thaw, an open, deterministic, continuous-time world in which a team of scientists keeps a remote outpost supplied. A scenario file sets the world, and a clock mode sets how much time passes while each agent decides. Task modifiers include limited sight, messaging, a changing economy, threats that require joint action and a covertly harmful teammate; each can be compared with a reference scenario. Each seat on the team can be held by a language model, a trained policy, a scripted program or a person. In experiments with six language models, behavior measures show that models can survive threats without repelling them jointly, a distinction survival scores alone miss. On a fast supply task, longer delays reduce survival even when drawn independently of the current decision. The simulator, scenarios, adapters and run records are open source.

## Metadata
- **Published**: 2026-12-18T17:12:45Z
- **Authors**: Jeffrey Kent, Robert Ronan, Gerasimos Lampouras
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.31169v1)