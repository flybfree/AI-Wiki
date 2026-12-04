---
title: EmbodiEvo: Continual Experience Evolution for Self-Improving Embodied Agents
url: http://arxiv.org/abs/2612.03276v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-02_06-51-26Z_EmbodiEvo_ContinualExperienceEvolutionforSelf_Impr.md
generated_at: 2026-12-03 18:51
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
EmbodiEvo is a self-improvement framework for embodied agents that continually evolves stored experience as environments and task demands shift. Because experiences are interdependent, revising one can change when and how other experiences apply, so the framework evolves experiences and their relations together rather than in isolation. It combines a Compositional Experience Graph, State-Grounded Experience Composition, and Joint Experience Evolution, and it improves held-out task success across EB-Habitat, EB-ALFRED, and EmbodiedCLBench.

## Key Takeaways
- The core challenge is experience drift: previously useful experience can become less effective as environments and task demands change, requiring embodied agents to continually evolve stored experience instead of reusing it as a static library.
- EmbodiEvo represents experiences and their relations explicitly in a Compositional Experience Graph; State-Grounded Experience Composition retrieves paths connecting current and target states, composing experiences from different tasks to guide execution in new tasks.
- Joint Experience Evolution uses execution trajectories and usage feedback to jointly plan updates to experiences and their relations while accounting for their dependencies; experiments show held-out task success gains over the strongest baselines of 9.0%, 5.7%, and 10.0% on EB-Habitat, EB-ALFRED, and EmbodiedCLBench, respectively.

## Context
Embodied AI agents increasingly rely on accumulated experience to act in changing physical or simulated environments, but conventional memory and skill libraries tend to treat past experience as fixed and largely independent. This paper addresses that limitation by modeling experience as a structured, interdependent system that must co-evolve with the agent's behavior. It sits at the intersection of continual learning, memory-augmented agents, and task-conditioned planning in embodied settings.

## Implications
For researchers, EmbodiEvo suggests that continual improvement in embodied agents depends on jointly updating experience and relational structure, not merely adding new skills. For practitioners building agents for dynamic environments, the framework offers a route to more robust held-out performance and reduced reliance on retraining from scratch. The reported gains across three benchmarks indicate that feedback-driven experience evolution can make embodied systems more adaptable to shifting task demands.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.03276v1)
