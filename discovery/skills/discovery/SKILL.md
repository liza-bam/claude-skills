---
name: "discovery"
description: "Runs UX discovery on a product: initial desk research (the company, the product, its value, the alternatives, what users say), its ecosystem, then stakeholder research, interviews and a workshop. A step in ux-process."
---

# Discovery

The first step in `ux-process` after `start-design-project`; usable on its own. If there is no project yet, run `start-design-project` first. Follow the shared rules in `ux-process`.

This skill holds the product and user research that no other step covers. The rest of the discovery stage has its own skills, in the order `ux-process` gives: `product-audit` and `site-map` (when something exists), `user-profiles`, `card-sort`, then the as-is `user-journeys` with a `service-blueprint` under each.

**In:** the brief, the product's site, any screens, demos or client materials, and access to the stakeholders. **Out:** a desk research doc; four boards on the project's diagrams canvas (Product on a page, Who else does this, Ecosystem, Stakeholder map); an interview guide with notes; a workshop plan with its results; research notes, one file per part; a Discovery section in the project doc; PDFs in the Discovery folder. All are linked in the brief.

## Why

Discovery boards are the first thing the client sees, and they decide whether the rest is read. They show that we understood the business before touching a screen. Stakeholder work turns fuzzy requirements into stated interests and risks before design starts.

## Steps

1. **Agree the scope in chat.** List the deliverables in a few words each, then wait for a yes.
2. **Initial desk research.** Public sources only, time-boxed (half a day unless agreed otherwise).
   - **Collect** every source on every part of the product (each app, module or menu item, not only what the demo shows): its site, product and feature pages, company page and pricing; public tours and demos, captured whole (the method is in `product-audit`, step 6); screenshots of its screens; help articles, technical docs and release notes; videos and webinars, with the timestamp of each screen shown; partner pages, press, reviews, forums and Reddit.
   - **Keep research notes,** one file per part. Each fact has its address, the date read, and whether the page was opened or only seen in search results. The product's words are taken as they are.
   - **Write the desk research doc,** in this order:
     1. **The company:** mission, vision and goals, in its own words.
     2. **The product on a page:** who it serves, the problem it solves, what it offers, how it makes money and how people get it. These are fields of the Lean Canvas (Ash Maurya: https://leanspark.ai/leancanvas).
     3. **The value:** for each audience, the jobs they do, their pains and gains, and what the product does about each. This is the Value Proposition Canvas (Strategyzer: https://strategyzer.com/canvas/value-proposition-canvas), and it feeds `user-profiles`.
     4. **The alternatives:** the closest direct competitors (two by default), indirect ones, and what people do instead (spreadsheets, an agency, nothing). Open each site and note what each does, with links. This is not a market map.
     5. **What users say:** what reviews and forums praise and complain about, quoted with their sources.
     6. **Assumptions and gaps:** what the sources don't answer, and every part of the product that no source covers. A gap is never filled by guessing.
   - Every line is marked as a fact, with its source, or as an assumption. The doc ends with two hand-offs: questions for the stakeholder interviews and hypotheses for the profiles.
3. **Desk research boards.** Get Sandy's yes on the desk research doc first. Then draw each board with `diagram-maker`, in the style saved in the brief, on the project's one canvas, with the client's own colour as the one accent.
   - **Product on a page:** the company's mission and goals; what goes in (data, inputs), the product in the middle, each audience with what it gets, and one example from the site. The caption says when the product isn't live yet.
   - **Who else does this:** two pictures side by side, today (done in pieces, with the real tools named on each link) and with the product, with the same parties in the same places in both. A gap nobody covers is a red dashed line with its words on it.
4. **Ecosystem.** One board, drawn the same way: where the data comes from (real logos), the product as the hub, and who sees it in their own product and what they get.
5. **Stakeholder map.** Who decides, who pays, who uses and who is affected. For each: their interest, their influence and the risk they bring to the project. Draw it as influence against interest, and say which stakeholder methods fit (interviews, workshop) and why.
6. **Stakeholder interviews.** A guide built from the brief and the desk research's questions, aimed at the fuzzy requirements and each person's interests: open questions, one hour, one person. Notes go into the project doc in the person's words, each with who said it. Requirements that contradict each other go on the open-questions list.
7. **Stakeholder workshop.** Pick the scenario that fits, and write its agenda, exercises and expected outputs:
   - **As-is process:** map how the work runs today and mark the pain points together. This feeds the as-is journeys and blueprints.
   - **Their idea of the product:** what they picture, for whom, and what success looks like. This feeds the profiles and the brief.

   The results go into the project doc and the brief.
8. **Review and hand over.** Save each deliverable's PDF to the Discovery folder and link it in the brief. Run the checks below with the shared checks. Then say what was made, what is needed from the client, and that `product-audit` or `user-profiles` comes next, and wait for Sandy's yes.

Any part can be skipped (no access to stakeholders, no time). Say in one line what the later steps lose, and record the skip in the brief.

## Checks before handing over

- Every fact has a source that was opened; each caption names its source and the date read.
- Every line of the desk research is marked as a fact or an assumption.
- Every part of the product has its sources, or is listed as a gap.
- No team, funding or investor names unless the brief asks for them.
- The competitors are the closest ones, each site opened; no padding.
- Every stakeholder has an interest, an influence and a risk; every interview note says who said it.
- Titles say what the board shows, never a slogan.
- No board repeats another board or the text beside it.
- All boards are the same width; the smallest text is 48 px on a 3200 px board (1/66 of the width), 40 px on a dense one.
- The boards look finished: pictures, icons and logos, one accent, no rows of identical cards.

## Lessons

- 2026-12-05 · all · Vision and mission, what it does and competitors were three separate steps, each with its own board. *They are one step, initial desk research, written to a fixed template.*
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

- 2026-12-05 · Vision and mission, what it does and competitors joined into one step, initial desk research, with a six-part doc and two boards instead of three; card-sort added to the discovery stage; checked for plain English and logic (boards drawn after the doc is approved, PDFs saved at hand-over) · Sandy: formalize them as initial desk research.
- 2026-12-04 · Step 2 became "Collect whatever we have": every public source on every part of the product, in research notes, with gaps listed · Sandy: "we need to collect WHATEVER WE HAVE".
- 2026-12-04 · First version, taken out of ux-process · ux-process named a discovery skill that didn't exist; scope from Sandy's plan: vision and mission, what it does, competitors, stakeholder research, interviews, workshop with scenarios.