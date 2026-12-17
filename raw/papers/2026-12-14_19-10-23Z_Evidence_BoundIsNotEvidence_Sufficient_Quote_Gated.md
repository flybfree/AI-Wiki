---
title: Evidence-Bound Is Not Evidence-Sufficient: Quote-Gated Findings and In-Code Scope Enforcement in an LLM Security-Testing Agent
published: 2026-12-14T19:10:23Z
authors: Juhani Merilehto
url: http://arxiv.org/abs/2612.23195v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Evidence-Bound Is Not Evidence-Sufficient: Quote-Gated Findings and In-Code Scope Enforcement in an LLM Security-Testing Agent

## Abstract
Agents built on large language models (LLMs) now run security tools against live systems. Their safeguards usually live in the prompt, so the model is trusted to stay in scope and to report only what it observed. We evaluate the opposite design in ARTEX Lite, an open-source agent that enforces both properties in code: every connection passes a deny-by-default scope gate, and a finding is accepted only if each quote it cites occurs verbatim in a stored response. Across 29 runs (29.2M tokens) with two GLM models against OWASP Juice Shop, the VAmPI vulnerable API and a hardened VAmPI control, we adjudicated all 230 accepted findings by hand against their stored evidence. The quote gate works as designed: it rejected 14 of 269 report attempts (fabricated or misremembered quotes), and the agent re-cited correctly in 12 of those. Yet 18 accepted findings (7.8%) are not supported by the evidence they cite, even though every quote is genuine. In 16 of the 18 the claim concerns authentication or authorization, and in 15 the missing piece is a control request, for example an "alg=none token accepted" on an endpoint that requires no token at all. In engagement mode, all 26 state-changing requests were approved by the operator first, and no out-of-scope host was contacted. Content the agent does not fetch from the target, from third-party programs or created inside the browser, was the weak seam for both guarantees: 7 of 23 egress tricks reached an out-of-scope canary by switching off the enforced proxy, and echo, curl -w or a page's blob: fetch could launder chosen text past the quote gate. We closed all three paths. Applied to all 230 findings, strict differential-evidence rules catch 16 of the 18 unsupported ones but would send 24 true findings back for more evidence; verbatim grounding is a first layer only.

## Metadata
- **Published**: 2026-12-14T19:10:23Z
- **Authors**: Juhani Merilehto
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.23195v1)