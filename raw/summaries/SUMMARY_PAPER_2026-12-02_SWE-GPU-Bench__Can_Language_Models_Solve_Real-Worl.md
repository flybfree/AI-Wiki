---
title: SWE-GPU-Bench: Can Language Models Solve Real-World GPU Software Engineering Tasks?
url: http://arxiv.org/abs/2611.41278v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-11-30_14-28-45Z_SWE_GPU_Bench_CanLanguageModelsSolveReal_WorldGPUS.md
generated_at: 2026-12-02 21:59
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
SWE-GPU-Bench targets a gap in GPU-programming evaluation: existing benchmarks mostly test whether a language model can generate an isolated kernel, operator, or standalone CUDA program, whereas real GPU software is built inside repositories where one change can span CUDA kernels, C++ host code, Python bindings, build files, and tests. The benchmark contains 417 tasks drawn from merged pull requests across 30 GPU repositories, including CUTLASS, CCCL, FlashInfer, Triton, and TensorFlow. In a pre-configured environment, a model receives a problem statement and the repository at the base commit and must generate a patch, which is scored using the pull request's test commands; a small Perf-Replay subset of performance tasks also adds benchmark commands to measure speedup of patches that pass correctness. The strongest evaluated configurations, GPT-6-Astra and GPT-6.1-Sol in Codex CLI, resolve 58.3% and 58.0% of tasks, respectively.

## Key Takeaways
- The benchmark is repository- and change-centric rather than kernel-centric: tasks require coordinated edits across CUDA kernels, C++ host code, Python bindings, build files, and tests, reflecting how GPU software is actually developed.
- The task mix is realistic and multi-file: bug fixes, feature implementations, and performance optimizations are included, with over a quarter of tasks editing more than four files and over half editing files in two or more languages.
- Performance is only partially measured: a small Perf-Replay subset of performance tasks includes benchmark commands that quantify speedup for patches that pass correctness tests, rather than treating speedup as a universal criterion.
- Frontier models remain far from solved: even the best configurations, GPT-6-Astra and GPT-6.1-Sol in Codex CLI, resolve only 58.3% and 58.0% of tasks, and evaluation spans both oracle and agent settings across frontier open-weight and proprietary models.

## Context
This work sits at the intersection of software engineering agents and GPU systems, where correctness depends on cross-language, cross-file consistency rather than isolated code generation. Prior GPU benchmarks emphasize narrow artifacts, which can overstate readiness for real repository maintenance. SWE-GPU-Bench therefore reframes evaluation around pull-request-style changes in mature GPU codebases, making it closer to the workflow of engineers maintaining CUDA, Triton, TensorFlow, and related stacks.

## Implications
For practitioners, the results suggest that current language models can assist with GPU software work but should not be treated as fully reliable autonomous engineers for repository-scale changes. For the field, SWE-GPU-Bench provides a more faithful yardstick for measuring agentic coding progress, especially for multi-file, multi-language GPU patches and for performance-oriented changes. It also highlights open needs: better evaluation of speedups, stronger agent settings, and models that reliably coordinate kernels, host code, bindings, and build/test infrastructure.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.41278v1)
