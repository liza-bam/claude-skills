# Lessons

Corrections made to diagrams, kept as rules so they are not repeated. Read this before building. After every correction, add a line to the Log: the date, the kind of diagram, the rule, and in italics why. When a rule becomes general, move it into `style.md` or `components.md` and leave a short pointer here.

The log below starts with Sandy Tayts's own corrections from the first diagrams this skill drew. Keep them: they are the style. Add your own under them.

## How this system grows

1. A new request is built from what is here. If its kind has no reference board yet (see Reference examples below), say so up front: this is the first of its kind.
2. Every correction becomes a rule in the log below, in Sandy's words where possible.
3. When Sandy approves a diagram ("так хорошо", "this is good"), it becomes the reference board for its kind: add it to Reference examples and to `kinds.md`. New parts it needed (a database, a queue, a decision diamond) become components in `components.md`.
4. New pictures go into the right folder in `pictures/`, cropped tight, named plainly.

## Reference examples

| Kind | Example | Approved |
| --- | --- | --- |
| Swimlane story | "A bad update · 2026", `examples/swimlane-a-bad-update-2026.webp` | 2026-11-28 |
| System map | "Pleasant Street at a glance · 2026", `examples/system-map-pleasant-street.webp` | 2026-11-28 |
| Flow, top to bottom | Pleasant Street, one area through five steps, `examples/flow-pleasant-street.webp` | 2026-11-29 |
| Problem to decision | Pleasant Street, risks of AI agents and the decisions that answer them, `examples/problem-to-decision-pleasant-street.webp` | 2026-11-29 |

Examples approved before 2026-11-30 show decisions on arrows only. For a decision with different paths, draw the diamond (Choice in `components.md`), not the older form.

## Log

- 2026-11-28 · all · The diagram's name is a caption under the board, never a title on top. *A title on top competes with the story.*
- 2026-11-28 · all · Sentence case on cards and labels, no caps lock. *Caps read as shouting and are harder to scan.*
- 2026-11-28 · all · Arrows start and end on cards. People arrows blue, system arrows black; no grey. *Grey arrows looked unfinished.*
- 2026-11-28 · all · Arrowheads small: 7.5px marker, not larger. *Big heads crowded the labels.*
- 2026-11-28 · all · Split an agent from its system: the robot with the system's logo as a badge is the agent; the logo alone is the system. *They do different things in the story.*
- 2026-11-28 · all · Logos and robots the same size in every card of a kind. Crop pictures tight; no wide empty margins. *Uneven sizes look careless.*
- 2026-11-28 · all · Messages and notifications for one moment sit on one line; nothing overlaps anything. *Overlaps make the story unreadable.*
- 2026-11-28 · all · The legend says what each actor does, in a few words. *A list of names explains nothing.*
- 2026-11-28 · all · Show the order of events exactly as it happened: settings change, everyone updates (Peter too), Digital Hub tells Peter, Peter rates, the ticket closes. *A wrong order tells a different story.*
- 2026-11-28 · all · Do only what was asked. Changing the canvas size, card heights or other things unasked broke the layout. *Guided generation: one request, one change.*
- 2026-11-28 · icons · Manual action is a plain black-and-white raised hand with drawn fingers and a white fill over the whole hand. *Outline-only hands looked see-through; stick fingers looked torn off.*
- 2026-11-28 · icons · The heads-up yellow must not be Digital Hub's yellow. *Two meanings for one colour.*
- 2026-11-28 · problem to decision · No legend. Never give a picture a role the diagram doesn't show. *The legend invented jobs for the robots.*
- 2026-11-28 · problem to decision · Every line and label says exactly what the source says: link a problem to a decision only where the case links them, and check what a number measures ("discarded photos", not "wrong photos"). *A row that mixed two stories could not be understood, even by the person who built the system.*
- 2026-11-28 · problem to decision · Order the decision rows so no line crosses another; a second line from one problem bends down into an empty row. *Crossing lines read as links that aren't there.*
- 2026-11-28 · problem to decision · A trade-off that isn't a problem gets one full-width card below the rows, with the heads-up icon. *A loose paragraph wrapped badly and looked orphaned.*
- 2026-11-28 · architecture · Human in the loop: draw exactly what reaches the person and what goes back, from the source (PIPELINE.md, Publishing), and close the loop with their answer. In Pleasant Street nothing waits for approval: Sandy sends "Continue, within a budget", gets "only what's stuck or scarce", sends an "answer". *An arrow of checked homes to Sandy with nothing coming back implied an approval that doesn't exist.*
- 2026-11-28 · architecture · Even level 1 shows the real system: its named parts (console, runner, agents, steps, publishing), what passes between them, and the records each part writes, taken from the code and its docs. *Four abstract boxes said nothing about Pleasant Street.*
- 2026-11-28 · architecture · Layout for a pipeline: three columns. People and sources on the left, what runs in the middle from top to bottom, records in a grey lane on the right. *Data flows down, inputs come from the left, outputs go right; no line crosses.*
- 2026-11-28 · architecture · Keep three things apart. A person's actions are blue arrows labelled with verbs, ending on the real buttons. What a screen shows is a list inside its card, never an arrow at the person. Data that moves is a black arrow labelled with a noun, and where it is stored is a record card. *"Stuck and scarce areas" drawn as an arrow at Sandy made them look like her input; they are on the console, and she acts on them.*
- 2026-11-28 · architecture · Every card says what the thing is, not a vague name: "Listing sites: tourism boards and managers", "Hosts' websites, a page per home". Group cards by where they live (on Sandy's Mac, on the web). *Boxes without meaning are just boxes.*
- 2026-11-28 · all · Before drawing a screen's buttons, open the real screen and its code and copy the labels exactly. Each card or label names what really happens, not a nearby step ("the console starts publishing every 5 minutes", not "dry run every 5 minutes"). *A "Continue California" button and a "Pause publishing" button were drawn from memory; neither exists as drawn.*
- 2026-11-28 · all · Every arrow starts and ends on a card: a person's card is as tall as all the arrows that leave it. A label fits on its line with line showing at both ends. *Arrows started in empty space beside Sandy's card.*
- 2026-11-28 · architecture · Before drawing a system, write an inventory from its code: every part, what it reads, writes and sends, every button, every record with who writes and reads it, every test. Draw only from the inventory. A label names exactly what happens ("runs the next work"), never a vague verb ("starts work"). *Three drafts drawn from memory each had wrong parts.*
- 2026-11-28 · system map · Dense, readable in one look, no extra detail: group the person's actions into a few verbs, show the console as one card, merge steps, put AI helpers inside their step, give records plain names with the file name small. *Eleven steps, button lists and file names everywhere were too much for a reader who is not an engineer.*
- 2026-11-28 · all · Arrow labels may take two lines; that keeps columns close and the board dense. *One-line labels pushed the columns far apart.*
- 2026-11-28 · all · Every record is joined to what writes or reads it; nothing ends in a box that leads nowhere. *Records listed on the side with no arrows looked like dead ends.*
- 2026-11-28 · all · Layers: frames first, then arrows, then cards, then labels, all as direct children of the board. When Sandy drags a label onto a frame, the canvas puts it inside the frame, under every arrow: after her edits, lift labels out of frames (keeping their place) and put them last. *Labels she moved kept going under the arrows.*
- 2026-11-28 · all · (Unless Sandy wants the frame to carry its content: see the next lesson about containers.) Frames (dashed lanes, the legend block) are drawn as svg shapes whose rect fills the box (width and height 100%), so Sandy can still select and resize them, never as divs: a div frame takes in any label dropped on it and puts it under the arrows. Layer order in the file: frames, plain text, arrows, cards, labels, marks. *Labels kept sliding under arrows every time Sandy moved them.*
- 2026-11-28 · all · A label's background is the colour behind it: grey inside the grey frame, white inside white frames and on the board. *White labels on grey looked like holes.*
- 2026-11-28 · all · Leave room for arrows: a gap wide enough that the line shows on both sides of its label. *Labels covered whole arrows.*
- 2026-11-28 · all · Text in arrow labels wraps (white-space: normal), so Sandy can set a label's width by dragging. *No-wrap labels could not be narrowed.*
- 2026-11-28 · all · When Sandy can't understand a line, reread the source and explain what it means before redrawing; fix the meaning, not the wording. *Rewording a wrong link only made it wrong in new words.*
- 2026-11-28 · flow · A wide left-to-right flow became narrow and dense by turning it top to bottom: steps as rows, actors as columns, cost on the right. *4168 px wide was too wide to read; 2600 reads in one look.*
- 2026-11-28 · all · When Sandy needs to move a group (a step's row, the legend), make it a container (a div) with its content inside, coordinates relative to it, and layer order kept inside it (frame, text, arrows, cards, labels, marks). Arrows that join two groups stay outside. *Separate band shapes fell apart from their content, and a click selected the whole board.*
- 2026-11-28 · flow · Separate the steps with a grey band per step, white gaps between them for the arrows that join steps. *Without bands the rows ran together.*
- 2026-11-28 · all · The caption describes what is drawn for someone who knows nothing about it (what, how many steps, who, what the numbers are), never a short tag like "One area, five steps · 2026". Every diagram gets a full legend: colours, arrow colours and marks, each saying what it stands for. *Nobody but the author could tell what "area" or "five steps" meant, and the flow had only half a legend.*
- 2026-11-28 · all · When Sandy renames something on the board ("You" to "Sandy"), carry the new name into the legend and caption too. *One person with two names reads as two people.*
- 2026-11-29 · all · Take every fact from its source, never from memory, and never invent an example value (a number of bedrooms, a price, a name). *Every value on a diagram must be traceable.*
- 2026-11-29 · all · Titles and captions are plain and descriptive: they say what the picture shows. Never a slogan or wordplay ("One value, one quote"). *Catchy titles do not belong in a serious portfolio.*
- 2026-11-29 · all · No comparisons with competitors or "the usual alternative", and no before and after unless there really was a before. *A diagram explains the thing itself.*
- 2026-11-29 · on a page · The diagram shows, the text explains: a good explanation goes in the text beside the diagram, not inside the picture. *A picture full of sentences stops being a picture.*
- 2026-11-29 · on a page · No repetition: the caption in the picture, the figure title on the page and the text beside it never say the same thing; cut the in-picture caption when the page has a title. *It came up again and again on the Pleasant Street case.*
- 2026-11-29 · on a page · Export from the drawing tool at 2x, never a screenshot; large diagrams run full width. *Screenshots of a canvas come out blurry.*
- 2026-11-30 · flow · A decision is its own shape: a diamond with the question inside, one labelled arrow per answer leaving its corners ("Yes", "No"); every branch ends in a card, a dead end in a "stops here" card with the red cross. *Choices written only on arrows were easy to miss; the shape shows where someone decides.*
- 2026-11-30 · ecosystem map · A person sits in the centre, never the company. A company with its units around it is an architecture map. Research how the method is done before drawing a new kind, and match the person's example. *The first Walmart map put Walmart in the middle and was not an ecosystem map.*
- 2026-11-30 · all · Every decision with different paths is a diamond, in every kind of diagram; a question with one answer and no split stays on the arrows. Don't redraw approved diagrams. *A yes/no split must be seen at first glance.*
- 2026-12-01 · panel · Ask everything before drawing in one panel: the diagram's own questions on top, then style and icons, and on the right a summary card that shows the chosen style and icon and holds the "Draw it" button. *Separate questions and numbered pictures felt unfinished; the summary card is what made the panel work.*
- 2026-12-01 · panel · Small buttons, text centred, 15 px or larger. A set of icons is shown by one icon, a style by a small piece of a diagram. Leave 8 px around the panel so selection rings aren't cut at the edge. *The first panels were bulky, cut off on the left and hard to read.*
- 2026-12-01 · panel · The panel's pictures come from one small image (`previews/chooser.webp`), never one file per picture. *Twenty separate files loaded slowly and one failed to load.*
- 2026-12-01 · all · Draw connector lines only after the fonts have loaded (measure after `document.fonts.ready`). *Lines measured earlier ran through card text.*
- 2026-12-01 · all · When the chosen icon set has no picture for a thing, take the closest one and say which you substituted. *The red-blue set has no courthouse; the magnifier stood in for the courts.*
- 2026-12-01 · all · The skill ZIP must stay under 200 files and 30 MB, or Claude refuses the upload. Pack a set of many pictures into one sheet image with an index, never one file per picture. *The first ZIP with the icon sets had 379 files and was refused.*
