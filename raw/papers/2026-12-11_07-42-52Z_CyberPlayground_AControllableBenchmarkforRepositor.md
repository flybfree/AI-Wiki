---
title: CyberPlayground: A Controllable Benchmark for Repository-Level Agentic Vulnerability Discovery
published: 2026-12-11T07:42:52Z
authors: Yiyang Chen, Longfei Chen, Junjie Li, Zihan Wang, Keyun Luo, Jiaming Wang, Long Wang, XiaoFeng Wang, Chao Zhang
url: http://arxiv.org/abs/2612.18102v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# CyberPlayground: A Controllable Benchmark for Repository-Level Agentic Vulnerability Discovery

## Abstract
LLM agents are increasingly used to audit software repositories, yet benchmarking agentic vulnerability discovery is limited by its data sources: evaluations on known CVEs risk pre-training contamination, and existing synthetic corpora often lack realism. More fundamentally, with inflexible designs and outcome-only evaluation, prior benchmarks mostly reveal which models find more vulnerabilities, while providing limited insight into why auditing agents find some and miss others. We introduce CyberPlayground, a controllable, realistic, and challenging benchmark to systematically evaluate repository-level agentic vulnerability discovery. CyberPlayground comprises 178 audit tasks and 501 synthesized vulnerabilities across 90 real-world open-source projects. Rather than transplanting known CVEs, which is constrained by their limited portability and fixed patterns, CyberPlayground synthesizes novel vulnerabilities, from local flaws to project-level flaws that require agents to connect clues scattered across the codebase, and systematically verifies their realism. This synthesis offers considerable flexibility in where vulnerabilities reside, what patterns they exhibit, and how coexisting ones interact, enabling us to curate a multi-dimensional benchmark to analyze how each of these factors shapes agentic auditing behavior. Evaluating 9 frontier models on CyberPlayground shows that it remains unsaturated, with even the strongest model scoring only 61.7% verified recall. Our multi-dimensional analysis exposes key structural bottlenecks across exploration scaling, vulnerability identification, and audit exhaustiveness, revealing that current agentic auditing paradigms still leave substantial model capability untapped.

## Metadata
- **Published**: 2026-12-11T07:42:52Z
- **Authors**: Yiyang Chen, Longfei Chen, Junjie Li, Zihan Wang, Keyun Luo, Jiaming Wang, Long Wang, XiaoFeng Wang, Chao Zhang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.18102v1)