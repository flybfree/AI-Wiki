---
title: Onchain Labs: A Smart Account Primitive for Human and AI Agent Research Teams
published: 2026-12-01T14:25:03Z
authors: Phillip Lee, Vladimir Demidov, Manuel Meinert, Nour Karoui, Tom Ploem, María Sanmartín, Lukas Weidener, Kevin Noessler
url: http://arxiv.org/abs/2612.02549v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Onchain Labs: A Smart Account Primitive for Human and AI Agent Research Teams

## Abstract
Decentralized science proposes to organize research on public blockchains, so that anyone can fund a project, inspect the rules that govern its assets, and verify its history. Such a project needs an account that can hold assets, act on its behalf and pass intact to new owners. No existing account type combines these with a verifiable link to the project's offchain data, and none gives the artificial intelligence (AI) agents that increasingly carry out research a scoped, revocable and attributable place in a project. We present the Onchain Lab, a smart account bound to a non-fungible token (NFT). Its address is the project's permanent identity, and its controller is the NFT's current owner. Each Lab is an ERC-6551 token-bound account, an ERC-4337 smart account and an ERC-7579 modular account whose modules install only under ERC-7484 attestation. A registry anchors offchain data identities to the account through co-attestation by two independent parties. An onchain role system admits humans and AI agents to a Lab's team. Agents join through an OAuth 2.1 and Model Context Protocol flow that ends in an onchain role grant, their writes are attributed to them, and they pay from owner-funded budgets. We follow one handover of a project between two teams to show what a transfer changes: control of the account moves with the NFT, the data link persists, and an agent's access ends when the person who granted it loses authority. The account contracts were audited and have been live on Base mainnet since June 2026. We describe the design, the security model and the deployed system, and compare its gas cost with two widely used account systems.

## Metadata
- **Published**: 2026-12-01T14:25:03Z
- **Authors**: Phillip Lee, Vladimir Demidov, Manuel Meinert, Nour Karoui, Tom Ploem, María Sanmartín, Lukas Weidener, Kevin Noessler
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.02549v1)