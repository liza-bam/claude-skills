---
name: product-audit
description: Collects what already exists in a product (site, app or client materials): map of pages, all text word for word in every language, forms, embedded services, broken links, analytics and the client brief.
---

# Product audit

Step 1 of most recipes in `ux-process`; usable on its own. Follow the shared rules in `ux-process`. Starts the project if there isn't one (see `ux-process`).

**In:** a URL, an app, or the client's materials. **Out:** findings added to the brief, the content table (Claude Sheets), the site map (from `site-map`).

## Steps

1. **Every page.** Collect pages from the menu, header and footer, every link on every page, and `sitemap.xml`. Mark pages that are live but linked from nowhere, and every broken link. Check outside entry points too (booking pages, social bios) before calling a page unlinked.
2. **Every language.** Look for a language picker and `link[hreflang]` (for example English at `/`, Ukrainian at `/uk`). Collect each language version; note blocks that are not translated.
3. **All text, word for word.** Use the built-in browser, not a summarising fetch: a fetch summary can miss content a script renders. Take two passes per page:
   - the live page's text after scripts have run (role lists, calendars, form options);
   - the page's HTML parsed with DOMParser, to catch hidden content (pop-ups with bios, tabs, accordions).
   Strip only scripts, styles and repeated header and footer.
4. **Forms and services.** Every form field and option as written; every embedded service (booking, payments, newsletter) and where it lives; what is broken or a placeholder (for example a newsletter form showing a site builder's placeholder).
5. **Facts and gaps.** Prices, schedules, sizes, languages, legal status, contacts, address, partners. Write what is missing as questions for the client (tax ID, amounts, spots, times, team roles).
6. **Analytics and requirements.** Ask Sandy for analytics (device split, entry pages, top pages). Write the client's requirements in their own words.

## Write

- **Content table** in Claude Sheets with the columns in `ux-process`. Fill Key, Page and block, Full text, Source URL, Language and Status now; the short versions come later in `content-table`. One row per block per language.
- **The brief** (made by `start-design-project`): add what the audit found (facts, gaps as questions, analytics, links to every file) to its sections; never start a second brief.
- **Site map:** run `site-map` on the inventory from steps 1–4; it draws with `diagram-maker`. For an app or materials without pages, map the screens or sections the same way.

End with what was collected, the questions for the client, and the next step from the recipe.

## Checks before handing over

Run with the shared checks in `ux-process`:
- Every page from the menu, footer, `sitemap.xml` and every link is in the inventory; the count is stated.
- Every language version is collected; untranslated blocks are marked.
- Script-rendered content and pop-ups are captured: the live page and the parsed HTML were both read.
- Each fact is noted with the page it appears on; inconsistent facts are listed as findings.
- The content table has one row per block per language, and each Full text matches the page exactly.

## Lessons

- 2026-12-02 · nonprofit site · A fetch summary said a page listed no volunteer roles; the live page had eight. *Script-rendered content needs the live page.*
- 2026-12-02 · nonprofit site · Group leaders' bios lived only in pop-ups. *Parse the HTML for hidden blocks too.*
- 2026-12-02 · nonprofit site · One region served was named on one page only. *Note where each fact appears; inconsistent facts are findings.*

## Changelog

- 2026-12-02 · First version, written while redesigning a nonprofit support site.
- 2026-12-02 · Checks before handing over, run by a separate reviewer.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Changelog moved into the skill as its last section, from CHANGELOG.md · tight-ship rule 2: every skill has a Changelog as its last section.
