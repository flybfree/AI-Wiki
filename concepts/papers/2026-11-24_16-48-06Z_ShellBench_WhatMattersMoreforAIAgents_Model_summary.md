# Summary: 2026-11-24_16-48-06Z_ShellBench_WhatMattersMoreforAIAgents_Models_orHar.md
Saved: 2026-11-28 21:38
Source: 2026-11-24_16-48-06Z_ShellBench_WhatMattersMoreforAIAgents_Models_orHar.md
Model: None

---

## Summary
The paper introduces ShellBench, a benchmark designed to help users determine the most effective configuration for AI agents in everyday tasks. It evaluates 12 models across 5 agent harnesses at 3 reasoning levels, totaling 53,100 rollouts, to understand how model and harness choices impact performance and safety. The study finds that model choice has a greater impact on performance than harness choice, though the top three models perform nearly identically. Ultimately, the research provides empirical data to guide users in selecting cost-effective and reliable configurations for personal use.

## Key Contributions
- Introduction of ShellBench, a new benchmark consisting of 100 day-to-day tasks derived from over 10 million user requests.
- A large-scale evaluation of 12 models across 5 agent harnesses and 3 reasoning levels (53,100 rollouts).
- Empirical evidence showing that model choice significantly impacts performance, while harness choice has minimal effect on both performance and safety.
- Identification of GPT-6.1 Sol as a highly cost-effective alternative to the top-performing model, GPT-6 Astra.

## Methodology
The authors constructed ShellBench using 100 tasks based on more than 10 million real-world user requests. These tasks are set in realistic workspaces that include messy files and competing data sources, reflecting the complexities of everyday use. The benchmark grades agents on both correctness and safety. The evaluation framework tested 12 different models across 5 different agent harnesses at 3 distinct reasoning levels, resulting in a total of 53,100 rollouts. Notably, 20% of these rollouts are designated for public release.

## Results
The study found that model choice impacts performance more than harness choice. The top three models differed by only 1.1 percentage points in performance. GPT-6 Astra led the benchmark at 62.5%, while GPT-6.1 Sol passed 61.4% of attempts—achieving this score at roughly one-sixth of GPT-6 Astra's estimated token cost per attempt. Conversely, harness choice had little effect on either performance or safety; all harnesses scored between 42.9 (Claude Code) and 45.2 (OpenClaw) for pass@1.

## Significance
As the use of AI agents among the general public grows, users often struggle to determine which configuration is most effective for their personal needs. ShellBench provides clear, data-driven clarity on this issue. By demonstrating that model selection is the primary driver of performance and that cost-effective models like GPT-6.1 Sol can nearly match the top performers, the paper helps users optimize their AI agent setups for both effectiveness and efficiency.

## Related Concepts
- AI Agents
- Agent Harnesses
- Model Evaluation Benchmarks
- Reasoning Levels
- Token Cost Efficiency
- Safety and Correctness Grading
- Pass@1 Metric

## Original Paper
[arXiv:2611.32946v1](https://arxiv.org/abs/2611.32946v1)
