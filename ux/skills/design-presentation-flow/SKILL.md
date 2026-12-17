---
name: "design-presentation-flow"
description: Sandy's UX process for a live presentation, with empty templates that build every board and the Live prototype fast. Use for a presentation, demo or practice run, and whenever Sandy asks for a Live prototype.
---

# Design presentation flow

`ux-process`, changed for showing on a screen: from the client's idea to a working prototype, and then a redesign. Everything is on one Claude Design canvas, each deliverable on its own board, with few words. The working app is a page of its own, the **Live prototype**, linked from the canvas.

**This skill holds only the process:** the steps, the rules and empty templates. No app, no texts, no screens, no design system, no brand book. Never save one here, not even as an example, and never start from an old one. The app is the one Sandy names in the chat, made fresh.

Answer Sandy in English. Everything on the boards is in English.

## The order

| | Claude | Sandy, at the same time |
|---|---|---|
| 1 | Brief | Tells the client's idea |
| 2 | Shows the diagram panel; Sandy chooses the style | |
| 3 | Canvas: the brief board, profiles, journeys, blueprints | Makes the first, serious theme and design system in another chat |
| 4 | Wireflows, with every wireframe in them | The same |
| 5 | Prototype, with the first design system | Clicks through it |
| 6 | | Brings the new logo; the brand book and the design system change to follow it |
| 7 | Redesign: the same prototype in the new design system | |

In 7 the flow, the steps and the words stay; only the look changes. The same page is updated, at the same address. Before it changes, keep a picture of the first design: the canvas then shows both, side by side.

## Speed comes first

People are waiting. The drawing, the layout and the checks are in this folder; only the words and the screens are written.

- Write all the content once, in `content.mjs`, right after the brief. The build makes every board in under a second.
- Publish step by step from `publish.json`: one call a step, as Sandy moves through the presentation. Start on the next step while one is being published.
- **Use the waiting time.** While Sandy designs, write the whole of `proto.js` from the wireframes: the state, the steps, the timing. When the design system arrives, only its parts have to go in.
- Keep what the app does apart from how it looks in `proto.js`, so the redesign changes only the second. The first redesign took 12 minutes; aim for less, and tell Sandy before it starts so she has something to talk about.
- Don't search old chats or artifacts. The only other skill to load is `diagram-maker`, for its panel and icons.
- Ask at most one question, at the start, only for what is missing.
- Check once, with the scripts, before the first publish of a step. One short sentence between steps.

## Three tabs on the right

Brief, Canvas, Prototype. They appear one at a time, at their step, in this order; no other tabs are open. There is no Wireframes tab and no Wireframes page.

- **Brief** is a Claude Doc named "Brief: <app>", made with the text of `out/brief.md`. The same short brief is the first board on the canvas.
- **Canvas** is the one Claude Design canvas, named "Canvas: <app>".
- **Prototype** is the Live prototype, named "Prototype: <app>".
- Open the first tab with `preview_start`; for each next one `tabs_create`, then `navigate` (`preview_start` would open over the first). Bring the one being worked on forward with `tabs_select`, then read `tabs_context`: it must say "displayed". If it says hidden, close every tab and open them again. Never ask Sandy to press anything, and never say they are open while it says hidden.
- After a publish, an open page can stay old or empty for a few seconds. If it does, `navigate` in the same tab to the same address.
- Three places, three links, and the addresses never change. Answers are one or two short sentences: what is ready and in which tab. No other pages or files are sent.
- Never write to the Project's notes while working: each change puts a card in the chat that means nothing to Sandy.
- Asked to change something, change that same document. Nothing left over: one page on the canvas, Presentation, with only the boards in use; a replaced board is deleted in the same publish.

## The diagram panel

Before the first board is drawn, show the panel of the `diagram-maker` skill (its step 1: `previews/chooser.html`, with the topic and no more than one or two questions) and wait. Sandy chooses; don't just go and build. Put the answer in `project.json`:

`{"look": 1, "primary": "#...", "secondary": "#...", "font": "serif", "icons": "red-blue", "pics": {"home": "people/person-waiting"}}`

- `look` is the number in the panel: 1 Default, 2 Blueprint, 3 Neo-brutalism, 4 Print. The colours and the font only if they were adjusted.
- The pictures in `kit/pics` belong to the `red-blue` set. For another set, give `icons` and, in `pics`, an icon for every name used in `content.mjs`; find names with `icons.py <set> --find`. Then run `python3 kit/icons.py <project> <diagram-maker folder>`; it lists the names it left in the old style.
- Until Sandy chooses otherwise, look 1: soft, thin light lines. She found heavy black outlines brutal.

## Build

1. `cp -r <this folder> /home/claude/dp && cd /home/claude/dp && cp -r template <app>`
2. Fill `<app>/content.mjs`. Every line there explains itself. Draw the app's own wireframe pictures with `P(path)` from `kit/sketch.mjs`, in `<app>/sketches.mjs`.
3. `node kit/build.mjs <app> /home/claude/out`
4. `python3 kit/check.py /home/claude/out` lists text that doesn't fit and saves `sheet.png`. Look at the sheet.
5. Make the canvas from the Design type, then for each step send what `out/publish.json` lists under it with `publish_files` (mode patch, `base_version` from the last answer). Each step's `canvas.json` holds only the boards published so far. If Sandy may have touched the canvas, read `project/canvas.json` first and keep her changes.

| In `publish.json` | Boards |
|---|---|
| `1-brief` | Brief, and the pictures |
| `2-profiles`, `3-journeys`, `4-blueprints`, `5-wireflow` | One board each |
| `6-brand` | Links to the brand book and the design system, once `links` is filled in `content.mjs`; their pictures go in `<app>/pics` |
| `7-prototype` | The link to the prototype, once its address is `live` in `project.json` and its picture is `<app>/live.webp` (1280 x 720, from the 1920-wide picture of `check_live.py`) |
| `8-redesign` | The first design and the new one side by side, once `<app>/before.webp` is there |
| `prototype` | The Live prototype itself, a page of its own |

## Live prototype

A prototype that really runs in the browser. When Sandy says "Live prototype", make this.

- The flows on the left, the flow in the middle as whole screens with arrows, the working phone on the right. Tapping a screen in the flow opens it. "All screens" shows every flow on one map.
- **Put the design system in:** read its files with `read_file` (`paths`) and save them as `<app>/live/ds/`: `tokens.css`, `components/bundle.css`, `components/bundle.js` and `fonts/`. Its namespace is in `design-system.json`. Read its README: its rules win over anything here.
- **`live/theme.css`** gives the page and the phone the design system's colours and type. **`live/proto.js`** has the screens, made only of the design system's real parts, never look-alikes. What it can define is listed at the top of `kit/live/app.js`.
- The main key of a screen carries `data-next`, so Next can press it. Things that can happen to the app (no internet, no GPS) are `switches`: keys under the phone.
- If the design system has no sign or picture for something, draw it in its style, keep it in `proto.js`, and tell Sandy. Don't change the design system without her yes.
- **Test it:** write `<app>/taps.py`, every flow to its end with every choice, then `python3 kit/check_live.py /home/claude/out <node_modules> <app>` (react and react-dom 18.3.1 from npm). It also opens every screen from the map and tries five window sizes. Look at the pictures of every screen, not only at the list.

**The redesign:** copy `live.webp` to `before.webp` first. Replace the whole `live/ds` folder, then `theme.css`, then the look of each screen in `proto.js`. Run the same `taps.py`. Publish the prototype with mode replace, so nothing of the old design stays, then `6-brand`, `7-prototype` and `8-redesign`.

## Think before you write

Before any sentence goes on a board:
1. Who is this about, and what exactly happens to them?
2. Is it true? Would "What would help" really solve "The problem"?
3. Would someone who sees only this board understand it, with nobody explaining?

If one answer is no, change the thought first, then the words.

## The flow must make sense

Before drawing screens, tell the flow as a story in five or six plain sentences, and check each step:
1. Why does the person do this now? Something before it must give the reason.
2. Does the app ask before it does something for them?
3. Does what happens next follow from their answer?
4. **Does the time work?** Someone asleep needs longer than someone awake. Versions of one moment go in one group; what happens at another time gets its own place.
5. Is it a loop? Then draw it as one, back to where it starts.
6. Does every path end with what they came for, with no screen without a way on?

One person in one place is one journey.

## Write in plain English

- Whole, ordinary phrases that a person would say out loud. Few words means fewer statements, never sentences with words missing.
- No invented labels and no shorthand. "Stops them: no internet" is wrong: stops them from what?
- Headings are ordinary words: The problem, What would help, Today, With the app.

## Content

- **Brief**: what it is, what it's for, the main functions, the main profiles, then what the client likes or three lines on the audience. Short. Ask about the audience; look the numbers up and name the sources.
- **Profiles**: who they are, three questions, two numbers with sources, the problem, what would help. Two are enough.
- **Journeys**: "With the app" on top, "Today" below, in the same steps. One trip is one journey, even on two boards, numbered straight through.
- **Blueprints**: person, screen, then backstage: app, phone, internet. Where the data comes from. No bold type, very few words. Blue arrows go to the system, red ones come from it. Where there is no internet, it says so.
- **Wireflows**: whole screens, straight arrows, each with the words that are tapped; a black arrow when time passes and nobody taps. Greys and one blue, hand-drawn. No brand.
- **Brand book and design system**: links on the canvas, not copies.
- Say that in a real project a panel of stakeholders reviews the wireflow.

Left out on purpose: the Drive folder, PDF copies, the Case study tab, the user tasks document, the sync table, the review by a second agent.

## Look

- UX boards are 1920 wide. No text under 28 px; text on cards is 32 px or more, except inside the phones and in six-step blueprints.
- Text on dark or coloured fills is white. No arrows in links or buttons. No beige unless Sandy asks for it.

## Canvas facts, so nobody has to look them up

- Pictures are files under `project/`, linked by a relative path (`pics/home.webp`). No uploads are needed.
- Links on a board open only when the board is played, so it is marked `is_interactive` and shows the address as text too.

## Lessons

- 2026-12-15 · All journeys and blueprints were on one huge board. *Each deliverable gets its own board, with fewer words.*
- 2026-12-15 · "Stops them: no internet" made Sandy ask "stops them from what?" *Use English, not an invented language.*
- 2026-12-15 · The problem and the help on a profile didn't match. *Think before writing: would it really help?*
- 2026-12-15 · Two parts of one trip were called Journey 1 and Journey 2. *One trip is one journey, numbered straight through.*
- 2026-12-15 · The working wireframe was a board on the canvas: "this is just a picture. It must work." *It is a page in the browser; the canvas links to it.*
- 2026-12-15 · Sandy waited while code was written again. *The templates live in this skill; only the content is written.*
- 2026-12-15 · A flow had "no logic whatsoever": it began with no reason and ended at the alert. *Tell it as a story first; the app asks, the person answers, the next step follows.*
- 2026-12-15 · An alarm for someone asleep rang as late as the alert for someone awake. *Check that the time works for each person.*
- 2026-12-15 · Three screens in a flow were cut off, with slanting arrows: "a completely meaningless picture". *Whole screens, straight arrows, one title over the group.*
- 2026-12-15 · A message about GPS had a sign that looked like Wi-Fi. *Check that the sign says the same as the words.*
- 2026-12-15 · Opening the canvas in the browser replaced the brief in the same tab. *Make a new tab first, then open the page in it.*
- 2026-12-15 · The chat filled with six cards for three pages. *One page, one tab; the result is on the right, not in links.*
- 2026-12-15 · An old board stayed on a second page of the canvas, and Sandy found it. *A replaced board is deleted at once.*
- 2026-12-15 · A whole finished app was saved inside this skill, to be fast. *The skill holds the process. A saved result replays instead of designing, and it is old as soon as the design changes.*

## Changelog

- 2026-12-15 · First version, from `ux-process` · Sandy wanted a shorter flow for presentations.
- 2026-12-15 · Plain English; think before writing; a check that the flow makes sense · Sandy asked for them.
- 2026-12-15 · The kit: all boards and the Live prototype from one content file · Sandy: the work must be done fast.
- 2026-12-15 · No mess of links; nothing left over; Claude opens the panel on the right itself · Sandy's instructions.
- 2026-12-15 · The finished example app, its design system and its brand book taken out; empty templates in their place, tried on the empty project and on a real one · Sandy: the presentation skill shouldn't have any designs.
- 2026-12-15 · The order of the talk: the UX while Sandy makes a serious design, the prototype, the new logo, the redesign, both designs side by side · Sandy's plan.
- 2026-12-15 · Three tabs, without Wireframes; the wireframes are in the wireflows · Sandy's instruction.
- 2026-12-15 · Softer boards; blueprints with front and back stage, data and coloured arrows; the diagram-maker panel comes first, and its four looks, colours, type and icons work here · Sandy: "less brutal", and she chooses the style.
- 2026-12-15 · Flows with groups, loops and two rows, drawn the same on the canvas and in the prototype; a map of all the screens; switches under the phone · Sandy wanted every screen on a map, and alarms and alerts in a loop.
