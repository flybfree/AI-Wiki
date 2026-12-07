---
title: Rewriting Can Delete but Not Restore: A Sabotage-Evasion Tradeoff in Defending Fact-Checkers against Persuasion Attacks
published: 2026-12-03T19:05:08Z
authors: Sungduk Yu, Xin Su, Phillip Howard
url: http://arxiv.org/abs/2612.06430v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Rewriting Can Delete but Not Restore: A Sabotage-Evasion Tradeoff in Defending Fact-Checkers against Persuasion Attacks

## Abstract
Persuasion attacks rewrite a claim with rhetorical techniques, such as appeals to authority or deliberate vagueness, while keeping it just as true or false. They make fact-checkers fail in two opposite ways: true claims get rejected (sabotage) and false claims get accepted (evasion). We evaluate a training-free defense that rewrites each incoming claim before verification, and find that it trades one failure for the other. On the FEVER benchmark with gold evidence, claim normalization by an 8B LLM gives the best accuracy of four defenses on four of five verifiers, against an attacker who searches the defended outputs. Yet its gain comes mostly from sabotage. Evasion falls less, and on three verifiers it rises. A simple entailment argument explains the asymmetry: adding content to a claim can only make a true claim lose its support, and removing content can only make a false claim lose its refutation. The errors of all five verifiers follow this pattern. A rewriter can delete rhetoric that an attack added but cannot restore a detail that an attack removed, and it sometimes drops a detail itself. Deleting more therefore lowers sabotage but risks more evasion. A larger rewriter and guards that undo detail-dropping rewrites both move along this trade-off, and neither improves both errors over the small (8B) rewriter. We recommend reporting a defense's effect by direction rather than as pooled accuracy. The distinction matters wherever people and platforms rely on fact-checkers to decide what to trust, because a defense that looks better on average while letting more false claims through makes a system look safer than it is.

## Metadata
- **Published**: 2026-12-03T19:05:08Z
- **Authors**: Sungduk Yu, Xin Su, Phillip Howard
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.06430v1)