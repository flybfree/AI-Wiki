---
title: Shared KV Heads, Sliding Windows, and Vocabulary Size: Measured Memory and Retrieval Trade-offs in LLaMA 7B, Mistral 7B, and Qwen2.5-7B
url: http://arxiv.org/abs/2611.37273v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_11-12-39Z_SharedKVHeads_SlidingWindows_andVocabularySize_Mea.md
generated_at: 2026-11-30 21:32
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper measures how three design choices — the number of key-value (KV) heads kept by attention layers (32, 8, and 4), whether attention is restricted to a sliding window (4,096 tokens in Mistral), and vocabulary size (32,000 versus 151,643 tokens) — affect memory use and retrieval in three widely used 7B-class models: original LLaMA 7B, Mistral 7B v0.1, and Qwen2.5-7B. All experiments run on one 16 GB T4 GPU, and the authors report that these choices jointly determine what fits on the card and what can actually be retrieved.

## Key Takeaways
- Mistral's sliding window hard-caps passkey retrieval. In 134 trials with the key placed 3,600 to 4,600 tokens from the end of the prompt, Mistral retrieved it in all 72 trials where it lay within 4,089 tokens and in none of the 62 trials where it lay 4,098 or more tokens away. With the same weights and the window turned off, retrieval succeeds at every tested position in 8K-token prompts, showing the mask causes the limit; however, at 16K and 32K tokens the window-free model fails completely, while the windowed model still retrieves nearby keys. Qwen2.5 retrieves the key in all 60 trials up to 32K tokens.
- KV-cache memory per token is 512, 128, and 56 KiB for LLaMA, Mistral, and Qwen2.5 respectively. LLaMA runs out of memory at 32K tokens, Qwen2.5 holds 64K tokens in 3.5 GiB, and Mistral's cache stops at 512 MiB.
- Vocabulary size interacts with KV sharing. On 1,997 parallel sentences in 15 languages, Qwen2.5's tokenizer removes 38-58% of tokens for five languages and 3-11% for the other ten; combined with KV sharing, LLaMA needs 9.5-22.0 times more cache memory than Qwen2.5 for the same sentence.
- Decode latency in a common runtime grows with cache size, and copying the cache, measured on its own, costs about as much as that growth. Code and results are public.

## Context
7B-class language models are increasingly deployed on small GPUs, where memory footprint and effective context length are the binding constraints. The three models compared here make different architectural trade-offs among KV-head count, sliding-window attention, and vocabulary size, so their practical behavior on a fixed-memory device is not predictable from parameter count alone. This paper provides controlled measurements of those trade-offs rather than relying on nominal context-length claims.

## Implications
Practitioners choosing a 7B-class model for memory-constrained deployment should evaluate KV-head count, windowing, and tokenizer behavior together, since they compound: Qwen2.5-style designs deliver far lower cache memory and stronger long-context retrieval, while LLaMA's larger KV cache and smaller vocabulary make it substantially more expensive per sentence. Mistral's window is a hard retrieval boundary that can be removed at 8K tokens but not at longer contexts, so windowed models should not be assumed to retrieve keys beyond the window. The public code and results make these measurements reproducible and useful for future model selection and evaluation.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37273v1)
