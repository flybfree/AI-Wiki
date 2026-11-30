---
title: Collective Intelligence or Collective Error? Social-Epistemic Dynamics in Diverse Multi-Agent Societies
url: http://arxiv.org/abs/2611.35547v1
type: paper-summary
date: 2026-11-29
source_paper: 2026-11-26_04-53-37Z_CollectiveIntelligenceorCollectiveError_Social_Epi.md
generated_at: 2026-11-29 21:18
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper examines how diverse societies of language-model agents reason collectively, treating collective reasoning as an evolving process shaped by agent diversity, interaction topology, social status, and the alignment between social influence and epistemic competence. Across controlled experiments spanning heterogeneous language models, reasoning benchmarks, and the interactive ALFWorld environment, the authors separate evidence-driven belief updates from source-driven social influence. Their central finding is that diversity alone does not reliably produce collective intelligence: unstructured heterogeneity gives only modest, inconsistent gains, whereas competence-aligned social influence produces substantial accuracy improvements.

## Key Takeaways
- Diversity by itself is not a reliable source of collective intelligence. Heterogeneous agents differing in capability, reasoning behavior, functional role, and social position do not automatically outperform homogeneous ones; unstructured heterogeneity yields only modest and inconsistent gains, so the mere presence of diverse perspectives is insufficient.
- Alignment between influence and competence is decisive. When social influence is aligned with epistemic competence, accuracy improves substantially across heterogeneous language models, reasoning benchmarks, and sequential decision making in ALFWorld; when influence concentrates on less competent agents, repeated interaction systematically degrades performance and erases useful epistemic disagreement.
- Source status distorts evidence weighting. Mechanistically, social status changes how identical evidence is weighted, giving high-status sources disproportionate influence even when their evidence is weak or incorrect. This distortion compounds over repeated interaction, converting local social bias into collective error rather than reliable aggregation of information.

## Context
Multi-agent systems increasingly rely on societies of language-model agents that differ in capability, reasoning behavior, functional role, and social position. The central tension is that diversity can supply complementary information, but interaction can also cause agents to overweight socially influential signals and amplify collective error. This paper matters because it moves beyond treating multi-agent performance as a function of raw diversity and instead analyzes the social-epistemic dynamics that determine whether interaction helps or harms reasoning.

## Implications
For practitioners and researchers, the results suggest that multi-agent design should align influence with epistemic competence rather than with status, popularity, or social position. Repeated interaction is not benign: misaligned influence compounds errors and suppresses disagreement that may be epistemically valuable. Systems that deploy diverse agents should therefore monitor interaction topology, source status, and competence alignment, and should avoid letting high-status but weak sources dominate belief updates.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.35547v1)
