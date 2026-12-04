---
name: wireframes
description: Builds a product's wireframes in code: every page of the planned site map and its pop-ups, on a scalable grid, at four breakpoints, with the site's real text; measures them for overflow and holes; ships them to a repo deployed with GitHub Pages, then into Claude Design.
---

# Wireframes

The last design step in `ux-process`; usable on its own. Follow the shared rules in `ux-process`. Starts the project if there isn't one (see `ux-process`).

**In:** the planned site map and the forms and pop-ups board (`site-map`), the task priorities (what each page holds, in order, per breakpoint), the content (the content table, or the site's text when there is no table), and the brief's design preferences. **Out:** a repo `<project>-wireframes`, its GitHub Pages deployment and a Claude Design canvas made from it, all linked in the brief.

Do the steps in this order. Each step is done when its last line holds.

## 1. Read the inputs

- Read the site map, the forms board, the task priorities, the content table and the brief.
- List the pages and pop-ups to build: those on the site map and the forms board, no more and no fewer.
- For each page, write down its blocks in the task priorities' order, per breakpoint.
- Load `frontend-design` and follow it for layout and copy; the look stays plain (step 6).
- Say in one line what will be built: the pages, the pop-ups, the breakpoints.

Done when every page and pop-up has its list of blocks.

## 2. Read the live site

- Open every page in the built-in browser: every pop-up, hidden section and script-rendered block, every language, every page title and description. Earlier notes are no substitute.

Done when every page of the site has been opened in every language.

## 3. Put in the content

- Copy the site's text into `data.js`, all of it, word for word, in every language. Nothing summarised, nothing reworded, nothing left out.
- Never invent anything: a number, a field, a name, a role, a quote, a partner, an ID, a price, an amount, a date. If the site does not have it, the row, column or block is left out. No sample values, no placeholders, no [to confirm], no question lists.
- Dynamic data comes from what the site states: sessions from the schedule it gives. What it does not state (spots left, a time it leaves to the booking page) is skipped.
- Interface words (buttons, headings, labels) are the only words you write, kept apart from the site's text: plain verbs, sentence case, no claims about the organisation, no strings joined with middle dots, no all-caps labels, no arrows in links or buttons.

Done when every text on every page comes from `data.js` and every value in it is on the live site.

## 4. Set up the grid

| Breakpoint | Width | Preview at | Columns |
|---|---|---|---|
| Phone | under 768 | 390 | 4 |
| Tablet | 768–1199 | 834 | 8 |
| Small display | 1200–1439 | 1200 | 12 |
| Desktop | 1440 and up | 1440, content 1200 | 12 |

- Put the grid tokens (columns, gap, margin, maximum width) first in `style.css`, in one place, so the grid scales.

Done when changing one token changes every page.

## 5. Lay out each page

Top to bottom in the task priorities' order, at each breakpoint:

- **What the page is for comes first.** The home page opens by saying what the service is, in the site's own words, then the main action. The hero holds one heading, one line and one main action, with the booking box aligned beside it.
- **Nothing twice.** No sentence twice on one screen; no subheading repeats its section heading.
- **Blocks sized to content.** Every block says how many columns it takes at each breakpoint: short lists 3–4 columns, running text 6–7 (lines under about 72 characters), tables and calendars 12.
- **No holes.** No row half empty: a short block shares its row; two columns end close together (move a block, or widen the longer column by one).
- **Lists that grow** (groups, roles, sessions) are rows built for many more items than today (4 today: design for 20), not a grid of identical cards. Patchy data is a list, not a table; drop a column that is empty or repeats a line already shown; a status never sits in a date column.
- **An action sits next to the thing it acts on.**
- **Compact controls.** Filters are a few selects in the toolbar they filter, not rows of chips.
- **A side box** goes under the main content on tablet, its lists in two columns.

Done when every block of step 1's list is placed at all four breakpoints.

## 6. Style it plain

- Greys, one blue for actions (`#07498f`, white text on it), a system sans. Never dark text on a dark or coloured fill.
- Hierarchy by size, weight and colour: body 17, h3 20, h2 28, h1 36; labels small and grey. Buttons take the page font.
- Space separates sections, not lines; more space above a heading than below it.
- Only what can be clicked gets an outline; information is tinted, with no border.
- Button weight follows state: the open action filled (Register), the others outlined (Join the waitlist).
- Every target is at least 24px (WCAG 2.5.8). Past days in a calendar are shown, not clickable.
- No palette, logo or brand font. Wireframes carry no brand, so they are never the source of a design system: a design system is built from the brand's own sources (logo, colours, fonts, the live site).

Done when no colour, size or border breaks a line above.

## 7. Build

- Files: `index.html`, `style.css` (grid tokens first), `data.js` (the content), `app.js` (pages, pop-ups, preview bar).
- The preview bar picks the page and the breakpoint at its real width: Phone 390, Tablet 834, Small display 1200, Desktop 1440. It opens at the largest that fits. Never scale the page down to fit, and no full-width option.
- Every pop-up and in-place element on the forms board works: it opens, holds what the board says, and its buttons lead where the board says.

Done when every page and pop-up opens from the preview bar and its links.

## 8. Measure

- Run `scripts/measure.py` on every page, every variant (each group, each role) and every language, at all four breakpoints. It reports anything outside the page and any row with a hole (cells differing by more than 100 px and 25%).
- Fix until it reports nothing, then look at the screenshots yourself.

Done when `measure.py` reports nothing and the screenshots show no overflow or hole. Never send before this.

## 9. Review

- A fresh agent checks the output against the live site, the inputs, the checks below and the shared checks in `ux-process`. Fix every failed check and rerun it.

Done when the review returns nothing.

## 10. Ship

- **Repo:** a new repo `<project>-wireframes` under the operator's account, created only with the operator's yes. If this session cannot create repos, create it in the built-in browser at https://github.com/new (no README), then attach it and push. Never the skills repo (no client names there).
- **Deployment:** turn on GitHub Pages for the repo (Settings, Pages: deploy from the `main` branch, root). Add an empty `.nojekyll` file so GitHub serves the files as they are; if the first build doesn't start, pushing that file starts it. From then on every push to `main` deploys. Open the address in the built-in browser and check every page loads with no errors.
- **Where the links go:** the README opens with the deployment link, and the deployment is set as the repo's website on GitHub. Both links are key links: the brief, the handoff, the Project's instructions and account memory (`ux-process`, "Key links, where every chat finds them"), replacing an earlier version's links.

Done when the repo is pushed, the deployment loads every page with no errors, and both links are in the brief and the handoff.

## 11. Move into Claude Design

- After the deployment is live, the wireframes go into Claude Design: one canvas, `<Project> wireframes`, with every page and pop-up as an artboard. Artboards are code (`.dc.html`), so the wireframes move as code.
- Read the Design type's instructions before building, and before saying what it can or cannot do.
- Link the canvas in the brief's files table.

Done when every page and pop-up is an artboard on the canvas and the canvas is linked in the brief.

## 12. Hand over

- Say what was made and where, and that the next step waits for Sandy's yes. Write this step's lessons below.

## Checks before handing over

- Every page and pop-up of the site map and forms board is built, and nothing else.
- The text is the site's own, word for word; nothing is invented; whatever the site lacks is skipped.
- `measure.py` reports nothing at any breakpoint, variant or language.
- The repo is pushed and deployed with GitHub Pages; the deployment loads every page; the Claude Design canvas holds every page and pop-up; all three are linked in the brief, and the repo and deployment are in the handoff too.

## Lessons

- 2026-12-02 · wireframes · The calendar ran off the screen and card fields spilled on a phone; Sandy found them. *Measure every page, pop-up and breakpoint before sending.*
- 2026-12-02 · wireframes · The preview scaled the page down to fit, then showed a full-width view. *Show real fixed widths only.*
- 2026-12-02 · wireframes · Desktop was set at 1440 with no laptop size. *Four breakpoints: phone, tablet, small display 1200, desktop 1440.*
- 2026-12-02 · wireframes · Missing facts were flagged [to confirm] and listed for the client. *No placeholders and no question lists in wireframes.*
- 2026-12-02 · wireframes · Blocks stacked with holes beside them, short lists stretched across the page, filters took three rows. *A scalable grid, blocks sized to content, no holes, compact controls.*
- 2026-12-02 · wireframes · Only part of the site's text was used. *Put in the actual content, all of it.*
- 2026-12-03 · wireframes · Team roles, two partners, a quote, an EIN, impact numbers and donation amounts were invented, though the site had the real partners. *Absolutely zero fantasies: take the content from the site as it is; a missing number or field is skipped.*
- 2026-12-03 · wireframes · The home page was built from old notes and missed the site's own title line. *Read the live site before building.*
- 2026-12-03 · wireframes · Home opened with "Book a call" and never said what the service is; the top bar repeated the opening sentence. *Describe the service first; never say the same thing twice on one screen.*
- 2026-12-03 · wireframes · Said Claude Design could not take the wireframes from memory, hedging. *Read a tool's instructions before saying what it cannot do.*
- 2026-12-03 · wireframes · Waited for the operator to create the repo. *Create it in the built-in browser when the session cannot.*
- 2026-12-03 · wireframes · The hero had two introductions, two booking actions and a floating box. *Hero: one heading, one line, one main action; the booking box aligned beside it.*
- 2026-12-03 · wireframes · Headings, body and labels were one colour and nearly one size; a broken font shorthand made buttons 13px. *Hierarchy by size, weight and colour: body 17, h3 20, h2 28, h1 36; labels small and grey; buttons take the page font.*
- 2026-12-03 · wireframes · Every section had a rule under it and the same padding. *Space separates sections, not lines; more space above a heading than below.*
- 2026-12-03 · wireframes · Bands and info boxes were outlined like buttons. *Only what can be clicked gets an outline; information is tinted, no border.*
- 2026-12-03 · wireframes · The groups table had half-empty columns, a Language column repeating the line under the name, and "Waitlist" in the date column. *Patchy data is a list, not a table; drop columns that are empty or repeat; a status never sits in a date column.*
- 2026-12-03 · wireframes · Four identical filled buttons competed. *Button weight follows state: Register filled, Join the waitlist outlined.*
- 2026-12-03 · wireframes · Register sat in the last column, far from the group's name. *An action sits next to the thing it acts on.*
- 2026-12-03 · wireframes · Past calendar days could be clicked and entries were 20px tall. *Past days are not clickable; every target is at least 24px (WCAG 2.5.8).*
- 2026-12-03 · wireframes · The motto showed twice and a "Groups" subheading repeated its section. *Nothing twice on a page: no subheading repeats its section heading.*
- 2026-12-03 · wireframes · On tablet "Before you join" pushed the groups below the fold. *What people came for comes first; a side box under it lays its lists in two columns.*
- 2026-12-03 · wireframes · The handoff named a design system "made from the wireframes" and Claude started building it. *Wireframes carry no brand; a design system is built from the brand's own sources, never from wireframes.*
- 2026-12-03 · wireframes · Claude Design was written as optional, though the flow is content and priorities, wireframes, published, then Claude Design. *After publishing, the wireframes always go into Claude Design.*
- 2026-12-03 · wireframes · The wireframes went to a one-file artifact page and a private repo; then they were deployed with GitHub Pages, and the first build only started after a push. *Deploy the repo with GitHub Pages, add `.nojekyll`, check every page loads, and put the repo and deployment links in the brief and the handoff.*

## Changelog

- 2026-12-03 · First version: grid, breakpoints, content, measure script, repo and page.
- 2026-12-03 · Content only from the live site, as it is; nothing invented; what is missing is skipped.
- 2026-12-03 · Lessons from the Hugspace home page critique.
- 2026-12-03 · Exact steps with done-when checks; Claude Design is the fixed step after publishing.
- 2026-12-03 · Ships to a repo deployed with GitHub Pages: .nojekyll, every page checked, links in the brief and the handoff.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Changelog moved into the skill as its last section, from CHANGELOG.md · tight-ship rule 2: every skill has a Changelog as its last section.
