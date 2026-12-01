---
title: CoPlay: Learning When to Speak and What to Say as Game Companions
url: http://arxiv.org/abs/2611.37162v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_09-57-13Z_CoPlay_LearningWhentoSpeakandWhattoSayasGameCompan.md
generated_at: 2026-11-30 21:27
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper introduces CoPlay, a framework for training game companions that must decide both what to say and whether to speak at all while watching a player's screen. It argues that existing question-driven video benchmarks evaluate only the answer to a posed question, not the decision to intervene, and that silence is often the correct response because a warning is useful only while the player can still act on it. The authors build CoPlayBench, a benchmark of 818 first-person videos from nine games with 5,153 event-level annotations of speaking windows, success criteria and reference replies, plus a disjoint 1,635-video training split, and train CoPlayer with shared supervised fine-tuning and separate track-specific reinforcement learning. CoPlayer achieves 34.3% correct advice with fitting support on advice questions, versus 14.5% for the best of eight frontier models, and its unprompted lines fall inside annotated speaking windows more often than a frequency-matched random speaker.

## Key Takeaways
- Game companionship is framed as two complementary modes: reactive answering, where a question accompanies the stream, and proactive intervention, where the companion must decide unprompted whether to speak. This separates the timing/judgment of intervention from the quality of the reply, which prior benchmarks conflate.
- CoPlayBench provides event-level annotations rather than clip-level labels: 818 first-person videos across nine games, 5,153 annotations covering speaking windows, success criteria and reference replies, plus a disjoint 1,635-video Train split. Evaluation spans grounded advice, situated support, response timeliness and intervention judgment across both modes.
- CoPlayer, trained via shared supervised fine-tuning followed by track-specific reinforcement learning, outperforms frontier baselines: 34.3% on advice questions versus 14.5% for the best of eight frontier models, and its unprompted lines land inside annotated speaking windows more frequently than a frequency-matched random speaker, indicating learned timing rather than mere verbosity.

## Context
This work sits at the intersection of embodied/video understanding, interactive agents and reinforcement learning. Most video-language benchmarks reward fluent answers to questions that are already posed, which implicitly marks the moment a reply is expected and therefore cannot measure whether an agent should intervene, stay silent or act at the right time. Gameplay is a natural testbed because the player's screen is a continuous first-person stream, actions are time-sensitive, and interruption is costly: a warning that arrives too late or too early is unhelpful, while most of a session should be met with silence.

## Implications
The results suggest that companion-style agents need explicit training and evaluation for intervention judgment, not just answer quality, which matters for assistants in gaming, livestreaming, training simulations and assistive or coaching systems. For practitioners, the shared supervised fine-tuning plus track-specific reinforcement learning recipe offers a reusable pattern for agents that must balance silence and speech across distinct modes. The benchmark and code also give the field a common testbed for measuring timeliness and appropriateness of proactive speech, potentially shifting evaluation away from answer-only metrics toward decision-aware metrics.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37162v1)
