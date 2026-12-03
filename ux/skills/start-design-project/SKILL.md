---
name: start-design-project
description: Starts a UX design project: makes the project's Google Drive folder with a Discovery subfolder, collects the brief, and starts the case study as a Claude Doc. The first skill under the UX umbrella.
---

# Start a design project

The first skill under `ux-process`, run when the operator says "I want to start a project" or the like. It does three things, in this order, and nothing else.

## 1. Google Drive folder

- Load `google-workspace` before the first Google Drive call.
- Through the Google Drive connector, create a folder named after the project in the operator's Drive, with a **Discovery** subfolder inside.
- Claude creates them itself: the connector can usually change only files it made, so a folder made by hand could be read but not written to.
- Client-facing deliverables are saved here.

## 2. The brief

What the brief includes is still being decided. For now, ask in one short message only what isn't known yet:
- What kind of project: redesign of a site, new site, new feature in a product, or one step only ("just profiles").
- The client and the product (URL, app, or materials if nothing exists yet).
- The audiences the client names, and the client's requirements in their words (for example: dense, cards, calendar, language switch, "people leave because they can't find what they need").
- Is there analytics access (device split, entry pages)?

## 3. The case study

- Create a Claude Doc named "<Project>: case study", outside any claude.ai Project (a doc made in a Project opens only for people in that Project).
- It is for the operator's portfolio and workshops: each entry gives the date, the step, a link to the deliverable, how it was done, what changed, and the lesson. Newest first.
- Add entries; never rewrite the whole doc.

## Checks

- The folder and its Discovery subfolder exist and were created through the connector.
- The brief's answers are recorded; gaps are [to confirm] placeholders.
- The case study doc exists outside any Project.

## Lessons

- 2026-12-02 · start · Discovery work (a kickoff, stakeholder interviews, recruiting) was offered as part of the start. *Those are project steps. The start is the folder, the brief and the case study only.*
- 2026-12-02 · start · The questions about project type, client, audiences and analytics sat in ux-process. *They are the brief: they live here, not in the umbrella skill.*
