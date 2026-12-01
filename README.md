# Claude skills

Skills I made for Claude, by Sandy Tayts: https://sandy.tayts.com

| Skill | What it does |
| --- | --- |
| [Diagram maker](diagram-maker/) | Draws explanatory diagrams (service blueprints, flows, system maps, problem-to-decision maps) with real pictures instead of boxes, and learns from every correction. |

## Install a skill

- **Claude app:** download the skill's ZIP. The ZIPs sit at the top of this repository; for Diagram maker it's https://github.com/liza-bam/claude-skills/raw/main/diagram-maker.zip. In Claude, go to Customize > Skills, click +, then Create skill > Upload a skill, and choose the ZIP.
- **Claude Code:** copy the skill's folder into `~/.claude/skills/`.

How to use each skill, step by step, is in its own README, for example [Diagram maker: How to use it](diagram-maker/README.md#how-to-use-it).

## Gallery

`gallery/` holds a PDF with one diagram of each of 42 kinds drawn with Diagram maker: https://github.com/liza-bam/claude-skills/blob/main/gallery/diagram-gallery-2026-11-30.pdf. It stays out of the skill ZIP.

## Icon library

`icon-library/` holds the originals of the drawn icon sets: the default set as SVGs with a description of each picture, and lilac-ink, red-blue and textured-print as full-size PNGs, 92 icons each. Lilac-ink is no longer in the skill; the simple set in the skill is Material Symbols. They stay out of the skill ZIPs, which carry each set as one sheet.
