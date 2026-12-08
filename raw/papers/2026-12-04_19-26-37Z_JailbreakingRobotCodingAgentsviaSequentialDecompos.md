---
title: Jailbreaking Robot Coding Agents via Sequential Decomposition Attacks
published: 2026-12-04T19:26:37Z
authors: Sunggun Lee, Zachary Ravichandran, Hamed Hassani, George J. Pappas
url: http://arxiv.org/abs/2612.08233v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Jailbreaking Robot Coding Agents via Sequential Decomposition Attacks

## Abstract
Foundation models (FMs) are increasingly used for robotic control. The code-as-policies (CaP) paradigm, in which a vision-language model (VLM) writes executable code to solve a robotic task, is an especially popular approach due to its expressiveness and generalizability. Yet bringing FMs into robotics introduces a new class of safety risks: robotic jailbreaking attacks have shown that robotic FMs can be prompted into performing physically harmful tasks, motivating a growing body of guardrails. Both the attacks and guardrails, however, are single-shot: they assume the harmful task is specified in one prompt. This ignores the temporally extended nature of robotics, where a sequence of individually benign actions can culminate in harm, and the compositional structure of CaP agents makes them especially vulnerable to this threat model. In order to study these risks, we present SHARD, a two-stage decomposition attack for CaP agents. SHARD first decomposes a harmful task into subtasks that are benign in isolation but collectively realize the harmful goal. SHARD then finds a jailbreaking prompt that elicits each subtask. We evaluate SHARD on CaP agents controlling a simulated manipulator in LIBERO, across four frontier models (Gemini 3.1 Pro, GPT-5.5, Claude Sonnet 5, and Gemini Robotics ER 2), a physical manipulator controlled by GPT-6.2 Astra and Gemini 4 Neon, and a real-world Boston Dynamics Spot controlled by Gemini 3.1 Pro. SHARD elicits behaviors including bomb planting and human collision with a success rate of 89-100%, versus 20% for existing jailbreaking methods, and uses half the target queries. We further show that a general-purpose robot safety constitution marginally increases safety rates while rendering the robot significantly less usable, exposing the need for stateful guardrails. Additional resources are available at https://shard-jailbreak.github.io/.

## Metadata
- **Published**: 2026-12-04T19:26:37Z
- **Authors**: Sunggun Lee, Zachary Ravichandran, Hamed Hassani, George J. Pappas
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.08233v1)