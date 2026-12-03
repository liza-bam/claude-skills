---
name: wireframes
description: Builds a product's wireframes in code: every page of the planned site map and its pop-ups, on a scalable grid, at four breakpoints, with the site's real text; measures them for overflow and holes; ships them to a private repo and a published page.
---

# Wireframes

The last design step in `ux-process`; usable on its own. Follow the shared rules in `ux-process`.

**In:** the planned site map and the forms and pop-ups board (`site-map`), the task priorities (what each page holds, in order, per breakpoint), the content (the content table, or the site's text when there is no table), and the brief's design preferences. **Out:** a private repo `<project>-wireframes` and a published page of it, both linked in the brief.

## 1. Before building

- Read every input above. Pages and pop-ups come from the site map and the forms board, no more and no fewer; what each page holds, and in what order, comes from the task priorities.
- Load `frontend-design` and follow it for layout and copy. The look stays plain (step 3).
- Say in one line what will be built: the pages, the pop-ups, the breakpoints.

## 2. Content

- **Read the live site first,** in the built-in browser: every page, every pop-up and hidden section, every language, the page titles and descriptions. Earlier notes are no substitute.
- **Take the text as it is, with no exceptions.** Word for word, nothing summarised, nothing reworded.
- **Never invent anything.** A number, a field, a name, a role, a quote, a price, a date: if the site does not have it, skip it. The row, the column or the block is left out, not filled with a sample or a placeholder.
- Dynamic data counts too: sessions come from the schedule the site states; what it does not state (spots left, a time it leaves to the booking page) is skipped.
- Interface words (buttons, headings, labels) are the only words you write: plain verbs, sentence case. They never claim anything about the organisation. No strings joined with middle dots, no all-caps labels, no arrows in links or buttons.
- The home page opens by saying what the service is, in the site's own words, then the main action. Never the same sentence twice on one screen.

## 3. Look

Default and plain: greys, one blue for actions (`#07498f`, white text on it), a system sans. No palette or brand until the design system. Never dark text on a dark fill.

## 4. Grid and breakpoints

| Breakpoint | Width | Preview at | Columns |
|---|---|---|---|
| Phone | under 768 | 390 | 4 |
| Tablet | 768–1199 | 834 | 8 |
| Small display | 1200–1439 | 1200 | 12 |
| Desktop | 1440 and up | 1440, content 1200 | 12 |

- The grid is set by tokens (columns, gap, margin, maximum width) in one place, so it scales.
- Every block says how many columns it takes at each breakpoint, sized to its content: short lists 3–4 columns, running text 6–7 (lines under about 72 characters), tables and calendars 12.
- No row half empty: a short block shares its row; two columns end close together (move a block, or widen the longer column by one).
- Lists that grow (groups, roles, sessions) are dense tables or rows, built for many more items than today, not a grid of identical cards.
- Controls are compact: filters as a few selects in the toolbar they filter, not rows of chips.

## 5. Build

- Files: `index.html`, `style.css` (grid tokens first), `data.js` (the content), `app.js` (pages, pop-ups, preview bar).
- The preview bar picks the page and the breakpoint at its real width: Phone 390, Tablet 834, Small display 1200, Desktop 1440. It opens at the largest that fits. Never scale the page down to fit, and no full-width option.
- Every pop-up and in-place element on the forms board works: it opens, holds what the board says, and its buttons lead where the board says.

## 6. Measure, then send

Run `scripts/measure.py` on every page, every variant (each group, each role) and every language, at all four breakpoints. It reports anything outside the page and any row with a hole (cells differing by more than 100 px and 25%). Fix until it reports nothing, then look at the screenshots yourself. Never send before this.

## 7. Ship

- **Repo:** a new private repo `<project>-wireframes` under the operator's account, with a short README naming the files. If this session cannot create repos, create it in the built-in browser at https://github.com/new (private, no README), then attach it and push. Never a public repo, and never the skills repo (no client names there).
- **Page:** publish the same files as one page and link both the repo and the page in the brief's files table, replacing an earlier version's row.
- **Claude Design:** its canvas makes working, interactive boards (links between boards, pop-ups, fluid page boards). When the operator wants the wireframes there, convert the pages to its board format; read the Design type's instructions before saying what it can or cannot do.

## Checks before handing over

- Every page and pop-up of the site map and forms board is built, and nothing else.
- The text is the site's own, word for word; nothing is invented; whatever the site lacks is skipped.
- `measure.py` reports nothing at any breakpoint, variant or language.
- The repo is private and pushed; the page is published; both are linked in the brief.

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
