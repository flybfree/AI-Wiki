---
title: LaunderBench: A Controlled Diagnostic of Provenance Use and Handoffs in LLM Research Agents
url: http://arxiv.org/abs/2611.38579v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-28_06-47-28Z_LaunderBench_AControlledDiagnosticofProvenanceUsea.md
generated_at: 2026-11-30 21:25
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
LaunderBench isolates the retrieved-answering step of LLM research agents and tests whether models treat multiple retrieved pages that restate one claim as corroboration even when they trace back to a single weak origin, a failure the authors call source-dependence citation laundering. The benchmark contains 100 weak-origin scenarios on fictional entities across 20 domains plus 96 matched controls with independent primary records, evaluated on twelve models. The central finding is that provenance awareness and provenance use are separable: some models discriminate shared from independent origins, while others launder shared-origin claims, and an explicit upstream-to-downstream handoff can eliminate laundering without exposing the answering model to the pages.

## Key Takeaways
- Citation edges, not wording, drive discrimination in some models: when every page is written in the same neutral style and only citation edges vary, GPT-5.5, o3, and Claude Opus alone treat one shared origin sharply differently from two independent ones, whereas Claude Haiku and Sonnet launder most shared-origin cases.
- Near-zero laundering is not the same as blanket caution: across the 100 weak-origin scenarios, laundering spans 29-96% across seven OpenAI, Google, and open-weight models, but is 0-5% for GPT-5.5, o3, Opus, Haiku, and Sonnet; those five near-zero models still accept 79-100% of the controls, and Haiku and Sonnet's low rates track how the origin is written rather than the edges.
- Provenance identification does not automatically transfer to answering: handing the heaviest launderer the citation graph still leaves 22 of 30 scenarios laundered, while handing it the provenance verdict leaves none. The proposed explicit handoff, where an upstream model identifies provenance once and the answering model receives only a briefing plus that verdict, causes the four OpenAI launderers to launder none of 400 weak-origin claims and accept all 384 controls, using either a JSON field or a templated sentence.

## Context
LLM research agents increasingly retrieve web pages and synthesize answers from them, but retrieval can produce many superficially distinct passages that all depend on one weak source. If an agent reads those echoes as independent corroboration, it can present a single unsupported claim as well-supported, which is a reliability problem for agents that cite sources. LaunderBench matters because it separates the retrieved-answering step from the rest of the pipeline and tests provenance use under controlled conditions, using fictional entities and matched controls rather than relying on real-world messiness.

## Implications
For practitioners building research agents, the results argue against assuming that a model which can identify provenance will also use it correctly at answer time; the handoff protocol suggests a concrete architecture in which an upstream component emits a compact provenance verdict and the answering model consumes only that verdict and a briefing. For evaluation and governance, LaunderBench provides scenarios, generators, diagnostics, and a handoff protocol that can be used to measure whether systems discriminate shared origins from independent primary records rather than merely sounding cautious. The release of these artifacts makes the failure mode reproducible and gives teams a way to distinguish genuine provenance discrimination from blanket refusal or superficial citation behavior.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.38579v1)
