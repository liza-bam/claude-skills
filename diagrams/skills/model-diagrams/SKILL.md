---
name: model-diagrams
description: Draws a product's data model and object model as two standard boards in Sandy's style - base objects on top, grey areas by part of the work, colour by type, hand-placed, no crossing lines.
---

# Model diagrams

Two standard diagrams of one product, drawn the same way:

- **Data model** (entity relationship): each record with its fields, PK and FK marked, crow's-foot ends, each line entering the child card at its FK row.
- **Object model**: each object with what it holds and its actions by role, lines labelled with a verb ("Account has Bank lines").

Both show what exists today and what is to be added, so they can be used to add the missing UI. Use this skill for those two diagrams; `diagram-maker` covers every other kind, and this skill uses its board files, checks and export. In an application project, `product-model` calls this skill to draw its board.

Follow `diagram-maker`'s shared rules (facts from the source only, plain titles, nothing invented). The look is fixed (look 1, no pictures, no lanes), so there is no style question; ask only what the facts leave open.

Do the steps in this order. Each step is done when its last line holds.

## 1. Collect the facts

- Take every object, field, link and action from the source: the code or prototype, the spec, the journeys, the gap list. Never from memory, never invented.
- Mark each field and action as there today or to be added, and name what "today" is (the prototype, the live product).
- Name the scope in the title, like "Data model · accounting staff work", and say in the caption what the scope covers.

Done when every card's content has a source.

## 2. Write model.json

One file per diagram (format below). For each object:

- A plain name the users would say ("User", not "Person"), and a one-line meaning under it ("A line in the chart of accounts: a bank account, a card, income or an expense"). Readers must know what each object is without asking.
- A **type**, coloured on the card header: setup data (what the others refer to) light green, transactions light amber, work items light violet. Text on the headers stays dark; fills stay light.
- An **area**, the part of the work it belongs to, drawn as a grey box. Objects used together sit together (Reconciliation with Account). The base objects (company, user, and what everything else refers to) form the top area.
- Blue (a light tint with a bar on the left) marks only what is to be added.

Every object is linked to something. When a link can't be drawn (a record "about any line"), it is a field on the card and the legend says so.

Done when every object has a meaning, a type and an area, and the legend accounts for every object with no lines.

## 3. Measure the cards

In a work folder holding `board.css` and `board.js` from `diagram-maker` and the fonts (`npm i @fontsource/inter @fontsource/inter-tight`):

    python3 <skill>/scripts/render.py model.json --measure

It writes `measure.json`: each card's height, the height of each field row, and the size of each line label.

Done when `measure.json` lists every card.

## 4. Check what is possible

    python3 <skill>/scripts/planarity.py model.json

It says whether the model can be drawn with the base objects on top and no crossings. It also gives the left-to-right order of the base cards and the order of the links around each card. When the answer is no, at least one jumper can't be avoided: plan where it goes.

Done when you know the order of the top row and how many jumpers there must be.

## 5. Place every card and route every line by hand

No automatic layout: it stacks the areas and can't keep lines from crossing. Write `layout.py` with `scripts/layout_kit.py` (see the examples):

- **Hierarchy:** the base area runs across the top. The other areas stand below it as columns, and each parent sits above its children.
- **Order:** put each base card above the columns it feeds, in the order `planarity.py` gave. Within an area, parents go above children, and a card sits on the side its lines come from.
- **Lines:** square corners only. In a data model, a line enters the child at its FK row, on the side facing the parent, and leaves the parent from the bottom or the side. Nest lines: the one entering lower comes from further out, so lines never cross each other. A link between far corners runs along the top, above the base area, or around the outside. Never route a line through a card or across an area title.
- **Room:** keep 60 px around cards inside an area, and widen an area's padding where lines run inside it. Keep lines apart by at least 40 px.
- **Jumpers:** use one only where step 4 said a crossing is unavoidable, or where avoiding it would mean a far longer line. Keep them as few as possible.

Then run `PYTHONPATH=<skill>/scripts python3 layout.py model.json`, which writes `layout.json`.

Done when every link has a route.

## 6. Draw and check

    python3 <skill>/scripts/render.py model.json layout.json data-model

It writes the board. It prints every crossing (drawn as a jumper) and any label or area title it couldn't place clear.

- Move cards or routes until the crossings are only the planned jumpers.
- Run `diagram-maker`'s checks (`check.py`, or `dgCheck()` in the page) and fix what they report. Margins inside the card are fine for these cards.
- Look at the PNG at full size: no line through a card or a title, every label next to its own line, even spacing.

Done when the crossings match the plan and the checks report nothing else.

## 7. Deliver

- **Canvas:** run `python3 <skill>/scripts/todc.py data-model.html data-model_size.json "<title>" <Name>.dc.html` in the work folder. Add the artboard to the project's diagrams canvas, beside its pair, with a title in `diagram-maker`'s set style ("Data model · <scope>").
- **PDF:** export with `diagram-maker`'s `export.py` and send the PDF only.
- Explain in a few lines what changed and what you decided (a link you added, an object renamed).

Done when both boards are on the canvas and Sandy has the PDFs.

## model.json

```json
{
  "kind": "er",
  "title": "Data model · <scope>",
  "caption": "What is drawn and where it comes from (full web addresses).",
  "legendNote": "What is not drawn and why.",
  "newLabel": "To add: not in the prototype yet", "oldLabel": "In the prototype today",
  "areaNote": "Grey areas: records of one part of the work",
  "types": [{ "id": "setup", "label": "Setup data: what the other records refer to", "fill": "#e2f0e5" },
            { "id": "money", "label": "Transactions: money moving in the books", "fill": "#fbeed6" },
            { "id": "work", "label": "Work items: what people and the agent act on", "fill": "#ece8f8" }],
  "areas": [{ "id": "base", "title": "Companies and users" }],
  "nodes": [{ "id": "account", "name": "Account", "desc": "One-line meaning", "type": "setup", "area": "bank",
              "rows": [["id", "PK", false], ["company", "FK", false], ["type: bank, card, income, expense", "", true]] }],
  "edges": [{ "parent": "company", "child": "account", "fk": "company", "childEnd": "many", "parentEnd": "one" }]
}
```

For an object model, `"kind": "obj"`. Each node has `"attrs": [["text", isNew]]` and `"actions": [["Role", "what they do", isNew]]` in place of `rows`. Each edge is `{ "parent", "child", "label": "verb", "many": "many" | "one" }`, and `"labelOnTop": true` puts a label on a top route. The ends are `one`, `many` and `opt` (zero or one).

## Files

- `scripts/render.py`: measures cards, draws the board, counts crossings, draws jumpers, places labels and area titles, writes the legend.
- `scripts/layout_kit.py`: helpers for `layout.py`: card edges, field rows, routes, and areas from padding.
- `scripts/planarity.py`: whether a crossing-free drawing exists, and in which order.
- `scripts/todc.py`: turns a board into a Claude Design artboard.
- `examples/accounting-staff/`: the reference pair, an accounting staff data model and object model, with their hand layouts.

## Lessons

- 2026-12-05 · data model, object model · The first board had lanes and pictures. *A data model is tables with fields, PK and FK, and crow's feet; no lanes, no pictures.*
- 2026-12-05 · data model, object model · Grid placement crossed lines; automatic layout stacked the areas, crossed lines and sent lines round the board. *Place and route by hand: base objects on top, areas as columns, nested lines; jumpers only where unavoidable.*
- 2026-12-05 · object model · Sandy couldn't tell what Person, Account, Customer and Company were. *Plain names ("User") and a one-line meaning on every card.*
- 2026-12-05 · object model · Four objects had no lines. *Connect every object, or say in the legend why a link isn't drawn.*
- 2026-12-05 · object model · A label sat between two lines and read as the other one's. *Labels go beside their own line, on a stretch no other line shares.*

## Changelog

- 2026-12-05 · First version: data model and object model, hand layout, areas, type colours, meanings, render and layout scripts, reference example · Sandy: "it looks marvelous and I 100% need this in a separate skill".
- 2026-12-17 · The reference example renamed to accounting-staff; the company name and the links to its prototype taken out · no company names or outside links in a shared skill.
