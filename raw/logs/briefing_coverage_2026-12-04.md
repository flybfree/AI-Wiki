# Briefing coverage audit — 2026-12-04 (18:00 CST interim)

- **Coverage window:** Friday, December 4, 2026, 00:00–18:00 CST (America/Chicago).
- **Canonical briefing:** `concepts/ai-trends/daily-ai-intelligence-blog-2026-12-04.md`.
- **Edition state:** interim; the canonical full-day archive currently ends on Dec 2. The Dec 3 interim run did not finish, so significant Dec 3 model releases found in this sweep are labeled as carry-forward context, not Dec 4 launches.
- **Scope:** AI models/research, product deployment, agents, safety/security, and materially AI-related governance. Generic business coverage and unrelated roundup items were excluded.

## Corpus, discovery, and classification

- `raw/articles/` contained **0 Dec 4 captures**. This is an external-source interim synthesis, not a claim that the local collection was complete.
- Direct Brave REST discovery was available and returned HTTP 200 for **25 targeted queries** covering major AI labs/vendors, model releases/updates, incidents, governance, and research. Google Research and OpenAI RSS feeds were checked. The Neuron Atom feed returned **10 entries**; its Dec 4 issue was reviewed and no future-dated issue was used. The AI Universe Explorer aggregator page was also checked; it reused an older Anthropic India-office story, which Anthropic’s own newsroom dates to February, so that item was excluded as stale.
- Retained claims were checked against primary material where available: Google Research and the linked arXiv paper; MiniMax’s M4 post; the Hugging Face Qwen4 launch and model card; Google’s MedGemma 2 post; Mistral’s Crashtral post; OpenAI’s alignment and California-government posts; Senator Schiff’s MONITOR Act announcement; ClientEarth’s complaint page; and the Bloomberg report on proposed chip restrictions. The Neuron was used as a cross-source digest, not as a substitute for first-party model details.
- **Include:** Google commitment tuning; MiniMax M4 with hosted-versus-promised-weight status; Qwen4’s confirmed public Apache-2.0 weights; MedGemma 2 and Crashtral with dates and availability caveats; OpenAI’s California agreement; the MONITOR Act proposal and ClientEarth’s complaint with status/uncertainty; Bloomberg’s reported legislative movement with its not-yet-enacted status; OpenAI’s Dec 3 alignment-measurement context.
- **Defer:** Bloomberg/The Neuron reporting that DeepSeek may change its open-release policy. No first-party confirmation was verified; it appears only as a clearly labeled watch item.
- **Exclude:** unrelated business/financing claims and unsupported secondary roundup items that were not necessary to explain the verified AI developments.
- No Dec 4 raw captures were created by this synthesis. Duplicate source coverage was clustered by event: Qwen4, M4, Crashtral, and chip controls each retain a canonical primary/reporting link rather than repeated feed bullets.

## Release-date and model-status checks

- MiniMax’s M4 article carries a `2026-12-04T12:00:00Z` publication timestamp (06:00 CST). The company’s initial M4 social announcement timestamp converts to Dec 3 09:15 CST. M4 is available through MiniMax’s API/products; the official article says weights will follow internal and third-party safety evaluations. Public weights and a license were not verified; it is not counted as currently open-weight.
- Hugging Face’s Qwen4 blog post is timestamped `2026-12-04T00:00:00Z` (Dec 3 18:00 CST); Qwen’s launch post timestamp converts to Dec 3 20:06 CST. The public model API identifies `Qwen/Qwen4-35B-A3B` as ungated with Apache-2.0 metadata. The model card lists a 1,048,576-token context and describes 35B main parameters / about 3B active plus additional n-gram/MTP components. It is labeled as a Dec 3 CST release/carry-forward, not a Dec 4 launch.
- Google’s MedGemma 2 page is dated Dec 3. Mistral’s Crashtral announcement is documented in the Dec 4 Neuron digest and Mistral’s official release page; Mistral says weights are planned for January 2027, so it remains preview-only in this pass.
- Google’s commitment-tuning blog is dated Dec 4 and links arXiv:2604.25907. The linked paper is not newly posted Dec 4 and is not treated as a daily curation Keep.
- No new closed general-purpose frontier flagship was verified for the Dec 4 CST window. No diffusion-language-model launch was independently confirmed in this pass.

## Research discovery and paper curation

- Read-only query of `/home/rich/wiki/ai-research/.curation/review.sqlite3` returned **946** rows with `decision='keep'`. Stored timestamps were converted to America/Chicago. **Confirmed Dec 4 CST Keep approvals: 0.** The Dec 2 canonical final already covered the previously uncovered older approved paper; no new approved carry-forward was identified for this interim.
- The exact arXiv API window query (`submittedDate:[202612040000 TO 202612042359]`) returned **0 records**. A wider category query returned HTTP 200 but its newest returned entry was `2026-12-03T18:59:57Z`, before the Dec 4 CST window. This is stale/incomplete recency coverage, not proof that no Dec 4 papers exist.
- No uncurated candidate paper was promoted, linked as an accepted paper, or counted as a Keep. Page-level review of older pending summaries was not performed in this interim run.

## Wiki and Logseq artifacts

- Created the dated interim briefing and this audit. The LLM Release Tracker, Open-Source Models State of the Art, model hub, daily-family rollup, wiki index, and audit log are updated to reflect the verified model statuses.
- Mirrored the seven changed public Markdown artifacts (briefing, index, log, family rollup, release tracker, open-model snapshot, and LLM hub) to both existing Logseq roots. All 14 source-to-mirror SHA-256 comparisons passed, and each mirror contained the expected dated briefing and model pages.
- No Lumistorm post was created: this is an interim edition and the scheduled canonical close is separate.
- GitHub push is required by the current run instruction after all local wiki writes and mirror checks; report only the verified script result.

## Limits

1. No same-day local raw-article captures; this interim relies on direct Brave discovery, feed checks, and source-page verification.
2. The exact-date arXiv API query returned zero; the broader result set stops before the local target window.
3. The Dec 3 interim did not finish. Late Dec 3 releases are included as explicitly dated catch-up context, not reassigned to Dec 4.
4. DeepSeek’s possible open-release policy change remains unverified by a direct company statement.
