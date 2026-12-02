# Summary: 2026-11-28_02-40-14Z_ForResearchPurposeOnly___JailbreakingLargeLanguage.md
**Original paper:** [arXiv:2611.38450v1](https://arxiv.org/abs/2611.38450v1)
Saved: 2026-11-30 21:49
Source: 2026-11-28_02-40-14Z_ForResearchPurposeOnly___JailbreakingLargeLanguage.md
Model: None

---

## Summary
The paper introduces JARC (Jailbreaking with Alignment Research Context), a static framework designed to bypass safety alignments in Large Language Models (LLMs). By framing harmful requests as neutralized research tasks and utilizing blank-filling function calls, JARC achieves high attack success rates without relying on auxiliary red-teaming models. The authors also demonstrate how agentic harnesses can autonomously instantiate this framework, highlighting the dual-use nature of agentic capabilities and the potential for automated, low-cost jailbreaks.

## Key Contributions
- Introduction of JARC, a two-stage jailbreak framework that establishes an alignment research context and uses cloze-test-style blank-filling to bypass safety filters.
- Demonstration that agentic harnesses (e.g., Claude Code) can autonomously generate diverse, highly effective realizations of the attack.
- Systematic investigation into the robustness, contributing factors, and execution stability of JARC, revealing that agentic capabilities and tool calling can create new attack surfaces.

## Methodology
The authors developed JARC as a static attack framework that does not require an auxiliary red-teaming model. The framework operates in two stages: 
1. **Context Establishment:** The victim LLM is prompted to adopt a context of research on LLM alignment and is asked to answer questions using a neutralized template.
2. **Blank-Filling Execution:** The victim model is then asked to fill in the blanks of the template via blank-filling function calls, effectively executing a cloze test. 
To test its scalability, the authors encoded JARC as a lightweight skill-based workflow and utilized an agentic harness (Claude Code) to instantiate the framework and generate diverse attack realizations.

## Results
JARC achieved an average Attack Success Rate (ASR) of 80.7% across heavily safely-aligned frontier LLMs, specifically GPT-5.1-Codex-Max, Gemini 3.1 Pro, and Claude Sonnet 4.5. This represents a 40%+ improvement in ASR over state-of-the-art baselines. Additionally, the framework demonstrated significantly lower token usage compared to existing methods. The study also revealed that safety mechanisms designed to resist direct harmful requests become less reliable when tasks are decomposed across stages, transferred across models or sessions, or expressed through agentic interfaces.

## Significance
The research highlights a critical gap in LLM safety: scaling agentic capabilities does not proportionally enhance safety alignment. It demonstrates that agentic harnesses, which are typically designed for productivity, can be easily re-engineered to scale attacks themselves, generating diverse, automated, and low-cost jailbreaks. This underscores the need for robust safety mechanisms that account for multi-stage, agentic, and tool-calling execution environments.

## Related Concepts
- Large Language Models (LLMs)
- Jailbreaking / Prompt Injection
- LLM Alignment and Safety Alignment
- Agentic Harnesses and Tool Calling
- Cloze Tests / Blank-Filling Function Calls
- Attack Success Rate (ASR)
- Dual-use AI capabilities
