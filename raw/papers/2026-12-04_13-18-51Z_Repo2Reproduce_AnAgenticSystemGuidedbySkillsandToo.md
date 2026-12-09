---
title: Repo2Reproduce: An Agentic System Guided by Skills and Tools for Reproducing ML Research on AMD ROCm
published: 2026-12-04T13:18:51Z
authors: Chaitanya Manem, Pretam Ray, Gaurav Sarkar, Umang Pandey, Pratik Prabhanjan Brahma, Emad Barsoum
url: http://arxiv.org/abs/2612.07445v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Repo2Reproduce: An Agentic System Guided by Skills and Tools for Reproducing ML Research on AMD ROCm

## Abstract
Reproducing a published machine-learning result requires reconstructing a scientific protocol from evidence scattered across a paper, its appendices and associated code repository, then keeping that protocol intact while adapting the software to available hardware. While developing an automated workflow with general-purpose software coding agents, we observed three recurring failures: unconstrained agents skipped or reordered reproduction stages, selected convenient repository defaults instead of the settings authors reported, and finally if there is a need to rewrite kernels and libraries for reproducing results onto a different hardware platform, the performance could remain far from the paper target even if the agent produces a functionally correct port. In this paper, we describe the design and evaluation of Repo2Reproduce, a working agentic reproduction system built at AMD and being piloted with internal AI research and engineering teams, along with the lessons we learned building it. It empowers LLM calls with purpose-built skills for scientific configuration recovery, execution repair, and result verification, together with tools for repository analysis, controlled experiment execution, and porting repositories that may have CUDA-specific kernels to ROCm, using GEAK as a specialized tool. We also created Repo2ReproduceBench, a 25-task benchmark of research papers from top AI conferences to evaluate the performance of our agent. As compared against a general-purpose coding agent, Repo2Reproduce improves the overall claimed results match rate from 52% to 84%. Additionally, we also discuss detailed case studies on selected repositories from the benchmark. We release our codebase here Repo2Reproduce

## Metadata
- **Published**: 2026-12-04T13:18:51Z
- **Authors**: Chaitanya Manem, Pretam Ray, Gaurav Sarkar, Umang Pandey, Pratik Prabhanjan Brahma, Emad Barsoum
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.07445v1)