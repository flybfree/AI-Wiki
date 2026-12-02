# Summary: 2026-11-26_18-55-06Z_ReinforcementBuilding_TowardSelf_ImprovingHarnesse.md
**Original paper:** [arXiv:2611.36559v1](https://arxiv.org/abs/2611.36559v1)
Saved: 2026-11-30 21:45
Source: 2026-11-26_18-55-06Z_ReinforcementBuilding_TowardSelf_ImprovingHarnesse.md
Model: None

---

## Summary
The paper "Reinforcement Building: Toward Self-Improving Harnesses for Defensive Software Security Agents" addresses the growing asymmetry between attackers and defenders in software security, driven by the rapid advancement of Large Language Model (LLM) agents. While multi-agent harnesses outperform single-agent baselines, they are typically hand-tuned for specific model versions and degrade when applied to new ones. The authors introduce Reinforcement Building (RB), a framework that automatically constructs and optimizes defensive agent harnesses for a given model without updating any model weights. RB iteratively runs the current harness on training vulnerabilities, grades patches using an execution oracle, and uses an optimizer model to propose edits to the harness's agents, tools, delegation edges, and memory. A validation gate ensures that only edits that strictly improve performance are retained.

## Key Contributions
- Introduction of Reinforcement Building (RB), an automated framework for building self-improving harnesses for defensive software security agents.
- Demonstration that RB significantly improves the repair success rate of open-weight models on held-out benchmarks without modifying model weights.
- Evidence that RB outperforms existing state-of-the-art harness builders and is significantly more sample-efficient than reinforcement learning with verifiable rewards (RLVR).

## Methodology
RB operates through an iterative process. In each round, the current harness is executed on a set of training vulnerabilities. Every generated patch is graded using an execution oracle to determine its effectiveness. An optimizer model then analyzes the results and proposes edits to the harness's architecture, specifically targeting its agents, tools, delegation edges, and memory components. To prevent performance degradation, a validation gate evaluates these proposed edits and only accepts them if they strictly improve the harness's performance. This process continues to refine the harness for the specific target model.

## Results
RB was evaluated on two open-weight models across three held-out benchmarks. The framework improved the repair success rate by 58% to 750% relative to the base harness (an absolute increase of 8.5 to 36.1 percentage points). On the SEC-bench benchmark, RB outperformed ContraFix, the state-of-the-art harness builder for vulnerability repair, by 21% relative for both models. Furthermore, compared to reinforcement learning with verifiable rewards (RLVR) using the same data, RB required 7.4 times fewer training episodes to reach the same success rate on the Gemma-4-31B model.

## Significance
As the pace of new LLM releases accelerates, manually rebuilding multi-agent harnesses for each new model generation is impractical. RB provides a scalable, automated solution that adapts defensive agent harnesses to new models without the need for expensive weight updates. This is critical for defenders, who must find and fix vulnerabilities faster than attackers can exploit them, helping to bridge the growing security asymmetry in real-world software.

## Related Concepts
- Large Language Model (LLM) Agents
- Multi-agent Harnesses
- Defensive Software Security
- Vulnerability Repair
- Execution Oracles
- Reinforcement Learning with Verifiable Rewards (RLVR)
- Harness Optimization
