---
title: Monitoring Activations for Real-Time Detection of Cyber Misuse
url: http://arxiv.org/abs/2611.37857v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_18-12-13Z_MonitoringActivationsforReal_TimeDetectionofCyberM.md
generated_at: 2026-11-30 21:26
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper addresses the dual-use risk of large language models: the same model that helps a defender secure a system can assist a user attempting to compromise it. It introduces Iris Cyber Probe (ICP), a small recurrent classifier that reads the deployed model's activations at every token to recognize when a user starts misusing the model and when the model starts providing harmful assistance. ICP is trained on over a million labeled chunks of agentic traces and is integrated into vLLM and SGLang for practical real-time use.

## Key Takeaways
- ICP is a small recurrent classifier that reads the deployed model's activations at every token, avoiding the significant inference cost and latency of using a second LLM to check each step of an agentic interaction.
- It is trained on top of Beam-501B-A23B using over a million labeled chunks of agentic traces sourced from automated red teaming and vendors, with labels identifying harmful user requests and model assistance.
- Calibrated to flag at most 5% of benign validation traces, ICP detects 93.1% of harmful test chunks, compared with 72.7% from a Kimi K3 text monitor.
- ICP is integrated into vLLM and SGLang; with SGLang, it measures only a 0.6% reduction in output throughput at 64 concurrent users when the probe runs on one additional GPU.

## Context
Agentic LLM systems increasingly perform multi-step tasks, and the same capability that makes them useful for defense can be repurposed for compromise. Existing safety monitoring often relies on a separate LLM judge, which becomes expensive and slow when applied to every step of an interaction. This paper situates activation-based monitoring as a practical alternative for real-time detection in deployed systems.

## Implications
For practitioners, ICP offers a low-overhead way to add real-time cyber-misuse detection to production LLM serving stacks without the latency and cost of a second model. The reported throughput impact and detection gains suggest activation-based probes could become a standard component of agentic deployment pipelines, improving safety while preserving performance. It also points toward broader use of internal model activations rather than text-only outputs for safety monitoring.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37857v1)
