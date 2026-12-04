---
name: client-input
description: Takes in what a client sends after a UX project has started (a document, an email, call notes, comments on a shared file), compares it with the brief and the work so far, and writes a client update doc of gaps filled, changes, contradictions, new requests, questions and decisions; applies only what the operator ticks.
---

# Client input

Runs whenever the client sends something after the project has started, at any step of `ux-process`; usable on its own. Follow the shared rules in `ux-process`.

**In:** the client's input in any form: a file they sent, an email, notes from a call, comments on a Drive copy or a shared doc, a message passed on by the operator. **Out:** the client's own file saved in Drive, a client update doc (Claude Docs) in the project's Artifacts folder, and, after the operator ticks them, the changes made upstream first.

Do the steps in this order. Each step is done when its last line holds.

## 1. Catch it

- Take the input as it is. A file the client sent goes into the project's Drive folder, in its stage subfolder, under its own name, before anything else.
- Comments: read every open comment on the Drive copies (`google-workspace`) and on the project's shared docs; each one is input.
- Email: search the operator's mail for the client's messages since the last client update, when the operator asks for it.
- Write down for each input: who sent it, when, where it came from.

Done when every input is saved where the operator can open it, with who, when and where.

## 2. Read what it is compared with

- Read fresh: the brief, every document the input touches (profiles, task priorities, site maps, content table), and the live work (the wireframes repo and its deployment).
- Note the brief's version and each document's version.

Done when every document the input touches has been read as it stands now.

## 3. Sort every point

Each point the client makes goes into one of these, in the client's own words:
- **Gaps it fills:** a [to confirm] or an open question in the brief that the input answers, fully or partly.
- **Changes:** something we built that would change. What the client says, what we have now (with a link to the file and line), what it would become, and how big the change is.
- **Contradictions:** a point that disagrees with what the client said before, with the research, or with the live site. Quote both sides. Never settle one yourself.
- **New requests:** anything outside the brief's scope.
- **Questions for the client:** what is needed to settle the contradictions and fill the gaps.

Done when every sentence of the input is in one of these, or noted as holding nothing new.

## 4. Write the client update doc

One Claude Doc, "Client update: <what the input is>", in the project's Artifacts folder:
1. **Summary:** what the input changes, in two lines; then the source (file, sender, date), what it was compared against (with links), what it holds (counts per section), and "Nothing has been changed yet."
2. **Gaps it fills:** a table: our gap, where it is, what the client says, filled or partly.
3. **Changes:** a table: number, the client says, what we have now, would become, size.
4. **Contradictions:** a table: topic, the client now, what we were told before, what it touches.
5. **New requests:** each with why it is outside the scope and what new work it would mean.
6. **Questions for the client:** numbered, ready to send, the contradictions first, then the brief's unanswered open questions. Name who gives the yes, from the brief. New questions are added to the brief's Open questions too.
7. **Decisions needed:** a checklist. "Tick what we go ahead with. Nothing changes until it is ticked."

Add a row for the doc and for the client's own file in the brief's sync table, and run the sync check (`ux-process`).

When the operator ticks what goes ahead, mark the questions the input answered as answered in the brief's Open questions, with the answer and its source.

Done when the doc is open for the operator and both rows are in the sync table.

## 5. Send the questions

- Draft the questions as an email to the person who gives the yes. Send only after the operator's yes.

Done when the draft is ready, or sent after the yes.

## 6. Apply what is ticked

- Only ticked items change, upstream first: the brief, then the content table, the site maps and task priorities, then the wireframes, then Claude Design. The brief rules in `ux-process` carry each change down.
- A change of look goes to the design system first.
- Mark each applied item in the doc with the date and where it changed. Copy the changed originals to Drive (the sync check).

Done when every ticked item is applied and marked, and the sync check finds nothing stale.

## 7. Hand over

- Add a case study entry: the input, what changed and the lesson.
- Say what changed, what is still waiting for the client, and which decisions are still open.

## Checks before handing over

- The client's own file is in Drive.
- Every point of the input is in the doc, in the client's words; nothing is paraphrased into a different meaning.
- Every contradiction quotes both sides and is left open.
- Nothing changed that was not ticked.
- The doc and the client's file are in the sync table; the sync check finds nothing stale.

## Lessons

- 2026-12-03 · client-input · The client's brief arrived as a file in a chat and never reached Drive. *Save the client's own file in Drive first.*

## Changelog

- 2026-12-03 · First version: catch, compare, sort, the client update doc, questions, apply what is ticked.
- 2026-12-03 · Marks the brief's open questions answered; adds new questions to that list.
- 2026-12-04 · Changelog moved into the skill as its last section, from CHANGELOG.md · tight-ship rule 2: every skill has a Changelog as its last section.
