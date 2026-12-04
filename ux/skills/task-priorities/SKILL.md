---
name: task-priorities
description: Lists each audience's tasks on phone, tablet and desktop, marks what is shown first, one step away, in another form or on one device only, and turns that into page-by-page rules for three breakpoints.
---

# Task priorities

A step in `ux-process`, after `navigation-sort`; usable on its own. Follow the shared rules in `ux-process`. Starts the project if there isn't one (see `ux-process`).

**In:** the user tasks (the rows), the navigation proposal (its categories and pages), the profiles (who uses which device, when), the brief, analytics if there are any. **Out:** a task priorities doc (Claude Docs), linked in the brief.

## The rule

Every piece of information stays on every device; only its form and order change, and a few tools exist on one device only. Cutting content on a phone repeats the commonest complaint ("people leave because they can't find what they need") on the smallest screen.

Breakpoints: phone under 768 px, tablet 768–1199 px, desktop 1200 px and wider, unless the project says otherwise.

## Steps

1. **Why people use each device.** Use the client's analytics when there are any (device split, entry pages). Without them, use open research and say plainly that the numbers are not the client's: nonprofit traffic and giving by device (M+R Benchmarks), smartphone-only users (Pew), older visitors and larger screens. Write one table: device, the situation (when, where, how long, from which link), what the research says, what it means for this product.
2. **One table per profile**: each task from the user tasks doc, as written there, as a row (never a task of your own); phone, tablet, desktop as columns. Mark each cell:
   - **Main**: visible on arrival;
   - **One step**: one tap, scroll or click away;
   - **Other form**: there, in a different shape (a list instead of a month, a button instead of open filters, folded sections);
   - **Only here**: a tool this device has and the others don't.
   Add a short note in the cell saying what it looks like.
3. **What exists on one device only, and what changes form**: one table of the site's parts (top bar, header, booking, filters, calendar, item pages, forms, paying, sharing) across the three devices.
4. **Page by page**, on the pages of the navigation proposal: the order of blocks from the top on each device; the first two are what fits on the first screen.
5. **Open questions** (as tasks) and **sources**.

## Checks before handing over

- **"Only here" means the platform limits it**, not that it matters most there. Check before marking: wallet payments (Apple Pay, Google Pay) work on desktops and tablets too; only their order changes. Calling by tap and the phone's own Share button really are phone-only.
- **Short wording keeps the product's own words.** A top bar, button or label shortens the site's text; it never swaps a word ("remote" stays "remote"). A better word is proposed in the content table as new wording for the client.
- **An assumption is marked as one** ("our assumption, to check with analytics").
- **Say how sources were read**: opened, or seen in search results only.

End with the doc, the open questions, and the next step from the stages (usually the to-be `user-journeys`, with their blueprints).

## Lessons

- 2026-12-02 · nonprofit site · Apple Pay was marked phone-only. *Check what the platform really limits before marking "only here"; often only the order changes.*
- 2026-12-02 · nonprofit site · The top bar said "Online" where the site says "remote". *Shorten the product's words, never swap them.*
- 2026-12-02 · nonprofit site · "Volunteers find roles on a phone and apply at a desk" was written as fact. *Mark assumptions and add them to the open questions.*

## Changelog

- 2026-12-02 · First version, written while redesigning a nonprofit support site.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Changelog moved into the skill as its last section, from CHANGELOG.md · tight-ship rule 2: every skill has a Changelog as its last section.
