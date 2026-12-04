---
title: Multi Surface Attack: An Agent Is Only as Safe as Its Weakest Surface
url: http://arxiv.org/abs/2612.04309v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-02_18-40-59Z_MultiSurfaceAttack_AnAgentIsOnlyasSafeasItsWeakest.md
generated_at: 2026-12-03 18:50
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
This paper systematically investigates how the choice of attack surface changes the effectiveness of prompt-based attacks against large language model (LLM) agents. Rather than binding a malicious prompt to one fixed surface, the authors deliver the same attack across nine common agent attack surfaces—such as user messages, system prompts, tool outputs, and environment states—across five LLMs and four existing benchmarks. They find that routing an identical malicious prompt through a more vulnerable surface can raise the attack success rate (ASR) by up to 100% relative to the baseline surface, and that chat LLMs are similarly vulnerable when given synthetic agentic context payloads. The authors also show that attacking multiple surfaces at once can significantly increase ASR, but more surfaces do not guarantee higher success because surfaces can interact positively or negatively. Based on these results, they propose a novel multi-surface attack (MSA) approach and release a comprehensive multi-surface attack benchmark adapted from four existing benchmarks.

## Key Takeaways
- Surface choice is a first-order security variable: the same malicious prompt can succeed far more often when delivered through a weaker surface, with ASR increasing by up to 100% relative to the baseline surface.
- Chat LLMs are not inherently safer than agents: when supplied with fake agent-like context payloads, they exhibit comparable vulnerability to agentic multi-surface attacks, suggesting that the agentic framing itself can be exploited.
- Simultaneous multi-surface attacks are powerful but non-monotonic: attacking several surfaces at once can significantly raise ASR, yet attacking more surfaces does not necessarily help and can even make an agent more resistant because surfaces interact both positively and negatively.
- The work introduces a reusable MSA methodology and a benchmark built by adapting attacks from four existing benchmarks, enabling systematic comparison of surface-dependent exploitability rather than single-surface evaluation.

## Context
LLM agents increasingly act as intermediaries that read user input, system instructions, tool outputs, and environment state before taking actions, which multiplies the number of places an adversary can inject content. Prior work largely evaluated attacks by fixing a single surface or a small combination, which can overstate or misstate an agent's true robustness. This paper matters because it reframes security evaluation from a single-channel test into a surface-aware question: an agent is only as safe as its weakest exposed surface. By evaluating nine surfaces across five models and four benchmarks, it provides a broader empirical picture of where agentic systems are most exposed.

## Implications
For practitioners, the results imply that hardening one channel is insufficient; defenses must be evaluated across the full set of input and state surfaces, and monitoring should account for cross-surface interactions rather than assuming that more attack vectors always mean more damage. For researchers and evaluators, the released multi-surface benchmark and MSA approach offer a more realistic way to compare models, agents, and defenses under adversarial conditions. For the broader field, the findings suggest that robustness claims for agents should be reported surface-by-surface and under combined attacks, since a model that looks safe on a single surface may be substantially weaker once the same attack is routed through a more vulnerable path.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.04309v1)
