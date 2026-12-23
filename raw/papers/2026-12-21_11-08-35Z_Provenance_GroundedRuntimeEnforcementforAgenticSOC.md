---
title: Provenance-Grounded Runtime Enforcement for Agentic SOC Assistants under Prompt Injection
published: 2026-12-21T11:08:35Z
authors: Georgios Koutidis, Nikolaos Kekatos, Theodoros Nestoridis, Alexios Lekidis, Panagiotis Katsaros, Tom Nianios
url: http://arxiv.org/abs/2612.34533v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Provenance-Grounded Runtime Enforcement for Agentic SOC Assistants under Prompt Injection

## Abstract
In this paper, we study how to stop a large language model assistant in a security operations centre (SOC) from executing response actions that an attacker has planted in the data it reads. Such assistants triage alerts and act through response tools, for example by isolating a host. Part of their input, such as log messages and threat-intelligence reports, can be written by attackers. An injected instruction can therefore make the assistant call a permitted tool with a wrong target, which a check on the type of the action cannot detect. Herein, we consider provenance-grounded enforcement, which permits a response action only when trusted evidence that the assistant itself retrieved supports its argument. We provide (i) five past-time obligations in metric first-order temporal logic that express this requirement and (ii) a runtime monitor that checks them on the tool trace before each action executes. We evaluate the monitor in a simulated SOC with three locally hosted models and with injections through alert, log and threat-intelligence fields. The monitor flagged every harmful action of the four base attack goals, and used in the loop it stopped these attacks. A per-call policy that queries the SOC back end made the same detections, and the two approaches differ when records change during a case.

## Metadata
- **Published**: 2026-12-21T11:08:35Z
- **Authors**: Georgios Koutidis, Nikolaos Kekatos, Theodoros Nestoridis, Alexios Lekidis, Panagiotis Katsaros, Tom Nianios
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.34533v1)