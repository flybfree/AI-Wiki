---
title: Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels
published: 2026-12-04T03:40:24Z
authors: Mohamed Tarek Ibn Ziad, Bodhisatwa Chatterjee, Siva Kumar Sastry Hari, Rajan Yadav, Humphrey Shi, Christos Kozyrakis
url: http://arxiv.org/abs/2612.06798v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels

## Abstract
LLM-based coding agents now write GPU kernels in minutes. Agentic optimization loops and kernel benchmark leaderboards accept these kernels once they pass a handful of tests. Yet passing those tests says nothing about their memory or thread safety. We present the first large-scale empirical study of this gap, spanning eight frontier and open-weight models, two public benchmarks, a production agentic framework, and agentic optimization loops. We find that about one in seventeen test-passing kernels reads out of bounds, reads uninitialized memory, or has a data race, and nearly half of these return correct outputs even where they violate. Worse, half the violations occur at untested inputs, so a sanitizer run on the tested inputs misses them too. However, checking safety in every round of an optimization loop cuts GPT-6 Sol's unsafe final kernels from 17 to 2 of 157, at a 14% speed cost for the simplest check.

## Metadata
- **Published**: 2026-12-04T03:40:24Z
- **Authors**: Mohamed Tarek Ibn Ziad, Bodhisatwa Chatterjee, Siva Kumar Sastry Hari, Rajan Yadav, Humphrey Shi, Christos Kozyrakis
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.06798v1)