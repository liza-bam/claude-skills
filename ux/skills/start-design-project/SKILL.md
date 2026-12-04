---
name: start-design-project
description: Starts a UX design project: makes the project's Google Drive folder with a Discovery subfolder, writes the brief and starts the case study in one Claude Doc, and copies the brief into Drive. The first skill under the UX umbrella.
---

# Start a design project

The first skill under `ux-process`, run when the operator says "I want to start a project" or the like. It does six things, in this order, and nothing else.

## 1. Google Drive folder

- Load `google-workspace` before the first Google Drive call.
- Through the Google Drive connector, create a folder named after the project in the operator's Drive, with one subfolder per stage, all at once:
  - **Discovery**: the brief PDF, discovery, the audit, the current site map, profiles, user tasks, as-is journeys and blueprints
  - **Navigation and content**: the card sort (cards, instruction, invitation), the navigation proposal, task priorities, to-be journeys and blueprints, the planned site map, process flows, the content table; together, because the card sort gives the content table its labels and the content table's rows go into the navigation's categories
- No Wireframes folder: the wireframes live in their repo (`wireframes`).
- Claude creates them itself: the connector can usually change only files it made, so a folder made by hand could be read but not written to.
- Client-facing deliverables are saved here.

## 2. The brief: ask, then write the Brief tab

Right after the folders, ask the operator in one short message only what isn't known yet: the client, the product, the audiences, the scope, the constraints, who gives the yes, existing research and data, and the deadlines.

Then create one Claude Doc named after the project, outside any claude.ai Project (a doc made in a Project opens only for people in that Project). It is the operator's alone; nobody else is invited. Open it for the operator as soon as it exists and leave it open, so they watch the brief fill in. Its first tab is **Brief**, with these sections (what templates agree on: UXPin, Salesforce Trailhead, InVision, Dovetail):
1. Client, product and contacts
2. Goals and what success looks like
3. Audiences, in the client's words
4. Scope: kind of project, what already exists that the work has to fit into (if anything), and what is out of scope
5. Constraints: technical (the current platform, and the platform for the new site), business (time, budget for tools). Only the client's constraints, never our own working decisions.
6. Stakeholders, and who gives the yes
7. Existing research and data (analytics, earlier studies, assets), with links
8. Schedule and deadlines
9. Design preferences: what the client likes and dislikes, in their words; sites or apps they point to as examples, with links, and for each exactly what to take from it and what not (an example is never copied whole; colours are read from its code, as hex values); the brand (colours, fonts, logo, or none); the accessibility level. Wireframes read it.

10. Open questions: one list for the whole project, each with the step that raised it, the date and, later, the answer. Every step adds to it (see `ux-process`).

A gap is a [to confirm] placeholder and a line in Open questions. The client's requirements go in their own words (for example: dense, cards, calendar, language switch, "people leave because they can't find what they need").

The brief rules every later document: see "The brief rules" in `ux-process`.

## 3. The project doc: Case study tab

- The second tab of the same doc is **Case study**, for the operator's portfolio and workshops.
- Each entry gives the date, the step, a link to the deliverable, how it was done, what changed, and the lesson. Newest first.
- The first entry is the start itself: the date, the folders and the brief made, with a link to the brief.
- Add entries; never rewrite the whole tab.

## 4. A copy of the brief in Drive

Put a PDF of the Brief tab in the Discovery folder, "Brief (version N, <date>).pdf", for sharing with the client. N is the doc's revision when copied. A PDF, so nobody edits the copy by hand: edits happen only in the Brief tab. Make it from the tab's full text (headings, lists, the files table with its links), upload it through the Drive connector, and open it once to check. Each time the brief changes, the new PDF replaces the old one.

## 5. The project's Artifacts folder

On the Artifacts page of claude.ai, make a folder named after the project and put the project doc in it. Every artifact of the project goes in it the moment it's made (`ux-process`, "Originals and copies").

## 6. Key links

Start the brief's "Key links" list with the project doc and the Drive folder, and follow "Key links, where every chat finds them" in `ux-process`: the same list opens `claude/handoff.md` in the project's claude.ai Project; give the operator the lines to paste into the Project's instructions and the line to save to account memory from a chat outside any Project.

## Checks

- The folder and its two stage subfolders (Discovery, Navigation and content) exist and were created through the connector; there is no Wireframes folder.
- The project doc exists outside any Project, with the Brief tab first and the Case study tab second.
- Every brief section is filled or marked [to confirm].
- The Drive copy of the brief is a PDF and names the version it copies.
- The project's Artifacts folder exists and holds the project doc.
- The brief's files table has the sync columns: Original, Drive copy, Sync, Last copied.
- The key links are at the top of the brief and of the handoff, and the operator has the lines for the Project's instructions and account memory.

## Lessons

- 2026-12-02 · start · Discovery work (a kickoff, stakeholder interviews, recruiting) was offered as part of the start. *Those are project steps. The start is the folder, the brief and the case study only.*
- 2026-12-02 · start · The questions about project type, client, audiences and analytics sat in ux-process. *They are the brief: they live here, not in the umbrella skill.*
- 2026-12-02 · start · The brief has to rule the documents after it, and change them when it changes. *It lives in a Claude Doc tab, where Claude can read exactly what changed since its last read; Drive gets a copy.*
- 2026-12-02 · start · The brief listed "the site runs on Squarespace" and "built in code" as constraints. *In a redesign the current platform isn't the new one: record both, the second as [to confirm]. How we work isn't the client's constraint and stays out.*
- 2026-12-02 · start · The Drive copy of the brief was left for later. *Make it in the same run, as the fourth step, and every time the brief changes.*
- 2026-12-02 · start · What comes right after the folders wasn't said. *One short message with the brief questions, then the Brief tab.*
- 2026-12-02 · start · The operator wants to see the brief as it's written. *Open the doc the moment it exists and keep it open.*
- 2026-12-02 · start · An editable copy of the brief in Drive could be changed by hand and drift from the Brief tab. *The copy is a PDF: edits happen only in the Brief tab.*
- 2026-12-02 · start · Only a Discovery subfolder was made, so later deliverables had nowhere to go. *Make every stage's folder at the start: Discovery, Navigation and content, Wireframes. Navigation and content share one folder: each feeds the other.*
- 2026-12-02 · start · The client's design wishes sat inside the constraints, where wireframes wouldn't look. *Design preferences are their own brief section, and wireframes read it.*
- 2026-12-02 · start · The client's example site was poor design, but two things in it mattered: the calendar and the palette. *For each example, write what to take and what not; take nothing else.*
- 2026-12-03 · start · Links saved in one claude.ai Project were invisible from the other. *Key links go into the brief, the handoff, the Project's instructions and account memory from the start.*
- 2026-12-03 · start · A project's artifacts were scattered across the Artifacts page. *The start makes a folder named after the project, and every artifact goes in it.*
- 2026-12-03 · start · The Wireframes folder in Drive muddied where the wireframes live. *Two stage folders only; the wireframes live in their repo.*

## Changelog

- 2026-12-02 · First version: the start moves out of ux-process into its own skill.
- 2026-12-02 · The brief lives in the project doc and rules every later document.
- 2026-12-02 · Four steps.
- 2026-12-02 · Constraints are the client's only; the current and the new platform kept apart.
- 2026-12-02 · How to copy the brief to Drive.
- 2026-12-02 · The brief questions are asked right after the folders.
- 2026-12-02 · The brief is opened for the operator and kept open.
- 2026-12-02 · The start is the case study's first entry.
- 2026-12-02 · The brief's scope says whether there is something existing to fit into.
- 2026-12-02 · The brief copy in Drive is a PDF; brief changes reach Drive files as suggestions, never overwrites.
- 2026-12-02 · A Drive subfolder per stage (Discovery, Navigation, Content, Wireframes).
- 2026-12-02 · One folder for navigation and content.
- 2026-12-02 · Folders match the new order (journeys, blueprints).
- 2026-12-02 · Design preferences: a brief section of their own, read by wireframes.
- 2026-12-02 · For each example site, what to take from it and what not.
- 2026-12-03 · Key links: in the brief, the handoff, the Project's instructions and account memory.
- 2026-12-03 · The project's Artifacts folder for the originals.
- 2026-12-03 · Brief section 10, Open questions: one list every step adds to.
- 2026-12-04 · Changelog moved into the skill as its last section, from CHANGELOG.md · tight-ship rule 2: every skill has a Changelog as its last section.
- 2026-12-04 · No Wireframes subfolder in Drive · Sandy: wireframes are in the repo.
