---
title: One Agent, Many Teams: Learning Pokémon VGC Doubles from Human Replays
published: 2026-12-08T02:45:26Z
authors: Xin Li
url: http://arxiv.org/abs/2612.12357v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# One Agent, Many Teams: Learning Pokémon VGC Doubles from Human Replays

## Abstract
Competitive Pokémon VGC (doubles) is a two-player, partially observable, simultaneous-move stochastic game in which each player also coordinates two units: each side brings four of six Pokémon, fields two, and picks a joint action for both every turn without seeing the opponent's. An irreversible bring-4/lead-2 preview precedes turn one, so good play depends on the matchup. Prior work established a specialist-generalist trade-off as the training team set grows. We train one policy for many teams by cloning a large human replay corpus and refining it with PPO on a small team pool, and ask which stage accounts for how well the agent plays a given team. The system combines a learned bring-4/lead-2 preview model, behavior cloning from human replays, and PPO against scripted opponents then a mixture that includes frozen self-play snapshots. We evaluate against poke-env's scripted players and in a small human playtest. We find that holding a team out of cloning barely changes how well the agent plays it, whereas the agent plays best on the teams PPO trained on. Teams as popular in the replays as those, but never seen by PPO, land between them and less popular teams. Some of that lead is from PPO, and the rest is from how often the teams appear in the replays.

## Metadata
- **Published**: 2026-12-08T02:45:26Z
- **Authors**: Xin Li
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.12357v1)