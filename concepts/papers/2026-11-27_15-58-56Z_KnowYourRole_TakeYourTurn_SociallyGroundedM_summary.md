# Summary: 2026-11-27_15-58-56Z_KnowYourRole_TakeYourTurn_SociallyGroundedMulti_Pa.md
Saved: 2026-11-30 21:47
Source: 2026-11-27_15-58-56Z_KnowYourRole_TakeYourTurn_SociallyGroundedMulti_Pa.md
Model: None

---

## Summary
The paper "Know Your Role, Take Your Turn: Socially Grounded Multi-Party Dialogue Agents" investigates how social relationship information influences an AI agent's ability to participate naturally in dynamic multi-party conversations. The authors propose a three-stage diagnostic framework to evaluate how agents understand social roles, recognize addressee targets, decide when to speak, and generate appropriate responses. By testing four large language models (LLMs) across different levels of social context, the study demonstrates that socially grounded reasoning is a critical component for AI agents to navigate complex social interactions.

## Key Contributions
- Introduction of a three-stage diagnostic framework for evaluating multi-party dialogue capabilities: addressee recognition, turn-taking judgement, and response generation.
- Evaluation of four LLMs across three levels of social information (none, positional, and relational) on the MPDD and a reconstructed English subset of Bazinga! datasets.
- Demonstration that relationship-aware prompting consistently improves addressee recognition in Chinese multi-party dialogue, particularly for role-based references, and also enhances turn-taking and response generation.

## Methodology
The authors approach the problem by examining the impact of social relationship information on AI agents' conversational abilities. They utilize a three-stage diagnostic framework to systematically test the agents' performance. The evaluation is conducted on the MPDD dataset and a reconstructed English subset of the Bazinga! dataset. The models are tested under three distinct levels of social information: no social information, positional information, and relational information. Additionally, the authors examine the results by addressee mention type to determine exactly when social cues provide the greatest benefit to the models.

## Results
The experimental results show that relationship-aware prompting consistently improves addressee recognition in Chinese multi-party dialogue. This improvement is particularly pronounced for role-based references. Furthermore, the inclusion of social relationship information also positively impacts turn-taking judgement and response generation. These findings indicate that providing AI agents with a deeper understanding of social dynamics and roles significantly enhances their ability to participate naturally in multi-party conversations.

## Significance
As intelligent assistants become more deeply embedded in everyday life, their ability to participate naturally in dynamic multi-party conversations becomes increasingly important. This research highlights that socially grounded reasoning is not merely an optional enhancement but an essential component for future AI agents. By understanding their social roles, recognizing whom an utterance targets, and deciding when to speak, AI agents can better navigate complex social environments and interact with humans more effectively.

## Related Concepts
- Multi-party dialogue
- Socially grounded reasoning
- Addressee recognition
- Turn-taking judgement
- Response generation
- Large Language Models (LLMs)
- Role-based references
- Social relationship information (positional vs. relational)

## Canonical Original Paper

[arXiv:2611.37659v1](http://arxiv.org/abs/2611.37659v1)
