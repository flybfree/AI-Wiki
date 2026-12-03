---
title: Anchor: Amortized KV-Cache Compaction for Procedural Skills
url: http://arxiv.org/abs/2612.02283v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-01_17-35-34Z_Anchor_AmortizedKV_CacheCompactionforProceduralSki.md
generated_at: 2026-12-02 21:49
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper addresses the context-cost problem of long procedural skills in LLM agents, which package tool schemas and invocation instructions and consume extensive context on every request. It shows that KV-cache compaction methods—which emit a compacted KV prefix for unseen skills in a single forward pass—perform poorly on procedural skills, producing missing or inaccurate tool calls. The authors identify the "anchoring effect": when knowledge-preservation (reconstruction) and instruction-following (tool-calling) objectives are trained sequentially, the second stage erases most of what the first stage stored. They propose ANCHOR, an emitter network trained with on-policy distillation anchored by a low-weight reconstruction objective, and introduce DomainBench, a benchmark of 716 tasks from 100 procedural skills graded on tool calls at three nested granularities. At 4x compaction, ANCHOR recovers 65.1% and 58.9% of full-context tool-use fidelity on two LLM backbones, versus 5.5–45.0% for four baseline methods.

## Key Takeaways
- The anchoring effect is the key training mechanism behind poor compaction: sequential reconstruction-then-tool-calling training causes the instruction-following stage to overwrite most of the knowledge stored by the reconstruction stage, yielding suboptimal final tool-call accuracy.
- Existing KV-cache compaction methods are inadequate for procedural skills because they do not preserve the information needed for correct tool invocation, leading to missing or inaccurate tool calls.
- Evaluation of skill compaction is an open problem: on some existing agentic benchmarks, strong base models score nearly as well without the skill in context, leaving no headroom to measure what a compacted prefix preserves; DomainBench (716 tasks from 100 procedural skills, answerable only with the skill in context, graded on tool name, argument keys, and argument values) is proposed to close this gap.
- At 4x compaction, ANCHOR recovers 65.1% and 58.9% of full-context tool-use fidelity on two LLM backbones, substantially outperforming four baseline methods (5.5–45.0%).

## Context
LLM agents increasingly rely on long procedural skills that must be re-injected into the prompt on every request, inflating context usage and cost. KV-cache compaction promises to reclaim this budget by compressing skills into a reusable prefix, but prior approaches were not designed for the tool-calling demands of procedural skills. This paper matters because it diagnoses a training-time failure mode, introduces a reconstruction-anchored training recipe, and supplies a benchmark that isolates what compacted prefixes actually preserve.

## Implications
For practitioners, ANCHOR offers a way to shrink the context footprint of procedural skills while retaining tool-call fidelity, potentially lowering latency and inference cost for tool-using agents. For the field, DomainBench provides a controlled evaluation setting that measures preservation rather than relying on benchmarks where the skill is unnecessary. The results suggest that reconstruction-anchored training is a practical recipe for reliable amortized KV compaction in agentic systems.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.02283v1)
