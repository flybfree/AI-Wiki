---
title: CloudFS: An Agent-Native Interface for Cloud Infrastructure Management
published: 2026-12-15T04:32:33Z
authors: Zhenning Yang, Minghao Li, Kaden Gruizenga, Yiming Qiu, Hui Guan, Ang Chen
url: http://arxiv.org/abs/2612.23711v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# CloudFS: An Agent-Native Interface for Cloud Infrastructure Management

## Abstract
AI agents are increasingly used to manage live cloud infrastructure, where mistakes can disrupt services or destroy data. Reliable management requires discovering existing infrastructure, keeping that view current, and managing every operation, yet current cloud interfaces leave all of it to the agent. CLIs expose thousands of service-specific operations that execute immediately, and infrastructure-as-code tools see only the resources declared in their configurations.   We present CloudFS, an agent-native cloud management interface that shifts infrastructure discovery, state maintenance, and operation management into the interface itself. CloudFS projects cloud resources into a unified hierarchical view: each resource is a directory holding its configuration and live state, and cross-resource dependencies are exposed through symbolic links and relationship queries. Agents and human operators explore and manage infrastructure through familiar shell commands (ls, cat, rm) and a small set of cloud-specific commands. Behind this view, CloudFS keeps the part of the infrastructure an agent is working in fresh and reports when it changes, and it stages, validates, and tracks every write operation. Evaluation across three DevOps benchmarks shows that agents using CloudFS achieve more comprehensive infrastructure discovery, higher task success rates, and greater robustness to concurrent infrastructure changes than those using existing cloud interfaces.

## Metadata
- **Published**: 2026-12-15T04:32:33Z
- **Authors**: Zhenning Yang, Minghao Li, Kaden Gruizenga, Yiming Qiu, Hui Guan, Ang Chen
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.23711v1)