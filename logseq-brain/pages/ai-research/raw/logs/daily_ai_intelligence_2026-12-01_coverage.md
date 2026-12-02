# Daily AI Intelligence Coverage Audit — 2026-12-01

**Run:** canonical midnight final, 2026-12-02 00:00 CST  
**Target:** Tuesday, 2026-12-01, America/Chicago  
**Canonical wiki page:** `concepts/ai-trends/daily-ai-intelligence-blog-2026-12-01.md`  
**Repository:** `/home/rich/wiki/ai-research`

## Intake and source verification

- The existing December 1 page was an 18:00 CST interim. No December 1 raw article captures were present in the local article-capture directory. The final edition retains the interim’s primary-source checks and adds date-verified source discovery for Baidu Unlimited-SVG, the December 1 TaoMate-F1 checkpoint, Mistral’s Voxtral Transcribe 3 technical note, New Mexico’s xAI complaint, the congressional Google-school-AI request, Google Ask Family Link, and the Google school-products lawsuit report.
- Direct Brave search was unavailable in this run. Date-focused fallback searches were used and are not represented as Brave. Primary-source checks included Amazon/AWS, OpenAI, NVIDIA, Google DeepMind, Mistral, Baidu’s official model repository, Hugging Face model cards, New Mexico DOJ, and congressional releases. The Neuron feed check from the interim remains in scope; its Dec 1 item was timestamped on Nov 30 CST and was not counted as a Dec 1 event. No DDGS/DuckDuckGo search was used.
- Model/date verification: Amazon Ergo is a Dec 1 open-weight release under Amazon’s custom license. NVIDIA’s Dec 1 announcement includes future Nemotron releases; Nemotron 4 Super is planned for early 2027 and Nemotron 3.5 Decision for mid-December, not available Dec 1. Alpamayo 2 Edge weights are dated Nov 10 and are not a Dec 1 release. Baidu Unlimited-SVG’s official Hugging Face card lists MIT and `custom_code`; its instructions require `trust_remote_code=True`. TaoLiveAIGC’s official model card records Dec 1 latest Taomate-F1 adapter weights, based on MiniMax H3 and distributed under the MiniMax H3 Community License. Mistral’s Dec 1 Voxtral Transcribe 3 page is treated as a technical/product update, not an open-weight release; the Voxtral 3 family announcement predates the target day.
- No qualifying new closed-frontier general-purpose model release was verified for Dec 1. OpenAI’s AWS partnership adds distribution for previously released gated cyber models, not a new model.

## Research discovery and curation

- Exact-window arXiv API request returned HTTP 429. The prior interim’s HTML fallback screened 996 category entries, deduplicated to 796 submission IDs, and yielded 330 titles for possible AI relevance. Candidate abstracts/pages were not all reviewed; discovery remains incomplete and no exhaustive-paper claim is made.
- Read-only SQLite query: **946** rows with `decision='keep'`; stable identity/path reconciliation yields **942** normalized identities. The Dec 1 CST query returns **8** confirmed approvals. Approval timestamps were converted from stored UTC to America/Chicago before day assignment.
- The eight target-day canonical summaries all exist under `concepts/papers/`, have visible original arXiv URLs, and have unique summary stems. Their public raw GitHub targets each returned HTTP 200 and each page contained an arXiv URL: **8 selected papers / 8 summary links / 8 original-paper links**.
- An initial stable-filename comparison surfaced two apparent older carries. Canonical arXiv-ID lookup confirmed both were already covered in earlier daily briefings: `2610.18159v1` (Claim Framing as a Driver of LLM Sycophancy) and `2611.09736v1` (Safety Is Π₁, Provability Is Σ₁). Therefore **0 uncovered carry-forwards** are included.
- Three legacy paths among the complete global keep store remain unresolved; one additional duplicate stable identity accounts for the row/identity difference. These global path issues do not affect the eight resolved Dec 1 approvals. Page-level review and paper discovery remain incomplete.

## Publication checks

- Repository existed at startup. Worktree was clean before edits at local HEAD `bb191ef133d024c490726ca6e9cb57a3d3aeffde`; no commit or push is authorized. GitHub synchronization remains pending Rich’s review and explicit approval.
- WordPress read-only preflight passed: `/users/me?context=edit` returned HTTP 200; the exact existing `Daily AI Briefing` category is ID 5; querying slug `daily-ai-intelligence-2026-12-01` with `status=any` returned no existing post. Credentials were loaded securely and not printed. Public write/read-back/live-page checks are recorded after publication below.
- Logseq mirrors and byte/hash comparisons are recorded after synchronization below.

## Final artifact verification

- **Wiki:** `/home/rich/wiki/ai-research/concepts/ai-trends/daily-ai-intelligence-blog-2026-12-01.md` exists as the canonical local full-day page.
- **Logseq:** 7 scoped files synchronized to `/home/rich/logseq-brain/pages/ai-research` and `/home/rich/wiki/ai-research/logseq-brain/pages/ai-research`; all 14 source-to-mirror SHA-256 comparisons passed. The final dated briefing hash is `754ef62a4b5f8e8a83cb88c846b6fec5bf56c17b825e82afcffeaabfafe83beb`.
- **GitHub:** no commit or push. Sync is blocked pending Rich’s review and explicit approval; the remote dated page may still represent the earlier interim.
- **WordPress/Lumistorm:** created post **#264**, slug `daily-ai-intelligence-2026-12-01`, published in the existing `Daily AI Briefing` category ID 5 at https://lumistorm.net/daily-ai-intelligence-2026-12-01/. Authenticated read-back confirmed status, slug, category, title, body and 8 unique paper-summary/8 original-arXiv links. Cache-busted live URL returned HTTP 200, showed the date and links, and contained no raw wiki or Markdown syntax. `/blog/` returned HTTP 200 and listed the new post before older editions.
- **Remaining issue:** direct Brave search and the arXiv API remained unavailable/rate-limited; paper discovery and page-level review are incomplete. Three legacy keep paths outside the resolved Dec 1 set remain unresolved.
