---
title: DASH: Drafting from Activations and State of Hybrids
published: 2026-12-23T03:19:38Z
authors: Wentao Lu, Li Wan, Jesse Clark
url: http://arxiv.org/abs/2612.38234v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# DASH: Drafting from Activations and State of Hybrids

## Abstract
Speculative decoding speeds up generation by letting a small drafter propose several tokens that the target model verifies in one forward pass. Current block drafters condition on the target's hidden states, a design built for attention-only models. Hybrid targets that interleave gated linear-attention (GDN) layers with full attention carry much of their context in a recurrent state, which these drafters never see. We present DASH (Drafting from Activations and State of Hybrids), a block drafter for hybrid targets that reads the target's GDN recurrent state alongside its hidden states. Three further parts sit on top of that read: a weight-shared second drafting pass, a low-rank refiner on the draft logits, and a carry of the target's hidden states at rejected positions into the next round. Its candidates are verified as a tree ranked by a learned selector.   We train DASH on Qwen3.8-27B, distilling the target's own greedy continuations: 2.6M rows, 5.85B tokens, thinking on and off. Across 14 benchmarks spanning math, code, tool use and chat, DASH accepts 7.07 tokens per verify round on average, against 4.37 for the released DFlash2 drafter (1.62x). On math and code it reaches 9.28 on MATH-500 (DFlash2: 5.47), 9.23 on HumanEval (5.32) and 8.97 on GSM8K (5.41). It leads on every one of the 14 benchmarks, from 1.51x on Arena-Hard v2 to 1.73x on HumanEval. With thinking on, where accepted lengths are shorter for both drafters, DASH accepts 4.58 tokens per round on eight public benchmarks against DFlash2's 3.03 (1.51x). Every output is checked token by token against the target's greedy decode; all of DASH's divergences are bf16 near-ties.

## Metadata
- **Published**: 2026-12-23T03:19:38Z
- **Authors**: Wentao Lu, Li Wan, Jesse Clark
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.38234v1)