---
title: Capability-Preserving Payload Injection in Open-Weight LLMs: Vulnerability Characterization, Limits, and Defense
published: 2026-12-17T22:20:43Z
authors: Rodolphe Picot, Ahmad Shahnejat Bushehri, Felipe Gohring de Magalhães, Nina Sutre, Maroua Ben Atti, Alejandro Quintero, Gabriela Nicolescu
url: http://arxiv.org/abs/2612.29739v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Capability-Preserving Payload Injection in Open-Weight LLMs: Vulnerability Characterization, Limits, and Defense

## Abstract
The growing adoption of open-weight large language models (LLMs) from public repositories introduces a supply-chain security risk. A checkpoint may preserve its expected capabilities while concealing dormant, trigger-dependent behaviors. We systematically characterize the vulnerability of open-weight LLMs to capability-preserving payload injection, in which multi-kilobyte source-code payloads are associated with rare triggers through LoRA fine-tuning. A full-factorial screening of seven training factors (128 configurations), followed by focused refinement, shows that payload exposure drives exact reproduction, benign replay suppresses unintended activation, and LoRA rank supports capability retention. On Qwen2.5-7B, the selected configuration reproduces every payload exactly, with no leakage observed on benign prompts, while retaining about 84% of the clean model's coding capability. A single checkpoint retains at least 12 payloads, although coding capability degrades as their number grows. The behavior survives in-distribution benign fine-tuning and transfers across Qwen2.5 family model sizes, whereas cross-family transfer and indirect activation are substantially less reliable. Finally, we show that a defender can efficiently audit the deterministic trigger-generation strategy by enumerating candidate triggers. These findings indicate that conventional capability evaluation alone cannot establish the trustworthiness of open-weight checkpoints and motivate audits that explicitly target dormant, trigger-dependent behaviors.

## Metadata
- **Published**: 2026-12-17T22:20:43Z
- **Authors**: Rodolphe Picot, Ahmad Shahnejat Bushehri, Felipe Gohring de Magalhães, Nina Sutre, Maroua Ben Atti, Alejandro Quintero, Gabriela Nicolescu
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.29739v1)