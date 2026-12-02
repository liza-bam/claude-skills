---
name: ux-process
description: Runs Sandy's UX process on a project (website redesign, new site, new feature): picks the recipe, keeps the shared rules and files, and proposes the step skills one at a time.
---

# UX process

The lead skill. It knows the whole path, holds the rules every step shares, and proposes the next step. The steps are separate skills, each usable on its own: `product-audit`, `site-map`, `user-profiles`, `task-priorities`, `navigation-sort`, `content-table`, `wireframes`. Pictures come from `diagram-maker`.

Talk to Sandy in the language she writes in (usually Russian). Skill files and project files stay in English.

## 1. Start

Ask, in one short message, only what isn't known yet:
- What kind of project: redesign of a site, new site, new feature in a product, or one step only ("just profiles").
- The client and the product (URL, app, or materials if nothing exists yet).
- The audiences the client names, and the client's requirements in their words (for example: dense, cards, calendar, language switch, "people leave because they can't find what they need").
- Is there analytics access (device split, entry pages)?

Then pick the recipe and say the steps in one line.

## 2. Recipes

| Project | Steps, in order |
|---|---|
| Redesign of a site | product-audit (with site-map of the current site), user-profiles, task-priorities, navigation-sort (with site-map of the planned site), content-table, wireframes |
| New site | user-profiles, task-priorities, navigation-sort (with site-map of the planned site), content-table, wireframes |
| New feature in a product | product-audit (that part only), user-profiles, task-priorities, wireframes |
| One step | that step alone |

Add a recipe here when a new kind of project comes up. Wireframes always come after task priorities and the content table: building them first means rebuilding them.

## 3. Rules every step follows

- **Text from the product is taken word for word**, every page, every language, hidden pop-ups and script-rendered blocks included. Never summarise it into the deliverable.
- **No invented facts.** A missing fact (price, tax ID, time, amount, count) is a visible placeholder like [to confirm] and goes on the list of questions for the client. No invented persona names or labels.
- **Each step ends with Sandy's yes.** Say what was made, what is needed from her or the client, and which step is next. Never start the next step on your own. Write the step's lessons before moving on.
- **Name tools exactly.** Canva is an app. Canvas is the artboard workspace of Claude Design. Claude Design is the Design artifact type. Code is code. Don't say "canvas" when you mean code, or the reverse.
- **Wireframes and templates are built in code**, not on a canvas or in Figma, unless Sandy asks otherwise.
- **Lean by default.** Lists a step makes for people (cards, form questions, options, tasks) come from the profiles' main tasks, as few as do the job; say what was left out and why.
- **One way per action.** Each thing the operator or a participant does has one way to do it, in the tool they already use.
- **Build for growth.** Lists that can grow (groups, services, roles) are designed for many more items than exist today (4 groups today: design for 20).
- **Build templates, not one-offs.** Theme, data and layout are kept apart so the next client changes data and theme only.
- **Open links in Claude's own built-in browser**, not Sandy's Chrome.

## Checks before handing over

Every step ends with a review before Sandy sees its output.

- **Who reviews:** a separate agent that did not do the work (a fresh subagent), given the output, its sources (product pages, content table, profiles), the shared checks below and the step's own checks. Where no subagent can be started, reread the output line by line against the list as an outsider would, and say the review was done by the same agent.
- **What it returns:** each failed check, with the line and the fix. Fix them all, rerun the failed checks, then hand over and say in one line what the review caught.
- **Shared checks:**
  1. Product text is word for word; short versions only shorten, never swap a word.
  2. No invented facts: every number, name, price and date has a source; every gap is a [to confirm] placeholder on the questions list.
  3. Assumptions are marked as assumptions and listed as open questions.
  4. Audiences and facts are not narrowed or widened beyond the source (country, nationality, region, who is served).
  5. Sources say how they were read: opened, or seen in search results only.
  6. Tools are named exactly.
  7. Nothing that goes to the public repository names a client.
- **When Sandy catches a miss** the review didn't, add it to that step's checks, or to the shared checks if it holds for every step.

## 4. Project files

Every step reads its input from files and writes its output to files, so any step can be rerun alone or picked up in a new chat. Keep them in the claude.ai Project of the client, under `ux/`, and keep `ux/brief.md` current: it lists every file and link below.

| File | Written by | Read by |
|---|---|---|
| `ux/brief.md`: product, client requirements, audiences, analytics, chosen diagram style, links to everything, open questions | product-audit (or ux-process when there is no audit) | all |
| Content table (Claude Sheets; link in the brief) | product-audit, extended by content-table | user-profiles, content-table, wireframes |
| Site map, current and planned (`site-map`, drawn with diagram-maker) | product-audit (current), navigation-sort (planned) | navigation-sort, wireframes |
| Profiles (Claude Docs) and profiles board (diagram-maker) | user-profiles | task-priorities, navigation-sort, wireframes |
| Task × device table | task-priorities | navigation-sort, content-table, wireframes |
| Card sorts: FigJam board (team sort, simulated sorters, results), user study link, navigation proposal (Claude Docs) | navigation-sort | wireframes |
| Wireframe template (code; published page) | wireframes | the client |

### Content table columns (shared by all steps)

Key (field name in the template data, e.g. `group.support.intro`) · Page and block · Full text, word for word · Source URL · Language · Label (2–4 words) · Heading (≤40 characters) · One line (≤90 characters) · Shown on (phone, tablet, desktop) · Status (from site, shortened, no translation, needed from client) · Notes.

## 5. Diagrams

Steps call `diagram-maker` for their pictures and pass it the finished content: site map, current and planned (`site-map`), profiles board (user-profiles), navigation and categories (navigation-sort), paths from arrival to action (task-priorities). `diagram-maker` asks for a style first: save the answer in the brief and reuse it for the rest of that project instead of asking again. A new project asks again.

## 6. Lessons

After each step, write the lesson where it applies: in the step skill it concerns, in its recipe here if it concerns one kind of project, or in the log below if it holds for every step. When a log line has held for a while, move it into the rules above. In this public repository, describe clients without naming them ("a nonprofit's support site").

### Log

- 2026-12-02 · all · Building wireframes before the feature list made us rebuild them twice (missing site text, then growth). *Order: profiles, tasks, navigation, content, then wireframes.*
- 2026-12-02 · all · "Канва" was read as the Claude Design canvas when Sandy meant the Canva app. *Say Canva, canvas or Claude Design exactly.*
- 2026-12-02 · all · Each group or service gets its own page; booking a first free step can sit on the home page. *People arrive from a link in a chat and must land on the thing itself.*
