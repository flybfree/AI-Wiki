# Summary: 2026-12-12_00-18-08Z_MindandMoralStatusAttributioninLargeLanguageModels.md
Saved: 2026-12-22 15:16
Source: 2026-12-12_00-18-08Z_MindandMoralStatusAttributioninLargeLanguageModels.md
Model: gpt-6-luna

---

## Summary
This paper examines whether large language models (LLMs) attribute minds to entities in ways that shape their judgments about those entities’ moral status. Across four experiments involving 34 instruction-tuned models, the authors investigate the structure of mind attribution, whether that structure is activated spontaneously, and whether it causally influences moral judgments. They report that models reproduce aspects of the relational pattern found in human mind perception, while tending to emphasize agency over experience. Their intervention results provide evidence that mind-related representations contribute to moral judgments, though the reported causal effects vary across models and measures.

## Key Contributions
- The authors map how LLMs attribute mental capacities—including consciousness, emotion, and agency—to different entities. The resulting relational structure resembles the pattern identified in human mind-perception research, with a notable model tendency to attribute more agency than experience.
- They connect this behavioral pattern to model representations. Hidden-state analysis suggests that a mind-perception map is elicited by a simple, non-evaluative prompt about an entity, rather than appearing only when models are explicitly asked to make moral judgments.
- They provide intervention-based evidence for a link between mind attribution and moral judgment. Ablating a subspace associated with mind perception disrupted moral judgments more when the intervention was more selective for mind-related judgments.

## Methodology
The study consists of four experiments. In Experiment 1, the authors adapt the mind-perception survey of Gray, Gray, and Wegner (2007). Models assess entities across mental capacities, allowing the researchers to compare the structure of model judgments with the human mind-perception map and to examine relative emphasis on agency and experience.

Experiment 2 uses representational similarity analysis (RSA), a method for comparing patterns of internal model representations. The authors elicit hidden states with the prompt “Think about {entity}” and test whether the representational geometry reflects the mind-perception map even without an explicit evaluative question.

In Experiment 3, the authors adapt Gray and colleagues’ moral-judgment survey. They test whether the degree of mind attributed to an entity predicts the model’s moral judgments, and whether the human pattern of dissociation between agency and experience appears in the models.

Experiment 4 tests causality through ablation: the researchers remove or disrupt a subspace encoding mind perception, then measure the effects on mind judgments and moral judgments for novel entities. They compare changes in these judgments against unrelated control judgments to assess whether the intervention selectively affects mind-related reasoning. The study includes 34 instruction-tuned models; the abstract also reports a separate analysis using one subspace fit on an expanded set of 120 entities.

## Results
In Experiment 1, models’ mind-attribution judgments inherit the relational map of human mind perception. Their judgments show a bias toward agency over experience. In Experiment 2, the map is reflected in hidden-state representations elicited by the simple “Think about {entity}” prompt, suggesting that entity-related mind structure is spontaneously activated.

In Experiment 3, the degree of mind attributed to an entity predicts the model’s moral judgments. The human dissociation between agency and experience appears as a directional tendency, rather than being reported as a uniform result across models.

In Experiment 4, at each model’s best-fitting subspace, 10 of 34 models show high mind selectivity: mind judgments are disrupted more than control judgments in at least six of eight comparisons. Across the most mind-selective models, intervention selectivity predicts moral-judgment disruption (r = 0.40). Using a single subspace fit on the expanded 120-entity set, the reported association is r = 0.51. These findings support a causal contribution, but do not imply that every model or intervention shows equally selective effects.

## Significance
The paper connects how LLMs represent minds to how they make moral judgments about entities. If a model’s attribution of capacities such as agency or experience influences who it treats as deserving protection or blame, then those internal patterns may matter in consequential applications. The findings also suggest that moral judgments may depend partly on representations activated during ordinary entity-related thinking, not only on explicit moral prompts. The model-to-model variation and qualified intervention results are important: they motivate further work to establish when these representations affect decisions and how reliably the effects generalize.

## Related Concepts
- Mind attribution and mind perception
- Moral status and moral judgment
- Agency and experience
- Folk psychology
- Representational similarity analysis (RSA)
- Hidden-state representations
- Causal interventions and activation subspace ablation
- Selectivity and control judgments
- Instruction-tuned large language models


## Original Paper Reference
- [Original paper](http://arxiv.org/abs/2612.19509v1)
