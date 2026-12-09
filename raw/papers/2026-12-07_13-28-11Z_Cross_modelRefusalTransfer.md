---
title: Cross-model Refusal Transfer
published: 2026-12-07T13:28:11Z
authors: Anthony Nguyen, Wenjun Lin, Yan Yan
url: http://arxiv.org/abs/2612.11053v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Cross-model Refusal Transfer

## Abstract
Safety alignment in large language models normally requires post-training repeated from scratch for every new model family. We introduce Cross-model Refusal Transfer (CRT), a gradient-free method that transfers refusal behavior from an aligned donor LLM into an unaligned recipient from a different architecture family. CRT learns an orthogonal map between model spaces to transport and purify the donor's refusal direction, then permanently writes it into recipient MLP weights via closed-form conditional editing. Across four cross-family pairs spanning four model families, CRT reaches up to an 85.3% Safe Rate on held-out harmful benchmarks while preserving general capabilities and low over-refusal.

## Metadata
- **Published**: 2026-12-07T13:28:11Z
- **Authors**: Anthony Nguyen, Wenjun Lin, Yan Yan
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.11053v1)