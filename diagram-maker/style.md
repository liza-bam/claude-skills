# Style

Sandy Tayts's style for explaining diagrams: service blueprints, flows, architecture, before-and-after stories. Plain cards, real pictures and logos, arrows that say who tells whom, and every choice visible. A reader who has never seen the system should be able to retell the story from the picture alone.

The style was set on one diagram, **A bad update · 2026** (a laptop update breaks Visio; agents find and fix it; the engineer says yes once). It is `examples/swimlane-a-bad-update-2026.webp`. When in doubt, open it and match it. Diagrams differ, though: that one is a swimlane story; flows, architecture maps, sequences, comparisons and timelines use the same parts in other layouts (`kinds.md`).

## What a diagram must do

- **Explain, not decorate.** Every card is someone or something doing one thing. Every arrow carries a message, written on it.
- **Pictures, not boxes.** People get their illustration, systems their logo, AI agents the robot with their owner's logo. Never a row of tidy, uniform text cards: that is the style to avoid.
- **Show the choices.** A decision with different paths is a diamond with a labelled arrow per answer; a question with one answer sits on the arrows (component Choice). Where a human must step in, the Manual action hand says so.
- **Tell it in order.** In the order things really happened, taken from the source, split into numbered steps (StepHeading).
- **Say what each thing is.** Every card says what someone does or what something is ("Listing sites: tourism boards and managers"), never a vague name. Group cards by where they live (on a laptop, on the web).
- **Nothing leads nowhere.** Every card and record is joined to what writes, reads or uses it.
- **Dense and readable.** Type as large as possible, columns close, arrow labels on two lines rather than wide gaps. A diagram that grows too wide turns top to bottom.
- **The thing itself.** No comparisons with competitors, and no before and after unless there really was a before.
- **Name it underneath.** The diagram's name is a caption under the board, never a title on top.

## Content fundamentals

- Sentence case everywhere: "Closes ticket", "Finds the cause, writes the fix". Uppercase only for the lane titles (PEOPLE, SYSTEM), step titles and LEGEND:.
- Cards say what someone does, as a short verb phrase ("Sees crash", "Pauses the update"), or who someone is ("Peter", "Engineer", "Everyone"). The system's name is in its logo and in the legend, not on the card.
- Line labels are the message itself, as the person would read it: "We know about it and working. Use Visio in the browser for now", "Software Update is the reason. OK to pause it?", "Fixed! We will push update shortly."
- The legend says what each actor does in a few words: "Nexthink: watches every laptop", "Microsoft Intune: changes laptop settings".
- Plain words. No invented labels, no jargon, no arrow symbols inside text or links.
- One thing, one name: when something is renamed, the new name reaches its card, the step text, every label about it, the legend and the caption.

## Visual foundations

**Colour.** White board (`board`), near-white cards (`card` #f9fafa) with an ink border (`ink` #333638). Two lane tints: blue-grey for people (`lane-people` #edf2f8), light grey for systems and the legend (`lane-system` #f2f3f3). Arrows are blue between people and systems (`people-blue` #4a7fd0) and black between systems (`ink`); no grey arrows. Colour beyond that comes only from the pictures (`picture-accent` orange) and the notification icons (`alert`, `heads-up`, `success`, `information`). Text is always `ink` or `label` on a light ground: never dark text on a coloured or dark fill, never beige. A notification colour never matches a brand colour in the same diagram (the heads-up yellow is not a company's yellow).

**Type.** Inter Tight for cards and titles, Inter for everything you read along a line (Google Fonts). Card text 32/40 semibold (`card`); line labels, legend words and the caption 32/40 regular in `label` grey; step titles 44/56 extra-bold uppercase; step text 34/48; lane titles 46 bold uppercase with 0.04em tracking.

**Lines.** Cards: 2.5px solid ink border, radius 10px. Lanes: 2.5px dashed border, radius 10px. Arrows: 4px, round caps, a small filled head (component Arrow for the exact marker).

**Space.** Board margin 40px. People lane on top, the message band (about 324px) below it, then the System lane, then the Legend. Cards in one row share one height and one top edge. Nothing touches or overlaps: at least 24px (`space-row`) between any two things.

**Alignment.** Everything is on a line with something else. Story columns line up from step heading to person to system. An arrow leaves the middle of a card's edge, or lines up with the card it points to, and runs straight across or straight down. Parallel arrows keep even gaps. Labels sit centred on their arrow.

## Cards at a glance

| Card | Height | Picture | Text |
| --- | --- | --- | --- |
| Person (PersonCard) | 184px | illustration 118px, above the name | name or role |
| System (SystemCard) | 130px | logo 72px, left | what it does |
| AI agent (AgentCard) | 130px | robot 84px with owner's logo 60px | what it does |
| Legend (Legend) | 100px | logo or robot 64px, badge 46px | name / what it does |

Each component's guidelines give the exact inline style to copy onto a canvas.

## Iconography

Three families, all in one hand-drawn line style with ink outlines and an orange accent:

- **People**: 30 illustrations of people at a moment (Peter with a crash, Peter fixed, the engineer approving, everyone else, guests, a courier, a technician…).
- **Agents**: the cropped robot `agents/agent` for any AI agent, plus seven robots with jobs for agent networks.
- **Things and places**: 26 objects (laptop with error, ticket, update, website, phone, house, warehouse…).

Plus **Notifications**: alert, heads up, bell, information, manual action (a white-filled raised hand), success circle, success checkbox, question (a check happens here) and error (something fails). Use these pictures as they are: never redraw, recolour or crop them. Need a picture that is not here? Ask for one rather than inventing a look-alike. This is the default icon set, `icon-styles/default.webp`; how to cut icons out of it is in `icon-styles/README.md`. Logos of real systems are not included: use each system's own logo. Three more icon sets in other looks are in the same folder.

## Building one

See `building.md`, and its checklist before handing a diagram over.
