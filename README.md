# AI Research Wiki

This repository is the working wiki for AI research curation, article summaries, paper notes, concepts, and navigation pages.

## Start here

- [Wiki Landing Page](wiki-landing-page.md) — high-level entry point
- [Wiki Topic Index](wiki-topic-index.md) — curated topic navigation
- [Index](index.md) — broader catalog / archive entry point
- [Wiki Usage Cheat Sheet](concepts/knowledge-management/wiki-usage-cheat-sheet.md) — compact workflow guide
- [SCHEMA](SCHEMA.md) — page-type and structure conventions

## Where to edit

- **Local wiki**: author and revise content here
- **GitHub wiki**: published remote copy
- **Local Logseq brain**: curated graph/backlink mirror for browsing and retrieval
- **SMB mirror**: backup copy
- **PRISM Logseq mirror**: fast access mirror only

## Page types

- `concepts/` — durable explanations, hubs, and framework notes
- `entities/article/` — current source-specific article takeaways with visible source links
- `articles/` — legacy article-summary/archive pages; keep only when no `entities/article/` equivalent exists
- `papers/` — paper notes and analyses
- `summaries/` or `*_summary.md` — derived summary pages
- `comparisons/` — side-by-side comparisons
- `tutorials/` — step-by-step guides
- `raw/` — immutable source captures
- navigation pages — `index.md`, `wiki-landing-page.md`, `wiki-topic-index.md`

## Conventions

- Keep **visible clickable source links** in rendered pages when the content comes from an external article or paper.
- Use `Summary:` titles/H1s for derived summary pages when needed.
- Prefer the original source over mirrors when the source is known.
- Do not mirror raw article/paper bodies into Logseq unless they add distinct retrieval value beyond the summary page.
- Avoid turning the raw query dump back into uncurated lists; use the navigation pages instead.

## Sync flow

1. Write in the local wiki.
2. Sync to the Logseq brain for graph use.
3. Sync to the SMB mirror for backup.
4. Keep the PRISM graph pointed at `file://PRISM/logseq-brain` only.

## Curation dashboard

The local review dashboard lets Rich review paper summaries and record `Keep`, `Reject`, or `Skip` decisions. Decisions are stored locally in `.curation/review.sqlite3` and are intentionally not committed to the wiki.

```bash
./run_curation_dashboard.sh
# open http://127.0.0.1:8765
```

After at least five reviewed decisions, the learned profile ranks the pending review queue so the most relevant candidates appear first. Papers that pass the explicit AI-interest gate and score at least `0.85` are automatically promoted to the canonical wiki and Logseq mirror, so important papers are not delayed when the queue is unattended. The threshold is configured in `curation_config.yaml`. Lower-scoring papers remain under `pending/papers` for manual Keep/Reject/Skip review. Automatically kept and manually kept papers are both recorded as `keep` decisions and are eligible for later briefings. Rejecting a paper permanently deletes its staged or curated summary and Logseq mirror after confirmation; raw source captures are retained for provenance.

## Useful links

- [AI Research Wiki — Topic Index](wiki-topic-index.md)
- [AI Research Wiki — Landing Page](wiki-landing-page.md)
- [AI Research Wiki — Index](index.md)
- [Knowledge management operating model](concepts/knowledge-management/logseq-brain-wiki-operating-model.md)

## License

The [MITNC-1.0 (MIT + NO CLAUDE)](LICENSE) license (`LicenseRef-MITNC-1.0`) applies only to original copyrightable material that flybfree owns or has authority to license. Third-party material, public-domain material, existing third-party license terms, attribution notices, and previously granted rights remain unaffected.

Raw source captures, third-party articles and papers, quoted excerpts, and external materials retain their original rights and terms.
