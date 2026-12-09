---
title: Alibaba Cloud DMS: An Agent-Native Gateway for Database Access Governance
published: 2026-12-07T09:51:34Z
authors: Jiajun Zhu, Tianzhen Wang, Bin Wu, Yin Li, Yanbei Pang, Yuling Cai, Xueqiang Wu, Longjiu Chen, Fangyuan Zhou, Wenchao Zhou, Xinjun Yang
url: http://arxiv.org/abs/2612.10717v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Alibaba Cloud DMS: An Agent-Native Gateway for Database Access Governance

## Abstract
AI agents increasingly query and modify enterprise databases, requiring access governance across context retrieval, SQL verification, and execution. Existing tools enforce permissions or block unsafe requests, but rarely guide an agent's next step, recheck policies after confirmation or approval, or report runtime restrictions in a structured form. We present an extension to Alibaba Cloud Data Management Service (DMS) that governs database access across four stages: agent authentication, safe generation, the SQL verification cycle, and safe execution. DMS authenticates the agent, resolves the permissions of the user bound to the request, and exposes only authorized schema metadata, business knowledge from DataWiki, and applicable policy hints for SQL generation. For each SQL operation, DMS checks syntax, execution plans, permissions, and governance rules. It returns one of four actions: Allow permits execution, Ask requests agent confirmation, Approve routes the operation to a designated approver, and Deny rejects it. Structured Governance Signals identify triggered rules and recommended actions so the agent can confirm intent, await approval, request privileges, or revise and resubmit SQL. DMS rechecks permissions and rules after confirmation or approval. During execution, it enforces resource limits, masks sensitive results, and reports these changes through Governance Signals. DMS governs more than 12,000 registered agents within Alibaba Group. Across 3,000 production records and 3,000 controlled test statements, it classifies immediate execution eligibility with 99.62% accuracy, versus 95.28% for ProxySQL, the strongest baseline. DataWiki reduces mean discovery calls by 52.4%, and read-only throughput reaches 92.87% of direct MySQL at 128 threads.

## Metadata
- **Published**: 2026-12-07T09:51:34Z
- **Authors**: Jiajun Zhu, Tianzhen Wang, Bin Wu, Yin Li, Yanbei Pang, Yuling Cai, Xueqiang Wu, Longjiu Chen, Fangyuan Zhou, Wenchao Zhou, Xinjun Yang
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.10717v1)