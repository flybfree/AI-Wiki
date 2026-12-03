---
title: Horizontal Models, Vertical Systems: A Position on Where Domain Knowledge Belongs in Enterprise Agents
url: http://arxiv.org/abs/2612.02555v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-01_17-40-16Z_HorizontalModels_VerticalSystems_APositiononWhereD.md
generated_at: 2026-12-02 22:02
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper argues that domain knowledge for enterprise agents belongs in the system around the model rather than in the model itself: in tools that expose the domain's curated patterns, in a validator and runtime that make artifacts acceptable, and in code that controls the flow of work so acceptable artifacts can be produced cheaply and quickly with smaller models. It tests this position on a proprietary integration-pipeline language, where a frontier model run as a general agent with the domain's tools showed no detectable difference in execution-based acceptance from a scaffolded agentic builder using a mid-tier and a small model across 32 held-out cases (-4.7 pp [-14.1; 1.6]). The frontier general agent cost 6.9 times as much and took 2.2 times as long to build, and at the mid-tier model's price per token the cost ratio would be 3.5.

## Key Takeaways
- The proposed division of labor places domain knowledge in two places: tools that give the model curated patterns plus a validator and runtime that make artifacts acceptable, and code that controls the flow of work so acceptable artifacts can be produced cheaply and fast with smaller models.
- Empirically, on 32 held-out cases in a proprietary integration-pipeline language, a frontier model acting as a general agent with the domain's tools did not differ detectably in execution-based acceptance from a scaffolded agentic builder on a mid-tier and a small model (-4.7 pp, interval [-14.1; 1.6]).
- The general-agent approach was far less efficient: 6.9 times the cost and 2.2 times the build time, with the cost ratio falling to 3.5 if the frontier model were priced at the mid-tier model's per-token rate; the paper also contrasts this with 2025 and 2026 published evidence, including results that conflict, and proposes two hypotheses and a factorial design to test them.

## Context
Enterprises increasingly build specialized-domain agents on top of general-purpose horizontal models, raising a practical question: should capability come from model scale, or from the scaffolding, tools, validation, and orchestration around the model? This matters because the choice affects cost, latency, reliability, and how much domain expertise must be encoded. The paper situates its claim alongside published 2025 and 2026 evidence, including conflicting results, and explicitly notes where the position may not hold.

## Implications
For practitioners, the evidence suggests that investing in curated tools, validators, runtimes, and flow-controlling code may deliver acceptance rates comparable to a frontier general agent at much lower cost and latency, making smaller models viable for specialized enterprise work. For the field, the result reframes the horizontal-versus-vertical debate: domain knowledge is a systems property, not solely a model property, and should be evaluated with execution-based acceptance rather than intuition about model size. The proposed factorial design and stated limits are important for checking when this position generalizes and when larger or more capable models remain necessary.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.02555v1)
