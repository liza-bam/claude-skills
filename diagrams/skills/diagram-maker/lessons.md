# Lessons

Read this before every diagram. It holds the approved examples and the corrections not yet folded into the other files.

## Reference examples

The approved board for each kind. When building that kind, open it and match it.

| Kind | Example | Approved |
| --- | --- | --- |
| Swimlane story | "A bad update · 2026", `examples/swimlane-a-bad-update-2026.webp` | 2026-11-28 |
| System map | "Pleasant Street at a glance · 2026", `examples/system-map-pleasant-street.webp` | 2026-11-28 |
| Flow, top to bottom | Pleasant Street, one area through five steps, `examples/flow-pleasant-street.webp` | 2026-11-29 |
| Problem to decision | Pleasant Street, risks of AI agents and the decisions that answer them, `examples/problem-to-decision-pleasant-street.webp` | 2026-11-29 |
| Route map | "Amtrak routes · December 2026", `examples/route-map-amtrak.webp` | 2026-12-01 |
| Every other kind | One board of each of the 42 kinds in the gallery, `examples/kinds/`, named by number and kind (`22-gantt-chart.webp`, `36-sankey-diagram.webp`) | 2026-11-30 |

Examples approved before 2026-11-30 show decisions on arrows only. For a decision with different paths, draw the diamond (Choice in `components.md`).

## Log

New corrections go here, one line each: date · kind · the rule, in the person's words where possible · *why, in italics*. When a rule holds for every diagram, move it into `style.md`, `components.md`, `kinds.md` or `building.md` and delete it here.

The 53 corrections made from 2026-11-28 to 2026-12-01, and the rules from drawing the 42 kinds on 2026-11-30, are already folded into those files.
- 2026-12-01 · panel · The chat restyles native form controls. Draw the control yourself (a colour circle, a button) and lay the native input over it, invisible and filling the tile. *The colour inputs came out as stretched ovals with the words squeezed.*
- 2026-12-02 · site map · Crawl the whole site, every level, before drawing: follow every link from every page (sitemap.xml included), the hidden sections and pop-ups, and the booking and social pages that link back. *The first map only read each page's own links, one level deep.*
- 2026-12-02 · flow · A step that calls another skill as its own part (an audit that draws its site map) shares one grey band with it, and the next arrow leaves the band. *The arrow from the step card alone read as if the next step started before the part was done.*
- 2026-12-02 · flow · Each step lists its deliverables in a block of its own (record colour, "Deliverables", one line each with where it is kept). *Deliverables written as small lines inside the step card weren't seen as deliverables.*
- 2026-12-02 · flow · When every step waits for the same approval, don't mark it on every arrow, neither words nor an icon. *"It IS the manual flow": the mark repeated on each arrow says nothing new.*
- 2026-12-02 · all · Send the PDF only; PPTX, SVG and PNG on request. *Four files per diagram crowded the project folder; the live original on the canvas covers editing.*
- 2026-12-02 · flow · A process diagram shows the process, not how far the tools behind it are built: no "not written yet" marks. *The reader needs the flow; build status is a separate question.*
- 2026-12-02 · flow · A branch that bends twice (out of a diamond's side, down past other rows, into a card's side) can't be drawn by `board.js`'s routes, which bend once; a route that starts off the card leaves the line floating. *Draw that one arrow as its own path with its head and label, and check it in the PNG.*
- 2026-12-02 · flow · A process with stages gets a stage heading in the free column beside the stage's first step (DISCOVERY, DESIGN), with one line of what the stage is. *The reader sees where one stage ends and the next begins.*
- 2026-12-02 · flow · Two steps that each make a diagram (journeys, then blueprints) were drawn side by side with one arrow to the maker. *They follow each other, stacked in the flow, and each gets its own arrow to the tool that draws it.*
- 2026-12-03 · all · A Claude Design artboard is at most 8000 px tall; a taller board is cut off at the bottom. Keep board and caption within 8000 (put the legend in an empty corner, or tighten rows). *The skill set board grew to 8350 px and its legend was cut.*
- 2026-12-04 · all · "Text AS LARGE AS POSSIBLE, so it doesn't get too small in the cases"; no exact number. *A fixed 1/100 of the width made boards unreadable once shrunk into a case page; size for the final width instead.*
- 2026-12-04 · swimlane · "Dense", "work on max density", no exact numbers. *A nine-column onboarding left 18 px gaps and wrapped every card; stacking two steps and dropping the label column fixed it.*
- 2026-12-04 · architecture · Merging data lines ran along the backend band's dashed border: "ugly". *Merge in the gap, outside the band.*
- 2026-12-04 · flow · Hand-drawn wireflow arrows crossed their own labels; `check.py` checked only `board.js` arrows. *check.py now checks every line against every text.*
