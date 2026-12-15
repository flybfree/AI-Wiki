---
title: Parametric Humans: A Psychologically Grounded Model of Human Personalities for Large Language Models
published: 2026-12-11T19:28:41Z
authors: Jorge E. León, Thomas Wachter
url: http://arxiv.org/abs/2612.19303v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Parametric Humans: A Psychologically Grounded Model of Human Personalities for Large Language Models

## Abstract
Large language models (LLMs) are increasingly used to simulate people (as participants in social-science studies, as characters in games and training scenarios, and as agents in simulated societies). In most of this work, a person is a short description in a prompt, and whatever psychology the simulation has is left implicit in the language model. We review the literature on modeling human personalities with LLMs and find that, although personality, dark traits, cognitive ability, psychopathology, memory, drives and emotion have each been studied, no existing work integrates them into one model of a person. We then propose such a model, the \emph{parametric human}. A persona is a vector of stable traits (the six HEXACO domains, the Dark Tetrad, general cognitive ability and disintegration, a trait of psychosis proneness), sampled from a population correlation structure, together with a state (homeostatic drives, core affect, memory and the state level of disintegration) that evolves in simulated time. A control layer updates the state with explicit equations taken from psychology and compiles it, at every step, into the conditioning of the language model through text, activation steering and decoding parameters, while a gate based on item response theory is designed to make the persona's cognitive performance follow that of a human of the same ability. We also propose a protocol to validate the realism of the resulting personas.

## Metadata
- **Published**: 2026-12-11T19:28:41Z
- **Authors**: Jorge E. León, Thomas Wachter
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.19303v1)