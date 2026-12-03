---
title: AI Coding Agents and Web Accessibility: Keyboard and Screen-Reader Access to Public-Benefit Forms
url: http://arxiv.org/abs/2612.02028v1
type: paper-summary
date: 2026-12-02
source_paper: 2026-12-01_15-28-16Z_AICodingAgentsandWebAccessibility_KeyboardandScree.md
generated_at: 2026-12-02 21:55
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
The paper asks whether code changes made by AI coding agents break keyboard completion of public-benefit application forms, and whether a project's own checks and an accessibility scanner would notice. Across three open-source applications, a scripted keyboard driver completed form tasks before and after each change, with a pointer driver used as a control. The study found that AI-agent changes did not break keyboard completion in the sampled pull requests, but hand-planted barriers showed that such breaks can pass every project check and most scanner output.

## Key Takeaways
- Merged agent pull requests did not break keyboard completion: 0 of 41 form-code changes (95% interval 0 to 9%), 0 of 91 interface-or-form changes (0 to 4%), and 0 of 48 changes commissioned from two AI models (0 to 7%). One pull request introduced radio buttons with a non-standard keyboard pattern, indicating that subtle accessibility regressions can still appear even when completion is not lost.
- Hand-planted barriers were invisible to routine checks: in one application, scripted runs confirmed ten keyboard barriers and four losses of information exposed to assistive technology, yet the project's linter, security scan, and unit and controller tests reported none of the 14. The accessibility scanner flagged a new problem for only one case, a removed label, and reported none of the keyboard barriers.
- Screen-reader behavior was not a reliable proxy: recorded NVDA speech was unchanged for eight of nine sampled pull requests and lacked something at the planted step for ten of the 14. By hand, all ten keyboard barriers stopped the plain keyboard, while NVDA's browse mode got past all six tried, showing that assistive-technology output can mask or miss failures that a keyboard user would hit.

## Context
AI coding agents are increasingly used to modify production web code, including forms that public-benefit programs depend on for access to essential services. Accessibility is often treated as a scan-time property, but a form can pass an automated scan and still be impossible to finish by keyboard. This paper situates that gap in the specific setting of public-benefit application forms and agent-generated changes, where a small regression can exclude people who rely on keyboards and screen readers.

## Implications
For practitioners, the results argue against treating linters, security scans, unit tests, and scanner output as sufficient evidence that forms remain usable. Keyboard-driven end-to-end checks, assistive-technology testing, and targeted review of agent-generated form changes should be added to release gates for public-benefit software. For the field, the study suggests that AI-agent adoption needs evaluation methods that measure actual task completion and assistive-technology exposure, not only static accessibility scores.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2612.02028v1)
