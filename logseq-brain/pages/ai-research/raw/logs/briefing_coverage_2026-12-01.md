# Briefing coverage audit — 2026-12-01 (18:00 CST interim)

- **Coverage window:** Tuesday, December 1, 2026, 00:00–18:00 CST (America/Chicago).
- **Canonical briefing:** `concepts/ai-trends/daily-ai-intelligence-blog-2026-12-01.md`.
- **Scope:** AI models, research, agent deployment, security, safety, and materially AI-related products. Generic AWS infrastructure and unrelated technology coverage were excluded unless directly tied to AI deployment.
- **Edition state:** interim through 18:00 CST; the local day was still in progress.

## Corpus and source verification

- The local article and summary intake trees contained no `2026-12-01` raw captures at the start of this run. Coverage therefore used a date-focused external search sweep, first-party company/newsroom pages, identifiable reporting, and the local curation database.
- The required direct Brave search could not be run: `BRAVE_SEARCH_API_KEY` was not present. General search results came from mixed keyless providers (`firecrawl`, `exa`, `parallel`, and `keenable`) and are recorded only as fallback discovery, not as Brave results. Company claims retained in the brief were checked against first-party OpenAI, AWS/Amazon, NVIDIA, and Google DeepMind pages. Gray Swan results are attributed to Gray Swan and TechCrunch rather than presented as independently replicated facts.
- First-party coverage included OpenAI’s AWS re:Invent announcement; AWS’s agent/control overview, Greenlight preview and Project C2 pages; Amazon’s Ergo release and Bedrock model card; NVIDIA’s open-model and Model Risk Bench announcements plus Hugging Face model cards; and Google DeepMind’s CellGemma release, research preprint and model card. The release dates and status labels were retained: Ergo launched; Greenlight is in preview; NVIDIA announced CodonFM 5B as newly available and staged other models for later dates; NVIDIA’s release also re-highlighted Alpamayo 2 Edge, but its Hugging Face card dates that checkpoint to November 10, so it is not counted as a Dec 1 model launch; OpenAI’s cyber-model update expands Bedrock availability rather than introducing a new model.
- Cross-source reporting included TechCrunch’s account of Gray Swan’s Frontier Hazard Tracker and initial reward-hacking/prompt-injection figures, plus GeekWire’s account of the OpenAI/AWS partnership. Reward-hacking and prompt-injection rates were kept separate because they are different evaluations. Single-provider benchmark rates were not converted into a universal model-safety ranking.
- The Neuron Atom feed was retrieved from its advertised `https://www.theneuron.ai/digest/feed/` endpoint and contained 10 entries. The latest entry is titled for Tuesday, December 1 but its timestamp is `2026-12-01T03:48:16Z`, or November 30 21:48 CST. Its page summarizes Nov 30 items and was not treated as evidence for Dec 1 events. No future-dated feed entries were used.

## Paper curation and discovery

- Read-only query of `.curation/review.sqlite3` enumerated **946 rows** with `decision='keep'`. Timestamps were converted to America/Chicago before bucketing. **8 Keep decisions** fall on December 1 CST; all eight have unique canonical summaries in `concepts/papers/` and corresponding raw arXiv records.
- The eight selected papers were published November 25–28, but approved locally on December 1. Their approval date determines inclusion. All eight canonical summaries now expose visible versioned original-paper links:
  - `2611.35203v1` — Advising or Convincing? Language Models Covertly Steer Advice Toward Their Own Opinions.
  - `2611.35539v1` — Functional Selves and AI Welfare: Multiple Realization, Content Similarity, and Moral Considerability.
  - `2611.36377v1` — Harness Tax for GUI Agents.
  - `2611.36559v1` — Reinforcement Building: Toward Self-Improving Harnesses for Defensive Software Security Agents.
  - `2611.37162v1` — CoPlay: Learning When to Speak and What to Say as Game Companions.
  - `2611.37352v1` — Towards Human-Like Interaction: A Structured Psychological Computation Framework for Persistent Personality, Dynamic Affect, and Experiential Learning.
  - `2611.38407v1` — The Conscience Fallacy: How AI Safety Builds the Agent It Fears.
  - `2611.38450v1` — For Research Purpose Only — Jailbreaking Large Language Models with Jailbreaking Research.
- Six exact-window arXiv API category/topic requests returned HTTP 429. As a first-party HTML fallback, the `new submissions` sections were retrieved from 11 arXiv category pages (`cs.AI`, `cs.CL`, `cs.LG`, `cs.CV`, `cs.CR`, `stat.ML`, `cs.SE`, `cs.HC`, `cs.RO`, `eess.AS`, `cs.NE`). This yielded **996 category entries** and **796 unique submission IDs after cross-list deduplication**. A broad title-keyword screen found **330 possible AI-relevant titles**; it is a discovery filter, not a relevance decision. Abstract/page-level review is incomplete. No uncurated candidate was included as a kept paper.
- Same-day preprint discovery and page-level review remain incomplete; the arXiv API failure and the HTML fallback are disclosed rather than used to infer that no other relevant papers exist.

## Local artifacts and synchronization

- Updated the Dec 1 18:00 CST interim briefing, this coverage audit, the local and GitHub-facing topic indexes, and the wiki landing page.
- Added the original arXiv URL to each of the eight approved paper summaries.
- Updated the release tracker and open-model snapshot, root/topic indexes, daily-family rollup, and work log to reflect the new edition and model releases.
- The scoped 18-file manifest was copied to both `/home/rich/wiki/ai-research/logseq-brain/pages/ai-research` and `/home/rich/logseq-brain/pages/ai-research`. All **36 source-to-mirror SHA-256/byte comparisons** passed.

## Publication and push verification

- GitHub: `bash /home/rich/.hermes/scripts/wiki_git_push.sh` ran from `/home/rich/wiki/ai-research` and exited 0 on its first pass, committing **36 files** as `e5b72433dd946a25f57ef7a9ec4262f95450e987` and pushing `master` to `origin`. `git ls-remote` returned the same remote SHA; the recursive GitHub tree returned HTTP 200 without truncation and contained the new briefing, audit, model trackers and indexes; the briefing, audit and all eight canonical paper-summary raw URLs returned HTTP 200. This audit/log verification follow-up is being pushed separately; final follow-up push status is reported in the job result.
- Lumistorm: no WordPress write was part of this wiki-update run. This interim file is the canonical local briefing; no live post or same-day publication is claimed.

## Limits

1. The Brave-backed sweep was unavailable; keyless web-search fallback is not equivalent provenance.
2. The arXiv API was rate-limited; the HTML category fallback is broad but does not replace abstract review or page-level curation.
3. The edition stops at 18:00 CST. Later Dec 1 events, decisions, or updates are outside this interim window.
