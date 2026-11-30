# Diagram maker

A Claude skill that draws explanatory diagrams in my style and learns from every correction. By Sandy Tayts, UX, product and service designer: https://sandy.tayts.com

![A bad update · 2026: a swimlane story drawn with this skill](examples/swimlane-a-bad-update-2026.webp)

## What it draws

Service blueprints, flows, system maps, architecture with checks, problem-to-decision maps, sequences, before and after, rollouts. Every kind uses the same parts:

- **Pictures, not boxes.** People get an illustration, systems their logo, AI agents a robot with their owner's logo as a badge.
- **Arrows that say something.** Each arrow carries its message, written on the line. Blue when a person is at either end, black between systems.
- **Visible choices.** A decision is a question on one arrow and an answer on each arrow back. A hand marks the steps a person does by hand.
- **Dense and aligned.** Cards in a row share height and top edge, columns line up, and nothing overlaps.

## How it learns

The skill keeps its own rules in `lessons.md`. When you correct a diagram, Claude fixes it and adds a dated rule: what was wrong, the rule, and why. The next diagram starts from that rule. When you approve one, it becomes the reference example for its kind. The log starts with the 44 corrections I made while the first diagrams were drawn.

## What's inside

| File | What it holds |
| --- | --- |
| `SKILL.md` | How Claude works: read the rules, take facts from the source, draw, check, learn |
| `style.md` | Colours, type, lines, spacing, cards |
| `kinds.md` | Which layout answers which question |
| `components.md` | Every part with its exact sizes and styles |
| `building.md` | How to build, export and check a board |
| `lessons.md` | Reference examples and the log of corrections |
| `board.css`, `tokens.json` | Design tokens and the parts as CSS |
| `template.html` | A starting board |
| `pictures/` | People, AI agents, things and places, notification icons |
| `examples/` | Diagrams drawn with the skill |

## Install

- **Claude app:** download `diagram-maker.zip` from this repository. In Claude, go to Customize > Skills, click +, then Create skill > Upload a skill, and choose the ZIP. Code execution must be on in Settings > Capabilities.
- **Claude Code:** copy the `diagram-maker` folder into `~/.claude/skills/`.

Then ask for a diagram, for example: "Draw a service blueprint of how a guest books a house: the guest, the website, the host, and the emails between them."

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
