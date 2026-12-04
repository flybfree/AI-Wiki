---
title: Harness or Fine-Tuning? Execution-Verified Agents for Qiskit-to-CUDA-Q Porting
url: http://arxiv.org/abs/2612.04403v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-01_12-12-31Z_HarnessorFine_Tuning_Execution_VerifiedAgentsforQi.md
generated_at: 2026-12-03 22:08
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper asks whether an agent harness—a loop in which a model runs code and checks its result—can replace fine-tuning for Qiskit-to-CUDA-Q translation, and which parts of the harness matter, what each option costs, and when to use both. Using the same execution-based verifier (correct only if the kernel matches the Qiskit reference state), a 3B-active mixture-of-experts model (Nemotron Cascade 2 30B-A3B) reaches 97% [89-99] on 60 tasks and 93.8% on all 640, versus 0% in a single attempt. A verifier-gated cascade—fine-tuned 7B first, harness only on rejection—reaches 98.9% on all 640 tasks, 5 points above either system alone, at roughly a third of the harness compute.

## Key Takeaways
- Execution-verified harnessing is the dominant lever: with the same verifier, the 3B-active MoE model goes from 0% single-attempt to 97% [89-99] on 60 tasks and 93.8% across all 640 tasks. API knowledge and verification in the loop are what matter, and even a weak run-only verifier keeps most of the gain.
- The loop is not universal: models without tool-use post-training do not gain from it (dense 4B/7B models and Llama 4 Scout, 17B active). So the choice depends on whether the base model can actually use the loop.
- Fine-tuning is cheaper but brittle: a fine-tuned 7B code model matches the harness on the sample at about a fifth of the compute, but drops on unseen style (80% vs. 90.5%) and on real QED-C kernels, where the harness reaches 63-100%.
- The best combined strategy is a verifier-gated cascade: fine-tuned 7B first, harness only on rejection, reaching 98.9% on all 640 tasks—5 points above either system alone—at a third of the harness compute.
- Language of the prompt is not a meaningful factor here: translating every prompt from Portuguese to English changed no result significantly on 60 tasks.

## Context
This sits at the intersection of code translation, agentic AI, and quantum software engineering. Prior work found that fine-tuning a small open model for Qiskit-to-CUDA-Q translation tied a 4-shot prompt and that no model translated any of 27 real QED-C kernels, which motivated the question of whether inference-time scaffolding can beat parameter updates. The study compares two ways of making small models reliable for a narrow, verifiable transformation: baking behavior into weights versus wrapping a model in an execution-checked loop.

## Implications
For practitioners, the practical answer is not “fine-tune or harness” but “match the method to the model and the drift.” If the base model has tool-use post-training and inputs may drift from training, an execution-verified harness is the more robust option; if inputs are in-distribution and compute is tight, a fine-tuned model is much cheaper but should not be trusted on unseen style or real QED-C kernels. The strongest default is the verifier-gated cascade, which combines a cheap fine-tuned first pass with harness escalation only when verification fails, offering the best accuracy-per-compute trade-off. Evaluations should therefore include unseen styles and real kernels rather than only in-distribution samples, and should report both accuracy and compute cost.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.04403v1)
