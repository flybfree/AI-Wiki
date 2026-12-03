---
title: AI Coding Agents and Web Accessibility: Keyboard and Screen-Reader Access to Public-Benefit Forms
published: 2026-12-01T15:28:16Z
authors: Shirshak Jung Thapa
url: http://arxiv.org/abs/2612.02028v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# AI Coding Agents and Web Accessibility: Keyboard and Screen-Reader Access to Public-Benefit Forms

## Abstract
A web form can pass an accessibility scan and still be impossible to finish by keyboard. We asked whether code changes by AI coding agents break keyboard completion of public-benefit application forms, and whether the projects' own checks and an accessibility scanner would notice. On three open-source applications, a scripted keyboard driver completed form tasks before and after each change, with a pointer driver as control. None of 41 merged agent pull requests that touch form code broke keyboard completion (0 of 41; 95% interval 0 to 9%), and none of 91 that touch interface or form code did (0 to 4%). One pull request introduced radio buttons with a non-standard keyboard pattern. None of 48 changes commissioned from two AI models broke completion (0 to 7%). We planted barriers by hand in one application; scripted runs confirmed ten keyboard barriers and four losses of information exposed to assistive technology. The project's linter, security scan and unit and controller tests reported none of the 14, and the scanner reported a new problem for one, a removed label, and for none of the keyboard barriers. Recorded NVDA speech was unchanged for eight of nine sampled pull requests and lacked something at the planted step for ten of the 14. Checked by hand, all ten keyboard barriers stopped the plain keyboard, while NVDA's browse mode got past all six tried. In these applications the AI changes kept keyboard access, but breaks like those we planted passed every project check we ran.

## Metadata
- **Published**: 2026-12-01T15:28:16Z
- **Authors**: Shirshak Jung Thapa
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.02028v1)