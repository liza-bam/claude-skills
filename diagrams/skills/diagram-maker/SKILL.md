---
name: "diagram-maker"
description: Draws explanatory diagrams (service blueprints, flows, architecture and system maps, problem-to-decision maps, sequences, before and after) in Sandy Tayts's style, with real pictures instead of boxes, and learns from every correction. Before drawing it always asks first, in a panel in the chat, what the diagram should show and which style and icons to use. Use when someone asks for a diagram, a blueprint, a flow, a chart or an architecture picture.
---

# Diagram maker

Draws diagrams a reader can retell without help: people with pictures, systems with logos, AI agents as robots, an arrow for every message with the message written on it, and every choice visible. Each correction becomes a rule in this folder, so the next diagram starts from it.

## 1. Ask first, always

Your first reply to a diagram request is the question, never the diagram. Do not draw, plan or research before the person has answered, and read no other file of this skill before the panel is shown: it should appear within seconds.

- **Panel** (where the chat can show an interactive widget, such as Claude's visual widget tool): show `previews/chooser.html`, a few lines that load the panel from jsDelivr; copy them as they are and change only `data-cfg` (JSON in single quotes; write an apostrophe as &#39;): the topic and at most three questions this diagram needs, each "one" (pick one) or "many" (pick any), with sensible defaults. The panel offers four looks, each a style, an icon set, a type and two colours that go together, and Adjust rows to change the icons, the type or the colours. It sends back the look and only what was adjusted.
- **Pictures** (no widget): show `previews/styles.png` (the four looks) and `previews/icons.png` (the four icon sets); in the Claude app, copy them to the outputs folder and present them. Ask the questions as a short numbered list.
- **Words** (a terminal): list the four looks in one line each and say that the icons, the type and the colours can be changed.

Skip asking only for what the person has already said or chosen in this chat, or when they say "just draw it". "Up to you" means look 1. Keep the choice for the rest of the chat.

| Look | Style sheet | Icons | Type | Colours |
|---|---|---|---|---|
| 1 Default | `board.css` only | `default` | sans | primary #4a7fd0, secondary #7a8088 |
| 2 Blueprint | `styles/blueprint/` | `simple` | IBM Plex | its own, on blue paper |
| 3 Neo-brutalism | `styles/brutalist/` | `red-blue` | Space Grotesk | its own |
| 4 Print | `styles/print/` | `textured-print` | serif | teal #1f8a8a, terracotta #c0603a |

Link `board.css`, then the look's style sheet. Get each icon with `python3 icons.py <set> <names>` in the board's folder (`icon-styles/README.md`). Adjusted:

- **icons N**: use that set instead.
- **font serif / font sans**, **colours primary … and secondary …**: run `python3 palette.py` with them (`--font`, `--primary`, `--secondary`; add `--paper "#1b4c88"` on Blueprint) in the board's folder and link the `look.css` it writes last. It derives the rest of the palette from the two colours and checks every contrast. Colours that were not adjusted are the look's own: give those.

## 2. Get the facts

- Take every fact from its source (the code, the spec, the report, the person, an official site), never from memory. Never invent an example value (a name, a price, a number).
- Use real data where it exists and name the source in the caption. Invent numbers only when the person allows it for an exercise, and say so in the caption.
- Real companies get their real logos wherever they help (`style.md`, Iconography).
- For a system, first write an inventory from its code and docs: every part, what it reads, writes and sends, every button with its exact label. Draw only from the inventory.
- If a fact is missing, ask.

## 3. Choose the kind

Pick the kind from the question the reader has (`kinds.md`, Choosing); colour comes last.

- A data model or an object model: use the `model-diagrams` skill, which draws both by hand on this skill's board files and checks.

- Research the kind first: look up its conventions and best practices and note what defines it (a decision tree uses squares for choices, circles for chance, triangles for results). `kinds.md` has the rules for each kind drawn so far.
- Pick an example that can be drawn well. If the subject needs a picture the icon sets can't give (a smart lock, a machine), choose a subject made of simple, recognisable shapes. Never ship a drawing that doesn't read.
- If the kind has no reference example in `lessons.md`, say so: this is the first of its kind.

## 4. Draw

1. Read `style.md`, `building.md`, `lessons.md` and the parts you will use in `components.md` and `kinds.md`.
2. Say in one or two lines what the diagram will show and its caption.
3. Build one HTML board from `template.html` with `board.css` (and the chosen style sheet) and `board.js`: cards absolutely positioned, arrows declared by their two ends (`building.md`). If the session can make a Claude Design canvas, build there the same way. Google Fonts doesn't load in the workspace: get the look's font from npm (`@fontsource/<font>`) and link it with `@font-face`.
4. Use the pictures as they are: never redraw, recolour or crop them. A real system gets its real logo. If the chosen set has no picture for something, take the closest and say which you used; if nothing is close, ask.
5. A link is drawn as a link and a button as a button: never a link shaped like a button. No arrow next to a link or a button, inside or beside it.
6. Run `check.py` until it finds nothing, go through the checklist in `building.md`, look at the PNG, then send the PDF from `export.py`. It also writes the PPTX, SVG and PNG: send those only when asked. The PNG is at most 3000 px on its longer side (this replaces the 8000 px in `building.md`).

## 5. Correct

- Do exactly what was asked and nothing else: no growing the board, no restyling neighbours, no fixing other things on the way.
- One exception: when a fact on the board turns out wrong, correct it without asking, and say what was corrected.
- "A bit wider" means wider, not taller. An example shown on one element applies to all similar elements, evenly.
- If a change runs into a limit (doesn't fit, would overlap), say so and ask.
- If the person edited the board by hand, read the file again first and keep their edits.
- If a line is unclear to them, reread the source and explain what it means before redrawing. Fix the meaning, not the wording.

## 6. Learn

- After every correction, add a line to the Log in `lessons.md`: date, kind, the rule in the person's words, and in italics why. If the folder can't be written to (as in the Claude app), give the person the line to add.
- When a rule holds for every diagram, move it into `style.md`, `components.md`, `kinds.md` or `building.md` and take it out of the log, so each rule lives in one place.
- After an approval ("this is good"), add the diagram to Reference examples in `lessons.md`, its layout to `kinds.md` if the kind is new, and any new part to `components.md`.
- New icons: add the original to `diagrams/icon-library/<set>/` in the repository, then rebuild that set's sheet and index in `icon-styles/`. Keep the skill under 200 files and 30 MB.

## On a page

- The diagram shows; the text beside it explains. Give each diagram a short lead: what it is and why it is there.
- The caption, a figure title and the text never repeat each other. If the page has a figure title, export without the caption.
- Titles and captions are plain and descriptive, never a slogan or wordplay.
- In a set or a gallery, every board gets a title on top: the kind in bold, the topic after a dot ("Funnel · From free trial to paying"). The caption under the board still says what is drawn. A single diagram on a page keeps the caption only.

## Changelog

- 2026-12-04 · PNG at most 3000 px on its longer side · 8000 px was far too large.
- 2026-12-04 · Links drawn as links, buttons as buttons, no arrows next to either · Sandy's standing rule, not yet in the skill.
- 2026-12-04 · Fonts from @fontsource on npm · Google Fonts doesn't load in the workspace, so the board fell back to another font.
- 2026-12-05 · Data and object models go to `model-diagrams` · Sandy wanted the hand-placed, area-grouped model boards in a separate skill.