---
title: Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation
url: http://arxiv.org/abs/2612.02084v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-01_15-48-20Z_Sage_Interaction_anOmniInteractionModelwithAgentic.md
generated_at: 2026-12-02 21:50
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
Sage-Interaction is an interaction omni-model designed to let assistants engage with users in real time while still carrying out tasks that take much longer than a single conversational response. It combines full-duplex communication with agentic task delegation through asynchronous background execution: a real-time frontend keeps interacting with the user, delegates longer-running tasks to a backend, and then folds the returned results back into the ongoing conversation. The model is trained with a role-playing multi-agent system that generates interaction data from real-world scenarios such as travel planning and scientific calculation, plus an asymmetric audio-video supervision objective that accounts for denser audio signals and sparser video signals.

## Key Takeaways
- On full-duplex audio evaluation, Sage-Interaction reaches state-of-the-art performance on FD-Bench V1.5, with an aggregate score of 80.73 and a turn-taking latency of 1.29 seconds, showing that real-time spoken interaction can remain responsive without sacrificing quality.
- It also performs strongly on streaming video understanding, leading open-source video models, indicating that the omni-model is not limited to audio and can handle continuous visual input.
- For agentic tasks, it achieves state-of-the-art delegation F1 on Daily Delegation with a time-to-speech latency of 1.02 seconds, demonstrating that background task delegation can be integrated into live conversation with low added delay.

## Context
The paper addresses a gap in conversational AI: everyday and scientific assistants need to respond naturally in the moment while also completing tasks that may run for far longer than a turn-taking exchange. Prior interaction systems often treat real-time dialogue and longer-horizon task execution as separate concerns, whereas Sage-Interaction unifies them by pairing full-duplex communication with asynchronous background execution. This positions the work at the intersection of speech/audio interaction, streaming multimodal understanding, and agentic tool use.

## Implications
For practitioners, the frontend-backend design offers a practical pattern for building assistants that stay conversational while delegating slow work such as planning, calculation, or research. The reported latency and delegation metrics suggest that such systems could be deployed in real-time settings without making users wait for long-running tasks to finish. More broadly, the approach points toward assistants that behave less like request-response tools and more like continuously present collaborators capable of handling both immediate dialogue and extended work.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.02084v1)
