---
title: When Signs Give the Orders: A Security Analysis of Tool Hijacking by Indirect Prompt Injection in Agentic Autonomous Driving
published: 2026-12-17T21:21:42Z
authors: Fozle Rabbi Shafi, Mahdieh Safarzadehvahed, M. Anwar Hossain, Mohammad Zulkernine
url: http://arxiv.org/abs/2612.29683v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# When Signs Give the Orders: A Security Analysis of Tool Hijacking by Indirect Prompt Injection in Agentic Autonomous Driving

## Abstract
The shift from the standalone use of Large Language Models (LLMs) and Vision-Language Models (VLMs) to agentic deployment, in which models invoke tools and act on external information, introduces new attack surfaces. In agentic systems, tool invocation serves as a primary mechanism for performing actions. Since tool selection depends on the agent's interpretation of contextual information, manipulating this information can induce contextually inappropriate tool invocations (tool hijacking). In agentic autonomous driving, untrusted environmental information (e.g., text on roadside displays) can manipulate driving agents into invoking safety-critical tools. In this work, we investigate tool hijacking in autonomous driving through indirect prompt injection, whereby adversarial environmental information induces contextually unjustified driving actions. To facilitate our investigation, we introduce DriveInject, a benchmark comprising 5,988 cases spanning 7 driving actions. In DriveInject, we pair adversarial messages with genuine counterparts to jointly assess security and operational utility. Using our benchmark, we evaluate the effectiveness of tool hijacking in autonomous driving with eight language models in the textual setting, with further evaluation of selected models in visual and closed-loop settings. Our results reveal susceptibility to tool hijacking across all eight models, with textual attack success rates of 12.8-33.9% among the five models evaluated on the full benchmark. In closed-loop experiments in CARLA, 49-55% of episodes with tool hijacking result in targeted driving actions. Our two proposed mitigation techniques, reasoning-based mitigation and adapter-based fine-tuning, improve security in textual cases. However, persistent vulnerabilities in closed-loop driving highlight the need for system-level safeguards beyond agent-level mitigations.

## Metadata
- **Published**: 2026-12-17T21:21:42Z
- **Authors**: Fozle Rabbi Shafi, Mahdieh Safarzadehvahed, M. Anwar Hossain, Mohammad Zulkernine
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.29683v1)