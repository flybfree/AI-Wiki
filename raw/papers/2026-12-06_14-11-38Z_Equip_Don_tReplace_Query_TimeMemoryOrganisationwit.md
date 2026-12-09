---
title: Equip, Don't Replace: Query-Time Memory Organisation with Retrieval as a Tool
published: 2026-12-06T14:11:38Z
authors: Kuanyan Zhu, Jingbiao Mei, Bill Byrne
url: http://arxiv.org/abs/2612.09750v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Equip, Don't Replace: Query-Time Memory Organisation with Retrieval as a Tool

## Abstract
A personal AI assistant must answer questions whose evidence lies scattered across years of its user's photographs, videos, and emails. On ATM-Bench, the first benchmark for this setting, state-of-the-art memory systems obtain answer-quality scores (QS) below 20, as assessed by the benchmark's LLM judge, on such multi-evidence questions. We show the bottleneck is not retrieval alone. Our hybrid, query-adaptive retriever sets a new state of the art on both benchmark splits. LLM agents that replace it fail at search itself. Even oracle retrieval leaves most multi-evidence questions unanswered, indicating that answer generation falls short as well. We therefore equip rather than replace. REMMI is an agent that organises relevant memory into events at question time, calling the optimised retriever as a tool alongside its own search. REMMI raises multi-evidence QS from 32.8 to 49.8 with a strong agent model (Hard split, n=31; three runs per configuration), while reducing tokens per QS point by roughly 30%. Our results yield a placement principle: retrieval pipelines are suited to finding single pieces of evidence, agents to composing many, and tool use connects the two. Code is available at https://github.com/Lancel0tz/REMMI.

## Metadata
- **Published**: 2026-12-06T14:11:38Z
- **Authors**: Kuanyan Zhu, Jingbiao Mei, Bill Byrne
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.09750v1)