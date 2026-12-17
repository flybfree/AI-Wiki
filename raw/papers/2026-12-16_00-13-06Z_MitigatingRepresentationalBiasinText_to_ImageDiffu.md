---
title: Mitigating Representational Bias in Text-to-Image Diffusion Models through Deterministic Taxonomy-Guided Reprompting
published: 2026-12-16T00:13:06Z
authors: Sergio Levy Nobre dos Santos, Hygor Piaget Monteiro Melo, Carlos Caminha
url: http://arxiv.org/abs/2612.25664v1
type: paper-summary
tags: [paper-summary, arxiv]
---

# Mitigating Representational Bias in Text-to-Image Diffusion Models through Deterministic Taxonomy-Guided Reprompting

## Abstract
Text-to-image diffusion models reproduce demographic stereotypes: asked for a nurse, they draw a woman nearly every time, and two thirds of the faces they produce are white. We show that a deterministic draw in code can mitigate this bias at the model's input, with no access to weights, no retraining and no hardware beyond the generator's own. TaxonomicReprompt is a prompt-enhancement layer placed in front of the generator. It keeps what the prompt specifies and fills the traits it leaves open (race, gender, age and body type) with a seeded draw from a statistical taxonomy kept in an editable file. On 38,400 images from eight architectures, read by an open face-analysis pipeline and checked by an independent vision-language model, the draw brings race from 0.60 to 0.15 in Jensen-Shannon distance to the target, improves all 56 race cells over the unmodified prompt under both readers, and beats the diversity instruction used in commercial system prompts in 96 to 98% of them. Whether the draw follows quotas or rolls weighted dice makes no measurable difference. Where it runs does: when we delegate it to a language model, the same draw is 0.59 from its target before any image exists, and the images follow its requests, so the layer installs the rewriter's own biases. Our evaluation keeps the layer from grading itself, shows that compliance alone ranks the two designs backwards, and confirms on eight current architectures that the primary reader carries part of the bias it measures.

## Metadata
- **Published**: 2026-12-16T00:13:06Z
- **Authors**: Sergio Levy Nobre dos Santos, Hygor Piaget Monteiro Melo, Carlos Caminha
- **Source**: [ArXiv Link](http://arxiv.org/abs/2612.25664v1)