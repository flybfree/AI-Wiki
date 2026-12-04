---
title: Separating Injection Presence from Executor Compromise in Residual-Stream Probes of Multi-Agent LLM Pipelines
url: http://arxiv.org/abs/2612.04649v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-12-02_21-30-17Z_SeparatingInjectionPresencefromExecutorCompromisei.md
generated_at: 2026-12-03 21:54
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper argues that indirect prompt injection in multi-agent LLM pipelines should be analyzed as three distinct phases—presence, propagation, and execution—rather than as a single attack-success event. Using a planner-worker-executor pipeline with a simulated tool, the authors test whether a supervised residual-stream probe that detects injection presence at the executor (which never sees the injected document) reliably predicts whether the injection will actually be executed. They find that probes detect injections well (AUROC 0.91–0.94) but add only marginal predictive power beyond design factors (0.898 to 0.914), and that greater delegation depth and removal of authority cues reduce execution across models.

## Key Takeaways
- Presence, propagation, and execution are separable attack phases: a third delegation hop cuts execution roughly threefold in Qwen3-32B without diminishing propagation, showing that propagation does not imply compromise and that existing attack-success metrics can be misleading.
- Residual-stream probes can detect injections at the executor despite the executor never receiving the injected document, achieving AUROC 0.91–0.94, but performance declines with delegation depth.
- Detection is not execution prediction: design factors alone predict which propagated injections are executed (AUROC = 0.898), and adding the probe only slightly improves this to 0.914; a stress test of 1,296 trajectories across Qwen3-32B, Qwen3.5-27B, and Qwen3.5-9B confirms that deeper delegation and removal of authority cues lower execution in every model, while the extra information activations provide beyond experimental conditions varies by model.

## Context
Indirect prompt injections are a growing security concern because malicious content can enter an agent's context and propagate across agents, triggering unauthorized tool calls in multi-agent systems. As LLM pipelines become more delegated and tool-using, the field needs metrics and monitors that reflect the actual risk of unauthorized action rather than merely flagging suspicious content. This work situates residual-stream probes within that threat model, asking whether internal activations carry actionable signal about compromise.

## Implications
Probe-based monitors should be evaluated on their ability to predict unauthorized actions, not solely on their ability to detect injections, because detection and execution are only weakly coupled. Practitioners should not treat a high injection-detection AUROC as evidence that an agent will be prevented from executing a harmful action, especially as delegation depth increases and probe performance degrades. Model selection and pipeline design—such as limiting delegation depth and removing authority cues—appear to matter as much as, or more than, activation-based detection for reducing execution risk.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.04649v1)
