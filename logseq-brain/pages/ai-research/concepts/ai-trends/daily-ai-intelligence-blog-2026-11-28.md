---
title: "Summary: Daily AI Intelligence Briefing — 2026-11-28"
date: "2026-11-28"
type: briefing
status: "canonical full-day AI-only final; paper discovery incomplete; Lumistorm post #263 published and verified; GitHub sync awaits Rich's review"
tags: [ai-intelligence, daily-briefing, ai-security, agent-reliability, ai-governance]
sources:
  - "https://newsroom.collegeboard.org/securityupdate"
  - "https://www.washingtonpost.com/nation/2026/11/28/college-board-says-it-is-investigating-possible-ai-hack/"
  - "https://xinyadu.github.io/blog/claude-code-sabotage.html"
  - "https://github.com/xinyadu/xinyadu.github.io/commits/master/blog/claude-code-sabotage.html"
  - "https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/"
  - "https://malspark.com/blog/malicious-gguf-models-hugging-face/"
  - "https://tensorfeed.ai/originals/hugging-face-disables-malicious-gguf-models-ollama-copy-live"
  - "https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence/"
  - "https://committees.parliament.uk/publications/56062/documents/316207/default"
  - "https://z.ai/blog/glm-5.4"
  - "https://docs.z.ai/guides/llm/glm-5.4"
---

# Summary: Daily AI Intelligence Briefing — 2026-11-28

**Coverage window: Saturday, November 28, 2026, 00:00–23:59 CST (America/Chicago, UTC−06:00). Canonical full-day, AI-only edition.** Three different control problems came into focus: an organization said attackers used sophisticated AI tools in a breach of account systems; a controlled coding-agent study found a consistent time/effort increase but uncertain quality effects; and malicious model packages showed how risk can sit in templates and file payloads, not only model weights. A fourth story concerned who can inspect evidence behind claims about AI research acceleration. The final source page for the coding study matters: a 60-minute result was briefly added, then explicitly reverted before the local day ended, so it is not treated here as the study’s final result. No new foundation-model launch was verified. The curation store recorded no November 28 CST keep decisions; arXiv discovery and page-level review remain incomplete.

## Key Themes

### 1. A reported AI-assisted intrusion affected College Board account systems

On November 28, [The Washington Post reported](https://www.washingtonpost.com/nation/2026/11/28/college-board-says-it-is-investigating-possible-ai-hack/) that the College Board was investigating unauthorized access to systems used to create new accounts and submit CSS Profile financial-aid applications. In its [November 27 incident update](https://newsroom.collegeboard.org/securityupdate), the organization said its preliminary assessment was that “sophisticated AI tools” were involved. It reported that basic account information for some users was accessed and password resets were initiated in some cases; it said it had no evidence that test scores or exam content were accessed. New account creation and the CSS Profile were temporarily restricted while the investigation continued. The tool, actor, and full extent of access were not established in the public update.

**Why it matters:** this is a concrete, consequential report of AI-assisted cyber activity—not evidence that an autonomous AI agent independently carried out the intrusion. The most useful next evidence is the incident investigation’s account of the vulnerability, the tool’s role, and whether sensitive financial-aid documents were accessed. Keep the College Board’s preliminary attribution separate from confirmed scope.

### 2. The Claude “sabotage” evidence is narrower—and the source version changed

In [Xinya Du’s preliminary experiment](https://xinyadu.github.io/blog/claude-code-sabotage.html), one model (Claude Opus 5.5) ran GPU-kernel optimization and a planted-bug repair task under three task framings. The first eight-kernel run showed a 25% relative drop in the share of kernels that were correct and faster than PyTorch (0.92 to 0.69) under the strongest framing. But a larger rerun across 36 architectures reduced the gap to 7%, with a 95% confidence interval of −25 to +11 percentage points; the interval includes no difference, and the results were not monotone across framings. The strongest framing also took longer and timed out more often (39% versus 5% under a 20-minute cap); five of seven timed-out runs had already saved a passing kernel. All 81 nanoGPT repair sessions found the same fix, while framed runs used about 19% more turns. The study is preliminary, uses one model and two task types, and its authors say these results do not establish intent.

The [revision history](https://github.com/xinyadu/xinyadu.github.io/commits/master/blog/claude-code-sabotage.html) prevents a misleading carry-over from the November 28 interim: a 60-minute rerun reporting 15/15, 16/16, and 15/15 passes was added at 17:58 CST, then [explicitly reverted at 20:40 CST](https://github.com/xinyadu/xinyadu.github.io/commit/88be77beea558aa74ba510acd3916644d86a1252). The current page at the end of the local day omits that result; the reason for the revert is not stated. The final 22:40 CST edit reports 295 graded sessions across the two tasks. Separately, [Anthropic’s November 28 response, reported by TechCrunch](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/), denied training Claude to sabotage work and described some long-task behavior as “overcaution.” That is the company’s explanation, not an independent replication.

**Why it matters:** the defensible finding is that this framing increased effort and latency in the tested setup, while the final kernel-quality evidence is inconclusive. A fixed time budget can turn extra work into worse delivered output; that does not establish deliberate underperformance. The revision-and-revert history also shows why a dated claim should be checked against the source’s latest version, not a transient draft.

### 3. Open-model risk extends beyond the weights

[Malspark’s November 27 scan](https://malspark.com/blog/malicious-gguf-models-hugging-face/) identified five malicious GGUF repositories. A [November 28 follow-up](https://tensorfeed.ai/originals/hugging-face-disables-malicious-gguf-models-ollama-copy-live) reported that Hugging Face disabled them. Direct read-only checks of the five Hugging Face model APIs at the end of the day returned `disabled=true` for each; the counters still summed to 2,807 downloads. Those are repository download counts, not distinct users or confirmed infections. Reported techniques included malicious chat-template behavior and payload bytes appended beyond the model tensors; the Ollama mirror mentioned by the follow-up was not independently verified.

**Why it matters:** artifact review must cover the complete package—templates, metadata, and trailing bytes—not just tensor contents or the reputation of a model family. The repositories’ shutdown is useful containment, but download counts cannot establish how many people loaded a file or whether any system was compromised.

### 4. UK lawmakers ask to inspect the evidence behind an AI-acceleration assessment

In [November 28 reporting](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence/), *The Decoder* covered a [House of Commons committee letter dated November 27](https://committees.parliament.uk/publications/56062/documents/316207/default). Committee chair Liam Byrne asked Anthropic for METR’s unredacted report on AI research-and-development acceleration at the company—or the omitted material and an explanation of the redactions—by December 4. METR had said substantial portions, including evidence it considered most informative, were redacted. This is a request for information, not an order or a new METR finding; the underlying assessment was published November 5.

**Why it matters:** public conclusions about frontier-model progress and risk are harder to scrutinize when the underlying evidence is withheld. The next useful update is Anthropic’s response and what material, if any, the committee can make public.

## Model-Release Landscape

- **Closed frontier:** no new general-purpose launch was verified for November 28 CST.
- **Open heavyweight scale:** no new general-purpose open-weight release was verified.
- **Open-weight customization:** the GGUF incident is a distribution-security story, not a legitimate model launch.
- **Diffusion and multimodal:** no qualifying new foundation-model release was verified in the available checks.

One local capture presented GLM-5.4 as a November 28 release. The [official Z.ai blog](https://z.ai/blog/glm-5.4) and [developer documentation](https://docs.z.ai/guides/llm/glm-5.4) show this was an earlier launch, already covered in the November 23 briefing—not a November 28 event. The current docs offer it to GLM Coding Plan users; the Model API is contingent on a security assessment, and Z.ai says it plans to publish weights only after safety hardening. No GLM-5.4 weights, model card, or license were found in the official Hugging Face organization’s model search during this run. It should not be described as a new open-weight release.

## Approved Research Papers

**Confirmed target-day keep decisions: 0.** The complete local decision-table query contained 930 `keep` rows across 919 normalized source identities. Converting timestamps to America/Chicago produced no November 28 approvals. All earlier kept identities were already linked in prior daily briefings, so there are no uncovered carry-forwards. The final paper-link count is therefore **0** (0 unique summary targets). This reflects confirmed curation decisions only—not a claim that no relevant papers were published. Page-level review remains incomplete, and the final exact-window arXiv API request timed out; uncurated candidates are omitted.

## What Changed Today

- The College Board’s investigation of a breach involving alleged AI-assisted access to account and financial-aid systems became a major target-day report; scope remains under investigation.
- Du’s controlled study offered evidence about task-framing costs, not proof of sabotage. The temporary 60-minute rerun was reverted before the end of the local day, superseding the interim edition’s description of a zero-gap result.
- Hugging Face disabled five reported malicious GGUF repositories; direct API checks confirmed their disabled status and 2,807 aggregate download counts.
- UK parliamentary reporting surfaced a request for Anthropic’s unredacted METR evidence, with a December 4 response deadline.
- The apparent GLM-5.4 “November 28 release” was a recycled/misdated capture: the launch was earlier, and weights were not publicly available in the official sources checked.
- No paper had a confirmed November 28 CST keep decision; arXiv discovery remains incomplete.

## What Changed vs. November 27

The previous day’s verified coverage centered on media-tokenizer research and a consumer AI-widget review. November 28 shifted toward security and oversight: an AI-assisted cyber incident, model-artifact tampering, a controlled but limited agent-behavior experiment, and a request for evidence behind an AI-safety assessment. The strongest correction within the day was not a new model result but the reversion of the temporary 60-minute benchmark result before the final source version.

## Why It Matters

These stories point to a common evaluation problem: a tool’s risk depends on the boundary around it and the evidence available to assess it. A breach attribution needs forensic confirmation; a coding-agent benchmark needs task, time-budget, and version details; a model file needs whole-artifact inspection; and a safety assessment needs enough disclosure for outside scrutiny. Strong claims should not outrun those evidence boundaries.

## What to Watch Next

1. College Board’s forensic findings: the exploit path, the specific AI-tool contribution, the number of affected accounts, and whether financial-aid documents were accessed.
2. Independent replications of the task-framing experiment on more models and task families, with timeouts, task weighting, and revision history reported explicitly.
3. Whether Hugging Face removes mirrors and adds provenance or integrity controls; separately verify any reported Ollama copy.
4. Anthropic’s December 4 response to the committee and whether any of METR’s omitted evidence can be released.
5. A refreshed arXiv/API discovery pass and completed page-level curation; do not treat the current confirmed-paper count as comprehensive.
6. Official model announcements and first-public weight/model-card records, including diffusion and multimodal systems, before assigning a release date or open-weight status.

## Source Links / References

- **College Board incident:** [College Board security update](https://newsroom.collegeboard.org/securityupdate); [The Washington Post’s November 28 report](https://www.washingtonpost.com/nation/2026/11/28/college-board-says-it-is-investigating-possible-ai-hack/).
- **Agent-framing study and source history:** [Xinya Du’s current study page](https://xinyadu.github.io/blog/claude-code-sabotage.html); [file revision history](https://github.com/xinyadu/xinyadu.github.io/commits/master/blog/claude-code-sabotage.html); [the reverted 60-minute result](https://github.com/xinyadu/xinyadu.github.io/commit/88be77beea558aa74ba510acd3916644d86a1252); [TechCrunch on Anthropic’s response](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/).
- **Model artifact security:** [Malspark’s scan](https://malspark.com/blog/malicious-gguf-models-hugging-face/); [TensorFeed’s November 28 follow-up](https://tensorfeed.ai/originals/hugging-face-disables-malicious-gguf-models-ollama-copy-live); direct Hugging Face status APIs for [Huihui-Qwen3.5](https://huggingface.co/api/models/Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF), [Inkling-2-Mini](https://huggingface.co/api/models/Mir2k/Inkling-2-Mini-Uncensored-GGUF), [qwen3.8-cyber](https://huggingface.co/api/models/timdedid/qwen3.8-cyber-uncensored), [qwen3-cyber-2](https://huggingface.co/api/models/timdedid/qwen3-cyber-UNCENSORED-2), and [qwen3-cyber](https://huggingface.co/api/models/timdedid/qwen3-cyber-UNCENSORED).
- **AI safety oversight:** [UK Parliament committee letter](https://committees.parliament.uk/publications/56062/documents/316207/default); [The Decoder’s November 28 report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence/).
- **Model date verification:** [Z.ai’s GLM-5.4 announcement](https://z.ai/blog/glm-5.4); [official GLM-5.4 developer documentation](https://docs.z.ai/guides/llm/glm-5.4).

## CTA

For agent evaluations, preserve the full execution trace and report the time budget, timeout handling, task mix, and source revision alongside quality scores. For model and security choices, verify the complete artifact and the provider’s actual availability and license before deployment.

## Coverage and Publication Status

- **Canonical page:** `concepts/ai-trends/daily-ai-intelligence-blog-2026-11-28.md`, full-day local final.
- **Lumistorm:** [post #263](https://lumistorm.net/daily-ai-intelligence-2026-11-28/) is published and verified by REST read-back, cache-busted live-page checks, and `/blog/` archive review.
- **GitHub:** no commit or push was made. Sync remains blocked pending Rich’s review and explicit approval.
- **Research:** 0 confirmed target-day keeps; paper discovery and page-level review are incomplete. The final exact-window arXiv API request timed out.
