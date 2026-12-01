# Diagram styles

The default style is in `board.css` and `style.md`. Each folder here is another look for the same diagram: it changes colours, lines, cards and type, never the layout rules. Every rule in the skill still holds in every style: a message on each arrow, a diamond at each split, blue arrows when a person is at one end, black between systems.

| Style | Looks like | Good for |
|---|---|---|
| default | Clean cards, soft blue-grey lanes, Inter type | Most diagrams |
| `blueprint` | A technical drawing: grid paper, thin precise lines, dotted links between systems, mono headings | Architecture, systems, engineering audiences |
| `brutalist` | Thick black outlines, hard offset shadows, light blue-grey lanes, Space Grotesk | Presentations and posts that must stand out |
| `sketch` | Drawn by hand: wobbly outlines and arrows, handwritten type | Workshops, early ideas, anything that should invite comments |

## Using a style

1. Build the board as usual with `board.css`.
2. Link the style after it: `<link rel="stylesheet" href="styles/blueprint/style.css">`.
3. Measure text in the style's own fonts (named at the top of its `style.css`). Another font changes the widths, so the layout is worked out again.
4. `sketch` only: put this block once at the start of the board, before anything else:

```html
<svg width="0" height="0" style="position:absolute"><filter id="dg-rough"><feTurbulence type="fractalNoise" baseFrequency="0.015" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter></svg>
```

## Changing a style

All colours sit at the top of each `style.css` as named values (`--lane-people`, `--lane-system`, `--people-blue`, `--ink`). Change one line and the whole diagram follows. Line width, corner radius and shadow are set the same way.
