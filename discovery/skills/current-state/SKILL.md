---
name: current-state
description: Finds how a product, service or process works today and where it breaks: the main tasks step by step, the tools and data behind them, pain points with their sources, numbers and constraints. Desk research by Claude; what needs people is listed, then recorded. A step in the Discovery family.
---

# Current state

A step in `discovery`; usable on its own. Follow the shared rules in `ux-process`. Starts the project if there isn't one (see `ux-process`).

**When:** core for a redesign (the whole product), a new feature (that area only) and a process (the whole process, with shadowing). Skipped for a new product: nothing exists yet.

**In:** the brief, the live product, whatever the client gives access to (analytics, support tickets, reviews, internal documents), `product-purpose` if it ran. **Out:** a current-state doc (Claude Docs), linked in the brief.

**What it is not:**
- `product-audit` collects what is there: pages, text, forms. This skill finds how it works and where it hurts.
- The as-is journeys (`user-journeys`) and blueprints (`service-blueprint`) are the picture of this skill's findings, not a second round of research.
- No research instruments: no surveys, interview guides, protocols or tool setups. Where people are needed, the skill lists what to find out and records what comes back.

Do the steps in this order. Each step is done when its last line holds.

## 1. Walk through it

- No `product-purpose`: when what the product does is obvious from the product itself, write it (`product-purpose`) and show it to the operator; otherwise ask the operator to do it first.
- List the main tasks from the brief and `product-purpose`, in the client's words. Tasks taken from the product's own menu and buttons are marked "from the site, not confirmed" until the brief confirms them.
- Do each one in the live product, in the built-in browser, step by step, with a screenshot per step.
- Note every dead end, workaround, wait, repeated entry and step that happens outside the product (an email, a phone call, a paper form).
- A step you can't reach (behind a sign-in or a payment) is marked as not seen and goes to the brief's Open questions.

Done when every main task is walked or marked not seen.

## 2. Tools and data

For every system involved (site, CRM, forms, spreadsheets, email, payments, calendars): who uses it, what goes in, what comes out, and where data is typed again by hand. Take this from what you can see and what the client says, never from a guess about how such systems usually work.

- Mark each tool by how much of it was seen (fully, up to a point, link only).
- Every hand-over between tools that can't be seen (where a form's message lands, how a phone booking gets into the schedule, whether one system's data is typed into another) becomes a question in the brief's Open questions.

Done when every tool in the walkthrough is listed with its users, its data and how much of it was seen, and every unseen hand-over is a question.

## 3. Evidence of pain

- Read what the client gave access to: support tickets, complaints, reviews, analytics (pages people leave from, searches with no results, device split).
- Every pain point names its source and a count where there is one. A pain point seen only in the walkthrough is marked "seen by us".

Done when every pain point has a source.

## 4. What needs people

List what only people can tell, as a short list of what to find out, for the operator or the client to collect:
- For a process: what to watch when someone does the real work (shadowing): the steps, the tools, the waits, the workarounds.
- The numbers the client has: volume, time per task, errors, cost.
- Constraints: what can't change (contracts, legacy systems, regulations).

When the answers come back, record them with who gave them and when. A number nobody gave stays a [to confirm] placeholder; nothing is estimated.

Done when the list went to the operator, and every answer received is recorded with its source.

## 5. If the service is growing

When `discovery` answered yes: for each task and tool, what breaks at many times the volume, in a new language or in a new market: manual steps, tools tied to one person, limits of each tool.

Done when every manual step and tool limit is listed.

## 6. Hand over

When the pain points need ranking or stakeholders disagree on them, the list goes to `stakeholder-workshop` scenario B as its input.

## Checks before handing over

- Every task is walked or marked not seen; every pain point and number has a source.
- No numbers estimated, no instruments built, nothing assumed about a tool that wasn't seen or said.
- No message went to the client without the operator's yes.

## Lessons

(none yet)

## Changelog

- 2026-12-03 · First version: walkthrough, tools and data, pain points with sources, what needs people, growth; no research instruments; flags a missing brief or purpose; hands pain points to the workshop.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Changelog moved into the skill as its last section, from CHANGELOG.md · tight-ship rule 2: every skill has a Changelog as its last section.
