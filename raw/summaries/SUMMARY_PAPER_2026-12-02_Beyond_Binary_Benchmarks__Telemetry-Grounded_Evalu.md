---
title: Beyond Binary Benchmarks: Telemetry-Grounded Evaluation of On-Device Computer-Using Agents
url: http://arxiv.org/abs/2612.02758v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-01_20-55-07Z_BeyondBinaryBenchmarks_Telemetry_GroundedEvaluatio.md
generated_at: 2026-12-02 21:51
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper argues that standard pass/fail benchmarks, typically run on datacenter GPUs, do not capture whether Small Language Model (SLM)-based Computer-Using Agents (CUAs) can actually run on client hardware. The authors characterize the UI-TARS CUA family on OSWorld across two hardware tiers, from H100 servers to a workstation PC, using a telemetry harness that logs per-step latency, token growth, VRAM composition, and GPU utilization. Their findings motivate AgOS, an OS-integrated system pairing a 2B CUA with NPU intent routing and vector task memory, which improves task success from 57% to 71% while cutting VLM calls by 2.0x, tokens by 2.3x, and latency by 1.8x on a consumer AI PC.

## Key Takeaways
- On-device CUA evaluation needs traces, not just success rate: the authors show that memory, context, and latency behavior on client hardware diverges from datacenter-GPU pass/fail results, so evaluation should be grounded in per-step telemetry rather than binary outcomes.
- Three concrete bottlenecks emerge: under long-context serving engines, non-weight serving state exceeds static model weights in VRAM; re-encoding full-frame screenshots rapidly inflates prompts and consumes a substantial portion of the context window within only a few steps; and compute is duty-cycled, with brief saturation bursts separated by multi-second idle gaps.
- AgOS improves efficiency and success on a separate 30-task suite (300 trials) on a consumer AI PC, raising task success from 57% to 71% while reducing VLM calls by 2.0x, tokens by 2.3x, and latency by 1.8x, alongside a trace-level taxonomy of agent failure modes.

## Context
SLMs are a natural component for on-device CUAs because they keep data local, work offline, and avoid per-token cloud costs. However, OSWorld-style benchmarks measured on datacenter GPUs say little about whether such agents can run on client hardware, where memory pressure, context growth, and latency are the binding constraints. This paper sits at the intersection of agent evaluation, systems profiling, and edge/on-device AI, arguing that the field needs hardware- and trace-aware measurement of computer-using agents.

## Implications
For practitioners, the message is that on-device CUA selection and benchmarking should report memory, context, and latency traces alongside success rate, rather than relying on binary pass/fail scores. For systems builders, the results point toward OS-integrated designs such as AgOS, which combine a small CUA with NPU intent routing and vector task memory to reduce calls, tokens, and latency. For the broader field, the work suggests that future agent evaluation should be co-designed with client hardware and serving stacks, since the dominant costs and failure modes are often systems-level rather than purely model-level.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.02758v1)
