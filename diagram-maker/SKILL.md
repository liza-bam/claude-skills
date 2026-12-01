---
name: diagram-maker
description: Draws explanatory diagrams (service blueprints, flows, architecture and system maps, problem-to-decision maps, sequences, before and after) in Sandy Tayts's style, with real pictures instead of boxes, and learns from every correction. Before drawing it always asks first, in a panel in the chat, what the diagram should show and which style and icons to use. Use when someone asks for a diagram, a blueprint, a flow, a chart or an architecture picture.
---

# Diagram maker

Draws diagrams a reader can retell without help: people with pictures, systems with logos, AI agents as robots, an arrow for every message with the message written on it, and every choice visible. Each correction becomes a rule in this folder, so the next diagram starts from it.

## 1. Ask first, always

Your first reply to a diagram request is the question, never the diagram. Do not draw, plan or research before the person has answered, and read no other file of this skill before the panel is shown: it should appear within seconds.

- **Panel** (where the chat can show an interactive widget, such as Claude's visual widget tool): show `previews/chooser.html`, a few lines that load the panel from jsDelivr; copy them as they are and change only the `CFG` line: the topic and at most three questions this diagram needs, each "one" (pick one) or "many" (pick any), with sensible defaults. The panel also asks for the style, the icons, the font (sans or serif) and two colours (primary and secondary), and sends all the answers back as a message.
- **Pictures** (no widget): show `previews/styles.png` and `previews/icons.png` (in the Claude app, copy them to the outputs folder and present them) and ask the questions as a short numbered list.
- **Words** (a terminal): list the four styles and four icon sets in one line each, then ask for sans or serif and for a primary and a secondary colour.

Skip asking only for what the person has already said or chosen in this chat, or when they say "just draw it". "Up to you" means style 1, icons 1, sans and the default colours. Keep the choice for the rest of the chat.

| | Style | Icons |
|---|---|---|
| 1 | default: `board.css` with `style.md` | `icon-styles/default.webp` |
| 2 | `styles/blueprint/` | `icon-styles/lilac-ink.webp` |
| 3 | `styles/brutalist/` | `icon-styles/red-blue.webp` |
| 4 | `styles/sketch/` | `icon-styles/textured-print.webp` |

How to use a style: `styles/README.md`. Font and colours: unless they are sans and the defaults (primary #4a7fd0, secondary #7a8088), run `python3 palette.py --primary … --secondary … [--font serif]` in the board's folder and link the `look.css` it writes after the style. It derives the rest of the palette from the two colours and checks every contrast. Sketch keeps its handwriting whatever the font. How to cut the icons out of a set's sheet: `icon-styles/README.md`.

## 2. Get the facts

- Take every fact from its source (the code, the spec, the report, the person, an official site), never from memory. Never invent an example value (a name, a price, a number).
- Use real data where it exists and name the source in the caption. Invent numbers only when the person allows it for an exercise, and say so in the caption.
- Real companies get their real logos wherever they help (`style.md`, Iconography).
- For a system, first write an inventory from its code and docs: every part, what it reads, writes and sends, every button with its exact label. Draw only from the inventory.
- If a fact is missing, ask.

## 3. Choose the kind

Pick the kind from the question the reader has (`kinds.md`, Choosing); colour comes last.

- Research the kind first: look up its conventions and best practices and note what defines it (a decision tree uses squares for choices, circles for chance, triangles for results). `kinds.md` has the rules for each kind drawn so far.
- Pick an example that can be drawn well. If the subject needs a picture the icon sets can't give (a smart lock, a machine), choose a subject made of simple, recognisable shapes. Never ship a drawing that doesn't read.
- If the kind has no reference example in `lessons.md`, say so: this is the first of its kind.

## 4. Draw

1. Read `style.md`, `building.md`, `lessons.md` and the parts you will use in `components.md` and `kinds.md`.
2. Say in one or two lines what the diagram will show and its caption.
3. Build one HTML board from `template.html` with `board.css` (and the chosen style sheet) and `board.js`: cards absolutely positioned, arrows declared by their two ends (`building.md`). If the session can make a Claude Design canvas, build there the same way.
4. Use the pictures as they are: never redraw, recolour or crop them. A real system gets its real logo. If the chosen set has no picture for something, take the closest and say which you used; if nothing is close, ask.
5. Run `check.py` until it finds nothing, go through the checklist in `building.md`, look at the PNG, then hand over the four files from `export.py`.

## 5. Correct

- Do exactly what was asked and nothing else: no growing the board, no restyling neighbours, no fixing other things on the way.
- "A bit wider" means wider, not taller. An example shown on one element applies to all similar elements, evenly.
- If a change runs into a limit (doesn't fit, would overlap), say so and ask.
- If the person edited the board by hand, read the file again first and keep their edits.
- If a line is unclear to them, reread the source and explain what it means before redrawing. Fix the meaning, not the wording.

## 6. Learn

- After every correction, add a line to the Log in `lessons.md`: date, kind, the rule in the person's words, and in italics why. If the folder can't be written to (as in the Claude app), give the person the line to add.
- When a rule holds for every diagram, move it into `style.md`, `components.md`, `kinds.md` or `building.md` and take it out of the log, so each rule lives in one place.
- After an approval ("this is good"), add the diagram to Reference examples in `lessons.md`, its layout to `kinds.md` if the kind is new, and any new part to `components.md`.
- New icons: add the original to `icon-library/<set>/` in the repository, then rebuild that set's sheet and index in `icon-styles/`. Keep the skill under 200 files and 30 MB.

## On a page

- The diagram shows; the text beside it explains. Give each diagram a short lead: what it is and why it is there.
- The caption, a figure title and the text never repeat each other. If the page has a figure title, export without the caption.
- Titles and captions are plain and descriptive, never a slogan or wordplay.
- In a set or a gallery, every board gets a title on top: the kind in bold, the topic after a dot ("Funnel · From free trial to paying"). The caption under the board still says what is drawn. A single diagram on a page keeps the caption only.
