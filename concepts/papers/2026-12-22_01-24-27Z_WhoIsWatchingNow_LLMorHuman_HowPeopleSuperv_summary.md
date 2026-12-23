# Summary: 2026-12-22_01-24-27Z_WhoIsWatchingNow_LLMorHuman_HowPeopleSuperviseAIAg.md
Saved: 2026-12-22 22:20
Source: 2026-12-22_01-24-27Z_WhoIsWatchingNow_LLMorHuman_HowPeopleSuperviseAIAg.md
Model: None

---

## Summary
This paper examines whether automated approval systems change how developers supervise AI coding agents, beyond simply reducing repetitive permission prompts. Using real Claude Code sessions spanning the introduction of auto mode, the authors find that approval requests also gave developers a chance to redirect the agent, specify requirements, and choose among workable approaches. When people’s decisions were replaced by a classifier, ordinary commands were blocked less often, but developers lost the opportunity to attach new instructions to those decisions. The paper argues that evaluations of automated approval should measure not only whether risky actions are blocked, but also whether people retain opportunities to guide work before it happens.

## Key Contributions
- Shows that human refusals often serve as actionable guidance: in 64% of typed refusal messages, developers asked the agent to change its approach, scope, or sequence. Only 5% mentioned a danger.
- Finds that these interventions frequently conveyed requirements not previously stated. In 88% of redirecting messages, the requirement was new in the context of the session; in 69%, the developer selected among multiple approaches that could have worked.
- Highlights a tradeoff in automated approval: the classifier blocked ordinary commands 5.7 times less often than people declined them, while providing no new developer instruction when it blocked an action.

## Methodology
The authors analyzed 88,787 tasks and 1,142,417 tool calls from real Claude Code sessions during the period in which auto mode arrived. They inferred permission requests from session records and examined refusal frequency, the text developers entered when refusing, and the surrounding conversation and subsequent agent actions. This contextual reading let them assess whether a refusal added a previously unstated requirement and whether the agent’s next relevant action followed the developer’s direction. They also compared behavior in default, ask-first modes with behavior in auto mode, including a group of 47 developers who switched from ask-first to auto. The study focuses on observable behavior in these sessions; the reported results do not establish what happened to requirements that were no longer expressed through approval prompts.

## Results
Refusals were uncommon: approximately 3.5% of inferred requests to edit a file were refused. In the default mode, developers typed text in 29% of refusals. Among 437 typed texts, 64% requested a change in approach, scope, or sequence, and 5% mentioned danger. For redirecting text, the authors found that 88% expressed a requirement not previously given and that 69% selected among options that would all have worked. The agent’s next relevant action followed the text in 86% of cases. Developers also provided guidance while approving actions, indicating that the value of these prompts was not limited to refusals.

When the system did not ask for approval, the same developers almost never refused. The classifier blocked ordinary commands 5.7 times less often than people declined them, and its blocks did not include a new instruction from the developer. Among developers who switched to auto mode, the share of tasks with a refusal fell by 2.3 percentage points from a baseline of 4.0%. The authors found no clear increase in interruptions or feedback on plans after the change.

## Significance
The findings complicate the idea that approval prompts are merely friction to remove. They can function as lightweight mixed-initiative interaction points: moments when a person and an agent coordinate by supplying missing constraints or choosing how to proceed. Automating the yes-or-no decision may reduce repetitive approvals, but it can also remove a channel for guidance. The study therefore suggests that agent oversight evaluations should track whether people can still shape the agent’s work, not just whether automated systems correctly permit or block actions.

## Related Concepts
- AI agent supervision and human oversight
- Permission requests and approval fatigue
- Automated approval classifiers
- Mixed-initiative interaction
- Human-in-the-loop and human-on-the-loop control
- Developer feedback and action redirection
- Requirement elicitation and specification
- Claude Code auto mode
- Safety evaluation and oversight opportunities


## Original Paper Reference
- [Original paper](http://arxiv.org/abs/2612.36092v1)
