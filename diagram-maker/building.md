# Building a board

How to build a diagram from this folder so it comes out like the examples in `examples/`.

## Set up

1. Write the story out before drawing: who, what, in which order, which choices.
2. Copy `template.html` next to `board.css`. The board is one `div.dg-board` with `position:relative`, a fixed width (the reference board is 2380 × 2100) and a white background.
3. Cut the icons the diagram needs out of the chosen set's sheet into the same folder (`icon-styles/README.md`). Use them as they are.

## Place

- Every element is absolutely positioned (`left`, `top`, `width`, `height` in px) inside the board, or inside a frame (lane, step band, legend). Inside a frame, positions are local: absolute position = frame position + local position.
- Frames first, at the board margin (40px) and the full width.
- Cards next, with the classes in `board.css` (or the inline styles in `components.md`). Cards in a row share height and top edge; story columns share a left edge or a centre.
- Arrows after the cards, measured from the cards' real edges: one `<svg>` per arrow, `overflow:visible`, one `<path>` with all its bends, marker in `<defs>` first and the path last. The line stops 8px short of the tip, and the tip stops 1px short of the target card. Give each arrow `role="img"` and an `aria-label` saying from whom to whom and what.
- Labels on the arrows, centred, with the background of whatever is under them.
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

Before showing a board, run these checks in code on the whole board (size the browser to the full board, not a corner): overlaps; cards closer than 24px; elements outside their lane or past the board edge; a label wider than its box or over an arrowhead; text on a line; a line through a node; margins inside boxes; text contrast 4.5:1; shape contrast 3:1. A screen shown for review may keep its own faults (mark it as a specimen). Then look at the PNG.

## Export

Every board ships as four files:

- an editable PPTX, one 16:9 slide 13.33 in wide, that also opens in Google Slides: each card a group of frame, picture and text, text live, one line per arrow, the diamond a real shape;
- an SVG: arrowheads drawn as triangles, not markers (Illustrator drops the line), fonts named by their PostScript name (InterTight-SemiBold);
- a transparent PNG at 2x;
- a PDF, with text kept as text.

No dark variant: the PNG stays transparent. The script that writes all four files is being rewritten; until it is in this folder, hand over the PNG and the PDF (below) and say which files are missing.

The PDF and the PNG: open the board in a headless browser at 2x, print it to one page, then screenshot the board element without its background. With Playwright (`pip install playwright`, then `playwright install chromium`; or pass `executable_path` to an installed Chrome):

```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(device_scale_factor=2)
    pg.goto("file:///path/to/board.html"); pg.wait_for_timeout(500)  # fonts
    w, h = pg.evaluate("[board.offsetWidth, board.offsetHeight]")
    pg.add_style_tag(content=f"@page{{size:{w}px {h}px;margin:0}} html,body{{margin:0;height:{h}px;overflow:hidden}}")
    pg.pdf(path="board.pdf", print_background=True, prefer_css_page_size=True)  # one page, text stays text
    pg.add_style_tag(content="html,body,#board{background:transparent!important}")
    pg.locator("#board").screenshot(path="board.png", omit_background=True)  # transparent PNG
```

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
