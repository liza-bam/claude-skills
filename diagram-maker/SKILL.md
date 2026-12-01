---
name: diagram-maker
description: Draws explanatory diagrams (service blueprints, flows, architecture and system maps, problem-to-decision maps, sequences, before and after) in Sandy Tayts's style, with real pictures instead of boxes, and learns from every correction. Use when someone asks for a diagram, a blueprint, a flow or an architecture picture.
---

# Diagram maker

Draws diagrams a reader can retell without help: people with pictures, systems with logos, AI agents as robots, an arrow for every message with the message written on it, and every choice visible. The style, the parts and the rules are in this folder. The rules grow: each correction becomes a dated rule in `lessons.md`, so the next diagram starts from it.

## Before drawing

1. Read `style.md`, `kinds.md`, `building.md`, `lessons.md` and the parts you will use in `components.md`. Read the lessons every time: they are the corrections already made.
2. Take every fact from its source (the code, the spec, the report, the person), never from memory. For a system, first write an inventory: every part, what it reads, writes and sends. If a fact is missing, ask. Never invent an example value (a name, a price, a number).
3. Choose the kind of diagram from the question the reader has (`kinds.md`, section Choosing). If its kind has no reference example yet, say so: this is the first of its kind.
   - **Ecosystem map** (who surrounds one person and what passes between them): a person sits in the centre, never a company. Draw a half circle with the person at the middle of its base. Rings show how close each actor is, from the inside out: direct contact, main actors, systems. Each phase of the person's work is a spoke, read left to right over the top. Each actor is a round picture on its phase's spoke, inside its ring, with its name and one grey line saying what passes between it and the person. Put people's pictures on people, real logos on companies and generic pictures on tools. A company with its own units around it is an architecture map, not an ecosystem map. Before drawing, research how the method is done (service-design sources) and take the phases from the person's real process.
4. Before drawing, ask in one panel everything you still need: the diagram's own questions and its look. Skip what the person has already said or chosen earlier in this chat.
   - **Panel, where the chat can show an interactive widget** (in Claude, the visual widget tool): show `previews/chooser.html`. Change only the `CFG` block at its top: the topic, and at most three questions this diagram needs, each with "one" (pick one) or "many" (pick any), and sensible defaults in `selected`. Keep the style and icon sections and the summary card as they are. The panel sends the answers back as a message; draw from that message.
   - **Pictures, where there is no widget:** show `previews/styles.png` and `previews/icons.png` in one message (in the Claude app, copy them to the outputs folder and present them), and ask the diagram's questions as a short numbered list. The person answers with numbers, for example "2 and 3".
   - **Words, where pictures can't be shown** (a terminal): list the four styles and four icon sets in one line each and point to the two files in `previews/`.
   - "Up to you", or no answer: style 1 and icons 1, and the defaults for the other questions. Keep the choice for the rest of the chat.
5. Say in one or two lines what the diagram will show, its parts and its caption. Then draw.

## Drawing

- Build the board as one HTML file from `template.html` with `board.css`: every card, arrow and label is its own absolutely positioned element, so it can be moved by hand. Compute positions with a short script, never by eye. Details in `building.md`.
- If the session can make a Claude Design canvas, build on the canvas the same way: same elements, same inline values.
- A decision with different paths ("Yes" leads one way, "No" another) is always its own shape, in every kind of diagram: a diamond with the question inside, and one labelled arrow per answer leaving its corners. Every branch ends in a card; a dead end ends in a "stops here" card with the red cross. In a swimlane the diamond sits in the lane of whoever decides. A question with one answer and no split stays on the arrows: the question on one, the answer on the arrow back. See Choice in `components.md`.
- Use the pictures in `pictures/` as they are. Never redraw, recolour or crop them. For a real system, use its real logo; never draw a look-alike. If a picture is missing, ask for one.
- Export a PNG with a headless browser at 2x (see `building.md`). Look at the PNG before handing it over, then run the checklist in `building.md`.

## Styles

The numbers in the previews:

| | Style | Icons |
|---|---|---|
| 1 | default: `board.css` with `style.md` | `pictures/` |
| 2 | `styles/blueprint/` | `icon-styles/lilac-ink.webp` |
| 3 | `styles/brutalist/` | `icon-styles/red-blue.webp` |
| 4 | `styles/sketch/` | `icon-styles/textured-print.webp` |

The default look is `board.css` with `style.md`. When the person asks for another look, use one of the styles in `styles/` (blueprint, brutalist, sketch) and follow `styles/README.md`. When they ask for another icon set, cut the icons you need from that set's sheet, `icon-styles/<set>.webp` (lilac-ink, red-blue, textured-print), using its index `<set>.json`, instead of taking them from `pictures/`. `icon-styles/README.md` shows how. A style changes how the diagram looks, never the rules in this skill.

## Guided generation

- Do exactly what was asked and nothing else: no growing the board, no restyling neighbours, no fixing other things on the way.
- "A bit wider" means wider, not taller. An example shown on one element applies to all similar elements, evenly.
- If an instruction runs into a limit (doesn't fit, would overlap), say so and ask instead of solving it another way.
- When the person has edited the board by hand, read the file again first and keep their edits.
- When a line or label is unclear to them, reread the source and explain what it means before redrawing. Fix the meaning, not the wording.

## Learning

- **After every correction:** fix it, then add a line to the Log in `lessons.md`: the date, the kind of diagram, the rule in the person's words where possible, and in italics why. If the skill folder can't be written to (as in some apps), give the person the new line to add, or keep `lessons.md` in their project.
- **After an approval** ("this is good"): add the diagram to Reference examples in `lessons.md`, and its layout to `kinds.md` if it's a new kind. Any new part becomes a component in `components.md`.
- **When a rule applies to every kind,** move it into `style.md` or the component's guidelines and leave a short pointer in the log.
- **New pictures** go into the right folder in `pictures/`, cropped tight and plainly named, and get a line in `pictures/README.md`.

## On a page

- The diagram shows; the text explains. Give each diagram a short lead in the text beside it: what it is and why it is there.
- Don't say anything twice: the caption under the board, a figure title on the page and the text beside it must not repeat each other. If the page already has a figure title, export without the caption.
- Titles and captions are plain and descriptive. They say what is drawn, for someone who knows nothing about the project. Never a slogan or wordplay.
