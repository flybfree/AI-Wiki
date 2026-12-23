---
title: When Does the Harness Matter for LLM-Driven Discovery?
published: 2026-12-22T05:17:28Z
authors: Furong Jia, Xinheng Ding, Chengrui Qu, Monica Agrawal, Akash Srivastava
url: http://arxiv.org/abs/2612.36303v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# When Does the Harness Matter for LLM-Driven Discovery?

## Abstract
LLM-driven discovery pairs a language model with a search harness that iteratively generates, executes, and evaluates candidate solutions. New harnesses are usually evaluated on different tasks, models, and budgets, making direct comparisons difficult. We compare eleven harnesses across five tasks in mathematical construction, GPU kernel optimization, and language-model training. The harnesses span search strategies, including independent sampling, greedy refinement, tree search, evolutionary search, and agent-directed search. We benchmark all harnesses with two model backbones and shared evaluators, comparing their performance under two budget dimensions: API cost and the number of evaluated candidates. Search harnesses outperform independent sampling in most settings, and choosing a harness often matters more than upgrading the model. However, the best-performing harness is a function of both the model and the budget dimension, which are underexplored factors in existing harness comparisons. At equal API cost, some harnesses propose nearly 20 times as many candidates as others, so switching the budget unit alters the top-ranked harness in half of the task-model combinations. Switching the model reverses the order of 41% of harness pairs and determines whether greedy refinement benefits from having a coding agent, rather than a fixed pipeline, run the loop. Moreover, harnesses with similar scores often reach them with different programs, and repeated runs of one harness follow different search paths. These results call for harness comparisons that span multiple models and budget dimensions and that examine the discovered programs.

## Metadata
- **Published**: 2026-12-22T05:17:28Z
- **Authors**: Furong Jia, Xinheng Ding, Chengrui Qu, Monica Agrawal, Akash Srivastava
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.36303v1)