---
name: ux-process
description: "Runs Sandy's UX process on a project (website redesign, new site, new feature, application): picks the recipe, keeps the shared rules and files, and proposes the step skills one at a time. Use also when someone asks what the process is: show its table of stages, methods and deliverables."
---

# UX process

The lead skill. It knows the whole path, holds the rules every step shares, and proposes the next step. The steps are separate skills, each usable on its own: `start-design-project`, `discovery`, `product-audit`, `site-map`, `user-profiles`, `card-sort`, `task-priorities`, `user-journeys`, `service-blueprint`, `content-table`, `process-flows`, `wireframes`, and for applications `product-model` and `story-map`. Client input after the start goes through `client-input`. Pictures come from `diagram-maker`.

Talk to Sandy in the language she writes in (usually Russian). Skill files and project files stay in English.

## Guiding principle: stages, methods and deliverables

Every project moves through four stages, from the Design Council's Double Diamond (https://www.designcouncil.org.uk/our-resources/the-double-diamond/): Discover, Define, Develop, Deliver. Each stage has its methods of research and user involvement, testing included, and each method leaves a deliverable. When someone asks what the process is, show this table.

| Stage | Method | Deliverable |
|---|---|---|
| **Discover** | Desk research | Desk research doc, research notes |
| | Competitive analysis | Who else does this board |
| | Ecosystem mapping | Ecosystem board |
| | Product audit, content inventory | Content table, current product map |
| | Review and forum analysis | "What users say" section |
| | Analytics review | Analytics summary |
| | Stakeholder mapping | Stakeholder map |
| | Stakeholder interviews | Interview guide and notes |
| | Stakeholder workshop | Workshop plan and results |
| | User interviews | Interview notes and findings |
| | Contextual inquiry, field study | Field notes |
| | Diary study | Diary findings |
| | Survey | Survey results |
| **Define** | Affinity diagramming | Themes and insights |
| | Personas | Profiles |
| | Task analysis | User tasks |
| | Journey mapping, as-is | As-is journeys |
| | Service blueprinting, as-is | As-is blueprints |
| | Open card sort | Navigation proposal |
| | Problem framing | Problem statements |
| **Develop** | Task prioritisation | Task priorities |
| | Journey mapping, to-be | To-be journeys |
| | Service blueprinting, to-be | To-be blueprints |
| | Object modelling | Product model |
| | Story mapping | Story map with release slices |
| | Information architecture | Planned site map |
| | User flows | Process flows |
| | Content design | Content table |
| | Co-design workshop | Concepts |
| | Sketching | Sketches |
| | Wireframing, prototyping | Wireframes in code |
| **Deliver** | Tree testing | Tree test results |
| | Closed card sort | Confirmed categories |
| | Usability testing, moderated and unmoderated | Test plan and findings |
| | First-click testing | Results |
| | A/B testing | Results |
| | Benchmark testing | Metrics baseline |
| | Accessibility evaluation | Accessibility report |
| | User acceptance testing | Sign-off |
| | Post-launch survey, analytics, support review | Findings for the next round |

Not every project uses every method: pick what fits, and record the skipped ones in the brief (section 2).

## 1. Start

Every project begins with `start-design-project`: the Google Drive folder, the brief and the case study. Then two questions, answered from the brief or asked:
1. **Is it a website or an application?** An application is something people sign into, with roles, where they create and change things. It picks the recipe: website (section 2) or application (section 2a).
2. **Is there something existing the work has to fit into?** (a site to redesign, a product a new feature goes into). It decides only whether discovery includes the audit.

Say the steps in one line.

## 2. Stages: website

| Stage | Steps, in order |
|---|---|
| Discovery, every project | discovery (stakeholders, competitors, the problem); product-audit with site-map of the current site, only when there is something existing to fit into (the whole site, or only the part a feature plugs into); user-profiles, then the user tasks derived from them; card-sort (cards from the main tasks, sorters from the profiles); as-is user-journeys with an as-is service-blueprint under each (for a new product: an experience map of the problem, not of a service) |
| Design | task-priorities (the tasks on each breakpoint, on the sorted pages); to-be user-journeys, compiled from the profiles, the prioritized tasks and the as-is journeys, with a to-be service-blueprint under each; site-map of the planned site and process-flows (one per main task), made together; content-table; wireframes, from the content table, the task priorities and the brief's design preferences |

Discovery documents are research people read; they live in the Discovery folder. The user tasks are derived from the profiles, and design takes them as written: no later step makes up its own tasks or rewords them.

**Every step, and every part of a step, can be skipped.** The operator says so, or Claude proposes it when a part doesn't fit the project (a blueprint for an all-digital service, a card sort with nobody to ask). Say in one line what the later steps lose, use what exists instead, and never invent the missing input. Record the skip in the brief.

Why this order: as-is maps first, then the to-be is layered on them (Jim Kalbach, *Mapping Experiences*; Stickdorn and others, *This Is Service Design Doing*; Adaptive Path, *A Guide to Service Blueprinting*); information architecture and interaction design (site map and process flows) are one plane, and wireframes build on them (Jesse James Garrett, *The Elements of User Experience*).

Any step can also run alone. Change the recipes when a real project shows they don't fit. Wireframes always come after task priorities and the content table: building them first means rebuilding them.

## 2a. Stages: application

An application is built from a model of its objects, not from pages. The same skills run with application settings: navigation comes from the model instead of a site map and card sort, screens are templates per object view instead of pages, and roles are variants.

1. **Discovery**: profiles, tasks, and as-is journeys with their blueprints, as in the website recipe (`discovery`, `product-audit` when something exists, `user-profiles`, `user-journeys`, `service-blueprint`).
2. **Task priorities** (`task-priorities`): what each role needs first, on each device. Its page-by-page part is skipped: there are no pages yet; the order on each screen comes from the attribute ranks in the model.
3. **To-be journeys and blueprints**, one per role (`user-journeys`, `service-blueprint`).
4. **Product model** (`product-model`): objects, relationships, attributes, actions by role, screens as templates, and flows, drafted from steps 1 to 3 and corrected by Sandy.
5. **Navigation, generated from the model**: top-level objects go in the menu, and the rest is reached through nested objects. A tree test then checks it (`card-sort`, tree test in UXtweak). This step replaces the site map and card sort.
6. **Story map** (`story-map`): the PO cuts release 1 here, and the slices mark which parts of the model ship first.
7. **Wireframes in code, built from the model** (`wireframes`): templates per object view, a role switcher, every state (empty, loading, error, no permission), and four breakpoints.
8. **Wireflows**, rendered from the same code for each main task (`wireframes`).
9. **Coverage check**: every journey step lands on a built screen and state, every action in the role matrix appears on a screen, and no object is a dead end (`wireframes`, on top of the model's own check).
10. **Ship**: repo, GitHub Pages, then Claude Design (`wireframes`).

Not in this recipe: card sort, planned site map, process flows, content table. The model's navigation, flows and attributes do their jobs.

Why this order: objects, relationships, calls to action and attributes before screens (Sophia Prater, Object-Oriented UX, ORCA: https://ooux.com); a conceptual model before the interface (Jeff Johnson and Austin Henderson, *Conceptual Models*); a tree test checks a proposed hierarchy (Nielsen Norman Group, https://www.nngroup.com/articles/tree-testing/); a story map's backbone is the users' activities in order, cut into release slices (Jeff Patton, *User Story Mapping*); wireflows document apps with few screens whose content changes (Page Laubheimer, Nielsen Norman Group, *Wireflows*).

## 3. Rules every step follows

- **Text from the product is taken word for word**, every page, every language, hidden pop-ups and script-rendered blocks included. Never summarise it into the deliverable.
- **No invented facts.** A missing fact (price, tax ID, time, amount, count) is a visible placeholder like [to confirm] and goes on the open-questions list. No invented persona names or labels.
- **Every skill starts the project.** Any skill can be the first one run. With no project yet (no brief, no Drive folder), it runs `start-design-project` first: what is obvious from the product itself goes into the brief marked "from the site, not confirmed"; the rest is asked. Only `client-input` needs a project already started.
- **One open-questions list, in the brief.** Every step writes its questions there, never in its own document only: each with the step that raised it and the date. The list goes to the client only after the operator's yes; answers come back through `client-input`, which marks each question answered and updates what it touches.
- **Instructions are literal.** Do exactly what Sandy says, the first time: no substitute for what she named (a picture or a link for the thing itself), no shortcut, no question when the instruction is already clear, nothing stopped halfway and called done.
- **Decisions rest on references.** Before deciding what a method is, where a step goes or what it holds, look it up (Nielsen Norman Group, government service manuals, the method's own sources) and cite it in the reply; never decide from memory.
- **A question is not a yes.** When Sandy asks ("yeah?", "WDYT?", "it is what it is"), answer it and wait; change nothing until she says to.
- **Ask where before searching again.** When Sandy says she saw something Claude can't find (a link, a page, a file), ask where she saw it before checking again.
- **Think the whole chain through before changing one step**, then give the simplest version: what changes in each step it touches, in a few lines.
- **A skill change reaches the current project at once,** unless Sandy says to leave the project as it is. When Sandy agrees a change to a skill (a folder, a file rule), apply it to the project in the same turn, without asking again.
- **Each step ends with Sandy's yes.** Say what was made, what is needed from her or the client, and which step is next. Never start the next step on your own. Write the step's lessons before moving on.
- **Only approved deliverables.** Within a step too, each deliverable gets Sandy's yes before anything is built from it (the profiles doc before the tasks and the board). Nothing unapproved goes on the canvas or into a later deliverable.
- **Name tools exactly.** Canva is an app. Canvas is the artboard workspace of Claude Design. Claude Design is the Design artifact type. Code is code. Don't say "canvas" when you mean code, or the reverse.
- **Wireframes and templates are built in code**, not on a canvas or in Figma, unless Sandy asks otherwise.
- **Lean by default.** Lists a step makes for people (cards, form questions, options, tasks) come from the profiles' main tasks, as few as do the job; say what was left out and why.
- **One way per action.** Each thing the operator or a participant does has one way to do it, in the tool they already use.
- **Build for growth.** Lists that can grow (groups, services, roles) are designed for many more items than exist today (4 groups today: design for 20).
- **Build templates, not one-offs.** Theme, data and layout are kept apart so the next client changes data and theme only.
- **Open links in Claude's own built-in browser**, not Sandy's Chrome.

### The brief rules

The brief is the Brief tab of the project doc (made by `start-design-project`). Every later document is built from it and follows it.
- **Each document says what it is built on**, in its first line: "Built on brief version N (<date>): <the brief sections it uses>".
- **Each step reads the brief fresh** before it starts, asking for only what changed since Claude's last read.
- **When the brief changed**, at the start of a step or when the operator says "the brief changed": list the documents built on the changed sections, show what would change in each, update them with the operator's yes, and move their "built on" line to the new version. Then replace the PDF of the brief in Drive.
- **Update carefully: people edit Drive files by hand.** Before changing a document, read it as it is in Drive now, never from Claude's last version, and check whether someone changed it since Claude last wrote it (the file's last change and who made it). Never overwrite: put the brief's changes into the file as suggestions, so hand edits stay and the operator accepts or rejects each one. Where the connector refuses suggestions, list the changes for the operator instead of editing.
- **What already ran can't be changed silently** (a launched study, a sent invitation): mark it "built on an older brief" and ask whether to redo it.
- **A step never contradicts the brief.** If the work shows the brief is wrong, say so and ask the operator to change the brief first.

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

Every step reads its input from files and writes its output to files, so any step can be rerun alone or picked up in a new chat. Two places: the **project doc** (Claude Doc, the operator's alone: Brief and Case study tabs) and the project's **Google Drive folder** (client-facing deliverables and the brief PDF), with a subfolder per stage: Discovery, and Navigation and content. No Wireframes folder: the wireframes live in their repo. Each deliverable goes into its stage's folder the moment it's made. The brief lists every file and link below.

| File | Written by | Read by |
|---|---|---|
| The brief (Brief tab of the project doc): the ten sections (the ninth, design preferences, feeds wireframes; the tenth, open questions, is the one list every step adds to), chosen diagram style, links to everything | start-design-project, extended by every step | all |
| Content table (Claude Sheets; link in the brief) | product-audit, extended by content-table | user-profiles, content-table, wireframes |
| Site map, current and planned (`site-map`, drawn with diagram-maker) | product-audit (current), site-map with process-flows (planned) | card-sort, content-table, wireframes |
| Profiles (Claude Docs) and profiles board (diagram-maker) | user-profiles | user-journeys, card-sort, task-priorities, service-blueprint, wireframes |
| User tasks, derived from the profiles, main ones marked | user-profiles | user-journeys, card-sort, task-priorities, service-blueprint, process-flows, content-table, wireframes |
| Task × device table | task-priorities | service-blueprint (to-be), site-map (planned), process-flows, content-table, wireframes |
| As-is journey maps with their blueprints, one per profile (diagram-maker) | user-journeys and service-blueprint, in discovery | service-blueprint (to-be) |
| To-be journey maps with their blueprints, one per profile (diagram-maker) | user-journeys and service-blueprint, in design | site-map (planned), process-flows, content-table, wireframes |
| Process flows, one per main task (diagram-maker) | process-flows, with the planned site map | content-table, wireframes |
| Card sorts: user study link (UXtweak), navigation proposal with the simulated sorts and the results (Claude Docs), with a PDF copy in the Discovery folder | card-sort | task-priorities, site-map (planned), content-table, wireframes |
| Wireframes (code in a repo `<project>-wireframes`, deployed with GitHub Pages), built from the planned site map, the forms and pop-ups board, the task priorities, the content and the brief's design preferences | wireframes | the client |
| Application only: product model (`model/product-model.json` in the `<project>-wireframes` repo) and its board (diagram-maker) | product-model | navigation, story-map, wireframes |
| Application only: tree test (UXtweak link) and its results | card-sort | product-model (navigation), wireframes |
| Application only: story map with release slices | story-map | wireframes |
| Application only: wireflows, one per main task, rendered from the wireframes' code | wireframes | the client |

### Originals and copies: Claude and Drive in sync

- **One original per deliverable**, edited only there. Originals made in Claude (docs, sheets, canvases, design systems) live in the project's folder on the Artifacts page, named after the project; each goes in the moment it's made. The wireframes' original is their repo.
- **Drive holds copies**, in the stage subfolders: a PDF of each Claude original (nobody edits it; the client can comment). Wireframes get no Drive copy: they live in their repo, and the repo and deployment are key links. A file the client writes into (content they owe us) is a Google Doc or Sheet in Drive, and that file is the original.
- **The brief's files table is the sync table:** Deliverable · Step · Original · Drive copy · Sync (Claude to Drive, Drive only, Link only, Outside tool, Dropped) · Last copied (the original's version and date).
- **Copy in place.** Make copies through the Drive connector (it can change only files it made) and replace a copy's content in the same file, so its link never changes. If Drive refuses, make a new file and change the row.
- **Sync check**, at the end of every step and when the operator says "sync": for each row, compare the original's version now with Last copied, and list what is missing, stale or unknown. Before replacing a copy, collect its open comments as client input (`client-input`); a copy with comments not yet carried back is never overwritten.
- **Drive to Claude** is client input only: comments on copies, and edits in the client's own Drive files, go through `client-input`.

### Key links, where every chat finds them

A project's key links are the project doc, the Drive folder, the diagrams canvas, and for wireframes the repo and its deployment. Each one, the moment it exists, goes into four places:
1. **The brief:** a "Key links" list at the top of the Brief tab, written in full. It is the source of truth.
2. **The handoff:** `claude/handoff.md` in the project's claude.ai Project opens with the same list and the line "All other links: the brief".
3. **The Project's instructions:** Claude can't edit them, so it gives the operator the exact lines to paste.
4. **Account memory:** a chat inside a Project can't write it, so Claude gives the operator one line to save from a chat outside any Project.

Keep one claude.ai Project per client project. A chat can write only into the Project it is in: when a link can't be saved somewhere, say exactly where, never "saved everywhere".

### Content table columns (shared by all steps)

Key (field name in the template data, e.g. `group.support.intro`) · Page and block · Full text, word for word · Source URL · Language · Label (2–4 words) · Heading (≤40 characters) · One line (≤90 characters) · Shown on (phone, tablet, desktop) · Status (from site, shortened, no translation, needed from client) · Notes.

## 5. Diagrams

All of a project's diagrams live as live, editable originals on ONE Claude Design canvas named "<Project> diagrams", side by side, one artboard each; each new diagram is added to that canvas, never a second canvas, a whiteboard, an image or a link card in its place. Its PDF goes into the project's Drive folder (one kind of file only; PNG, SVG or PPTX on request), and the brief links the canvas and the PDF. When a board moves onto the canvas, its stylesheet's `@import` font lines are removed whole and replaced by a font `<link>`: a broken leftover wipes the board's styles.

Steps call `diagram-maker` for their pictures and pass it the finished content: site map, current and planned (`site-map`), profiles board (user-profiles), navigation and categories (card-sort), paths from arrival to action (task-priorities). `diagram-maker` asks for a style first: save the answer in the brief and reuse it for the rest of that project instead of asking again. A new project asks again.

## 6. Lessons

After each step, write the lesson where it applies: in the step skill it concerns, in its recipe here if it concerns one kind of project, or in the log below if it holds for every step. When a log line has held for a while, move it into the rules above. In this public repository, describe clients without naming them ("a nonprofit's support site").

### Log

- 2026-12-02 · all · Building wireframes before the feature list made us rebuild them twice (missing site text, then growth). *Wireframes come last, after the content table.*
- 2026-12-02 · all · "Канва" was read as the Claude Design canvas when Sandy meant the Canva app. *Say Canva, canvas or Claude Design exactly.*
- 2026-12-02 · all · It took five tries to put "the originals on the board": Claude gave images, link cards and questions instead. *Instructions are literal: the thing itself, the first time, no substitutes or shortcuts.*
- 2026-12-02 · all · Diagrams were scattered (a whiteboard, images, two artifacts with the same name). *One Claude Design canvas holds every diagram as a live original; delete stray copies.*
- 2026-12-02 · all · A board moved onto the canvas lost its styles: the `@import` lines had been cut halfway. *Remove them whole; use a font `<link>`.*
- 2026-12-02 · all · Only some formats of a deliverable reached Drive. *Every deliverable goes into Drive and gets a link in the brief.*
- 2026-12-02 · all · The brief's file list missed deliverables made in other chats and files sent only in chat. *Every deliverable, from any chat, goes in the brief's list the moment it's made; a file goes into the Drive folder at once, so it has a link.*
- 2026-12-02 · all · Changing the brief left the documents built on it out of date. *The brief rules: each document names the brief version it's built on, and a brief change updates them with the operator's yes.*
- 2026-12-02 · all · The start questions lived here and would have been asked twice. *The start is its own skill, start-design-project; the umbrella only points to it.*
- 2026-12-02 · all · Each group or service gets its own page; booking a first free step can sit on the home page. *People arrive from a link in a chat and must land on the thing itself.*
- 2026-12-02 · all · Four project kinds (redesign, new site, new feature, one step) didn't sort cleanly into design and redesign. *Ask one question instead: is there something existing the work has to fit into? Yes adds the audit to discovery; discovery runs either way.*
- 2026-12-02 · all · Four files per diagram crowded the Drive folder. *One kind in the folder: the PDF. The live original is on the canvas; other formats are exported on request.*
- 2026-12-02 · all · Updating documents after a brief change would overwrite edits made by hand in Drive. *Read the Drive file as it is now, check for hand edits, and change it only through suggestions.*
- 2026-12-02 · all · After the folder rule changed, Claude asked whether to apply it to the project too. *Apply an agreed skill change to the current project right away.*
- 2026-12-02 · all · The planned site map came straight after the card sort, before anyone knew what each page holds. *The planned site map comes after task priorities and the to-be journeys and blueprints, made with the process flows.*
- 2026-12-02 · all · Task priorities ran before the card sort, so its page-by-page order ranked the current site's pages, which the sort was about to change. *Task priorities come after the card sort. The cards come from the main tasks.*
- 2026-12-02 · all · Discovery was treated as the new-product branch, opposite the audit. *Discovery runs for every project; the audit is part of it when something exists. Profiles, tasks, and the as-is journeys and blueprints are discovery; design takes the tasks as written.*
- 2026-12-02 · all · The order was rebuilt around the tasks: profiles, then user tasks derived from them; the sort from tasks and profiles; task priorities from the sort. *Each step takes what the one before it made.*
- 2026-12-02 · all · Twice a question from Sandy was taken as a yes and two skills were changed. *Answer the question and wait for the word to do it.*
- 2026-12-02 · all · A new task list was patched into one skill at a time, then over-designed with keys and restructured profiles. *Think the whole chain through first, then offer the simplest version.*
- 2026-12-02 · all · After Sandy said to leave the project alone, it was still about to be changed. *Her word on the project overrides the apply-at-once rule.*
- 2026-12-02 · all · The service blueprint was paired with the site map from memory; the sources put it under the journey, from the business's side. *Look the method up and cite it before deciding where it goes.*
- 2026-12-02 · all · Journeys and blueprints were placed from memory. *As-is journeys and blueprints are discovery, assumption-based where there's no research yet, marked as such; the to-be blueprint is compiled from the profiles, the prioritized tasks and the as-is journeys; the site map and process flows are made together, before the content table and wireframes. Sources: Kalbach, Stickdorn, Adaptive Path, Garrett.*
- 2026-12-02 · all · A step that didn't fit the project had no way out. *Every step and every part can be skipped; say what the later steps lose; never invent the missing input.*
- 2026-12-02 · all · The to-be journey was hidden inside the to-be blueprint. *Journeys come twice, as-is and to-be, each its own step with a blueprint under it.*
- 2026-12-03 · all · The wireframes links were "saved everywhere" but missing from the Project where they would be asked for: each Project has its own handoff and memory. *Key links go into the brief, the handoff, the Project's instructions and account memory; say exactly where a link could not be saved.*
- 2026-12-04 · all · Applications don't fit a page-based recipe: their screens are views of objects that change with role and state. *Ask website or application at the start; applications run the model-based recipe (section 2a).*
- 2026-12-03 · all · Deliverables lived in Claude and in Drive with nothing checking that the Drive copies were current; the first check found 8 missing and 2 stale. *One original each, in the project's Artifacts folder; PDF copies in Drive replaced in place; a sync check after every step.*
- 2026-12-04 · all · Sandy said she saw links Claude couldn't find; several long checks ran before anyone asked where. *Ask where she saw it first.*
- 2026-12-04 · application · A profiles board was built from profiles nobody had approved: "you make approved deliverables". *Each deliverable is approved before the next is built from it.*
- 2026-12-03 · all · A link went into the brief's table by counting rows and landed in the wrong row. *Find a table row by its id or its text, never by counting; read the change back.*
- 2026-12-03 · all · A Wireframes folder in Drive muddied where the wireframes live. *Wireframes live in their repo only; Drive holds the documents.*

## Changelog

- 2026-12-02 · First version, written while redesigning a nonprofit support site.
- 2026-12-02 · Checks before handing over, run by a separate reviewer.
- 2026-12-02 · Participants list and card sort board added to project files.
- 2026-12-02 · Rules: lean by default, one way per action. Card sorts replace the participants list in project files.
- 2026-12-03 · Key links in four places (brief, handoff, Project instructions, account memory); one claude.ai Project per client project.
- 2026-12-03 · Originals and copies: the project's Artifacts folder, PDF copies in Drive replaced in place, the sync table and the sync check.
- 2026-12-03 · One open-questions list, in the brief: every step adds to it; sent after the operator's yes; answered through client-input.
- 2026-12-03 · Every skill starts the project when there isn't one; only client-input needs one already started.
- 2026-12-04 · Application recipe: website-or-application question at the start; model-based stages (product model, navigation from the model with a tree test, story map, wireframes, wireflows, coverage check, ship); application files.
- 2026-12-04 · Added the rule "Ask where before searching again" and its log line · Long checks ran before asking where Sandy saw the links.
- 2026-12-04 · No Wireframes folder or Drive copy; two log lines (rows by id, wireframes in the repo) · Sandy: wireframes are in the repo, no unlinked copies.
- 2026-12-04 · Rule: ask where before searching again · Sandy said she saw links Claude couldn't find.
- 2026-12-04 · Changelog moved into the skill as its last section · tight-ship rule 2: every skill has a Changelog as its last section.
- 2026-12-04 · Rule: only approved deliverables, each approved before the next is built from it · a profiles board was built on unapproved profiles.
- 2026-12-05 · navigation-sort renamed card-sort and moved from Design to Discovery, after user-profiles; it no longer reads the as-is journeys, which come after it · Sandy: card sorting belongs in discovery.
- 2026-12-05 · Guiding principle: the table of stages (Double Diamond), methods and deliverables, shown whenever someone asks what the process is · Sandy: "add it to the UX skill as a guiding principle".