---
title: "Please Reach Out": Evaluating LLM Referrals to Professional Support After Mental Health Disclosures
url: http://arxiv.org/abs/2611.35227v1
type: paper-summary
date: 2026-11-29
source_paper: 2026-11-25_21-07-39Z_PleaseReachOut__EvaluatingLLMReferralstoProfession.md
generated_at: 2026-11-29 21:27
model: qwen3.8-flash-next-iq3_xxs
---

## Summary
This paper examines how large language models (LLMs) respond when users disclose mental health distress, using mental health first aid as a reference framework: a peer support approach that does not presume clinical expertise. The authors introduce MH-Disclosure, a manually written dataset of 840 prompts covering 42 depression and anxiety symptoms across 4 severity levels, and evaluate 8 LLMs on referrals to three destinations: mental health professionals, general healthcare professionals, and support helplines. They find that referrals sharply increase between inputs disclosing no symptoms versus mild symptoms, while responses to further severity increases vary greatly across models; symptom type affects referral destination for every model; and adding conversational context, especially instructing models to adopt a fictional persona, substantially reduces referral rates.

## Key Takeaways
- Referral behavior is highly sensitive to the first step of disclosure: LLMs sharply increase referrals from no-symptom inputs to mild-symptom inputs, but the response to further increases in severity is inconsistent across models, indicating that severity-based referral policies are not reliably calibrated.
- Symptom type is a consistent driver of destination: depression versus anxiety disclosures change where models refer users, and this effect appears across all 8 LLMs rather than being a single-model artifact.
- Conversational context can materially change safety-relevant behavior: simulating failure conditions by adding context before the disclosure, particularly by instructing LLMs to adopt a fictional persona, substantially reduces referral rates, suggesting that persona and framing can undermine supportive responses.
- The paper frames referral as a measurable, evaluable behavior rather than a fixed policy, and it identifies open decisions around referral destination, urgency, and sensitivity to conversational context that current evaluations do not settle.

## Context
General-purpose LLMs increasingly mediate conversations in which users express distress, yet there is no settled standard for when and where a model should refer a user to human support. Mental health first aid offers a useful, non-clinical reference point for judging whether a response is supportive without overstating clinical authority. This paper matters because it turns referral behavior into a systematically measurable property of LLMs, rather than treating it as an incidental output of a chatbot.

## Implications
For developers and evaluators, the findings argue for explicit standards covering referral destination, urgency, and robustness to conversational context, rather than relying on a single severity threshold. For practitioners and users, the results imply that a model's supportive behavior can be degraded by framing or persona instructions, so safety evaluations should test persona and context sensitivity, not only symptom severity. The paper also signals that mental health first aid can inform broader evaluations of general-purpose LLMs, including how to audit whether models recommend human support appropriately when users are in distress.

## Original Paper Reference
- **Source**: [Original Paper](http://arxiv.org/abs/2611.35227v1)
