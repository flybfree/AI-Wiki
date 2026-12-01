---
title: Know Your Role, Take Your Turn: Socially Grounded Multi-Party Dialogue Agents
url: http://arxiv.org/abs/2611.37659v1
type: paper-summary
date: 2026-11-30
source_paper: 2026-11-27_15-58-56Z_KnowYourRole_TakeYourTurn_SociallyGroundedMulti_Pa.md
generated_at: 2026-11-30 21:23
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper investigates how social relationship information shapes an AI agent's ability to participate naturally in dynamic multi-party conversations. It frames the problem as four linked capabilities: understanding social roles, recognizing whom an utterance targets, deciding when to speak, and responding appropriately. Using a three-stage diagnostic framework, the authors evaluate four LLMs on MPDD and a reconstructed English subset of Bazinga! across three levels of social information: none, positional, and relational. Their main finding is that relationship-aware prompting consistently improves addressee recognition in Chinese multi-party dialogue, with particularly clear benefits for role-based references, and can also improve turn-taking judgement and response generation.

## Key Takeaways
- Social grounding is measurable and stage-specific: the authors separate addressee recognition, turn-taking judgement, and response generation rather than treating multi-party competence as a single skill, making it possible to see where relationship information helps most.
- Relationship-aware prompting is most reliable for addressee recognition in Chinese multi-party dialogue, especially when utterances use role-based references, suggesting that role and relationship cues are especially useful for identifying the intended target.
- Social information can extend beyond recognition: the same relational cues can also improve turn-taking judgement and response generation, indicating that social grounding is a broader component of natural multi-party participation rather than only an attribution task.
- The evaluation varies by addressee mention type and by information level, none, positional, and relational, which helps determine when social cues provide the greatest benefit instead of assuming more context always helps.

## Context
As intelligent assistants become more deeply embedded in everyday life, they are expected to join group conversations rather than answer isolated single-turn questions. That requires more than linguistic fluency: an agent must infer who is speaking, who is being addressed, when it is appropriate to intervene, and how its response should fit the social situation. This paper matters because it tests whether social relationship information, rather than only positional or surface cues, can improve those abilities across datasets and mention types.

## Implications
For practitioners, the results suggest that prompts and system designs for group-facing assistants should explicitly encode roles, relationships, and addressee structure, particularly for role-based references. For researchers, the framework points to a useful evaluation pattern: measure recognition, turn-taking, and generation separately, and report gains by mention type and information level. The evidence is strongest for Chinese multi-party dialogue, with a reconstructed English subset of Bazinga! used as a comparison, so broader validation across languages, cultures, and real group settings remains important before treating relationship-aware prompting as a universal solution.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.37659v1)
