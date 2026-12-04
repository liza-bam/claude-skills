---
name: discovery
description: Runs the discovery of a UX project, sized to its case (new product, redesign, new feature, or a process behind the screen): what the product is and why, how it works today, competitors, stakeholders with their risks and tools, stakeholder interviews, a workshop from three scenarios, user research, and a synthesis that hands design its direction.
---

# Discovery

The first step after `start-design-project` in `ux-process`; usable on its own. Follow the shared rules in `ux-process`.

**In:** the brief (its scope says what kind of project this is), whatever the client has sent, the live product if there is one. **Out:** the discovery documents below (Claude Docs in the project's Artifacts folder, PDF copies in the Discovery folder), the stakeholder map on the diagrams canvas (`diagram-maker`), all in the brief's sync table.

Discovery is sized to the project: not every project gets every activity. The aim is to understand the problem before building anything (GOV.UK Service Manual, How the discovery phase works).

Do the steps in this order. Each step is done when its last line holds.

## 1. Pick the case

Read the brief's scope and pick one case, or two when they combine (a redesign with a process underneath):

| Case | What exists | Activities |
|---|---|---|
| New product | Nothing yet: discovery is about the problem and the market | 1, 3, 4 (the founders), 5, 6 (scenario C), 7 (jobs to be done), 8 |
| Redesign | A product or site people use today | All eight; workshop scenario A or B |
| New feature | A product the feature goes into | 2 (that area only), 5 (the area's owners), 7, 8 |
| Process | The work behind the screen: staff, tools, data | 2 (with shadowing), 4, 5, 6 (scenario A), 8 |

Changing tooling or a platform is the Process case, with extra weight on the tools, the data and what must not break in the move.

Then one question: **is the service growing** (more users, markets, languages, volume)? If yes, activities 2 and 4 also check what breaks at scale.

Say the case and the activities in one line, record them in the brief, and wait for the operator's yes. Every activity can still be skipped; record the skip in the brief.

Done when the case and its activities are in the brief and the operator said yes.

## 2. The activities

Run only the case's activities, in this order.

### 1. What it is and why

- The vision, the mission and what the product does and for whom, in the client's own words: from their site, founding documents, grant applications, reports and the stakeholder interviews. Quoted with the source, never drafted.
- Where stakeholders describe it differently, note each version: the differences go to the workshop.
- For a redesign: what exists today next to what the client believes exists; the gaps are findings.

Done when every statement has a source and the differences are listed.

### 2. How it works today

- Existing data first: analytics, site search terms, support emails, call logs, reviews, social comments. Note where people struggle, with numbers.
- Then go through it yourself as a user, end to end, emails and waiting included (a service safari). For the Process case, watch the people who run it at work (shadowing): what they do, in which tool, where it breaks.
- Growing: where volume, languages or new markets would break it.

Done when each struggle has its evidence (a number, a screenshot, an observed step).

### 3. Competitors and research

- Desk research: the field, the audiences, open data, each with its source and how it was read (opened, or seen in search results only).
- Competitors: direct ones, alternatives, and what people do instead. For each: what they offer, how people get in, what works, what doesn't, and what to take or not take.

Done when the competitor table is filled and every claim has a source.

### 4. Stakeholders

- Everyone who affects or is affected by the work: owners, staff, volunteers, funders, partners, regulators.
- Map them on a power/interest grid, with each one's attitude (supports, neutral, opposes); the grid alone doesn't show support or opposition. Where claims compete, add the salience model (power, legitimacy, urgency). Draw the map with `diagram-maker`.
- Risks: a powerful stakeholder who is opposed or uninterested, one person who alone knows how it works, conflicting goals, a decision-maker missing from the project.
- Who decides what: a decision table (RACI when there are many people).
- The tools they work with: booking, calendar, CRM, spreadsheets, forms, email: what each is for, who owns it, what it costs. This feeds the blueprint's support layer.
- Constraints: legal, privacy, accessibility, funding rules, when the client is a nonprofit, a health service or a public body.
- Data: where the service's data lives, who owns it, what is missing, when the work touches records, bookings or reports.
- Growing: who and what must change to scale.
- The map is revisited when people change (Nielsen Norman Group, Stakeholder Analysis for UX Projects).

Done when every stakeholder is on the map with an attitude, and the risks, decisions, tools, constraints and data are listed.

### 5. Stakeholder interviews

- One to one, in the order the map gives, before any workshop.
- Ask about: their role and what success means to them; their requirements, turned from fuzzy into checkable; their interests and fears; constraints (time, money, rules, tech); what the problem costs today; what they would never change; who else to talk to.
- Draft every invitation for the operator; send nothing without their yes.
- Synthesis: requirements sorted into agreed, disputed and unclear; interests; contradictions for the workshop.

Done when every planned interview is held or marked as declined, and the synthesis is written.

### 6. Workshop

Pick one scenario from what the interviews showed. Skip the workshop when there are only one or two stakeholders: the interviews do the job.

- **A. As-is process** (an existing service or process): map how it works today, step by step, who does what, in which tool, where it hurts. Feeds the as-is journeys and blueprints.
- **B. Pain points to problem** (everyone agrees something is wrong, not what): collect the pains, cluster them, vote, write one problem statement.
- **C. Their idea of the product** (a new product, or visions that differ): each person describes or sketches the future; compare, find the conflicts, prioritise.

For the scenario: the agenda with times, the materials, the questions it must settle, who must be in the room. The aim is to gather what the client already knows and agree on plans and priorities (Nielsen Norman Group, discovery workshops).

Done when the scenario's output is written and every question it had to settle is settled or listed as open.

### 7. User research

What real people do, in the Users lane of the process:
- Interviews about their needs; for a new product or an unclear audience, jobs-to-be-done interviews (what they hire the service to do, what they used before).
- A survey only after the interviews, to check at scale what they suggested.
- A diary study for long journeys, where one interview misses the arc.
- Draft every invitation for the operator; send nothing without their yes.

Done when the findings are written with who said what, and the open questions are listed.

### 8. Synthesis

- List what the team believes; rate each belief by risk and by evidence. The risky, unproven ones become the research questions for later steps (assumption mapping, Lean UX).
- One problem statement.
- The direction for design: the goal, the opportunities from the findings, and possible solutions for each (an opportunity solution tree).

Done when the problem statement, the ranked assumptions and the direction are written and linked in the brief.

## 3. Hand over

- Each document goes to its place: the original in the project's Artifacts folder, a PDF copy in the Discovery folder, a row in the brief's sync table; then the sync check (`ux-process`).
- Add a case study entry.
- Say what discovery found, what is still open, and the next step (`product-audit` when there is something existing, else `user-profiles`); wait for the operator's yes.

## Checks before handing over

Run with the shared checks in `ux-process`:
- Only the case's activities ran; every skip is recorded in the brief.
- Vision, mission and requirements are the client's words, quoted with sources; nothing drafted or invented.
- Every stakeholder has an attitude; every risk names the stakeholder it comes from.
- No invitation or message went out without the operator's yes.
- Every document is in the sync table, with its PDF copy in the Discovery folder.

## Lessons

(none yet)
