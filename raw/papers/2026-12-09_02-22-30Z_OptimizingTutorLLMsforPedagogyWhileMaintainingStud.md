---
title: Optimizing Tutor LLMs for Pedagogy While Maintaining Student Engagement
published: 2026-12-09T02:22:30Z
authors: Xueyan Li, Jakub Macina, Jonas Geiping, Mrinmaya Sachan
url: http://arxiv.org/abs/2612.14193v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Optimizing Tutor LLMs for Pedagogy While Maintaining Student Engagement

## Abstract
Large language models for education are optimized to follow effective pedagogy: they scaffold student learning and help students evaluate and self-correct their reasoning, without giving direct answers. These tutors are typically trained with supervised learning and reinforcement learning against a simulated student that is an assistant LLM. Such simulated students are always enthusiastic and respond at every turn, unlike real students. As a result, when a student becomes less cooperative, current tutors give away solutions too often and struggle to keep the learner engaged. To address this, we train tutors with reinforcement learning against a user model: an LLM trained to imitate human users, rather than being a helpful assistant. Like real students, it can lose interest and quit the conversation at any time, so the tutor must keep it engaged to teach it anything. We train using a combination of two rewards: an engagement reward to keep the student's attention, and a learning reward to maintain pedagogy. We find that the engagement reward is key to learning, as staying engaged enables longer conversations where learning happens in later turns. Overall, our tutors achieve higher judged learning than prior tutor models while leaking solutions less. We release two open-source tutors, one for easier and one for harder math problems.

## Metadata
- **Published**: 2026-12-09T02:22:30Z
- **Authors**: Xueyan Li, Jakub Macina, Jonas Geiping, Mrinmaya Sachan
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.14193v1)