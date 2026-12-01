# Briefing coverage audit — 2026-11-30 (interim)

- **Coverage window:** Monday, November 30, 2026, 00:00–18:00 CST (America/Chicago; 06:00–00:00 UTC, end exclusive). Interim only; later same-day events are not covered.
- **Canonical briefing:** `/home/rich/wiki/ai-research/concepts/ai-trends/daily-ai-intelligence-blog-2026-11-30.md`.
- **AI-only scope:** include AI research, models, deployment controls, safety, governance, and product announcements. Generic business/technology material is excluded unless it directly changes AI capabilities, access, safety, or governance.

## Corpus and discovery

- Scanned the daily index, root log, daily-family rollup, raw article/paper directories, current dated briefings, and available local summaries. No November 30 raw article captures or paper-summary candidates were present in the wiki at run time.
- Ran **45 direct Brave API queries** across major AI labs/vendors, model releases, safety/incident, governance/regulation, research, and product launches, then performed targeted source-follow-up searches. All returned HTTP 200. Query families covered OpenAI, Anthropic, Google/DeepMind, Meta, xAI, Qwen, Z.ai, Mistral, DeepSeek, Microsoft, NVIDIA, Cohere, Perplexity, Hugging Face, and AI21. Search snippets were treated as leads; included claims were checked against company pages, original reporting, or release pages.
- The Neuron Atom endpoint `https://www.theneuron.ai/digest/feed/` returned HTTP 200; its newest entry was dated Nov 27 UTC. The AI Universe Explorer aggregator page returned HTTP 200 but its page metadata lists a May 22, 2026 modification date. Neither supplied a reliable Nov 30 feed item; stale aggregators were not treated as evidence that nothing happened.
- Cross-source clusters retained: (1) Anthropic/OpenAI frontier pacing and control proposals; (2) Ai2 Olmicro and Mistral Clipstral research releases; (3) Google’s Search Services History control and Tencent Hy3D 3.6 product launch; (4) a human-checked historical-research example and Reuters’ correction that the AI-encryption scare had not produced a verified breach.
- **Date checks:** OpenAI and Google first-party pages are dated Nov 30. Anthropic’s Nov 30 essay and model-delay/waiting-period claims were checked against Reuters coverage, including Reuters’ CTV syndication. Mistral and Ai2 first-party posts are dated Nov 30. Tencent’s PR Newswire item reports Nov 30 08:26 UTC, converting to 02:26 CST. No later-than-18:00 CST story was included.
- **Classification:** include the four clusters above. Defer StepFun API/model-listing claims and the reported Sakana memory release because no qualifying same-day first-party announcement was confirmed before cutoff. Exclude uncorroborated capability rumors as claims of a successful cryptographic break; cite Reuters only to state that no breach was verified. Generic business and unrelated technology search results were excluded.

## Paper discovery and curation

- Read-only query of `.curation/review.sqlite3` found **0 keep decisions updated on Nov 30 CST**. No paper summary was promoted.
- Queried the arXiv API directly with seven broad categories (`cs.AI`, `cs.CL`, `cs.LG`, `cs.CY`, `cs.MA`, `stat.ML`, `cs.IR`) and five targeted topic searches (agents, large language models, AI safety, open-weight, multimodal models), bounded to the local coverage window. **All 12 requests returned HTTP 200 and zero exact-window records.** The broad category top results had newest submitted timestamps on Nov 27 UTC. This is a bounded search result, not proof that no relevant papers exist; rerun after the arXiv index advances.

## Verification, local artifacts, and sync

- **Briefing:** source links point to original company posts, original reporting, or release/model pages. OpenAI/Anthropic statements are distinguished from enacted policy; vendor benchmarks remain attributed. Clipstral is labeled an embedding model, Olmicro a small research suite, and Hy3D 3.6 a hosted product; no unsupported frontier/open-weight classification was added.
- **Model pages:** the living release tracker and open-model snapshot were updated with the Nov 30 artifacts and their distinct roles/openness. No frontier-generalist ranking changed.
- **Navigation:** updated `index.md`, both topic indexes, the wiki landing page, daily-variants rollup, and `log.md`.
- **Logseq:** after wiki edits, the changed dated briefing, coverage audit, indexes, rollup, model pages, and root log were mirrored to both `/home/rich/wiki/ai-research/logseq-brain/pages/ai-research` and `/home/rich/logseq-brain/pages/ai-research`; exact bytes/SHA-256 are to be verified during the scoped sync step.
- **GitHub:** the dated briefing was committed and pushed once before follow-up wiki updates. That push was verified: local and origin/master both resolved to `419328fe838d40b0f8744e3f23cf7d138ee45020`, and the raw briefing URL returned HTTP 200. Follow-up wiki changes require a second push and remote read-back before this audit is final.
- **External publishing:** no email or public/Lumistorm post was created by this wiki-update run.

## Remaining limitations

1. The coverage stops at 18:00 CST; later Nov 30 reporting is not included.
2. The Neuron feed is stale after Nov 27 and the AI Universe Explorer page’s metadata is stale after May 22; direct Brave and primary-source searches supplied the current-day coverage.
3. Exact-window arXiv requests returned no records, while the newest broad-category results observed were Nov 27 UTC; check again after index refresh.
4. Mistral/Ai2 benchmark and evaluation claims are publisher-reported. Tencent’s release notice does not establish public weights or an open license.
