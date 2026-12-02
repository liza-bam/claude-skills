# Components

The parts every diagram is built from. `board.css` has a class for each; on a Claude Design canvas, write the same values inline.

## Lane
A wide dashed frame that holds one kind of actor: People on top, System below, Legend at the bottom.

- People: fill `lane-people` #edf2f8, border 2.5px dashed `people-blue-deep` #07498f, title PEOPLE top-left at (41, 39), coloured `people-blue-deep`.
- System: fill `lane-system` #f2f3f3, border 2.5px dashed `lane-system-border` #4a4f51, title SYSTEM bottom-left, `ink`.
- Legend: fill and border both `lane-system`, LEGEND: top-left in `legend-title`.
- All three: radius 10px, full board width minus 40px each side (`space-board`), same left and right edges.
- Between People and System leave the message band, about 324px (`space-band`): arrows and their labels live there.
- Lane titles are the only uppercase words besides step titles. Not every diagram needs lanes: see Kinds of diagrams.

## PersonCard
A person in the story: their picture on top, their name or role underneath, inside one card.

- Size: height 184px (`card-person-height`); width fits the name, at least 278px. Same height for every person in a row.
- Picture: 118 × 118 (`picture-person`), cropped tight, no negative margin; gap 6px (`space-picture`) to the name. (The board Dense still uses the older uncropped pictures at 168px with `margin:-26px 0`; with the cropped pictures from this system use 118px.)
- Text: style `card`, sentence case: a name ("Peter") or a role ("Engineer").
- Many people (everyone else, a team): add the stacked edge `box-shadow: 8px 8px 0 -2.5px #f9fafa, 8px 8px 0 0 #333638`.
- Pick the picture that shows the moment: the same person can appear twice with different pictures (Peter with the crash, Peter with the fix).
- People live in the People lane only.

Canvas style, copy as is:
`box-sizing:border-box; background:#f9fafa; border:2.5px solid #333638; border-radius:10px; color:#333638; font-family:'Inter Tight', Inter, sans-serif; font-weight:600; font-size:32px; line-height:40px; padding:10px 8px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px; text-align:center; white-space:nowrap; height:184px`

## SystemCard
A system doing one thing: its logo on the left, what it does on the right, as a short verb phrase.

- Size: height 130px (`card-system-height`); width fits the text. Break a long phrase with `<br>` rather than widening.
- Logo: 72 × 72 (`logo-system`); gap 10px (`space-logo`); padding `0 14px 0 10px`.
- Text: style `card`, sentence case, says what it does ("Sees crash", "Closes ticket"), never the system's name: the logo and the legend name it.
- One card per action. The same system can appear several times in the story.
- Systems live in the System lane only.

Canvas style: the PersonCard style with `padding:0 14px 0 10px; display:flex; align-items:center; gap:10px; height:130px` instead of the column layout.

## AgentCard
An AI agent: the robot with a small logo of the system it belongs to, then what it does.

- Same card as SystemCard (height 130px), but the logo is replaced by a 114 × 84 box: robot 84 × 84 (`robot-agent`), owner's logo 60 × 60 (`badge-agent`) at `right:0; bottom:-10px`.
- Always use the cropped robot `agents/agent` from the default icon set; never the uncropped one, it leaves wide margins. Every logo and robot in one kind of card is the same size.
- Keep the agent and its system apart: the ServiceNow agent "Finds the cause" and ServiceNow itself "Closes ticket" are two cards.
- The other robots in Agents (collector, critic, designer…) are for diagrams of agent networks, where each agent has a job.

## Arrow
A straight line with a filled arrowhead that says who tells whom. Blue between people and systems, black between systems.

- Colour: `people-blue` #4a7fd0 when a person is at either end; `ink` #333638 between systems. No grey arrows.
- Stroke 4px (`stroke-arrow`), round caps and joins.
- Arrowhead marker: `markerWidth="7.5" markerHeight="7.5" refX="4.67" refY="3.33"`, path `M0 0 L6.67 3.33 L0 6.67 Z` filled with the line colour. The marker's path goes inside `<defs>` first; the line `<path>` comes last.
- The line stops 8px (`stroke-gap`, twice the stroke) short of where the tip ends; the tip stops 1px short of the target card's edge. The tail starts on the source card's edge.
- Arrow style is one setting per diagram: straight (across or down, never diagonal), rounded corners, or curved. Each arrow is one path with all its bends and the head at the end.
- Every arrow starts and ends on a card. A person's card is as tall as all the arrows that leave it.
- Parallel arrows keep even spacing.
- Never cross a card or a label. If two arrows would cross, move a card.

## LineLabel
What travels along an arrow, in plain words, sitting on the line itself.

- Style `line-label` (Inter 400, 32/40), colour `label` #5f6468, centred, `padding:4px 0`.
- Background: `board` #ffffff in the message band, `lane-system` #f2f3f3 inside a lane, so the line disappears behind the words.
- A label may take two lines; that keeps columns close. Let the text wrap (`white-space: normal`) so its width can be set by dragging.
- Write the message itself, as the person would read it: "Software Update is the reason. OK to pause it?", "Fixed! We will push update shortly." Sentence case.
- Centre the label across its arrow, so the line runs through its middle. Along the arrow: in the message band of a swimlane, put labels just under the People lane, all on one line, with any notification icon on the arrow below them (as in the reference board); elsewhere, centre it on the arrow. Never let it touch a card or another label (at least 24px, `space-row`), and leave the line showing at both ends.
- A question on one arrow and the answer on the arrow back is how a choice is shown: see Choice.

## Choice
A decision in the story. Two forms, depending on whether the story splits.

**Decision with different paths: a diamond.** When "Yes" leads one way and "No" another, the decision is its own shape, so it is seen at first glance. Use it in every kind of diagram.

- A diamond (`dg-decision` in `board.css`) with the question inside, ending with "?", in the card style. About twice as wide as the question and tall enough for its lines plus room above and below; break a long question with `<br>`. Its corners sit at the middle of each edge of its box, so arrows are measured from the box like any card.
- Markup: `<div class="dg-decision" style="position:absolute;left:…;top:…;width:…;height:…"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><polygon points="50,0 100,50 50,100 0,50"/></svg><span>Host confirms?</span></div>`
- One arrow per answer, leaving a corner of the diamond, each labelled with the answer ("Yes", "No", "No, wait").
- Every branch ends in a card. A dead end ends in a "stops here" card with the red cross (`notifications/error`) on its top-right corner.
- The arrow into the diamond comes from what raises the question. In a swimlane the diamond sits in the lane of whoever decides; arrows from a person or to a person are blue.
- Show the branch nobody takes when it matters to the story.

**Question with one answer: on the arrows.** When someone is asked and the story goes on one way (no split), the question is a LineLabel ending with "?" on the arrow to the person, and the answer is a LineLabel on the arrow back.

- Put the Manual action hand next to the person when a human has to step in.
- Never hide a decision inside a card's text: if someone chooses, the diagram shows the choice.

## StepHeading
A numbered chapter of the story with one or two sentences, set above the column it explains.

- Title: style `step-title` (Inter Tight 800, 44/56), uppercase, "1 · Crash": number, middle dot, one word.
- Text: style `step-text` (Inter 34/48), `ink`, one or two short sentences.
- Left edge of each heading lines up with the first card of its column.
- Three to five steps per diagram. Read left to right in the order things happen.

## NotificationIcon
A small signal placed on the diagram where something happens: an alert, a notice, a step a human must take, a success.

- On the diagram: 96 × 96 (`icon-notification`). In the legend: 56 × 56 (`icon-legend`).
- Alert (red triangle): something broke, someone must act. Heads up (yellow triangle): worth knowing, nothing to do yet. Notification (bell): someone is told. Information (blue "i"): a plain update. Manual action (hand): a person must do something by hand. Success (green check circle; checkbox for a finished task): done.
- Place the icon next to the card or the arrow it is about, aligned to it, never covering a line or text. Same distance every time.
- Every icon used on the diagram appears in the legend row with its word. The words are: Alert, Notification, Information, Manual action, Success.
- Also in the default set's notifications: question (blue "?", a check happens here) and error (red cross, something fails or is stuck), placed at 56px on a card's top-right corner in system maps.

## Legend
The key at the bottom of the board: every actor with what it does, both arrow kinds, and every notification icon used.

- Lives in the Legend lane, full board width, under the System lane.
- A grid: every sample centred in a cell of the same size, columns lined up, the same padding all round; a lone long item spans the row. Samples are drawn shapes, never empty boxes; pale swatches get a frame (the legend is grey).
- Actor rows: legend cards, height 100px (`card-legend-height`), logo or robot 64px (`logo-legend`), badge 46px (`badge-legend`). Two lines: the name, then what it does ("ServiceNow AI agent / finds and fixes problems"). All legend cards the same width, in a grid.
- Arrow samples: a short blue arrow "between system and users", a short black arrow "between systems".
- Notification row: 56px icons, each followed by its word: Alert, Notification, Information, Manual action, Success. Only the icons the diagram uses.
- Every logo, robot, arrow kind and icon on the board appears here; nothing appears here that is not on the board. Never give a picture a role the diagram doesn't show.

## Caption
The diagram's name, written as a caption under the board, never as a title on top of the diagram.

- Style `caption` (Inter 32/40), colour `label`.
- Say what is drawn, for someone who knows nothing about it: what, who, how many steps. "How a guest books a house on the host's website: the website emails the host, the host confirms, and the guest gets a confirmation email". Never a short tag ("Booking · 2026"). Sentence case.
- When two diagrams sit together (2019 and 2026), each keeps its own caption.
