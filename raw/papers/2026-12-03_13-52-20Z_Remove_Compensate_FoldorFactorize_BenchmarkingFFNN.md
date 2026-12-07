---
title: Remove, Compensate, Fold or Factorize? Benchmarking FFN Neuron Pruning in LLMs
published: 2026-12-03T13:52:20Z
authors: Jose I. Mestre, Alberto Fernández-Hernández, Cristian Pérez-Corral, Vicent Navarro Arroyo, Manuel F. Dolz, Enrique S. Quintana-Ortí
url: http://arxiv.org/abs/2612.05711v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Remove, Compensate, Fold or Factorize? Benchmarking FFN Neuron Pruning in LLMs

## Abstract
Pruning feed-forward neurons yields smaller dense LLMs, but published results confound methods with models, budgets, calibration and recovery. We classify methods by neuron operation and benchmark 28 with public code, plus four controls, on six models, with authors' recipes and shared defaults. At equal feed-forward width, a least-squares refit of most selectors' kept neurons halves their mean zero-shot spread (15.1 to 7.8) and raises magnitude selection from below random to above refitted random, which still trails the best by 2.7-8.3 points on 7-8B models. For the best methods, MMLU degrades faster than zero-shot accuracy. Width pruning reduces batch-1 decode latency only with CUDA graphs.

## Metadata
- **Published**: 2026-12-03T13:52:20Z
- **Authors**: Jose I. Mestre, Alberto Fernández-Hernández, Cristian Pérez-Corral, Vicent Navarro Arroyo, Manuel F. Dolz, Enrique S. Quintana-Ortí
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.05711v1)