---
name: discovery
description: Leads the discovery of a UX project: picks the case (new product, redesign, new feature, process), runs only that case's core discovery skills plus the add-ons whose condition holds, and hands design the direction. The first skill of the Discovery family.
---

# Discovery

The lead skill of the Discovery family, run right after `start-design-project`; usable on its own. Follow the shared rules in `ux-process`. Starts the project if there isn't one (see `ux-process`).

**In:** the brief (its scope says what kind of project this is), whatever the client has sent, the live product if there is one. **Out:** the case and its skills recorded in the brief, the documents each skill leaves, and the direction from `discovery-synthesis`.

Discovery is sized to the project: never every skill on every project. The aim is to understand the problem before building anything (GOV.UK Service Manual, How the discovery phase works).

Do the steps in this order. Each step is done when its last line holds.

## 1. Pick the case

Read the brief's scope and pick one case, or two when they combine (a redesign with a process underneath):

| Case | Core: always | Add-ons: only when |
|---|---|---|
| New product | `product-purpose`, `competitor-research`, `stakeholder-interviews` (the founders), `user-research` (jobs to be done), `discovery-synthesis` | `stakeholder-workshop` scenario C: the founders disagree |
| Redesign | `current-state`, `stakeholder-interviews`, `user-research`, `discovery-synthesis` | `product-purpose`: the purpose itself is in question; `competitor-research`: repositioning or a new market; `stakeholder-map` in full: many stakeholders (otherwise only who decides and their tools); `stakeholder-workshop` A or B: more than two stakeholders disagree, or the pain points need ranking (B) |
| New feature | `current-state` (that area), `stakeholder-interviews` (the area's owners), `discovery-synthesis` | `user-research`: the feature changes how people work |
| Process | `current-state` (with shadowing), `stakeholder-map` (with their tools), `stakeholder-interviews`, `discovery-synthesis` | `stakeholder-workshop` scenario A: more than two people run the process |

Changing tooling or a platform is the Process case, with extra weight on the tools, the data and what must not break in the move.

Then one question: **is the service growing** (more users, markets, languages, volume)? If yes, `current-state` and `stakeholder-map` also check what breaks at scale.

Say the case, the core skills and the add-ons that apply, with the reason for each add-on, in a few lines. Record them in the brief and wait for the operator's yes. Every skill can still be skipped; record the skip in the brief.

Done when the case and its skills are in the brief and the operator said yes.

## 2. Run the skills

In this order, only the ones chosen: `product-purpose`, `current-state`, `competitor-research`, `stakeholder-map`, `stakeholder-interviews`, `stakeholder-workshop`, `user-research`, `discovery-synthesis`. Each ends with the operator's yes before the next.

When something existing has to be fit into, `product-audit` (UX family) runs alongside `current-state`.

Done when every chosen skill has handed over.

## 3. Hand over

- Every document is in the project's Artifacts folder, its PDF copy in the Discovery folder and its row in the brief's sync table; run the sync check (`ux-process`).
- Add a case study entry: the case, what ran, what was skipped and why, what discovery found.
- Say what discovery found, what is still open, and the next step (`user-profiles`); wait for the operator's yes.

## Checks before handing over

Run with the shared checks in `ux-process`:
- Only the case's core skills and the add-ons whose condition held ran; each add-on names its reason; every skip is in the brief.
- No invitation or message went out without the operator's yes.

## Lessons

- 2026-12-03 · discovery · The first version put every activity in one skill and gave a redesign all of them. *One skill per activity; each case runs its core, and an add-on only when its condition holds.*

## Changelog

- 2026-12-03 · First version: four cases (new product, redesign, new feature, process), eight activities, three workshop scenarios, the growing question.
- 2026-12-03 · Lead of the Discovery family: each case runs its core skills, add-ons only when their condition holds; workshop B also when pain points need ranking.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Changelog moved into the skill as its last section, from CHANGELOG.md · tight-ship rule 2: every skill has a Changelog as its last section.
