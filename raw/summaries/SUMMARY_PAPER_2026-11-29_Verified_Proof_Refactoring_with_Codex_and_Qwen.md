---
title: Verified Proof Refactoring with Codex and Qwen
url: http://arxiv.org/abs/2611.31762v1
type: paper-summary
date: 2026-11-29
source_paper: 2026-11-24_01-06-35Z_VerifiedProofRefactoringwithCodexandQwen.md
generated_at: 2026-11-29 21:29
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper presents a verified refactoring pipeline for Lean 4 proofs that reduces source length and checking cost while keeping theorem statements and cross-version compatibility intact. A locally served Qwen model, driven through the open-source Codex CLI, inspects proof sources, retrieves declarations, and proposes replacement proofs; a host accepts a replacement only when it improves the objective and Lean accepts it on every required version. A deterministic CPU pass then refines the verified proofs. On the 60 problems in Lean Refactor Arena, model search reaches a local mean combined score of 82.07, and cleanup raises it to 82.18, with the final proofs passing all 127 required proof-version checks.

## Key Takeaways
- The system couples a local LLM with a formal gate: Qwen uses the Codex CLI to inspect source, retrieve declarations, and test replacements, but no change is kept unless it improves the objective and is accepted by Lean across every required version.
- Optimization is two-stage: model search produces verified candidates (local mean combined score 82.07 on 60 Lean Refactor Arena problems), and a deterministic CPU cleanup pass lifts the score to 82.18.
- The resulting proofs pass all 127 required proof-version checks and placed first in the open-source LLM track of Lean Refactor Arena at VeriCodeGen, demonstrating that verified, version-compatible refactoring can be automated without sacrificing correctness.

## Context
Formal proof assistants such as Lean 4 require proofs to be machine-checked, but proof sources can grow long and expensive to verify as libraries evolve. This paper sits at the intersection of large language models and formal verification, where the central challenge is not merely generating plausible code but producing artifacts that remain valid under a trusted checker and across toolchain versions. By combining a locally served model with an open-source agent CLI and a deterministic refinement stage, the work shows how LLM-guided search can be made trustworthy through formal acceptance criteria rather than by trusting the model's output.

## Implications
For practitioners, the approach offers a practical route to shrink and speed up existing Lean 4 developments while preserving theorem statements and compatibility, which is valuable for large formal libraries and proof-heavy software. For the field, it illustrates a repeatable pattern in which an LLM proposes and a verifier disposes, reducing the risk of unsound or version-fragile changes. The strong Lean Refactor Arena result suggests that verified refactoring, rather than raw proof generation, may become a realistic benchmark and workflow for AI-assisted formal methods.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.31762v1)
