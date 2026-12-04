---
name: user-journeys
description: "Maps one journey per profile, twice: as-is in discovery (research-based where there is research, assumption-based and marked where there isn't; for a new product, an experience map of the problem) and to-be in design, compiled from the profiles, the prioritized tasks and the as-is journeys; drawn with diagram-maker, each with a service blueprint under it."
---

# User journeys

A step in `ux-process`, in two places, each usable on its own and skippable:
- **As-is**, in discovery, after `user-profiles`, with the as-is `service-blueprint` under each journey.
- **To-be**, in design, after `task-priorities`, compiled from the profiles, the prioritized tasks and the as-is journeys, with the to-be `service-blueprint` under each. Follow the shared rules in `ux-process`.

Starts the project if there isn't one (see `ux-process`).

**In:** the profiles, the user tasks, the audit (when there is one), stakeholder and user research from discovery, the brief. **Out:** one journey map per profile, as-is and to-be, drawn by `diagram-maker` (kind: journey map), live on the project's canvas and a PDF in the stage's folder (Discovery for as-is, Navigation and content for to-be), linked in the brief.

## Why

A current-state map shows the experience as it is today; the future is designed as a layer on top of it (Jim Kalbach, *Mapping Experiences*). The gaps between visits (waiting, an email, coming back on another device, asking someone else) are where people drop out, and only a journey shows them. A process flow later zooms into one part of it.

## Steps

1. **One sample journey per profile, written as one paragraph:** a real situation from the trigger to done, in the profile's words. A journey is not the task list. The map untangles the paragraph into stages, and the tasks (as written in the user tasks doc) sit inside the stages.
2. **Phases**: what happens to them first (the trigger), how they arrive (which link, from where, on which device), what they try to do, and what comes after (confirmation, waiting, the session, the next visit, other people involved).
3. **For each phase**: what they do, what they think (in their words from the research), what they feel, what goes wrong, and the opportunity.
4. **Scale it to the path.** A straight path (a link, the site, book, done) is a few lines, and that's fine. A path with waiting, emails, second visits or other people gets the full map.
5. **Say what it rests on.** Research-based where there is research; assumption-based where there isn't, marked as such on the map. Assumption-based maps are quick and show where research is needed, but are risky used alone (Stickdorn and others, *This Is Service Design Doing*: https://www.thisisservicedesigndoing.com/methods/mapping-journeys). List the points that most need checking with real people.
6. **A new product** has no service to map yet: map how people deal with the problem today, product-agnostic (an experience map: Adaptive Path, *Guide to Experience Mapping*).
7. **To-be**: the same profile, the same phases, now through the sorted pages, on the device task priorities sets, fixing what the as-is journey shows breaking. Every change names the as-is problem it answers. Marked as a hypothesis until the wireframe tests check it.
8. **Screens under the journey.** Each board has the journey on top and the screens under it: the as-is on the current screens, the to-be on the new wireframes or prototype. The same pain points are numbered on both, and each to-be fix carries the number of the pain point it answers. On the as-is board the pain list sits beside the screen, not on a board of its own.
9. **Wireflows from real taps.** On a to-be board every arrow starts at the control that was tapped and every tap works in the prototype; capture the screens by tapping through it. Compare like with like: desktop with desktop, phone with phone.

## Checks before handing over

Run with the shared checks in `ux-process`:
- Every task on a journey is in the user tasks doc, word for word; no new tasks.
- Each map says whether it is research-based or assumption-based, and lists what to check.
- Each journey has its as-is blueprint under it, or the skip is recorded in the brief.
- Each journey starts from its sample paragraph; the same pain point numbers appear on the as-is and the to-be board.
- Every wireflow arrow starts at a tapped control that works in the prototype.
- All journey boards are the same width, with text as large as the board allows.

End with the maps, the open questions, and the next step from the stages.

## Lessons

- 2026-12-02 · all · Journeys were first placed after task priorities as a future state, then only as-is. *Journeys come twice: as-is in discovery, to-be in design, each with a blueprint under it.*
- 2026-12-03 · seed startup · A journey was drawn as the task list. *Each profile gets a sample journey paragraph; the map untangles it into stages with the tasks inside.*
- 2026-12-03 · seed startup · "Where do you click?": wireflow arrows didn't start at the control. *Every arrow starts at the tapped control, captured from real taps in the prototype.*
- 2026-12-03 · seed startup · The to-be used phone screens against desktop as-is screens: "bad form to compare desktop and mobile". *Compare like with like.*
- 2026-12-03 · seed startup · Separate friction boards repeated the journey screens. *The pain list sits beside the as-is screen on the journey board.*

## Changelog

- 2026-12-02 · First version: user journeys as their own skill, in the new order with user tasks from profiles, the site map and the service blueprint.
- 2026-12-02 · The blueprint goes with the journeys; the planned site map follows them and is checked against them.
- 2026-12-02 · As-is journeys in discovery; to-be journeys from the profiles, the prioritized tasks and the as-is journeys; every step skippable.
- 2026-12-02 · Each journey, as-is and to-be, has a blueprint under it.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Sample journey paragraph, screens under the journey with shared pain point numbers, wireflows from real taps, like-for-like devices · rules used on a seed startup case that never reached the skill.
- 2026-12-04 · Changelog moved into the skill as its last section, from CHANGELOG.md · tight-ship rule 2: every skill has a Changelog as its last section.
