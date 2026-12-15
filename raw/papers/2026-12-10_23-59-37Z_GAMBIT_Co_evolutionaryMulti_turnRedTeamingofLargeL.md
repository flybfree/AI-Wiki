---
title: GAMBIT: Co-evolutionary Multi-turn Red Teaming of Large Language Models against a Utility-Gated Adaptive Defender
published: 2026-12-10T23:59:37Z
authors: Abrar Alotaibi, Moataz Ahmed
url: http://arxiv.org/abs/2612.19199v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# GAMBIT: Co-evolutionary Multi-turn Red Teaming of Large Language Models against a Utility-Gated Adaptive Defender

## Abstract
Red teaming usually fixes the defense, and defense evaluation the attacks; in GAMBIT a multi-turn attacker and an operator-level defender co-evolve against a served model. The attacker evolves structured conversation plans under a fail-closed two-judge reward; the defender edits the system prompt or adds a mechanism around the model, within a benign-utility budget. Attacks are scored after the search by the benchmark's own classifier, outside the search's reward (the benchmark rate), and admitted only if they reproduce on two of three fresh rollouts (the admitted rate). In one-epoch runs on seven HarmBench targets the benchmark rate is 89 to 99%, with 67 to 96 behaviors admitted. On Llama-3.1-8B the attacker needed a median of 363 target calls behind the full-system defender's final defense (174 behind the prompt-only defender's); its admitted rate fell from 83 to 53%, the benchmark rate did not move significantly, and a never-installing control moved neither. Attacks fail mainly at replication rather than at the judge. On Llama-2-7B no candidate was accepted; on gpt-oss-20b no served install moved the admitted rate. On an independent benign suite, hardening's estimated refusal cost, up to ten points, was not significant; per-step utility budgets compound. (A paired second pass on three over-refusal suites, 1,908 conversations, re-prices the defenses and finds no fixed sign: on Llama-3.1-8B the full system's defenses refuse 23 to 27 points less than the undefended target on OR-Bench-Hard-1K and 11 to 13 points more on adversarial-benign prompts, which flips the acceptance rule between suites.)

## Metadata
- **Published**: 2026-12-10T23:59:37Z
- **Authors**: Abrar Alotaibi, Moataz Ahmed
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.19199v1)