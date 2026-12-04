---
name: discovery
description: Runs UX discovery on a product: vision and mission, what it does, competitors and the difference, its ecosystem, then stakeholder research, interviews and a workshop. A step in ux-process.
---

# Discovery

The first step in `ux-process` after `start-design-project`; usable on its own. If there is no project yet, run `start-design-project` first. Follow the shared rules in `ux-process`.

This skill covers only what no other step covers. The rest of the discovery stage has its own skills, in the order `ux-process` gives: `product-audit` and `site-map` (when something exists), `user-profiles`, then the as-is `user-journeys` with a `service-blueprint` under each.

**In:** the brief, the product's own site and pages, any screens, demo or client materials, access to the stakeholders. **Out:** four boards on the project's diagrams canvas (Mission and vision, What it does, Who else does this, Ecosystem), a stakeholder map, an interview guide with notes, a workshop plan with its results, a Discovery section in the project doc (stakeholders, the problem, competitors with sources), PDFs in the Discovery folder, all linked in the brief.

## Why

Discovery boards are the first thing the client sees, and they decide whether the rest is read. They show that we understood the business before we touch a screen. Stakeholder work turns fuzzy requirements into stated interests and risks before design starts.

## Steps

1. **Agree the scope in chat first.** List the deliverables in a few words each and what each board will show, then wait for a yes. Minimum words; no plan documents.
2. **Collect whatever we have.** Every public source on the product, not just its own site, for every part of it (each app, module or menu item, not only the ones the demo shows):
   - its site, product and feature pages, the company page, pricing and sell sheets;
   - public product tours and demos, grabbed whole (`product-audit`, step 6);
   - screenshots and images of its screens on any page, with their addresses;
   - help and support articles, technical docs, release notes and product-update posts;
   - videos and webinars, with the timestamp of each screen shown;
   - partner, reseller and consultant pages, press, reviews, community forums and Reddit, for how it works and what goes wrong.
   Save it all in research notes, one file per part, each fact with its address, the date read, and whether the page was opened or seen in search results only. Take the product's words as they are. End with the list of parts that nothing covers: those are gaps, never filled by guessing.
3. **Vision and mission.** One board: the company's mission and vision in plain words, then its goals, each with an icon.
4. **What it does.** One board: what goes in (data, inputs), the product in the middle, each audience with the product name it uses, what it gets, and one example from the site. Say in the caption when the product is not live yet.
5. **Research and competitors.** Search for who serves the same people the same way. Pick the closest (two by default), open each site, and note what each does, with links. Not a market map. Then one board, **Who else does this**: two pictures side by side, today (done in pieces, the real tools named on each link) and with the product, the same parties in the same places in both. A gap nobody covers is a red dashed line with its words on it.
6. **Ecosystem.** One board: where the data comes from (real logos), the product as the hub, who sees it in their own product and what they get, and what they use today, one pair at a time.
7. **Stakeholder research.** List who decides, who pays, who uses, who is affected. For each: their interest, their influence, and the risk they bring to the project. Draw it as a stakeholder map (influence against interest). Say which stakeholder tools fit (map, interviews, workshop) and why.
8. **Stakeholder interviews.** A guide built from the brief and the research, aimed at the fuzzy requirements and each person's interests: open questions, one hour, one person. Notes go into the project doc, in their words, each line with who said it. Requirements that contradict each other go on the questions list.
9. **Stakeholder workshop.** Pick the scenario that fits, and write its agenda, exercises and expected outputs:
   - **As-is process:** map how the work runs today and mark the pain points together. Feeds the as-is journeys and blueprints.
   - **Their idea of the product:** what they picture, for whom, and what success looks like. Feeds the profiles and the brief.
   The results go into the project doc and the brief.
10. **Draw** with `diagram-maker`, in the style saved in the brief, on the project's one canvas; the client's own colour is the one accent.
11. **Review and hand over:** run the checks below with the shared checks, then say what was made, what is needed from the client, and that `product-audit` or `user-profiles` comes next, waiting for Sandy's yes.

Any part can be skipped (no access to stakeholders, no time): say in one line what the later steps lose, and record the skip in the brief.

## Checks before handing over

- Every fact has a source that was opened; each caption names the source and the date read.
- Every part of the product (each app, module or menu item) has its sources collected, or is listed as a gap.
- No team, funding or investor names unless the brief asks for them.
- The competitors are the closest ones, each one's site opened; no padding to a longer list.
- Every stakeholder line has an interest, an influence and a risk; every interview note has who said it.
- Titles are plain and descriptive: what the board shows, never a slogan.
- No board repeats another board or the text beside it.
- All boards are the same width; the smallest text is 48 px on a 3200 px board (1/66 of the width), 40 px on a dense one.
- The boards look finished: pictures, icons and logos, one accent, no rows of identical cards.

## Lessons

- 2026-12-03 · seed startup with three products · The first ask was only what it is and offers, its two closest competitors, the difference, then mission and vision: "no noise", no team or funder information. *Discovery opens with these.*
- 2026-12-03 · seed startup · "Please make these diagrams beautiful", "like it is a first cut", "it is what he will see". *Discovery boards are the client's first impression: design them finished, in the portfolio design system, from the first version.*
- 2026-12-03 · seed startup · The difference was first a comparison table; it read as a list, not a difference. *Who else does this is two pictures side by side, the same parties in the same places.*
- 2026-12-03 · seed startup · Friction boards repeated the screens already on the journey boards ("you show them twice"). *Nothing appears on two boards; put a list beside the picture it belongs to.*
- 2026-12-03 · seed startup · Boards came out at very different sizes and the text was small; later, dense boards needed smaller text. *All boards the same width; 48 px at 3200, 40 px on dense boards.*
- 2026-12-03 · seed startup · The ecosystem board was asked for after the rest. *An ecosystem board is part of discovery from the start.*
- 2026-12-03 · seed startup · The case was collected by listing the sequence and the content in chat first, "minimum words, then we decide and go". *Agree the scope in chat, briefly, before building.*
- 2026-12-04 · enterprise software · The public tour covered 25 screens of a product with more than a dozen apps; the rest stayed blank until asked for. *Collect whatever we have on every part of the product, then list what's still missing.*
- 2026-12-03 · seed startup · No stakeholders were reachable, so the journeys rested on assumptions and the case had to say so. *When stakeholder work is skipped, record it and mark everything built on it as an assumption.*

## Changelog

- 2026-12-04 · Step 2 became "Collect whatever we have": every public source on every part of the product, in research notes, with gaps listed · Sandy: "we need to collect WHATEVER WE HAVE".
- 2026-12-04 · First version, taken out of ux-process · ux-process named a discovery skill that didn't exist; scope from Sandy's plan: vision and mission, what it does, competitors, stakeholder research, interviews, workshop with scenarios.