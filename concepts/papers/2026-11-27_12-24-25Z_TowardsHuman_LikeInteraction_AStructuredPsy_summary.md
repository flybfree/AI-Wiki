# Summary: 2026-11-27_12-24-25Z_TowardsHuman_LikeInteraction_AStructuredPsychologi.md
**Original paper:** [arXiv:2611.37352v1](https://arxiv.org/abs/2611.37352v1)
Saved: 2026-11-30 21:46
Source: 2026-11-27_12-24-25Z_TowardsHuman_LikeInteraction_AStructuredPsychologi.md
Model: None

---

## Summary
The paper introduces the Psychological Modeling Module (PMM), a stateful psychological computing framework designed to model persistent psychological states—such as personality, affect, cognition, and experience—independently of general-purpose language models. While personality-conditioned large language models (LLMs) can exhibit distinctive social behaviors, the mechanisms by which persistent psychological states shape decisions and evolve through experience have remained difficult to examine. PMM connects these psychological states to action evaluation, self-monitoring, and long-term updating, providing a structured approach to tracing how psychological states influence decision-making and develop over time.

## Key Contributions
- Introduction of the PMM, a framework that maintains and updates psychological states independently of the language model's linguistic generation.
- Demonstration that PMM achieves task quality comparable to persona prompting while significantly reducing final response length.
- Identification of trait-specific contributions to action appraisal, discrepancies between assigned and effective runtime affective states, and experience-dependent personality changes that preserve initial individual differences.

## Methodology
The authors evaluated PMM through five experiments (E01–E05) designed to examine personality conditioning, cognitive appraisal, affect-related behavior, record-grounded self-evaluation, and longitudinal learning. The framework operates independently of the general-purpose LLM responsible for linguistic interaction, maintaining internal psychological states that are connected to action evaluation, self-monitoring, and long-term updating. The experiments utilized a total of 457 complete records (from E01–E04) and 48 longitudinal trajectories comprising 576 events (in E05).

## Results
- **E01 (Personality Conditioning):** PMM achieved task quality comparable to persona prompting, with 62 of 64 matched decisions retaining the same core action. Mean final response length decreased by 67.98%, though internal token use increased substantially.
- **E02 (Cognitive Appraisal):** Identified trait-specific contributions to action appraisal, even though final choices frequently converged.
- **E03 (Affect-Related Behavior):** Observed differences in expression and appraisal, alongside discrepancies between assigned and effective runtime affective states.
- **E04 (Record-Grounded Self-Evaluation):** Successfully distinguished maintained choices, implementation adjustments, and core decision changes.
- **E05 (Longitudinal Learning):** Showed experience-dependent personality changes that preserved initial individual differences and increased changes in responsibility planning relative to memory-only learning.

## Significance
This research provides a computational approach for tracing persistent psychological states through decision-making, short-term dynamics, self-evaluation, and experiential development. By separating psychological modeling from linguistic generation, PMM offers a structured way to understand how persistent psychological states shape AI behavior and evolve over time, moving beyond simple persona prompting to model human-like interaction.

## Related Concepts
- Psychological Modeling Module (PMM)
- Personality-conditioned Large Language Models (LLMs)
- Stateful psychological computing
- Cognitive appraisal
- Affective states (assigned vs. effective runtime)
- Record-grounded self-evaluation
- Longitudinal learning and experiential development
- Persona prompting
