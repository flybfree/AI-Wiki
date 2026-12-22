# Summary: 2026-12-03_13-15-15Z_HarnessTax_HowMuchDoestheHarnessMatterforCodingAge.md
Saved: 2026-12-22 14:24
Source: 2026-12-03_13-15-15Z_HarnessTax_HowMuchDoestheHarnessMatterforCodingAge.md
Model: gpt-6-luna

---

## Summary
HarnessTax studies how much a coding agent’s harness—the surrounding software, instructions, tools, and execution features used to run a model—affects task success and cost. The authors compare eight models across three production harnesses: Claude Code, Codex, and Pi. They report that changing the harness often has a much larger effect on cost than on success rate, a difference they call the “harness tax.” The paper also investigates which harness components contribute to that cost and when system-level features can affect what a model is able to solve.

## Key Contributions
- The paper presents a systematic comparison of three production coding-agent harnesses across multiple models and benchmarks, examining both cost and success rather than treating model performance as the only factor.
- It finds that harness overhead can be substantial even when success rates are statistically indistinguishable. For example, on Terminal-Bench 4.0 with Claude Fable 5, Claude Code costs 2.1 times as much as Pi without a statistically detectable success-rate gap.
- It isolates the effects of five harness components by modifying them one at a time. One reported example is that enabling subagents in Codex raises cost by 3.0 times on Terminal-Bench 2.0 without improving success.

## Methodology
The researchers evaluate eight models in Claude Code, Codex, and Pi on four benchmarks: SWE-bench Lite, Terminal-Bench 2.0, Terminal-Bench 4.0, and Terminal-Bench Science 0.1. They compare task success and cost across harnesses while holding the model fixed, allowing the harness’s contribution to be distinguished from the model’s. They also test models outside their own providers’ harnesses and conduct component-level experiments, changing five harness components individually to observe their effects. The supplied abstract identifies subagents as one such component, but does not name the other four or provide detailed experimental settings.

## Results
For a fixed model, success rates generally vary little across harnesses, while costs can differ substantially. Pi, which uses only four tools, lies on the cost-success Pareto frontier on every benchmark: in other words, no alternative reported option offers a better cost-success tradeoff. Models also perform competitively outside their provider’s harness, sometimes at lower cost.

A substantial portion of the extra expense comes from repeated input: system prompts, tool definitions, and accumulated context are sent again with each model call. This includes definitions for tools that the model never uses. Harness differences can sometimes affect success, and the authors attribute part of some gaps to system-level capabilities, such as handling large image inputs. The abstract reports that enabling Codex subagents increases Terminal-Bench 2.0 cost by 3.0 times without a corresponding success improvement.

## Significance
The findings caution against attributing coding-agent results solely to the underlying model. A benchmark comparison that changes the harness may also change cost, tool availability, prompts, context, and system capabilities. For practitioners, a more feature-rich harness is not automatically better: it may consume more resources without increasing the probability of solving tasks. For researchers, the study motivates reporting harness details and cost alongside success rates, and testing components separately so their benefits and overhead are visible.

## Related Concepts
- Coding-agent harnesses
- Harness tax and inference cost
- Cost-success Pareto frontier
- Tool definitions and tool use
- System prompts and accumulated context
- Subagents
- Benchmark evaluation
- Statistical significance
- Cross-provider model evaluation
- System-level capabilities and image inputs


## Original Paper Reference
- [Original paper](http://arxiv.org/abs/2612.05657v1)
