# Diagram maker

A Claude skill that draws explanatory diagrams in my style and learns from every correction. By Sandy Tayts, UX, product and service designer: https://sandy.tayts.com

**Download the skill:** https://github.com/liza-bam/claude-skills/releases/download/skills/diagram-maker.zip

![A bad update · 2026: a swimlane story drawn with this skill](examples/swimlane-a-bad-update-2026.webp)

## What it draws

Service blueprints, flows, system maps, architecture with checks, problem-to-decision maps, sequences, before and after, rollouts. Every kind uses the same parts:

- **Pictures, not boxes.** People get an illustration, systems their logo, AI agents a robot with their owner's logo as a badge.
- **Arrows that say something.** Each arrow carries its message, written on the line. Blue when a person is at either end, black between systems.
- **Visible choices.** A decision with different paths is a diamond, with a labelled arrow for each answer. A hand marks the steps a person does by hand.
- **Dense and aligned.** Cards in a row share height and top edge, columns line up, and nothing overlaps.

## Styles and icon sets

- **Four looks**, each a style, an icon set, a type and two colours that go together: Default; Blueprint (an engineer's drawing on blue paper, simple outline icons); Neo-brutalism (thick outlines, hard shadows, red and blue icons); Print (warm print colours, serif type, textured icons). See `styles/README.md`.
- **Four icon sets:** the default set (73 hand-drawn icons), simple (3,945 Material Symbols outline icons), red-blue and textured-print (92 icons each). See `icon-styles/README.md`. Full-size originals of the drawn sets: `diagrams/icon-library/` in the repository.

Before it draws, Claude shows a panel in the chat with the questions your diagram needs, the four looks with a folded Adjust row for the icons, the type and the colours, and a card that shows your choice; press "Draw it". Where the chat can't show a panel, it shows two pictures and you answer with numbers ("2 and 3"). You can also name them in your first message: "draw it in the Blueprint look with the red-blue icons".

## Gallery

The gallery (https://github.com/liza-bam/claude-skills/blob/main/diagrams/gallery/diagram-gallery-2026-11-30.pdf) shows one diagram of each of 42 kinds drawn with this skill: swimlanes, service blueprints, journey maps, sequences, state diagrams, org charts, decision trees, timelines, Gantt charts, matrices, Venn diagrams, mind maps, Sankey diagrams, heatmaps, storyboards, exploded views and more.

## How it learns

The skill keeps its own rules in `lessons.md`. When you correct a diagram, Claude fixes it and adds a dated rule: what was wrong, the rule, and why. The next diagram starts from that rule. When you approve one, it becomes the reference example for its kind. A rule that holds for every diagram moves into the style and parts files, so each rule lives in one place; the 53 corrections I made while the first diagrams were drawn are already folded in.

## What's inside

| File | What it holds |
| --- | --- |
| `SKILL.md` | How Claude works: read the rules, take facts from the source, draw, check, learn |
| `style.md` | Colours, type, lines, spacing, cards |
| `kinds.md` | Which layout answers which question |
| `components.md` | Every part with its exact sizes and styles |
| `building.md` | How to build, export and check a board |
| `board.js` | Draws a board's arrows from their two ends and checks the board |
| `check.py` | Lists a board's problems before it is shown |
| `palette.py` | Makes the board's colours from a primary and a secondary colour, and sets sans or serif type |
| `export.py` | Writes a board as PPTX, SVG, PNG and PDF |
| `lessons.md` | Reference examples and the log of corrections |
| `board.css`, `tokens.json` | Design tokens and the parts as CSS |
| `template.html` | A starting board |
| `styles/` | The style sheets of the other looks: blueprint, brutalist, print |
| `previews/` | The choice panel (`chooser.html`), its preview image, and the two pictures used where a panel can't be shown |
| `icon-styles/` | The four icon sets (default, simple, red-blue, textured-print) |
| `icons.py` | Puts the icons a board needs next to it, from any set |
| `examples/` | Diagrams drawn with the skill; `examples/kinds/` holds one approved board for each of 42 kinds |

## How to use it

### 1. Install

- **Claude app (web, desktop):** code execution must be on in Settings > Capabilities. Download `diagram-maker.zip`: https://github.com/liza-bam/claude-skills/releases/download/skills/diagram-maker.zip. In Claude, go to Customize > Skills, click +, then Create skill > Upload a skill, and choose the ZIP. If you already have a skill called diagram-maker, turn it off first so the two don't mix.
- **Claude Code:** `/plugin marketplace add liza-bam/claude-skills`, then `/plugin install diagrams@sandy-tayts-skills`. Or copy the `diagram-maker` folder into `~/.claude/skills/` (for all projects) or into `.claude/skills/` inside one project.

### 2. Ask for a diagram

Open a new chat and describe what the diagram should show, in plain words. Give the facts: who takes part, which systems, what passes between them, where the choices are. For example:

"Draw a service blueprint of how a guest books a house: the guest books on the host's website, the website emails the host, the host confirms, and the guest gets a confirmation email."

You can also point Claude at a source instead: a spec, a report, a repository. Claude takes the facts from it and asks when one is missing; it never makes up names, prices or numbers.

### 3. What happens

1. Claude asks first, in a panel: what the diagram should show, and which style and icons.
2. It reads the skill's rules, picks the kind of diagram that answers your question and tells you in a line or two what it will show and the caption.
3. It builds the board as an HTML file (or on a Claude Design canvas, if your session has one).
4. It checks the board in code and against the skill's checklist, then hands it over as an editable PPTX (opens in Google Slides too), an SVG, a transparent PNG and a PDF, all written by `export.py`.

### 4. Correct it

Say what's wrong, the way you'd tell a colleague: "the confirmation comes before the email", "make the host column wider". Claude changes only that, then writes your correction down as a dated rule in `lessons.md`, so the next diagram starts from it.

- **Claude Code:** the rule is saved in the skill folder by itself.
- **Claude app:** an uploaded skill can't be changed from a chat, so Claude gives you the new line instead. To keep it, add the line to the end of `lessons.md` in your copy of the folder, zip the folder again and upload it in place of the old one.

When you like a diagram, say so. Claude adds it to the reference examples in `lessons.md`, and later diagrams of that kind follow it.

### 5. Add your own icons

Put the new icon (SVG or PNG, cropped tight, plainly named) into its set's folder in `diagrams/icon-library/`, then rebuild that set's sheet and index in `icon-styles/`.

### Update to a newer version

Download the new ZIP and install it the same way. Your own `lessons.md` is replaced, so copy your added lines into the new one first.

## Examples

| Kind | Diagram |
| --- | --- |
| System map | ![Pleasant Street at a glance](examples/system-map-pleasant-street.webp) |
| Flow, top to bottom | ![Five pipeline steps for one area](examples/flow-pleasant-street.webp) |
| Problem to decision | ![Risks of AI agents and the decisions that answer them](examples/problem-to-decision-pleasant-street.webp) |
| Architecture with checks | ![The checks between a host's page and the map](examples/architecture-checks-pleasant-street.webp) |

The examples come from two of my case studies: Pleasant Street (https://sandy.tayts.com/pleasant-street.html) and Digital Hub (https://sandy.tayts.com/dh.html).

## Logos

Logos of real companies aren't included. Use each system's own logo.
