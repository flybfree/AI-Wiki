---
title: iMS Priority: A Resilient Scheduler for Chains of Intelligent Microservices
published: 2026-12-18T00:04:25Z
authors: Sajad H. Al Hamada, Arvind Krishnamurthy, Dongfang Zhao
url: http://arxiv.org/abs/2612.29803v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# iMS Priority: A Resilient Scheduler for Chains of Intelligent Microservices

## Abstract
An LLM agent turns one user request into a chain of dependent model calls: a ReAct loop, a tree search, a multi-turn conversation. Serving engines still schedule each call as an independent request, and schedulers that look across calls rank an agent only by the service it has already received. We view the design patterns inside an agent as Intelligent Microservices: each is invoked by a prompt, keeps state in the KV cache, and follows a characteristic computation rhythm, the way its remaining work changes as it runs. iMS reads that rhythm from the structure of the running call graph with a meta-trained graph encoder and orders requests in a multi-level feedback queue whose levels come from the predicted remaining time of the agent's pattern. A bounded TD3 residual, trained with a slowdown reward that charges an agent for its own waiting and for the delay it inflicts on others, shifts each agent by at most one level. All learning runs in a control plane beside the engines, off the token-generation path, so inference cannot add latency to decoding. We implement iMS in vLLM and evaluate it on Qwen3-4B with four GPUs against stock vLLM scheduling and the Autellix multi-level queue on a mixed load of Chat, ReAct and LATS agents. We also test serving without declared agent types, a transfer to a larger model, and the headroom left to an oracle that knows every agent's remaining time. Beyond gains in latency, iMS opens a broader agenda: pattern-level service objectives, elastic placement and scaling of agent workloads, resilience to failures and load spikes, and a reusable abstraction layer between agent frameworks and inference infrastructure.

## Metadata
- **Published**: 2026-12-18T00:04:25Z
- **Authors**: Sajad H. Al Hamada, Arvind Krishnamurthy, Dongfang Zhao
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.29803v1)