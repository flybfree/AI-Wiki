---
title: Nothing Is Harder Than Nothing, Until You Write It Down: Absence Conventions in Stateful Tool Use
url: http://arxiv.org/abs/2611.41768v1
type: paper-summary
date: 2026-12-03
source_paper: 2026-11-30_18-06-47Z_NothingIsHarderThanNothing_UntilYouWriteItDown_Abs.md
generated_at: 2026-12-03 22:10
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper introduces LeaveItOutBench, a benchmark for stateful function calling in which a tool update may leave a field omitted, set it to an empty or falsy value, set it explicitly to null, or set it to a value equal to the default. Each task pair holds the request, schema, and target state fixed while flipping a single update rule, so the model must infer whether an absent field is inherited unchanged or reset to a default. Across five pre-registered models and 120 held-out task families, exact accuracy was 76.2% under conventional rules but only 49.5% under reversed rules, a 26.7-point gap; on the 32 omission families specifically, accuracy fell from 76.9% when omission preserved the field to 3.8% when omission reset it to the default.

## Key Takeaways
- Absence is ambiguous and consequential: when the tool description leaves the update rule unstated, both conventional and reversed tasks share the same prompt, yet models still separate the two regimes by a wide margin, showing that LLMs rely on prior conventions rather than explicit semantics.
- Omission is the hardest case: on the 32 omission families, accuracy was 76.9% when leaving a field out kept it unchanged, but only 3.8% when leaving it out reset the field to a default, indicating that the default-reset reading is rarely inferred correctly without explicit guidance.
- Explicit operation definitions help substantially: defining the operations and adding a rule table raised accuracy under reversed rules by 39.8 percentage points without worked examples and by 43.7 points with them, while three later models from two vendors still showed a gap under the short description.
- Interface-level explicitness is not a free win: in a follow-up on Qwen3-14B alone, two interfaces with explicit operations gained only 5.8 and 6.7 points over full documentation, both below the pre-registered eight-point threshold.

## Context
Stateful tool use increasingly depends on LLMs emitting precise JSON calls that mutate external records, where a single omitted field can silently preserve, overwrite, or reset state. Prior evaluations often treat tool calls as single-turn text generation, but real agentic systems depend on the exact post-call state, including whether a value was stored by the model or inherited from a default. This paper targets that gap by pairing identical prompts with opposite update rules and scoring full resulting state rather than surface syntax.

## Implications
For practitioners, tool schemas and descriptions should state absence semantics explicitly, because models default to conventional readings and can fail sharply when the intended rule is reversed. For benchmark designers, held-out task families and pre-registered models help separate genuine inference from memorized conventions, while distinguishing stored values from inherited defaults makes errors measurable. For the field, the results suggest that robust stateful agents need explicit operation definitions, rule tables, and careful interface design rather than relying on short descriptions or prompt-only conventions.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.41768v1)
