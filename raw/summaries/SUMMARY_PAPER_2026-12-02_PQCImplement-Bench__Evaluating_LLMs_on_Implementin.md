---
title: PQCImplement-Bench: Evaluating LLMs on Implementing NIST Post-Quantum Standards in Production Cryptographic Libraries
url: http://arxiv.org/abs/2612.03088v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-02_03-47-46Z_PQCImplement_Bench_EvaluatingLLMsonImplementingNIS.md
generated_at: 2026-12-02 21:51
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
PQCImplement-Bench evaluates whether coding agents can convert NIST post-quantum standards into working, conforming patches for existing production cryptographic libraries. The benchmark contains 15 tasks derived from 14 pull requests across nine repositories and seven programming languages, pairing each pre-change repository snapshot with a reviewed specification of requirements and interfaces. It grades patches with two independent oracles—repository tests and NIST validation vectors—to separate in-repo correctness from conformance to the standard. Evaluating GPT-6.1-Sol, Kimi K3.1 Pro, and GLM-5.3-FlashX in OpenHands, the authors find that models struggle without interface guidance but can reach high conformance once interfaces are specified. The dataset and evaluation framework are released for future research.

## Key Takeaways
- Given only the problem statement, GPT-6.1-Sol reaches a mean pass rate of 29.0% on NIST validation vectors and 18.9% on repository tests, showing that raw problem-statement prompting is insufficient for producing conforming post-quantum implementations.
- With the interface specification added, GPT-6.1-Sol rises to 100% on validation vectors, while Kimi K3.1 Pro reaches 55.8% and GLM-5.3-FlashX only 6.7%, indicating that explicit interface/requirements guidance is the dominant factor in conformance.
- On repository tests, the three models reach mean pass rates of 93.7%, 52.4%, and 0.0% respectively, revealing a gap between passing in-repo tests and satisfying the external NIST standard; the two-oracle design is therefore essential rather than optional.

## Context
Public-key cryptography underpins today's communications, and a large-scale quantum computer would break it, which is why NIST standardized ML-KEM, ML-DSA, and SLH-DSA (FIPS 203-205) as replacements that libraries must implement. Until now, it was unexplored whether coding agents can turn such a standard into a working and conforming patch for an existing library rather than merely generate isolated code. This paper situates that question in realistic pull-request settings, where correctness inside a repository and conformance to the external standard are distinct properties.

## Implications
The results suggest that interface and requirements specifications, not model scale alone, are the key lever for reliable post-quantum library patching, so practitioners should invest in precise specifications and conformance testing rather than relying on problem statements alone. The two-oracle methodology—repository tests plus NIST validation vectors—provides a reusable template for assessing whether AI-generated cryptographic changes are both locally correct and standards-conformant. For the field, the released dataset and framework enable systematic comparison of coding agents on high-stakes, security-critical implementation tasks and highlight that conformance to NIST standards remains a hard, unsolved benchmark for current models.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.03088v1)
