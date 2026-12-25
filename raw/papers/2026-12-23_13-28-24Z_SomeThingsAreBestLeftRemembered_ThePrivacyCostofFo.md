---
title: Some Things Are Best Left Remembered: The Privacy Cost of Forgetting in AI Agents
published: 2026-12-23T13:28:24Z
authors: Igor Santos-Grueiro
url: http://arxiv.org/abs/2612.39085v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Some Things Are Best Left Remembered: The Privacy Cost of Forgetting in AI Agents

## Abstract
Language-model agents now act for the same user again and again, on services that keep a linked record of every choice. Deleting the agent's memory is the standard way to protect the user. We show that, against a service that links choices, deletion can reveal more than keeping the memory, because it also resets the randomness that kept the agent's choices consistent. We define this price of forgetting, the extra leakage of exact deletion, in bits. We prove that, when sessions repeat the same task, a tool storing only a secret seed independent of the user avoids it, and that a memory that only copies past choices never makes deletion worse than having no memory; Lean checks the main steps. Across nine models, three environments built on published agent benchmarks and memories written with the prompts of two deployed memory systems, deleting the memory halfway through fifteen sessions lets the service see 0.35 (95% interval 0.32-0.38) more of the user's three to five acceptable options than keeping it, when the user asks for a repeat purchase and result lists are reordered between sessions. Memory systems should therefore delete the user's data and keep the seed.

## Metadata
- **Published**: 2026-12-23T13:28:24Z
- **Authors**: Igor Santos-Grueiro
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.39085v1)