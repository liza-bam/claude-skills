# Claude skills

Skills I made for Claude, by Sandy Tayts: https://sandy.tayts.com

The main set is a UX design process for websites and applications, from the brief to the built product. Each step is a skill of its own; the lead skill, [ux-process](ux/skills/ux-process/), runs them in order and proposes one step at a time. Every picture is drawn with [diagram-maker](diagrams/skills/diagram-maker/).

[How to download and install](#how-to-download-and-install)

## The process

![The UX design process: what users do, the steps in order, and what each step leaves](docs/ux-process.png)

The board has three lanes: what real people do, the steps in order, and what each step leaves. Each step carries its stage of the Double Diamond: Discover, Define, Develop, Deliver.

**The start is the same for every project.**
1. **Brief:** goals, audiences, scope, design preferences and one list of open questions. The brief rules every document after it.
2. **Discovery:** desk research on the company, the product, its value, the alternatives and what users say; the product's ecosystem; then the stakeholders, interviews with them and a workshop. User interviews feed it.
3. **Audit,** only when there is something existing to fit into: every page and every text, word for word, and the current site map.
4. **Profiles and tasks:** a profile of each audience, then the tasks that follow from it, the main ones marked.

**Then a website and an application go different ways.**

*A website*
1. **Navigation:** categories and labels from a card sort, with real people and with sorters simulated from the profiles.
2. **As-is journeys,** one per profile, before, on and after the site; **as-is blueprints** under them for a long service with many people or systems behind it.
3. **Task priorities:** each task at each breakpoint, page by page.
4. **To-be journeys,** from the profiles, the tasks and the as-is journeys, with **to-be blueprints** under them when the service needs them.
5. **Site map and process flows,** together: the planned site and a flow for each main task.
6. **Content:** every text, for each breakpoint.
7. **Wireframes** in code, at four breakpoints, with the site's own text; tested with users.
8. **Visual design and build:** layout, look and the design system in Claude Design, then the built site; prototype testing and UAT with users.

*An application* (at "A" on the board)
1. **As-is journeys and blueprints,** as for a website.
2. **Task priorities** by role and device, and **to-be journeys** per role, with blueprints when needed.
3. **Product model:** the objects, their relationships, the actions each role takes and the screens they need.
4. **Navigation** from the model, checked with a tree test.
5. **Story map:** the activities in order, with release 1 cut out.
6. **Wireframes** from the model: one template per object view, for each role, in every state, with wireflows and a check that every task is covered.
7. **Visual design and build,** as for a website.

Every step can be skipped, and the brief records why. Each step ends with the operator's yes before the next one starts.

## The skills

| Family | Skill | What it does |
| --- | --- | --- |
| [UX](ux/) | [ux-process](ux/skills/ux-process/) | The lead skill: the stages, the recipes for a website and an application, the shared rules and files; proposes the next step and waits for a yes. |
| | [start-design-project](ux/skills/start-design-project/) | Starts a project: a Google Drive folder per stage, one doc with the brief and the case study, the brief copied to Drive. |
| [Discovery](discovery/) | [discovery](discovery/skills/discovery/) | Desk research, the ecosystem, the stakeholders, interviews and a workshop. |
| [UX](ux/) | [product-audit](ux/skills/product-audit/) | Collects what exists: every page, all text word for word in every language, forms, services, broken links, analytics. |
| | [user-profiles](ux/skills/user-profiles/) | Profiles of each audience, the user tasks derived from them, and a profiles board. |
| | [card-sort](ux/skills/card-sort/) | Card sorts for a website's navigation: real people through a UXtweak link and sorters simulated from the profiles; proposed categories and labels. |
| | [user-journeys](ux/skills/user-journeys/) | One journey per profile: as-is in discovery, to-be in design. |
| | [service-blueprint](ux/skills/service-blueprint/) | What happens behind each journey (staff, volunteers, systems), as-is and to-be. |
| | [task-priorities](ux/skills/task-priorities/) | Each audience's tasks on phone, tablet and desktop, turned into page-by-page rules. |
| | [site-map](ux/skills/site-map/) | Site maps, current or planned: every page, what is on it, where every button leads. |
| | [wireframes](ux/skills/wireframes/) | Wireframes in code at four breakpoints, deployed with GitHub Pages, then handed to Claude Design. |
| | [product-model](ux/skills/product-model/) | For applications: objects, relationships, actions by role, ranked attributes, screen templates and flows, in one JSON file with a check script and a board. |
| [Diagrams](diagrams/) | [model-diagrams](diagrams/skills/model-diagrams/) | A product's data model and object model as two standard boards. |
| [UX](ux/) | [client-input](ux/skills/client-input/) | Takes in what a client sends after the start and writes an update of gaps, changes, contradictions, questions and decisions; applies only what is ticked. |
| | [design-presentation-flow](ux/skills/design-presentation-flow/) | The process for a live presentation: every board and a working prototype, from empty templates. |
| | [tight-ship](ux/skills/tight-ship/) | Keeps the skills matched across the Claude account, this repository and each skill's changelog. |
| | [navigation-sort](ux/skills/navigation-sort/) | The card sort under its old name; use card-sort. |
| [Diagrams](diagrams/) | [diagram-maker](diagrams/skills/diagram-maker/) | Draws explanatory diagrams with real pictures instead of boxes, and learns from every correction. |
| [Discovery](discovery/) | [product-purpose](discovery/skills/product-purpose/), [current-state](discovery/skills/current-state/) | Drafts, not used by the process yet: what the product is and why; how it works today and where it breaks. |
| [Others](others/) | [napkin](others/skills/napkin/), [ponytail](others/skills/ponytail/), [founder-board](others/skills/founder-board/) | Skills by other people that I use, under their authors' MIT licenses; sources in [others](others/). |

Not written yet: process flows, the content table and the story map. The process names them; until they exist, those steps are done by hand.

### Rules every skill follows

- Text comes from the product word for word; nothing is invented; a missing fact stays a visible [to confirm] and goes on the brief's open questions.
- Every skill starts the project when there isn't one yet.
- Each deliverable gets a yes before anything is built from it.
- Originals live in Claude; Google Drive holds a PDF copy of each, listed in the brief's sync table.
- Every correction becomes a lesson in the skill it concerns. Lessons describe clients without naming them.

## How to download and install

Install all of them: the steps call each other, and every picture comes from diagram-maker.

**In the Claude app (web or desktop)**
1. Open the [skills release](https://github.com/liza-bam/claude-skills/releases/tag/skills). It holds one ZIP per skill, rebuilt from this repository on every change.
2. Under **Assets**, download the ZIP of each skill, for example `ux-process.zip`. Don't unzip them.
3. In Claude, open **Plugins** in the sidebar (https://claude.ai/plugins), select **Add**, then **Upload plugin**, and choose the ZIP. Repeat for each skill. On accounts that still show **Customize**: Customize › Skills › + › Upload a skill.
4. In a chat, type `/` and pick **ux-process**, or just ask to start a design project.

Your organization may need to allow skills: if Upload is missing, ask its owner.

**In Claude Code**
```
/plugin marketplace add liza-bam/claude-skills
/plugin install ux@sandy-tayts-skills
/plugin install discovery@sandy-tayts-skills
/plugin install diagrams@sandy-tayts-skills
/plugin install others@sandy-tayts-skills
```
Or copy a skill's folder into `~/.claude/skills/`.

**One skill only:** each ZIP has a fixed address, `https://github.com/liza-bam/claude-skills/releases/download/skills/<skill>.zip`, for example https://github.com/liza-bam/claude-skills/releases/download/skills/diagram-maker.zip.

## How this repository works

- **ZIPs are built, not stored.** On every push to `main`, a GitHub Action runs `make-zips.sh` and uploads one ZIP per skill to the `skills` release. To build them locally: `sh make-zips.sh` (they land in `dist/`, which git ignores).
- **Each skill keeps its own Changelog and Lessons** as the last sections of its SKILL.md.
- **The board above** is `docs/ux-process.png`, drawn with diagram-maker.
- **Outside the skills:** `diagrams/gallery/` holds a PDF with one diagram of each of 42 kinds drawn with Diagram maker (https://github.com/liza-bam/claude-skills/blob/main/diagrams/gallery/diagram-gallery-2026-11-30.pdf). `diagrams/icon-library/` holds the originals of the drawn icon sets.
