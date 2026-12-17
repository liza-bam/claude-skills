---
name: site-map
description: "Draws a site map with diagram-maker: every page of a current site (crawled to the last level) or of a planned one, what is on each page, where every button leads, outside services, unlinked pages and broken links."
---

# Site map

A step in `ux-process`, called by `product-audit` (the current site), and, for the planned site, made together with `process-flows` after the to-be `service-blueprint`; usable on its own ("draw me a site map of example.org"). Follow the shared rules in `ux-process`. The drawing itself is done by `diagram-maker`: load it, use its style chosen for this project (saved in the brief), and follow its rules. This skill decides what goes on the map. Starts the project if there isn't one (see `ux-process`).

**In:** a URL (current site), or, for the planned site, the navigation proposal, the task priorities (what each page holds, in order) and the to-be blueprints (where people come in, what they meet on the site). **Out:** the map from `diagram-maker`: the live original on the project's canvas and a PDF in the Drive folder, both linked in the brief.

## 1. Inventory: crawl the whole site, every level

In the built-in browser, before drawing anything:

- Every page from the menu, header and footer, every link on every page (follow them all, not one level), and `sitemap.xml`.
- What each page holds, in page order: headings, buttons and text links with their exact labels and where they lead, forms with their fields, embedded calendars and booking, filters, pop-ups and hidden sections (parse the HTML, not only what shows).
- Every outside service the site sends people to or shows inside its pages (booking, payments, calendars, social), and the pages on those services that link back to the site.
- Every language version.
- Pages that are live but that no link on the site leads to. Before calling one unlinked, check the outside entry points too (booking pages, social bios). Say it plainly: "live, but no link on the site leads to it".
- Broken links: the button, the page it sits on, and the address it leads to.
- Crawl from inside the built-in browser: the workspace can't reach outside sites. One script on the open page loads each address and lists its links.
- Run short checks and say what each one found as you go; never one long silent run.

A planned site starts from the user tasks: every Main task gets a place on the map, and no page exists that no task asks for. The inventory is the page list from the navigation proposal, what each page holds in the order task priorities sets, and the entry points from the to-be blueprints. Make it with the process flows: the map says where things are, the flows how each main task moves through them (information architecture and interaction design, one plane: Jesse James Garrett, *The Elements of User Experience*).

## 2. What the map shows

- **Home on top, the menu below it as a tree** of lines: a page and the pages in its menu.
- **One card per page:** its picture, its name, its address. Under it, what is on the page in page order, one row each:
  - heading;
  - button (as a button) and text link, each with where it leads: the page name, or the outside address marked as another site;
  - embedded calendar or booking, with the service's logo;
  - form, with its fields in one line;
  - a short note where needed ("6 team profiles, each in a pop-up"), as plain text: only real links are underlined.
- **What is on every page** (header, footer: contacts, socials, partners, newsletter, legal pages) once, in its own band, not repeated on every card.
- **Live, but not linked:** a separate lane with those pages, each with its address.
- **Broken:** the red cross on the button that leads nowhere, with the missing address.
- **Outside services with their real logos** (from the `simple-icons` npm package or the brand kit). When a logo can't be found, use the closest icon from the set and say which.
- **Forms, pop-ups and whatever opens in place** go on a second board beside the map: for each, where people open it from, what it holds (fields, sections) and where each button leads.
- **Legend:** every kind of row, line, mark and logo used, and nothing else.
- **Caption:** what is drawn, how many pages, the date it was checked, and for a planned map that it is a plan.

## 3. After drawing

Build the map on the project's canvas from the start, not as files first. Run `diagram-maker`'s checks and send the PDF. Then, in the reply, list what needs fixing (broken links, unlinked copies and drafts, placeholder pages) and what was substituted. Add the findings to the brief.

When Sandy points out a wrong fact on the map, check it and correct it without asking first.

## Checks before handing over

Run with the shared checks in `ux-process`:
- Every page of the inventory is on the map, no more and no fewer.
- Every button's destination was checked by following it; each broken link was checked twice.
- Every page called "live, but not linked" was checked against the outside entry points.
- Every logo is real; every substitute is named in the reply.
- The legend lists every mark used on the map, and nothing else.

## Lessons

- 2026-12-02 · nonprofit site · The first map read each page's own links one level deep and missed pages. *Crawl the whole site, every level, sitemap.xml, hidden sections, pop-ups and the outside pages that link back.*
- 2026-12-02 · nonprofit site · "What do you mean not connected??" *Say "live, but no link on the site leads to it", and check outside entry points before saying it.*
- 2026-12-02 · nonprofit site · Asking before correcting a wrong fact wasted a round. *Correct it, then say what changed.*
- 2026-12-02 · nonprofit site · A booking service's logo couldn't be found; a stopwatch icon stood in. *Name every substitute in the reply.*
- 2026-12-02 · planned site · The planned map came out as boxes of section lists, not a site map. *A planned map takes the same form as the current one: home on top, the menu as a tree, one card per page with its rows, buttons and where they lead, outside services with logos, on the same canvas. Low fidelity means fewer details, never another form.*
- 2026-12-02 · planned site · Leader pages were made up and Who we are, the team and partners had no place. *Derive the planned map from the user tasks; check every Main task has a place before sending.*
- 2026-12-02 · planned site · Forms and pop-ups were missing from the map. *Map them on a second board.*
- 2026-12-04 · nonprofit site · Sandy stopped two long checks because nothing came back. *Short checks, reported as you go.*
- 2026-12-04 · nonprofit site · The map was made as files and the canvas link was needed later. *Build on the canvas from the start.*
- 2026-12-04 · nonprofit site · A note was drawn as a text link. *Underline only real links.*

## Changelog

- 2026-12-02 · First version, written while redesigning a nonprofit support site.
- 2026-12-02 · Checks before handing over, run by a separate reviewer.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Crawl from the built-in browser; short checks reported as you go; canvas from the start; only real links underlined · Lessons from the nonprofit site map.
- 2026-12-04 · Changelog moved into the skill as its last section · tight-ship rule 2: every skill has a Changelog as its last section.
