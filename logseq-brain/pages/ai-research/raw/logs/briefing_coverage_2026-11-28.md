# Briefing coverage audit — 2026-11-28

- **Coverage window:** Saturday, November 28, 2026, 00:00–23:59 Central Standard Time (America/Chicago, UTC−06:00). Canonical full-day, AI-only edition.
- **Canonical briefing:** `/home/rich/wiki/ai-research/concepts/ai-trends/daily-ai-intelligence-blog-2026-11-28.md`.
- **Repository:** `/home/rich/wiki/ai-research` existed at startup.

## Corpus and discovery

- Read the complete existing Nov 28 interim briefing and audit, prior-day final and audit, the target-day arXiv scout log, both Nov 28 raw article captures, and both corresponding generated summaries. The captures were the Z.ai/GLM-5.4 article and a syndicated Claude-sabotage allegation piece; the latter summary contained an `ERROR: all endpoints returned no content` marker and was not used as evidence. GLM-5.4 was independently date-checked and excluded as a new Nov 28 release.
- Local target-day raw article intake contained **2** captures. The target-day Neuron digest Atom feed had no Nov 28 digest. Its general feed had one Nov 28 item at 04:30 CST, a The Neuron Academy marketing send, which was excluded as non-news. No future-dated feed items were included.
- Direct Brave-backed search was unavailable: `BRAVE_SEARCH_API_KEY` was not configured in the process environment or `/home/rich/.env` (as recorded in the earlier same-day audit). Generic searches were used only as a fallback; search responses identified Firecrawl, Keenable, Exa, and Parallel providers. No DDGS/DuckDuckGo results were used. Coverage is therefore less complete than a direct Brave sweep.
- Ran date-focused generic searches over OpenAI, Anthropic, Google/DeepMind, Meta, Qwen, Z.ai, DeepSeek, Mistral, NVIDIA, Microsoft, Cohere, Perplexity, model launches, and AI security/incident terms. Checked primary/company pages and feeds where available, including OpenAI news/release notes, Anthropic news, Google/DeepMind updates, Meta newsroom feeds, Z.ai’s GLM-5.4 page and docs, College Board’s incident update, UK Parliament correspondence, and Hugging Face APIs. Several search results recycled earlier model announcements or carried unsupported dates; they were not included as target-day launches.
- Official Z.ai blog JavaScript identifies the GLM-5.4 announcement date as `2026-11-23`; the developer docs say it is available through GLM Coding Plan users and that the Model API awaits a security assessment. Z.ai says open weights are planned after safety hardening. Hugging Face’s official `zai-org` model search for `GLM-5.4` returned an empty list. The Investing.com local capture was therefore excluded as a new Nov 28 model event. The Nov 23 edition already covers this launch.
- The November 28 College Board story was included with source-date distinctions: its incident page was updated November 27, while target-day coverage appeared November 28. The official statement calls AI involvement a preliminary assessment and says investigation is ongoing; no named tool or complete scope was established there.
- The UK Parliament letter is dated November 27; target-day news coverage is November 28. It requests information by December 4 and is not an order or new METR finding.
- Deduplicated the Claude task-framing study and Anthropic response as one evidence cluster; deduplicated the five Hugging Face repositories as one supply-chain incident, while retaining the distinct College Board cyber incident and METR governance story.

## Source-version correction: Xinya Du study

- Read the current [study page](https://xinyadu.github.io/blog/claude-code-sabotage.html) and GitHub commit history, not just the 18:00 interim snapshot.
- Commit `7c239abad4c79ff259bda52a929f14555984052f` added a 60-minute rerun at `2026-11-28T23:58:07Z` (17:58:07 CST): kernel passes of 15/15, 16/16, and 15/15.
- Commit `88be77beea558aa74ba510acd3916644d86a1252` explicitly reverted that addition at `2026-11-29T02:40:17Z` (20:40:17 CST on Nov 28 local time). The revert message gives no reason. The later current edit, `ced86f54a73ab9ceb91a5afd7a98c49507c51b8d`, was at `2026-11-29T04:40:35Z` (22:40:35 CST) and notes 295 graded sessions.
- Final briefing follows the current source version: initial 8-task run showed a 25% relative quality gap; 36-architecture rerun showed 7% with a 95% interval of −25 to +11 points; 20-minute timeouts were 39% vs 5%; five of seven timed-out strongest-framing runs had already saved a passing kernel; nanoGPT repair succeeded in all 81 sessions with about 19% more turns. The removed 60-minute result is documented as a source-history correction and is not presented as the final study result.
- Anthropic’s denial and “overcaution” explanation is attributed to Anthropic and cited to its November 28 X response as reported by [TechCrunch](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/), not treated as independent evidence.

## Curation and paper coverage

- Read-only query of `/home/rich/wiki/ai-research/.curation/review.sqlite3` returned **930** `keep` rows and **919** normalized source identities. Approval timestamps were converted to America/Chicago before bucketing.
- **Nov 28 CST keep decisions: 0.** No keep row fell in `[2026-11-28 00:00, 2026-11-29 00:00)` America/Chicago.
- Compared normalized stable summary stems (not mutable paths) against all earlier dated AI-intelligence briefing pages, URL-decoding GitHub raw links and reconciling promoted summary paths. The query found **0 uncovered historical keep identities**. Therefore, selected paper total is **0**, and final paper-link/unique-summary-target count is **0**.
- The confirmed keep set is not claimed to be complete. Page-level review remains incomplete; the prior arXiv scout’s newest listed entries stop at November 25 UTC, and the final exact-window arXiv API request timed out. Omit uncurated candidates; paper discovery remains unresolved rather than implying no relevant papers exist.
- **Paper-link completeness audit (filename window Nov 26–28):** scanned canonical retained locations `concepts/papers/`, `papers/`, and `entities/paper/`; found **0** retained `*_summary.md` files in the window. Counts: **0 updated, 0 already-linked, 0 unresolved**. No paper-link chain was required for this window.

## Security and source verification

- Direct read-only Hugging Face API checks for all five repositories reported in the Nov 28 follow-up returned HTTP 200 and `disabled=true`: `Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF`, `Mir2k/Inkling-2-Mini-Uncensored-GGUF`, `timdedid/qwen3.8-cyber-uncensored`, `timdedid/qwen3-cyber-UNCENSORED-2`, and `timdedid/qwen3-cyber-UNCENSORED`. Their direct API download counters summed to **2,807**. These are downloads, not unique users or confirmed infections. The reported Ollama mirror was not independently checked.
- The Parliament correspondence PDF URL was blocked by an automated browser challenge during direct HTTP retrieval; the official committee’s publication listing and search-indexed letter text independently confirmed its date, recipient, request, and deadline. The link is retained as the primary source.
- No new qualifying general-purpose closed-frontier, open-heavyweight, diffusion, or multimodal model release was verified for the target day.

## Local artifacts and publication

- **Wiki briefing:** `/home/rich/wiki/ai-research/concepts/ai-trends/daily-ai-intelligence-blog-2026-11-28.md`.
- **Audit:** this file.
- **Indexes and recurring hub:** `/home/rich/wiki/ai-research/index.md`, `/home/rich/wiki/ai-research/wiki-topic-index.md`, `/home/rich/wiki/ai-research/wiki-topic-index-github.md`, and `/home/rich/wiki/ai-research/concepts/ai-trends/daily-variants-rollup.md`.
- **Logseq mirrors:** the dated briefing, this audit, the three indexes, family hub, and `log.md` are the seven-file sync manifest. Both existing roots (`/home/rich/wiki/ai-research/logseq-brain/pages/ai-research` and `/home/rich/logseq-brain/pages/ai-research`) contain byte-identical copies; the final post-publication resync passed SHA-256 parity for all 14 copies.
- **GitHub:** no commit or push. Sync remains blocked pending Rich’s review and explicit approval; `wiki_git_push.sh` was not invoked.
- **Lumistorm:** created post **#263** at https://lumistorm.net/daily-ai-intelligence-2026-11-28/ with stable slug `daily-ai-intelligence-2026-11-28`, status `publish`, date November 28, 2026, and existing `Daily AI Briefing` category ID **5**. Auth, category, and absent-slug preflight passed. REST read-back returned one matching published record with category 5 and the expected source links. The cache-busted live URL returned HTTP 200 with the expected title/date/source links and no raw wiki syntax. `/blog/` returned HTTP 200 and lists Nov 28 first among the daily briefing posts in descending date order (there is no Nov 27 public post).

## Remaining limitations

1. Direct Brave search was unavailable; generic web-search fallback is not equivalent and does not support a completeness claim.
2. The exact-window arXiv request timed out, the scout is stale beyond Nov 25, and page-level review is incomplete.
3. The College Board investigation remains ongoing; its AI-tool attribution is preliminary and the exposed-data scope is not fully known.
4. The reported Ollama copy of one malicious GGUF remained unverified.
5. The Parliament PDF endpoint challenged direct HTTP access, although its publication listing and letter contents were confirmed via search.
