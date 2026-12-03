---
title: Onchain Labs: A Smart Account Primitive for Human and AI Agent Research Teams
url: http://arxiv.org/abs/2612.02549v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-01_14-25-03Z_OnchainLabs_ASmartAccountPrimitiveforHumanandAIAge.md
generated_at: 2026-12-02 22:02
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper presents the Onchain Lab, a smart account primitive designed for decentralized science research teams that combine humans and AI agents. Each Lab is a smart account bound to a non-fungible token (NFT): the account address serves as the project's permanent identity, while the NFT's current owner acts as its controller. The design unifies ERC-6551 token-bound accounts, ERC-4337 smart accounts, and ERC-7579 modular accounts, with modules installed only under ERC-7484 attestation, plus a co-attested registry for offchain data and an onchain role system for team membership.

## Key Takeaways
- The Onchain Lab is an ERC-6551 token-bound account, an ERC-4337 smart account, and an ERC-7579 modular account in one; its address is the project's permanent identity, its controller is the NFT's current owner, and its modules install only under ERC-7484 attestation.
- A registry anchors offchain data identities to the account through co-attestation by two independent parties, giving the project a verifiable link between onchain control and offchain research artifacts that persists across ownership changes.
- Humans and AI agents are admitted through an onchain role system; agents join via an OAuth 2.1 and Model Context Protocol flow that ends in an onchain role grant, their writes are attributed to them, and they pay from owner-funded budgets.
- A traced handover between two teams shows that control of the account moves with the NFT, the data link persists, and an agent's access ends when the person who granted it loses authority; the audited contracts have been live on Base mainnet since June 2026, with gas cost compared against two widely used account systems.

## Context
Decentralized science proposes organizing research on public blockchains so that anyone can fund a project, inspect the rules governing its assets, and verify its history. Existing account types do not combine asset holding, acting on a project's behalf, intact transfer to new owners, and a verifiable link to offchain data, and none gives the AI agents that increasingly carry out research a scoped, revocable, and attributable place in a project. This paper matters because it supplies the missing account primitive at the intersection of decentralized research governance and agentic AI.

## Implications
For practitioners, the Onchain Lab offers an auditable, deployable way to run research teams in which ownership, offchain data provenance, and agent permissions are all verifiable onchain. The handover semantics are notable: control follows the NFT while the data link persists and agent access is revoked when the granting authority is lost, which clarifies governance and accountability across team transitions. The gas-cost comparison against two widely used account systems gives builders and funders a practical basis for deciding whether this primitive is viable for real research deployments.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.02549v1)
