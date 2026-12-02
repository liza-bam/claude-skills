# Diagram styles

The default style is in `board.css` and `style.md`. Each folder here is another look for the same diagram: it changes colours, lines, cards and type, never the layout rules. Every rule in the skill still holds in every style: a message on each arrow, a diamond at each split, blue arrows when a person is at one end, black between systems.

| Style | Looks like | Good for |
|---|---|---|
| default | Clean cards, soft blue-grey lanes, Inter type | Most diagrams |
| `blueprint` | An engineer's drawing on blue paper: a white grid, white lines and words, light cards with rounded corners, arrows with rounded bends, mono headings | Architecture, systems, engineering audiences |
| `print` | The default board in warm print colours, teal and terracotta, with serif type | Reports, essays, editorial pages |
| `brutalist` | Thick black outlines, hard offset shadows, light blue-grey lanes, Space Grotesk | Presentations and posts that must stand out |

## Using a style

1. Build the board as usual with `board.css`.
2. Link the style after it: `<link rel="stylesheet" href="styles/blueprint/style.css">`.
3. Measure text in the style's own fonts (named at the top of its `style.css`). Another font changes the widths, so the layout is worked out again.

## Changing a style

All colours sit at the top of each `style.css` as named values (`--lane-people`, `--lane-system`, `--people-blue`, `--ink`). Change one line and the whole diagram follows. Line width, corner radius and shadow are set the same way.
