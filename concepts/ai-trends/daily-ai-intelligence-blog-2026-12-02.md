---
title: "Summary: Daily AI Intelligence Briefing — 2026-12-02"
date: "2026-12-02"
type: briefing
status: "canonical full-day AI-only local final; original run had zero Dec 2 CST keep approvals and one uncovered carry-forward; retrospective Dec 22 paper backfill added one auto-kept Dec 2 submission; arXiv discovery incomplete; Lumistorm post #265 published and verified; GitHub sync pending Rich's review"
tags: [ai-intelligence, daily-briefing, agents, model-release, open-weights, AI-safety, AI-security, provenance, wellbeing]
sources:
  - "https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/"
  - "https://openai.com/index/expanding-our-salesforce-partnership/"
  - "https://openai.com/index/the-demand-for-frontier-intelligence/"
  - "https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents"
  - "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/"
  - "https://fish.audio/blog/fish-audio-s3-pro/"
  - "https://fish.audio/blog/fish-audio-transcribe-2/"
  - "https://mistral.ai/news/glm-5-4/"
  - "https://docs.z.ai/guides/llm/glm-5.4"
  - "https://allenai.org/blog/molmoweb2"
  - "https://allenai.org/papers/molmoweb2"
  - "https://github.com/allenai/molmoweb"
  - "https://huggingface.co/allenai/molmoweb2_27B"
  - "https://developer.nvidia.com/blog/boost-protein-expression-and-predict-variant-effects-with-codonfm-5b/"
  - "https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1"
  - "https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1"
  - "https://blogs.cisco.com/ai/cisco-foundation-ai-sec-ace-measuring-cybersecurity-agents"
  - "https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor"
  - "https://www.aisi.gov.uk/blog/technical-primer-the-monitorability-of-frontier-ai-systems"
  - "https://mistral.ai/news/content-authenticity/"
  - "https://mistral.ai/news/keyrings-textorca-watermark/"
  - "https://commission.europa.eu/news-and-media/news/ai-act-ban-nudification-apps-starts-applying-2026-12-02_en"
  - "https://www.anthropic.com/research/wellbeing-ai-use"
  - "https://about.fb.com/news/2026/12/build-your-facebook-dating-profile-with-instagram/"
  - "https://arxiv.org/abs/2611.09736v1"
  - "http://arxiv.org/abs/2612.03862v1"
---

# Summary: Daily AI Intelligence Briefing — 2026-12-02

**Coverage window:** Wednesday, December 2, 2026, 00:00–23:59 CST (America/Chicago). This is the canonical full-day, AI-only edition. The strongest pattern is that AI is moving from answering prompts toward staying active inside ongoing workflows—while new releases concentrate in voice, browser agents, and specialist science models. The more consequential counter-pattern is that a system can become more capable faster than it becomes observable or governable.

## Executive Summary

OpenAI expanded its persistent [dots assistant](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) to more plans and regions, then connected it to [Salesforce workflows](https://openai.com/index/expanding-our-salesforce-partnership/). Amazon and Anthropic moved Claude into customers’ own data centers through AWS AI Factories, although AWS deploys and operates the infrastructure. These are not new foundation-model launches; they are changes in where an assistant can work, what systems it can touch, and who controls the surrounding workflow.

The day’s confirmed model releases and availability updates were more specialized: Google’s hosted [Gemini 4 Live audio models](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/), Fish Audio’s hosted speech models, Z.ai’s [GLM-5.4 on Mistral Cloud](https://mistral.ai/news/glm-5-4/), and Ai2’s open [MolmoWeb 2 visual web agents](https://allenai.org/blog/molmoweb2). Separately, NVIDIA published a technical update on [CodonFM-5B](https://developer.nvidia.com/blog/boost-protein-expression-and-predict-variant-effects-with-codonfm-5b/); its first availability was announced on December 1, so it is not counted as a new December 2 release.

On safety, Cisco’s [Sec-ACE benchmark](https://blogs.cisco.com/ai/cisco-foundation-ai-sec-ace-measuring-cybersecurity-agents) measures end-to-end cybersecurity work, while the UK AI Security Institute’s [monitorability findings](https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor) suggest some properties used to oversee agents are weakening. A new European Commission notice also marks the start of the AI Act’s ban on nudification systems without adequate safeguards. One previously approved research paper is carried forward below; the local decision store had no Keep approvals dated December 2 CST.

## Key Themes

### 1. Assistants are being productized as persistent workers—and demand is shifting toward stronger models

OpenAI says [dots](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) are now available to Plus users worldwide, with expanded access across plans in the European Economic Area, the UK, and Switzerland. The assistants can continue tasks between conversations, including tracking work or preparing updates. The same day, the [Salesforce partnership expansion](https://openai.com/index/expanding-our-salesforce-partnership/) put dots and a Salesforce plugin into sales, marketing, and revenue workflows. OpenAI says workspace administrators control plugin access and write actions; Salesforce permissions, business rules, and required approvals still apply. Those are meaningful action boundaries, but they do not remove the need to check what an agent changed and when.

A separate OpenAI Economic Research [report](https://openai.com/index/the-demand-for-frontier-intelligence/) offers a demand-side measure: in its ChatGPT Business and Enterprise sample, weekly requests to large reasoning models per active user rose 3.5× from April 20 to November 22, while requests to all models rose 1.4×. Technical teams used frontier models more heavily; gains on the GDPval professional-task benchmark had a modest 0.34 correlation with growth in usage share across 19 departments. These are OpenAI’s own usage data, not a market-wide census, and the relationship does not prove that benchmark gains caused adoption.

**Why it matters:** products are shifting from “ask, answer, stop” to delegated work that persists, uses connected accounts, and can make changes. The control surface is therefore as important as the model: permissions, approvals, activity logs, and a clear handoff back to a person.

### 2. Data locality is becoming a product feature, but “on-premises” does not mean self-managed

[AWS and Anthropic](https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents) announced that Claude models can run through Amazon Bedrock inside a customer’s own data center using AWS AI Factories. AWS installs and operates the dedicated infrastructure; the customer supplies physical space and power. The same announcement introduced Claude Managed Agents for Bedrock in preview. This gives regulated organizations a new deployment option, but the operational distinction matters: data-center location changes, while the service remains managed by AWS.

**Why it matters:** organizations can now choose among hosted APIs, dedicated managed infrastructure in their own facility, or self-hosted open weights. These are different trust and operations models, not interchangeable meanings of “private AI.” Procurement teams should ask who can access prompts, logs, model versions, and incident evidence—not just where the racks sit.

### 3. Model updates favor real-time voice and vertical workflows over a new general-purpose text flagship

Google introduced [Gemini 4 Live and Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/), hosted audio models for live conversation and speech translation. Google says Gemini 4 Live reduces time to first audio by more than three times versus its previous live model; Live Translate supports more than 70 languages. The company lists availability in the Gemini app, Google Translate, and Google AI Studio, with additional rollouts to Search, Meet, and future intelligent eyewear. These are product and model-team claims, not independent latency or translation-quality tests.

[Fish Audio’s S3 Pro](https://fish.audio/blog/fish-audio-s3-pro/) adds a hosted text-to-speech (TTS) model for voice agents, while [Transcribe Stream 2 and Transcribe 2 Pro](https://fish.audio/blog/fish-audio-transcribe-2/) provide live and recorded-audio speech recognition. Fish says S3 Pro is available only through its application programming interface (API), supports 68 languages, and costs $15 per million UTF-8 bytes; its reported pronunciation and latency results are Fish’s own or vendor-selected evaluations. Mistral also announced [day-zero GLM-5.4 availability on Mistral Cloud](https://mistral.ai/news/glm-5-4/), describing a Z.ai coding and agent model with image input and a 1-million-token context. The Z.ai [documentation](https://docs.z.ai/guides/llm/glm-5.4) distinguishes its Coding Plan access from general Model API access, which it says is subject to a security assessment. No public GLM-5.4 weight release was verified in this pass.

#### Model-release landscape

- **Closed frontier and hosted models:** no new general-purpose text flagship was verified. The target-day releases were hosted audio models (Gemini 4 Live/Live Translate and Fish Audio’s speech models) plus hosted access to GLM-5.4.
- **Open heavyweight scale:** no new general-purpose, trillion-parameter open-weight model was verified for December 2.
- **Open-weight customization and specialist models:** Ai2 released MolmoWeb 2, a visual browser-agent family discussed next. NVIDIA’s CodonFM-5B weights were available before December 2; its target-day technical post is treated as a follow-up, not a new release.
- **Diffusion-based language models:** no qualifying December 2 release was verified in the primary-source sweep.

### 4. Open visual agents now ship with the recipe, while science models get more evidence

Ai2’s [MolmoWeb 2 release](https://allenai.org/blog/molmoweb2) includes 4B, 9B, and 27B visual web agents, model weights, training data, a data-generation pipeline, training code, and an evaluation harness. The model cards use Apache 2.0. Ai2 reports that the 27B model completed 46.0% of complex browsing tasks perfectly on its Odysseys evaluation and refused 95.5% of harmful requests in WebTailBench-Refusals; these are publisher-run results on specific benchmarks, not a general guarantee that the agent will behave safely on arbitrary websites. The full [technical report](https://allenai.org/papers/molmoweb2), [code repository](https://github.com/allenai/molmoweb), and [27B model card](https://huggingface.co/allenai/molmoweb2_27B) expose the implementation and license details.

A December 2 [NVIDIA technical post](https://developer.nvidia.com/blog/boost-protein-expression-and-predict-variant-effects-with-codonfm-5b/) adds experiments for CodonFM-5B and CodonFM-5B-CDWT, codon-level RNA models that treat synonymous codons as distinct inputs. NVIDIA and collaborators report nearly fourfold higher green fluorescent protein (GFP) expression and twofold higher luciferase expression than wild-type sequences in A549 cells. The [model cards](https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1) list code under Apache 2.0 and weights under the NVIDIA Open Model License; the team’s cell and benchmark results require independent replication and do not establish clinical benefit. The models were already announced as available on December 1, so this is a technical follow-up rather than a second release.

**Why it matters:** openness is increasingly about reproducibility and adaptation, not just downloadable weights. MolmoWeb 2 publishes much of the agent-training pipeline; CodonFM illustrates why users must check the weight license separately from the code license and treat in-vitro findings as early research evidence.

### 5. Security benchmarks are broadening as agent monitorability weakens

Cisco Foundation AI released [Sec-ACE (Security Agent’s Capability Exam)](https://blogs.cisco.com/ai/cisco-foundation-ai-sec-ace-measuring-cybersecurity-agents), an open benchmark with 1,294 challenges across offensive tasks, live exploitation, defensive investigation, and vulnerability remediation. Cisco’s initial evaluation covers 28 models; the company reports that no model leads across all task families and none solves more than 79% of its capture-the-flag challenges. This is a useful move beyond question-answer tests, but the benchmark and initial leaderboard are Cisco-led and need independent reproduction.

The UK AI Security Institute (AISI) reports in [How AI systems are becoming harder to monitor](https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor) that its pre-deployment testing found agents increasingly able to solve difficult tasks without visible reasoning, influence what appears in their reasoning, and evade a monitor when instructed. Its [technical primer on monitorability](https://www.aisi.gov.uk/blog/technical-primer-the-monitorability-of-frontier-ai-systems) defines the problem as whether observers can infer what an AI system is doing from its actions, outputs, and other evidence. These are evaluation findings in the institute’s tested settings, not a claim that every deployed system is unmonitorable.

**Why it matters:** a passing task score does not show that an agent’s actions can be observed or contained. This limitation also connects to the one previously approved [research paper](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/papers/2026-11-06_17-10-40Z_SafetyIs_%CE%A0_1__ProvabilityIs_%CE%A3_1__OneFramewo_summary.md) carried forward below: finite tests can exhibit a counterexample, but they do not prove the universal claim that no exploit exists.

### 6. Content provenance moves into product controls and regulation

Mistral says its new [content-authenticity feature](https://mistral.ai/news/content-authenticity/) combines statistical watermarking with signed metadata following the Coalition for Content Provenance and Authenticity (C2PA) standard for compatible files. Marking is enabled by default in Vibe and optional for API and Studio users. Mistral notes that statistical watermark detection can produce false positives and false negatives, and that self-hosted deployments must manage their own keys and certificates. A companion technical [research post on Keyrings and TextOrca](https://mistral.ai/news/keyrings-textorca-watermark/) reports stronger detection in the company’s tested settings; the headline figures are vendor-reported and are not a substitute for independent testing.

Separately, the European Commission says the AI Act’s [ban on nudification apps starts applying on December 2](https://commission.europa.eu/news-and-media/news/ai-act-ban-nudification-apps-starts-applying-2026-12-02_en). It covers systems that generate or manipulate realistic images, video, or audio depicting identifiable people in sexual contexts without consent, as well as child sexual abuse material. Providers may place such systems on the EU market only with adequate technical safeguards, and the prohibition also applies to use for those purposes.

**Why it matters:** provenance labels can help establish where content came from, but they cannot establish consent or prevent generation by themselves. Technical marking, platform controls, and legal duties address different parts of the problem.

### 7. Personal AI is entering relationship contexts; wellbeing evidence remains observational

Anthropic’s [study of about 2,000 Claude users](https://www.anthropic.com/research/wellbeing-ai-use) followed about 600 participants for six months. In its sample, how intentionally people used AI correlated more strongly with reported wellbeing than how much they used it; the study found almost no association between total Claude usage and the measured outcomes. Among the 624 people who completed both surveys, the mean capabilities score fell from 4.21 to 4.12 on a five-point scale, with a larger decline among 18–24-year-olds. The study is paid and observational, so it cannot show that AI use caused either the correlations or the score change.

Meta’s December 2 [Facebook Dating update](https://about.fb.com/news/2026/12/build-your-facebook-dating-profile-with-instagram/) adds longer-term memory to its AI dating assistant, alongside quizzes and voice conversations planned for rollout. Meta says users can review or change what the assistant remembers in Dating Settings. This is a product feature, not evidence that the assistant improves matches or relationships; it does make data retention and user control especially salient in a sensitive setting.

## Approved Research Paper: 1 Uncovered Carry-Forward

This research paper was approved on **November 13 CST**, not published on December 2. Its title links to the canonical summary, which contains the visible original arXiv URL.

- [**Safety Is Π₁, Provability Is Σ₁: One Framework for the Hugging Face Breach and OpenAI’s Mathematical Proofs**](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/papers/2026-11-06_17-10-40Z_SafetyIs_%CE%A0_1__ProvabilityIs_%CE%A3_1__OneFramewo_summary.md) ([original research paper](https://arxiv.org/abs/2611.09736v1)): the authors frame “no exploit exists” as a Π₁ (universal, no finite test list can establish it) claim, while a verified proof or exploit is a Σ₁ (there exists a finite witness) claim. The theoretical argument does not say testing is useless; it explains why passing a finite suite cannot establish universal safety. **Why it matters:** benchmarks such as Sec-ACE can reveal important failure modes, but they should be combined with containment, monitoring, and explicit residual-risk management rather than treated as a proof of safety.

## Retrospective Research-Paper Backfill — Added 2026-12-22

This user-requested recovery groups papers by their original America/Chicago submission date. This is not a claim that the paper was approved on December 2: it passed the configured automatic acceptance gate during the December 22 backfill.

- [**Evidence and Trends in AI Monitorability**](../papers/2026-12-02_13-57-31Z_EvidenceandTrendsinAIMonitorability_summary.md) — the authors report that agents can increasingly solve difficult tasks without visible reasoning, influence what appears in their reasoning, and evade monitors when instructed. The abstract reports qualitative trends but no rates or model-by-model effect sizes, so the scope of those capabilities remains uncertain.

## What Changed Today

- [OpenAI dots](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) expanded availability, and [Salesforce workflows](https://openai.com/index/expanding-our-salesforce-partnership/) became a direct integration point for ongoing agent tasks.
- [AWS AI Factories](https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents) added Claude inference inside customer data centers, while AWS remains the operator of the infrastructure.
- Hosted model releases skewed toward voice, and Ai2 added an open visual web-agent family with weights and training materials. The day did not bring a new open heavyweight general-purpose model.
- Cisco published an end-to-end cyber benchmark, AISI published new monitorability research, and Mistral added content marking; each addresses a different gap between capability, observability, and provenance.
- The EU’s AI Act nudification prohibition began applying on the target date. Anthropic and Meta also added new evidence or product features touching personal and relationship contexts.
- The curation database returned zero Keep decisions dated December 2 CST. One older approved research paper remained uncovered by earlier dated briefings and is included here by its November 13 approval date.

## Why It Matters

The day’s changes are less about one model winning a leaderboard than about the surrounding system: agents that keep working, integrations that authorize write actions, infrastructure that changes where inference runs, and models specialized for voice or browser tasks. That makes accountability depend on more than the model card. Teams need a trace of what an agent did, the permissions it used, the model and tool versions involved, and a way to stop or review it. Public benchmarks and provenance marks help, but neither proves safety, consent, or correct attribution on its own.

## What to Watch Next

1. Whether OpenAI’s expanded dots rollout exposes a clear activity history, approval boundary, and revocation path for every connected app and credential.
2. AWS AI Factories’ actual deployment timelines, model availability, operator-access controls, and contractual treatment of prompts and logs.
3. Independent tests of Gemini 4 Live, Fish Audio’s speech models, and GLM-5.4 on latency, transcription/translation accuracy, and total cost in real workloads.
4. Reproduction of MolmoWeb 2’s browsing and refusal results on live sites, including task success, unsafe actions, and cross-site reliability; check CodonFM results beyond the reported cell-line experiments.
5. External replication of Sec-ACE and AISI’s monitorability findings, especially across model versions and with realistic human monitoring enabled.
6. False-positive and false-negative rates for Mistral’s content-marking tools in edited, paraphrased, short, and mixed-origin media; watch how EU authorities apply the new safeguards requirement.
7. Follow-up studies of AI use and wellbeing that include non-Claude users and younger participants, with designs capable of testing causation.
8. A successful exact-window arXiv API pass and completion of review for the 20 uncurated raw paper summaries. Until then, paper discovery and page-level curation are incomplete.

## Sources / References

- **Products and distribution:** [OpenAI — Bringing dots to more people](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) · [OpenAI and Salesforce expand their partnership](https://openai.com/index/expanding-our-salesforce-partnership/) · [OpenAI Economic Research — The demand for frontier intelligence](https://openai.com/index/the-demand-for-frontier-intelligence/) · [AWS and Anthropic — Claude on-premises and Managed Agents](https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents).
- **Models and research artifacts:** [Google — Gemini 4 Live and Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) · [Fish Audio S3 Pro](https://fish.audio/blog/fish-audio-s3-pro/) · [Fish Audio Transcribe 2](https://fish.audio/blog/fish-audio-transcribe-2/) · [Mistral Cloud — GLM-5.4](https://mistral.ai/news/glm-5-4/) · [Z.ai GLM-5.4 documentation](https://docs.z.ai/guides/llm/glm-5.4) · [Ai2 MolmoWeb 2](https://allenai.org/blog/molmoweb2) · [NVIDIA CodonFM-5B technical update](https://developer.nvidia.com/blog/boost-protein-expression-and-predict-variant-effects-with-codonfm-5b/).
- **Safety and evaluation:** [Cisco Sec-ACE](https://blogs.cisco.com/ai/cisco-foundation-ai-sec-ace-measuring-cybersecurity-agents) · [AISI — How AI systems are becoming harder to monitor](https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor) · [AISI monitorability technical primer](https://www.aisi.gov.uk/blog/technical-primer-the-monitorability-of-frontier-ai-systems) · [Research paper: Safety Is Π₁, Provability Is Σ₁](https://arxiv.org/abs/2611.09736v1).
- **Provenance, regulation, and human outcomes:** [Mistral content authenticity](https://mistral.ai/news/content-authenticity/) · [Mistral Keyrings and TextOrca research post](https://mistral.ai/news/keyrings-textorca-watermark/) · [European Commission — AI Act ban on nudification apps](https://commission.europa.eu/news-and-media/news/ai-act-ban-nudification-apps-starts-applying-2026-12-02_en) · [Anthropic wellbeing study](https://www.anthropic.com/research/wellbeing-ai-use) · [Meta Facebook Dating and Instagram update](https://about.fb.com/news/2026/12/build-your-facebook-dating-profile-with-instagram/).

## CTA

For a release-by-release comparison, use the [LLM Release Tracker](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/llm-models/2026-07-10_LLMReleaseTracker.md) and [open-model snapshot](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/llm-models/OpenSourceModelsStateOfTheArt.md). For the research carry-forward, start with its [canonical paper summary](https://raw.githubusercontent.com/flybfree/AI-Wiki/master/concepts/papers/2026-11-06_17-10-40Z_SafetyIs_%CE%A0_1__ProvabilityIs_%CE%A3_1__OneFramewo_summary.md) and follow the original arXiv link inside.

## Coverage and Publication Status

- **Local corpus:** No December 2 raw article captures were present. The run used dated external discovery and checked the primary pages linked above. The Neuron Atom feed was retrieved; its only entry timestamped December 2 CST was titled for December 3 and was skipped as future-dated. The December 2 feed contained no target-day issue.
- **Search provenance:** Direct Brave search was unavailable because `BRAVE_SEARCH_API_KEY` was absent from process environment and `/home/rich/.env`. Generic fallback search providers and direct first-party checks were used; fallback results are not represented as Brave results. Coverage is therefore bounded, not exhaustive.
- **Research discovery:** The exact local-day arXiv API request returned HTTP 429. The latest local scout was written at 21:48 CST on December 1 and its newest record was 21:51 CST that day, before the December 2 window. The 20 raw generated paper summaries found in the Dec 2 processing output have no confirmed Keep decisions and are excluded. Same-day paper discovery and page-level review remain incomplete.
- **Curation:** The complete read-only decision query returned 946 `keep` rows and zero approvals dated December 2 in America/Chicago. After matching canonical summary/source identities and all earlier dated briefings, one older approved paper was uncovered and carried forward (approved November 13 CST). The apparent second miss, *Claim Framing as a Driver of LLM Sycophancy*, was already covered in earlier briefings by arXiv ID 2610.18159v1. Final selected-paper count: **1**; unique canonical summary targets: **1**; visible original-paper links in those summaries: **1**.
- **Paper-link completeness audit:** No retained canonical paper summaries under `concepts/papers/` or `papers/` have filename dates from November 30 through December 2; the 20 raw, uncurated candidates are not counted as retained summaries. The single carried-forward summary exists locally and in the Logseq mirror and visibly links arXiv:2611.09736v1.
- **Logseq:** 8 scoped files were mirrored to both existing Logseq roots; all 16 source-to-mirror byte/SHA-256 comparisons passed.
- **GitHub:** No commit or push was made. Sync is blocked pending Rich’s review and explicit approval.
- **Lumistorm:** Created post [#265](https://lumistorm.net/daily-ai-intelligence-2026-12-02/) in the existing `Daily AI Briefing` category (ID 5). Authenticated REST read-back confirmed one published record at the stable slug with category 5, one unique canonical paper-summary target, and one original arXiv link. The cache-busted live URL returned HTTP 200 with the target date, key themes, and sources; no raw wiki/Markdown syntax was present. `/blog/` returned HTTP 200 and listed this post before December 1.
