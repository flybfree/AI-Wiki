---
title: Monitorability Is Not Portability: Directed Evidence for Runtime Monitor Reuse
published: 2026-12-09T11:58:43Z
authors: Zhuang Qiang Bok, Zhongtian Sun
url: http://arxiv.org/abs/2612.14846v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Monitorability Is Not Portability: Directed Evidence for Runtime Monitor Reuse

## Abstract
AI safety monitors cannot be assumed to remain reliable when the underlying agent changes, even when upgrading to a more capable model. Across multiple language models and agent environments, we show that previously reliable monitors can perform no better than random guessing or even mistake safe behavior for harmful behavior and vice versa. Neither greater model capability nor similarity between environments reliably predicts successful monitor reuse.   In our experiments, directly evaluating monitors on up to 20 labeled examples outperforms more sophisticated statistical prediction methods. We introduce SELECT TRUST, a framework for determining when sufficient evidence exists to reuse a monitor while controlling the risk of misplaced trust under stated assumptions. We further show that detecting harmful behavior and detecting it early enough to enable intervention are distinct challenges.   For researchers, these findings call for separating detectability, transferability and actionability in safety evaluations. For AI practitioners, they highlight the need to revalidate safeguards whenever an agent's model, tools, permissions or operating environment materially changes.

## Metadata
- **Published**: 2026-12-09T11:58:43Z
- **Authors**: Zhuang Qiang Bok, Zhongtian Sun
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.14846v1)