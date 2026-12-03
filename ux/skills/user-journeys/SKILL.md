---
name: user-journeys
description: Maps one future-state journey per profile, from what happens before people arrive, through their main tasks on the device they use, to what comes after; drawn with diagram-maker. Scales from a few lines for a straight path to a full map for one with waiting, emails, second visits and other people.
---

# User journeys

A step in `ux-process`, after `task-priorities`; usable on its own. Follow the shared rules in `ux-process`.

**In:** the profiles, the user tasks, the navigation proposal (the pages), the task priorities (which device, what comes first), the brief. **Out:** one journey map per profile, drawn by `diagram-maker` (kind: journey map), live on the project's canvas and a PDF in the Navigation and content folder, linked in the brief.

## Why

A journey shows the whole path of one person, before, on and after the site; a process flow later zooms into one part of it (Nielsen Norman Group: https://www.nngroup.com/articles/user-journeys-vs-user-flows/). The gaps between visits (waiting, an email, coming back on another device, asking someone else) are where people drop out, and only a journey shows them.

## Steps

1. **One journey per profile**, built from its main tasks as written in the user tasks doc.
2. **Phases**: what happens to them first (the trigger), how they arrive (which link, from where, on which device), the main tasks on the sorted pages in the order task priorities sets, and what comes after (confirmation, waiting, the session, the next visit, other people involved).
3. **For each phase**: what they do, what they think (in their words from the research), what they feel, what goes wrong, and the opportunity.
4. **Scale it to the path.** A straight path (a link, the site, book, done) is a few lines, and that's fine. A path with waiting, emails, second visits or other people gets the full map.
5. **Future state, marked as a hypothesis.** Journeys should rest on research with real people (Nielsen Norman Group: https://www.nngroup.com/articles/journey-mapping-101/). Ours come from the profiles' research: each map says so and stays a hypothesis until the wireframe tests check it.

## Checks before handing over

Run with the shared checks in `ux-process`:
- Every task on a journey is in the user tasks doc, word for word; no new tasks.
- Every page on a journey is in the navigation proposal.
- Every journey says which device, at each phase, from task priorities.
- Each map is marked as a future-state hypothesis.

Make them together with `service-blueprint`: each journey gets its blueprint underneath. End with the maps, the open questions, and the next step: the planned site map.

## Lessons

- 2026-12-02 · all · Journeys were first placed right after the profiles. *They come after task priorities, so they run through the new structure on the right device, not a guess.*
