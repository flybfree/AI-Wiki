---
title: PaperPush: A Toolkit and AI Companion for Scientific Publishing
published: 2026-12-11T19:23:25Z
authors: Joseph Rich, Lior Pachter
url: http://arxiv.org/abs/2612.19299v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# PaperPush: A Toolkit and AI Companion for Scientific Publishing

## Abstract
Publishing a scientific manuscript involves a series of often tedious tasks, including selecting a venue, updating a manuscript to fit a venue's guidelines, filling out submission portals, responding to reviewers, and potentially repeating this process multiple times. To address this challenge, we present PaperPush, a toolkit that provides an AI agent plugin with manuscript preparation skills, a Model Context Protocol (MCP) server, a website, and a command-line interface to assist with these tasks. PaperPush organizes all metadata required by a venue into a standardized .sub file that can be saved and shared with co-authors. Some of the core functions include autofill, which fills the .sub file from the manuscript files; and validate, which performs 186 total venue-specific and general checks on the manuscript files. PaperPush contributes two open databases, one of author guidelines and another of submission portals, that can be expanded with an AI agent skill. On manuscripts with planted errors, Claude found 96% of the errors with the validation skill and 83% without it; and with the autofill skill, Claude left author-only fields, such as consent and license choices, untouched in every run, against 37% of runs without it. On ICLR 2026 submissions, PaperPush would have flagged the stated reason for 97% of the desk rejections whose reason was visible in the PDF. PaperPush is open source under the BSD-2-Clause license at https://github.com/pachterlab/paperpush, with a website at https://paperpush.onrender.com.

## Metadata
- **Published**: 2026-12-11T19:23:25Z
- **Authors**: Joseph Rich, Lior Pachter
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.19299v1)