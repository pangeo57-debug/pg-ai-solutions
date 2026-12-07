---
name: seo
description: On-page and technical SEO for this static bilingual site (EN root, EL in /el/). Use when writing or changing page titles, meta descriptions, headings, links, structured data, sitemap, hreflang or copy meant to rank, or when asked to "do SEO", audit SEO or fix meta tags.
---

# SEO for PG AI Solutions

All page text lives in `scripts/build.py`. Never edit generated `.html` by hand. After any change run:

```sh
python3 scripts/build.py && python3 scripts/validate_seo.py
```

## Titles (`titles=` in T["en"] / T["el"])
- 30–60 characters, brand last: `Primary keyword, place | PG AI Solutions`.
- Unique per page and per language. Greek titles are written in Greek, not translated word for word.
- Lead with what people search: "Κατασκευή ιστοσελίδων Πάτρα", "SEO Πάτρα", "AI agents για επιχειρήσεις".

## Meta descriptions (`descs=`)
- 120–160 characters, one concrete promise and the place (Patras / Πάτρα).
- No em dashes (—). Use a colon, comma or full stop.

## Headings and copy
- One `h1` per page, containing the page's main keyword.
- Short paragraphs: one idea, at most two sentences. Cut adjectives before facts.
- Section `h2`s describe the content, not slogans only.

## Links
- Descriptive anchor text ("Website services", not "Learn more").
- Internal links relative; external links `target="_blank" rel="noopener"`.
- Every page reachable from header and footer; breadcrumbs on inner pages.

## Technical (already handled by build.py, keep it working)
- `canonical`, `hreflang` en / el / x-default, Open Graph, Twitter card.
- JSON-LD graph: ProfessionalService, WebSite, WebPage, BreadcrumbList, Service, FAQPage, ItemList.
- `sitemap.xml` with alternates, `robots.txt` pointing to it.
- When the domain is bought: `scripts/set-domain.sh https://domain` and HTTPS only (Pages "Enforce HTTPS").

## Checklist before commit
1. `validate_seo.py` passes.
2. Title and description lengths in range (the validator reports them).
3. No `—` in visible copy or meta.
4. New services or projects also appear in JSON-LD (they do automatically when added to `svc_detail` / `PROJECTS`).
