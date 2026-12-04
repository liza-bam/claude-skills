# Kinds of diagrams

Diagrams differ. "A bad update · 2026" is a swimlane story; other questions need other layouts. The parts stay the same (cards, pictures, arrows with labels, notification icons, legend, caption); the arrangement follows the question the reader has.

## Swimlane story (service blueprint)

*Who did what, and who told whom, over time.* The reference diagram: `examples/swimlane-a-bad-update-2026.webp`.

- Step headings across the top, one per chapter, left to right.
- People lane, message band, System lane, Legend lane, full board width.
- People cards in the People lane, system and agent cards in the System lane, under the moment they act.
- Blue arrows cross the message band; black arrows stay inside the System lane.
- Notification icons where something breaks, someone is told, a human must act, or it is done.
- Maximum density, for every swimlane: no empty columns; a column only as wide as its cards and labels; steps that don't depend on each other share a column; a lane takes a second row before the board gets wider; a decision column is wider and its diamond narrower, so the arrow labels fit; lane titles sit at the top of their lane, not in a column of their own.

## Flow (process with choices)

*What happens next, and what if.* For onboarding, a booking, a request from start to finish.

- One row of steps left to right. Wrap to a second row only below the first, never back to the left.
- Each step is a card: a person, a system or an agent, with its picture.
- Every decision with different paths is a diamond (Choice), one labelled arrow per outcome, each leading to a card; a branch that ends ("no, stop") ends in a "stops here" card.
- A flow too wide to read in one look turns top to bottom (below).
- Lanes are optional. Use them when it matters who does each step.

### Flow level 1, top to bottom (who does each step)

*One pass through a pipeline: the steps, who does each one, what passes between them, what each costs.* First drawn for Pleasant Street: `examples/flow-pleasant-street.webp`.

- Steps are rows, top to bottom, numbered ("1 · Plan"); columns are the actors (the person, Script, AI agents) and, on the right, a cost column. Narrow and dense: card width ~420, gap between columns ~270.
- The main work goes down one column (the script), one black arrow per step, labelled with what passes on. Inside a row, a pair of arrows (one each way) joins two actors, labels on the line (above: what goes; below: what comes back). The person's arrows are blue.
- Each step sits on its own grey band (#f2f3f3, radius 10, no border) that is a container: everything in the row is inside it, so dragging the band moves the row. The arrows between steps stay outside, in white gaps. Labels inside a band are grey.
- The result (the live site) sits below the last step, under the main column.
- A full legend strip under the diagram, itself a container: the colours with what each actor does ("Script, runs each step"), blue and black arrows ("What Sandy does", "What passes on"), and the three marks.
- The caption says what the diagram shows, for someone who has never heard of the project: "How Pleasant Street collects homes in one area, such as a town: five steps, who does each one (Sandy, a script or an AI agent) and what each step has cost so far".

## Architecture map

*What is connected to what, and what flows between them.* For a set of systems or an agent network.

- System and agent cards only, grouped in lanes by owner or layer (a lane per team, per company, per layer). People only at the edges, where they use the system.
- Arrows are black and carry what moves ("ticket", "laptop settings", "crash report"), not a sequence.
- Agent networks: one robot per job (Agents: collector, researcher, writer, critic, designer, integrator, orchestrator), the orchestrator in the middle.
- No step headings: an architecture map has no time.
- Even level 1 shows the real system: its named parts, what passes between them and the records each part writes, from the inventory.
- A pipeline: three columns. People and sources on the left, what runs in the middle from top to bottom, records in a grey lane on the right; no line crosses.
- Keep three things apart. A person's action is a blue arrow labelled with a verb, ending on the real button. What a screen shows is a list inside its card, never an arrow at the person. Data that moves is a black arrow labelled with a noun, and where it is kept is a record card.
- A human in the loop: draw exactly what reaches the person and what goes back, from the source, and close the loop with their answer. Never imply an approval that doesn't exist.

## System map (architecture at a glance)

*How the whole system works, for a reader who is not an engineer, in one look.* First drawn for Pleasant Street: `examples/system-map-pleasant-street.webp`.

- Built from an inventory of the code (every part, what it reads, writes and sends), never from memory. Then cut to the few parts a reader needs.
- The person on the far left, outside every frame. Their arrows are blue, labelled with one or two verbs (reviews, starts work, approves, unblocks), and end on one console card. The person's card is as tall as the arrows that leave it.
- The console is one card: what it shows and what it does by itself, in plain words. No buttons listed.
- What runs: one column, top to bottom, five or six steps, every card the same size, two lines of plain words. AI helpers are a robot picture inside the step they help, not cards of their own.
- Records: a column of their own in a white dashed frame inside the system's frame, each card the same size: the file name small and grey, a plain name under it ("Status of every area"). Each record sits on the row of the step that writes or reads it, joined by a short labelled arrow. The console reads the records and writes decisions with one pair of arrows to the frame.
- The outside world (web sites, the live site) in a white dashed frame on the right, one card per row, arrows to the step that uses it.
- A loop back ("source missed: search again") is a bent arrow beside the column.
- Arrow labels are short nouns for data and verbs for actions, on the line, in one or two lines so the columns stay close.
- Frames: the system's ("On Sandy's Mac") tinted grey; frames inside it and outside it white.
- Margins even everywhere: 24–32 px inside frames, the same gap between every row.
- Colour by group, pale fills with dark text, the 2.5px ink border kept: people and their console #e3ecf9; script #def2f6; AI agent #ece6f8; record #fff3c4; result #dff2e3; on the web #ffffff. A legend on the left, under the person: the six colours, then the three marks.
- Marks, 56px, on a card's top-right corner (or beside a label): a green check on a result, a blue question mark where a check happens, a red cross where something gets stuck or fails.

## Problem to decision

*Which problem each decision answers.* Example: `examples/problem-to-decision-pleasant-street.webp`.

- Problems on the left, decisions on the right, lines labelled with what each decision achieved.
- Each line and its label say exactly what the source says: link a problem to a decision only where the source links them, and check what a number measures before using it.
- Order the decision rows so no line crosses another; a second line from one problem bends down into an empty row.
- A trade-off that isn't a problem goes on its own full-width card below, with the heads-up icon.
- No legend.

## Architecture with checks (level 2)

*Where each check sits and where a failure goes.* Example: `examples/architecture-checks-pleasant-street.webp`.

- The parts in run order, top to bottom. Checks are small gates with an icon and a question on the line they guard; failures are coloured return arrows to where the work goes back.

## Sequence

*Who says what to whom, in order*, when the order of many messages is the point.

- Actors across the top as cards (people with pictures, systems with logos), each with a thin ink line straight down.
- Messages are horizontal arrows between those lines, top to bottom in time order, each with its label. Blue when a person is at either end, black between systems.
- Notification icons beside the message they belong to.
- A busy bar on the lifeline while an actor works; replies dashed; labels above the line; options in an "alt" frame.

## Before and after

*What changed.* For example the same incident in 2019 and in 2026.

- Two complete diagrams of the same kind, side by side or one above the other, at the same scale and with the same lanes, so the same actor sits in the same place.
- Each keeps its own caption ("A bad update · 2019", "A bad update · 2026").
- One shared legend if the actors are the same; otherwise one each.
- Or one board: the same layout, step under step; gone steps stay faint and crossed out with what replaced them; the difference counted at the row's end.

## Rollout or timeline

*What happens in which phase.*

- Phases as step headings across the top, left to right, each with its dates or its trigger.
- Under each phase, the people, systems and agents that start, change or stop, as cards.
- Arrows only where one phase hands something to the next.
- A timeline keeps spacing true to time: eras as bands, events above and below on two levels, ten at most.

## Ecosystem map

*Who surrounds one person, how close each one is, and what passes between them.* First drawn for a Walmart Marketplace seller.

- A half circle. The person sits at the middle of its base, larger than everyone else.
- Rings from the inside out: direct contact, main actors, systems. Ring names sit on the baseline.
- One spoke per phase of the person's work, read left to right over the top, with the phase name at the spoke's end.
- Each actor is a round picture on its phase's spoke, inside its ring, with its name and one grey line saying what passes between it and the person.
- People get people's pictures, companies their real logos, tools generic pictures.
- A company with its own units around it is an architecture map, not an ecosystem map.
- Before drawing, find out how the method is done (service-design sources) and take the phases from the person's real process.
- Later: an "i" mark on an actor links to their profile.

## Route map (transit diagram)

*Which lines run where, and where they meet.* First drawn for Amtrak: `examples/route-map-amtrak.webp`.

- Built from the operator's own route list, every route on it, each stop named as the source names it. Show the main stops and the places where lines split; leave out smaller stops to make room for names.
- Lines run at 0, 45 or 90 degrees. Keep each city roughly where it is on the map, but give crowded regions more room. Say in the caption that it is not to scale.
- Colour by kind of service (primary and secondary), not one colour per line. Each line's name is written once beside it, in a darker shade of its line colour, where it runs alone or on the outside of a bundle. Use two lines for long names in tight spots.
- Lines that share track run side by side in a bundle. Order them by where they go next, so they don't cross where the bundle splits.
- Stops are white circles with an ink outline. Where several lines stop together, the circle stretches across the whole bundle. Hub names are bold.
- Station names never touch a line, a stop or another name. Check this in code, not by eye.
- Legend: one line sample for each kind of service, a single stop and a shared stop. The caption gives the date, the route counts, what is not shown, and the source.

## More kinds

Rules for the other kinds drawn so far. Each has an approved board in `examples/kinds/`, named by number and kind: open it and match it. Charts, funnels, Sankey diagrams, heatmaps and tile maps: read the dataviz rules first.

- **Service blueprint (classic):** lanes evidence, customer, frontstage, backstage, support; the three lines named between lanes; one column per step.
- **Journey map:** the lens on top (who, scenario, expectations); rows doing, thinking (quotes), feeling (one line through the phases), pain points, ideas.
- **State machine:** rounded states, black start dot, ringed end dot; arrows say the event that moves it on.
- **User flow:** screens as simple wireframes, the tapped button in blue, the action on the arrow.
- **Information architecture:** utility, global and local navigation, search and filters, content types with tags and the links between them.
- **Org chart:** solid = reports to, dashed = works with; teams as stacked cards in bands by place.
- **Decision tree:** squares for choices, circles for chance (each branch with its %), triangles for results; each node's worth under the line coming in; best path thick; numbers computed in code.
- **ER diagram:** fields listed, PK and FK marked, crow's foot ends entering at the FK row.
- **Treemap:** squarified, nested in group bands with totals; each tile name, $ and %.
- **Network graph:** nodes on a circle in groups, sized by links; ties bundled toward their group; colour = kind of tie; white casing on every line.
- **Data flow (Gane and Sarson):** outside entities square, processes rounded and numbered, stores open-ended with a code; data never goes straight between a store and an outside entity.
- **Gantt:** dates and critical path computed in code; critical path coloured; today line; milestones as diamonds; only the critical chain drawn as arrows; a "waits for" column for the other dependencies.
- **Roadmap (Now, Next, Later):** columns by confidence, rows by theme in its colour; items are problems with evidence; border style shows confidence.
- **2×2:** the question first, then the axes; each quarter an action named in its corner with who acts; items as chips with pictures.
- **Comparison table:** products as columns, questions as rows in groups; mark only differences (best framed green with a check and a word, the one to watch yellow); badges at the bottom of the cell so values line up.
- **Venn:** two or three sets; fill the middle first; show every region, an empty one labelled; see-through fills.
- **Positioning map:** axes customers choose by, both ends named; brands as logo tiles coloured by type; one gap in a dashed box; no tile on an axis.
- **Mind map:** one picture in the centre, one colour per branch, curved branches that thin out, short words on the leaves.
- **Affinity map:** themes in people's words, notes coloured by kind (said, did, noticed), dots counting people; a picture on every theme.
- **Empathy map:** the person in the middle; Says, Thinks, Does, Feels; pains and gains below; faces showing feelings, logos for tools.
- **Fishbone:** the problem with its size in the head; six coloured bones with a picture each; every cause with its reason under it.
- **Opportunity solution tree:** outcome as a number on top, opportunities in the customer's words, the chosen one heavier, solutions and tests below; branches not being worked on dashed and grey.
- **Charts (bar, line, dots):** ranked bars with the value at the tip; lines labelled at their ends; one emphasised point instead of more colours.
- **Funnel:** bars from one left edge with a faded tail for each loss and the reason after it.
- **Sankey:** bands coloured by who receives, ordered to avoid crossings.
- **Heatmap:** one hue, no numbers in cells, notes above the grid.
- **Tile map:** every state one tile, real data, white text on the dark steps.
- **Infographic:** the finding as the headline; count with pictures (one drop = one gallon); big numbers with a picture each; one practical tip.
- **Storyboard:** who and the scenario on top; the same person in every frame; a stage band per frame; a speech bubble with a small face of who speaks; one or two lines of caption.
- **Exploded view:** the parts in assembly order on one axis, spaced so none hides another, each at its real size; leader lines from each part to its label; what each part does.
- **Annotated screenshot:** numbers outside the screen, level with the fault; the fault outlined in the note's colour; notes beside the screen in the same order; include what works.

## Choosing

Ask what the reader wants to know. Who did what over time: swimlane story. What happens and what if: flow. What talks to what: architecture. The exact order of messages: sequence. What changed: before and after. When: rollout. Why each decision was made: problem to decision. If the request does not say, ask.
