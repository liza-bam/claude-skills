# Claude skills

Skills I made for Claude, by Sandy Tayts: https://sandy.tayts.com

They come in families. Each family is a folder with its skills under `skills/`, and each skill is a folder you can install on its own.

| Family | Skill | What it does |
| --- | --- | --- |
| [Diagrams](diagrams/) | [diagram-maker](diagrams/skills/diagram-maker/) | Draws explanatory diagrams (service blueprints, flows, system maps, problem-to-decision maps) with real pictures instead of boxes, and learns from every correction. |
| [UX](ux/) | [ux-process](ux/skills/ux-process/) | Runs a UX project (redesign, new site, new feature, application): picks the recipe, keeps the shared rules and files, proposes the steps one at a time. |
| | [start-design-project](ux/skills/start-design-project/) | Starts a project: the Google Drive folder with Discovery inside, and one doc with the brief and the case study; the brief rules every document after it. |
| | [product-audit](ux/skills/product-audit/) | Collects what already exists: every page, all text word for word in every language, forms, services, broken links, analytics, the brief. |
| | [site-map](ux/skills/site-map/) | Draws a site map, current or planned, with diagram-maker: every page, what is on it, where every button leads. |
| | [user-profiles](ux/skills/user-profiles/) | Researches each audience and writes profiles, then a profiles board with diagram-maker. |
| | [navigation-sort](ux/skills/navigation-sort/) | Runs card sorts: a user sort through a UXtweak link and simulated sorters; proposed categories and labels. |
| | [task-priorities](ux/skills/task-priorities/) | Lists each audience's tasks on phone, tablet and desktop and turns them into page-by-page rules for three breakpoints. |
| | [user-journeys](ux/skills/user-journeys/) | Maps one journey per profile, as-is in discovery and to-be in design, before, on and after the site, with diagram-maker. |
| | [service-blueprint](ux/skills/service-blueprint/) | Draws what happens behind each journey (staff, volunteers, systems): as-is in discovery, to-be in design. |
| | [product-model](ux/skills/product-model/) | For applications: objects, relationships, actions by role, ranked attributes, screen templates and flows, in one JSON file with a check script and a board. |
| | [tight-ship](ux/skills/tight-ship/) | Keeps the skills in sync across the Claude account, this repository and each skill's changelog. |
| | [client-input](ux/skills/client-input/) | Takes in what a client sends after the start, compares it with the brief and the work, and lists gaps, changes, contradictions, questions and decisions; applies only what is ticked. |
| [Discovery](discovery/) | [discovery](discovery/skills/discovery/) | Leads discovery sized to the case (new product, redesign, new feature, process): runs the case's core skills, and the others only when their condition holds. |
| | [product-purpose](discovery/skills/product-purpose/) | Collects what the product is and why, in the client's own words, with a source for every line. |
| | [current-state](discovery/skills/current-state/) | Finds how it works today and where it breaks: tasks walked step by step, tools and data, pain points with sources. |

The UX family is new and still growing: content table comes next. Its skills use diagram-maker for their pictures, so install both families. The Discovery family follows the UX rules and is still being written.

## Install a skill

- **Claude app:** download the skill's ZIP from the [skills release](https://github.com/liza-bam/claude-skills/releases/tag/skills), for example https://github.com/liza-bam/claude-skills/releases/download/skills/diagram-maker.zip. In Claude, go to Customize > Skills, click +, then Create skill > Upload a skill, and choose the ZIP.
- **Claude Code:** add this repository as a plugin marketplace and install a family:
  ```
  /plugin marketplace add liza-bam/claude-skills
  /plugin install diagrams@sandy-tayts-skills
  /plugin install ux@sandy-tayts-skills
  /plugin install discovery@sandy-tayts-skills
  ```
  Or copy one skill's folder into `~/.claude/skills/`.

How to use each skill is in its own folder, for example [Diagram maker: How to use it](diagrams/skills/diagram-maker/README.md#how-to-use-it).

## How this repository works

- **ZIPs are built, not stored.** On every push to `main`, a GitHub Action runs `make-zips.sh` and uploads one ZIP per skill to the `skills` release. To build them locally: `sh make-zips.sh` (they land in `dist/`, which git ignores).
- **Each skill keeps its own Changelog and Lessons** as sections of its SKILL.md. Lessons describe clients without naming them.
- **Outside the skills:** `diagrams/gallery/` holds a PDF with one diagram of each of 42 kinds drawn with Diagram maker (https://github.com/liza-bam/claude-skills/blob/main/diagrams/gallery/diagram-gallery-2026-11-30.pdf). `diagrams/icon-library/` holds the originals of the drawn icon sets: the default set as SVGs with a description of each picture, and lilac-ink, red-blue and textured-print as full-size PNGs, 92 icons each. Lilac-ink is no longer in the skill; the simple set in the skill is Material Symbols. They stay out of the skill ZIPs, which carry each set as one sheet.
