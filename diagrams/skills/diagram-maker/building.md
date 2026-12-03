# Building a board

How to build a diagram from this folder so it comes out like the examples in `examples/`.

## Set up

1. Write the story out before drawing: who, what, in which order, which choices.
2. Copy `template.html` next to `board.css` and `board.js`; link the chosen style and `look.css` from `palette.py` after `board.css`, in that order. The board is one `div.dg-board` with `position:relative`, a fixed width (the reference board is 2380 × 2100) and a white background.
3. Put the icons the diagram needs in the same folder with `python3 icons.py <set> <names>` (`icon-styles/README.md`). Use them as they are.

## Place

- Every element is absolutely positioned (`left`, `top`, `width`, `height` in px) inside the board, or inside a frame (lane, step band, legend). Inside a frame, positions are local: absolute position = frame position + local position.
- Frames first, at the board margin (40px) and the full width.
- Cards next, with the classes in `board.css` (or the inline styles in `components.md`). Cards in a row share height and top edge; story columns share a left edge or a centre.
- Arrows are declared, not drawn: `<i class="dg-link" data-from="guest" data-to="site" data-label="…"></i>`, placed after the frames and before the cards. `board.js` draws each one from the cards' real edges once the fonts have loaded: one path with all its bends, the tip 1px short of the card, the line 8px short of the tip, blue when a person is at either end, the label centred on the longest segment (above the line on a short one). Options are listed at the top of `board.js`: the route (straight, across then down, down then across), a fixed line position for parallel arrows, the label's width and place, a dashed line.
- Labels take the background of whatever is under them: add `data-label-class="dg-label--in-lane"` inside a grey lane.
- Notification icons beside what they mark. Then the legend. Then the caption under the board.
- Layer order in the file: frames, plain text, arrows, cards, labels, marks.
- When a group must move together (a step's row, the legend), make it a container with its content inside and coordinates relative to it. Arrows that join two groups stay outside.

## Measure, don't guess

Text widths change the layout. Compute positions with a short script, measure text in the real fonts (after `document.fonts.ready`, or lines land on top of text) before setting card and label widths, give cards `white-space:nowrap` and break lines yourself with `<br>`. After any change to a card, recheck every arrow that touches it.

## Editing by hand

The person may move things on the board or on a canvas. Build so that their edits hold.

- Frames (lanes, bands, the legend block) are svg shapes whose rect fills the box (width and height 100%), so they can be selected and resized; a div frame takes in any label dropped on it and puts it under the arrows.
- Layer order in the file: frames, plain text, arrows, cards, labels, marks, all direct children of the board. After the person's edits, lift labels out of frames, keeping their place, and put them last.
- A group that must move together (a step's row, the legend) is a container with its content inside, layer order kept inside it. Arrows that join two groups stay outside.

## Checks in code

Before showing a board, run `python3 check.py board.html`. It checks the whole board, not a corner, and lists every problem: overlaps; cards closer than 24px; elements outside their lane or past the board edge; a label wider than its box or over an arrowhead; text on a line; a line through a node; margins inside boxes; text contrast 4.5:1; shape contrast 3:1. A screen shown for review may keep its own faults (mark it as a specimen). Fix each one, run it again until it prints none, then look at the PNG.

## Export

Every board ships as a PDF. `export.py` writes four files in one run; the PPTX, SVG and PNG go out only when asked for:

```
pip install playwright python-pptx pillow    # once; then `playwright install chromium`, or set CHROME to an installed Chrome
python3 export.py board.html out             # out/board.pptx, .svg, .png, .pdf
```

- **PPTX:** one 16:9 slide, 13.33 × 7.5 in, the board fitted and centred, so it pastes into any deck and opens in Google Slides. Each card is a group (frame, picture, text), text stays live, each arrow is one line with its head, the diamond is a real shape.
- **SVG:** every part is a vector; arrowheads are drawn triangles, not markers (Illustrator drops the line); fonts are named by their PostScript name (InterTight-SemiBold); pictures are embedded.
- **PNG:** transparent, at 2x, at most 8000 px wide so the chat accepts it (a wider board comes out at a smaller scale). No dark variant.
- **PDF:** one page, text kept as text.

The PPTX and SVG show the right type only where the board's fonts are installed (Inter and Inter Tight, IBM Plex for Blueprint, Space Grotesk for Neo-brutalism, Source Serif 4 for serif type); Google Slides has them all. Blueprint's grid shows in the PNG and PDF; the PPTX and SVG keep its blue paper without the grid. The script reads the board as the browser draws it, so build the board first and check it (above).

For a web page, save the PNG as WebP about 2400px wide. On a Claude Design canvas, use the canvas's own export, never a screenshot of the screen.

## Checklist before handing over

- [ ] The kind of diagram fits the question; the story reads in the right order.
- [ ] Every person has a picture, every system its logo, every agent the robot with its owner's logo.
- [ ] Every arrow has a label, starts on one card's edge and ends 1px from another's; blue with a person at an end, black between systems.
- [ ] Every decision with different paths is a diamond, each answer a labelled arrow, every branch ending in a card; a question with one answer sits on the arrows. Manual steps carry the hand.
- [ ] The checks in code pass. Nothing overlaps, nothing touches; cards in a row share height and top; columns line up; no line through a node or text.
- [ ] Sentence case on cards and labels; uppercase only for lane titles, step titles and LEGEND:.
- [ ] Contrast meets WCAG AA; colour never alone; no dark text on a coloured fill; no beige; no arrow symbols in text.
- [ ] The legend lists every actor, both arrow kinds and every icon used, and nothing else.
- [ ] The caption is under the board.
- [ ] Every value, label and link says exactly what the source says; every card is joined to something.
- [ ] One thing, one name, everywhere it appears.
- [ ] Looked at as a picture (the exported PNG), not only as code.
