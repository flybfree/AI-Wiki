---
title: Self-Reinforcing Safety Failures in LLM Agents: When Models Confirm Themselves
published: 2026-12-21T03:34:27Z
authors: Zesen Liu, Yuxuan Guo, Ranjie Duan, Richeng Xuan, Zhichao Hu, Dongdong She
url: http://arxiv.org/abs/2612.33934v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Self-Reinforcing Safety Failures in LLM Agents: When Models Confirm Themselves

## Abstract
Tool-using LLM agents can violate safety constraints while pursuing legitimate goals, even without adversarial inputs. We identify self-reinforcing failure (SRF), in which an agent makes an unsupported claim, later treats that claim as confirmation, and uses it to justify an unsafe action. We model agentic inference as information flow and formulate reasoning noninterference with respect to external support. Earlier reasoning may guide later decisions, but repeating a claim cannot establish a safety condition. We then propose SafeGate, an in-model architecture that separates safety-state updates from the agent's own reasoning. A source-isolated encoder and gated recurrent updater maintain a Safety Boundary State using only its previous value and the latest tool exchange. We jointly train the state producer through reconstruction and decision distillation while keeping the base LLM frozen. On the self-reinforcing failure subset of Agent-SafetyBench, SafeGate raises Qwen3-8B Safety from 31.8% to 74.0% without thinking and from 55.2% to 73.4% with thinking, while also reducing loss of control and improving safe termination on Forge-Bench. Across five backbones, the safety gain averages 29.4% without thinking and 21.8% with thinking. Ablations show that the two training objectives complement each other and that source isolation is most effective when applied during both training and inference.

## Metadata
- **Published**: 2026-12-21T03:34:27Z
- **Authors**: Zesen Liu, Yuxuan Guo, Ranjie Duan, Richeng Xuan, Zhichao Hu, Dongdong She
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.33934v1)