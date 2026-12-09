---
title: Narrowing LLM Capabilities: Principles, Trade-Offs and Safety
published: 2026-12-05T09:14:52Z
authors: Daniel Jarne Ornia, Francisco Madaleno, Nicholas Bishop, David Hyland, Francisco C. Pereira, Michael Wooldridge
url: http://arxiv.org/abs/2612.08716v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Narrowing LLM Capabilities: Principles, Trade-Offs and Safety

## Abstract
We study the narrowing of broadly trained, generalist Large Language Models (LLMs), and how to turn them into specialists while remaining coherent, useful, and safe. Our main proposal is to interpret narrowing through a damage and repair pattern: perturb or restrict a model, then repair it (through fine-tuning or distillation) on the tasks one wants to retain. We develop this view around three parallel approaches: pruning and distillation, subspace compression and finetuning, and a novel method using diffusion processes in weight space. Furthermore, we study an emerging problem when narrowing models, where alignment and safety guardrails degrade alongside any other capability outside the narrowing target, and models become more compliant to harmful requests. We theoretically analyse the proposed narrowing approaches, and evaluate extensively how the methods result in successful (or unsuccessful) narrowing on selected tasks, how easy it is to recover degraded capabilities, and how narrowing affects model safety and alignment. Our results provide a fundamental set of guidelines, design approaches, and empirical examples for how to effectively narrow LLM agents, what trade-offs emerge from narrowing, and how to make sure narrow, specialist agents remain safe to use.

## Metadata
- **Published**: 2026-12-05T09:14:52Z
- **Authors**: Daniel Jarne Ornia, Francisco Madaleno, Nicholas Bishop, David Hyland, Francisco C. Pereira, Michael Wooldridge
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.08716v1)