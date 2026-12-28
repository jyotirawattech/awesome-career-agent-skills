---
name: aeo-geo-citation-auditor
description: Audit a web page for answer engine and generative engine visibility. Checks whether the page clearly answers target questions, whether claims are specific, sourced, and dated, whether entities are consistent, and whether crawlers can access and parse the content, then lists prioritized fixes without inventing citations or statistics.
category: builder-growth
tags: [aeo, geo, seo, ai-search, citations, content-audit]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# AEO / GEO Citation Auditor

Answer engines and AI assistants tend to cite pages that answer a question directly, state facts clearly, show who wrote them and when, and can be crawled and parsed. This skill audits a page against those properties and produces prioritized fixes. It improves clarity and trustworthiness; it does not guarantee citations, and it never invents sources or numbers.

## When to use

- A product or content page gets little visibility in AI answers or search.
- Before publishing guides, comparison pages, or documentation.
- Reviewing whether structured data and crawl settings support discovery.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `url` | string | yes | Page to audit. |
| `page_content` | string | yes | Extracted text or HTML of the page. |
| `target_questions` | list | yes | Questions the page should answer. |
| `robots_txt` | string | no | Site robots.txt content. |
| `sitemap_entry` | string | no | Whether the URL is in the sitemap and its lastmod. |
| `structured_data` | string | no | JSON-LD blocks from the page. |
| `rendered_html` | string | no | HTML after JavaScript rendering, if content is client-rendered. |
| `search_console_data` | object | no | Queries, impressions, clicks if available. |

## Audit dimensions

| Dimension | What to check |
|---|---|
| Direct answers | Does the page answer each target question in a clear sentence or short section near a matching heading? |
| Question-shaped structure | Headings that match how people ask; FAQ sections where appropriate. |
| Specificity | Concrete facts, steps, definitions, and comparisons instead of vague marketing language. |
| Evidence and sourcing | Claims that need support link to primary sources; data has dates. |
| Freshness | Visible updated date; content consistent with current product state. |
| Entity clarity | Product name, maker, and category stated consistently; consistent naming across pages. |
| Authorship and trust | Author or organization identified; about/contact pages reachable. |
| Crawl access | robots.txt allows relevant crawlers; page is indexable (no unintended `noindex`); canonical is correct. |
| Renderability | Main content present in HTML or reliably rendered; not hidden behind interactions only. |
| Structured data | Valid JSON-LD matching visible content (e.g. Article, FAQPage, Organization, SoftwareApplication). |
| Internal linking | Page linked from relevant pages; descriptive anchor text. |

## Workflow

1. **Map questions to content.** For each target question, find the passage that answers it. Mark `answered`, `partially`, `missing`.
2. **Check directness.** Is the answer in the first sentences of the relevant section, or buried?
3. **Review claims.** List claims that need evidence (numbers, comparisons, "best", "fastest"). Mark whether each has a source and date.
4. **Check freshness and entity consistency.**
5. **Check technical access.** robots.txt, meta robots, canonical, sitemap, rendering.
6. **Validate structured data** against visible content. Flag markup that describes content not on the page.
7. **Prioritize fixes** by impact and effort: missing answers first, then evidence, then technical access, then structured data and polish.
8. **Draft suggested passages** for missing answers using only facts provided or present on the site. Mark any fact that needs confirmation.

## Outputs

```json
{
  "url": "",
  "question_coverage": [{"question": "", "status": "answered | partially | missing", "passage": "", "suggested_fix": ""}],
  "claims_needing_evidence": [{"claim": "", "has_source": false, "dated": false}],
  "freshness": {"updated_date_visible": false, "notes": ""},
  "entity_consistency": {"status": "ok | issues", "notes": ""},
  "technical": {"robots": "ok | blocked | unknown", "indexable": "yes | no | unknown", "canonical": "", "rendered_content": "ok | issue | unknown"},
  "structured_data": [{"type": "", "valid": true, "matches_visible_content": true}],
  "fixes_prioritized": [{"fix": "", "impact": "high | medium | low", "effort": "low | medium | high"}],
  "draft_passages": [{"question": "", "draft": "", "facts_to_confirm": []}],
  "limitations": ["Citation behavior varies by engine and changes over time; this audit checks page quality and access, not guaranteed outcomes."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Guaranteed citations | "This will get you cited by ChatGPT" | State limitations. |
| Invented sources | Adds citations that do not exist | Only reference real sources; mark missing. |
| Invented statistics | Adds numbers to sound authoritative | Use only provided or sourced data. |
| Markup mismatch | Recommends FAQ schema for hidden or absent content | Structured data must match visible content. |
| Ignoring rendering | Audits raw HTML of client-rendered page | Compare with rendered HTML or mark unknown. |
| Keyword stuffing | Repeats question phrases unnaturally | Write clear answers for readers. |

## Verification checklist

- [ ] Every target question has a coverage status.
- [ ] Claims needing evidence are listed.
- [ ] Technical access checks are reported or marked unknown.
- [ ] Structured data is checked against visible content.
- [ ] Fixes are prioritized by impact and effort.
- [ ] Draft passages use only known facts and flag facts to confirm.
- [ ] No guarantee of citation is made.

## Anti-patterns

- Writing long introductions before answering the question.
- Hiding key information in images.
- Publishing comparison pages without dates.
- Blocking crawlers unintentionally in robots.txt.
