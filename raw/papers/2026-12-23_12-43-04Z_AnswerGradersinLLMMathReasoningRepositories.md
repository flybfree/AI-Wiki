---
title: Answer Graders in LLM Math Reasoning Repositories
published: 2026-12-23T12:43:04Z
authors: Ehsan Rassekh
url: http://arxiv.org/abs/2612.39009v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Answer Graders in LLM Math Reasoning Repositories

## Abstract
Research on mathematical reasoning with large language models (LLMs) depends on answer graders: small programs that decide whether a model answer matches the reference answer. These programs are often copied from one repository to another. This paper studies 57 popular repositories; grader files are found in 25 of them. Copies are rarely edited after they are added, and 12 of the 25 repositories contain a file that calls eval(), a pattern linked to a published vulnerability. Graders from different families disagree on simple inputs. On 220 model responses with one numeric answer from VerifierBench, the share of accepted responses ranges from 6.8% to 57.7% depending on the grader, while human annotators accept 55.9%. The results suggest that papers should report which grader they use, and that copied grading code needs maintenance.

## Metadata
- **Published**: 2026-12-23T12:43:04Z
- **Authors**: Ehsan Rassekh
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.39009v1)