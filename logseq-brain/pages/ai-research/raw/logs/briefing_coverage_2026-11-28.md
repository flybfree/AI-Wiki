# Briefing coverage audit — 2026-11-28

- **Coverage window:** Saturday, November 28, 2026, 00:00–18:00 Central Standard Time (America/Chicago, UTC−06:00). AI-only interim edition.
- **Canonical briefing:** `concepts/ai-trends/daily-ai-intelligence-blog-2026-11-28.md`.
- **Local corpus:** no raw article captures or paper summaries with a November 28 filename were present. Read the November 27 final briefing, coverage audit, and arXiv scout before searching.
- **Search provenance:** `BRAVE_SEARCH_API_KEY` was not configured in the environment or `/home/rich/.env`. The available generic web-search integration failed over from its OpenAI-native configuration to free fallback providers (Firecrawl, Keenable, and Exa across calls). Results are **not** described as Brave. No DDGS/DuckDuckGo results were used. Major-lab, model, safety/incident, and target-topic queries ran before local-corpus conclusions; all material retained below was checked against a primary page or clearly attributed to its reporting source. Coverage remains less complete than a direct Brave sweep.
- **The Neuron:** fetched its official Atom feeds at `https://www.theneuron.ai/digest/feed/` and `https://www.theneuron.ai/feed/`; skipped future-dated entries. The digest feed’s newest entry is timestamped `2026-11-27T03:43:34.622Z` (November 26, 21:43 CST), before the target window. The general feed’s newest item is `2026-11-28T10:30:08.461Z` (04:30 CST), also before the 06:00 CST window. No target-window digest was available in these feeds.

## Items retained

### Include — revised agent-framing benchmark

- [Xinya Du, *Does Task Framing Change How Claude Code Works? A Preliminary Study*](https://xinyadu.github.io/blog/claude-code-sabotage.html). The blog’s initial publication was listed as 05:32 CET on Nov 28 (04:32 UTC / 22:32 CST Nov 27), so the initial post predates this local-day window. The material target-day development is the latest revision: GitHub’s [file history](https://github.com/xinyadu/xinyadu.github.io/commits/master/blog/claude-code-sabotage.html) records commit `7c239abad4c7` at `2026-11-28T23:58:07Z` (17:58:07 CST), adding a 60-minute rerun. The primary page says all tasks passed in each framing condition (15/15, 16/16, 15/15), for an exact zero quality gap; it attributes the earlier gap to task weighting and the 20-minute cap. More time and steps remained a cost signal. In the nanoGPT repair arm all runs found the same fix. The author notes that the initial checker contained comments about the study, one model family was tested, and intent is not established.
- [The AI Gazette afternoon edition](https://luongnv.com/news/reports/2026-11-28-afternoon.html) timestamped its report at 16:08 CET (09:08 CST) and described the post’s earlier state, read at 16:06 CET. It predates the 17:58 CST 60-minute update and is not treated as corroboration for the final quality result. The briefing links the current primary page and edit history so readers can distinguish versions.

### Include — follow-up on malicious GGUF distribution

- [TensorFeed’s November 28 report](https://tensorfeed.ai/originals/hugging-face-disables-malicious-gguf-models-ollama-copy-live), published at `2026-11-28T15:00:00Z` (09:00 CST), reports that Hugging Face disabled five repositories first identified in [Malspark’s November 27 scan](https://malspark.com/blog/malicious-gguf-models-hugging-face/). The original Malspark scan is prior-day source material; the target-day item is the reported takedown/current-status update.
- At the 18:00 CST run, direct read-only GET requests to each Hugging Face model API returned HTTP 200 with `disabled=true`: `Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF`, `Mir2k/Inkling-2-Mini-Uncensored-GGUF`, `timdedid/qwen3.8-cyber-uncensored`, `timdedid/qwen3-cyber-UNCENSORED-2`, and `timdedid/qwen3-cyber-UNCENSORED`. Download counts were 1711, 574, 288, 151, and 83 respectively, totaling **2,807**. These are repository download counters, not unique people or confirmed infections. Malspark’s high-level finding is malicious chat-template behavior and/or bytes appended beyond GGUF tensors; it provides a static scanning tool. TensorFeed reports an Ollama mirror remained live; that specific mirror was not independently checked.

### Include — report on parliamentary request for METR evidence

- [The Decoder’s report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence) was published at `2026-11-28T13:42:00Z` (07:42 CST). It links the [official UK Parliament letter](https://committees.parliament.uk/publications/56062/documents/316207/default), dated November 27 and requesting by December 4 that Anthropic provide the unredacted METR report or omitted material and explain its redactions. The letter’s date and the underlying METR report’s November 5 publication are kept distinct from the November 28 reporting event. This is a request, not an order or a new finding; claims about acceleration are attributed to the older report.

## Classification / exclusions / deferrals

- **No verified target-day general-purpose model launch.** The interim direct-source checks of OpenAI’s newsroom/feed, Anthropic’s newsroom, Google Research/DeepMind, and Qwen’s release documentation showed no November 28 CST launch. Other search results contained recycled/forward-dated claims; they were not included without target-day primary-source confirmation. Because direct Brave was unavailable, the conclusion is limited to the sources and window actually checked.
- **No paper promoted.** Read-only curation DB query found 930 existing `keep` rows overall and zero `keep` rows updated in the exact November 28 CST interval `[2026-11-28T06:00:00Z, 2026-11-29T00:00:00Z)`. A prior approval at 21:54 CST on November 27 is not reassigned to November 28. The exact-window arXiv API query returned HTTP 429; candidate discovery is incomplete and no zero-submission inference is made.
- **Humanity’s First Exam:** excluded as a new target-day research event. Google’s official launch post is dated November 24; The Decoder’s Nov 28 report timestamp (`11:12Z`) converts to 05:12 CST, before this local-day window.
- **Heretic repository archive:** deferred from the dated synthesis because the official GitHub issue is timestamped `2026-11-28T10:21:18Z` (04:21 CST), before the target window, while the archive action itself has no verified time in this run. It is an open-source refusal-modification tool, not a model release.
- **Malspark’s original scan:** not counted as a new Nov 28 discovery (published Nov 27); only its separately reported Nov 28 takedown/status update is included.
- **Saturday AI Universe / model-market roundup claims:** excluded where the source was a roundup, rumors, stale release, or unsupported date. The Neuron feed contained no in-window daily digest.

## Model-release and paper coverage

- No new closed-frontier or general-purpose open-weight foundation model release was verified through 18:00 CST.
- One blog experiment was included as a primary researcher post, not a peer-reviewed paper; it has no arXiv identifier.
- No approved paper summary is linked for this date. The arXiv API failure and broad page-level curation backlog remain explicit limitations.

## Local artifacts and publication

- **Wiki briefing:** `concepts/ai-trends/daily-ai-intelligence-blog-2026-11-28.md`.
- **Audit:** this file. The main index, industry topic indexes, family rollup, and log were updated.
- **Logseq:** all seven scoped changed files were synchronized to `/home/rich/wiki/ai-research/logseq-brain/pages/ai-research` and `/home/rich/logseq-brain/pages/ai-research`; each copy matches its wiki source and the other mirror by SHA-256. The complete roots differ in unrelated existing content; no whole-tree identity is claimed.
- **GitHub:** after scoped local changes and mirror synchronization, run `bash /home/rich/.hermes/scripts/wiki_git_push.sh` from `/home/rich/wiki/ai-research`; success and remote sync must be verified before completion.
- **Lumistorm:** no post created; this run is an interim through 18:00 CST, not a full-day edition.

## Remaining limitations

1. Direct Brave search was unavailable; fallback search provenance is disclosed.
2. arXiv exact-window search was rate-limited (HTTP 429), so target-day paper discovery is incomplete.
3. The daily local raw-capture intake was empty; this interim relies on direct source checks and linked reporting.
4. The reported Ollama mirror was not independently checked.
5. Full-day coverage after 18:00 CST and final source-date checks remain open.
