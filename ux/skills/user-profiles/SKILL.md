---
name: user-profiles
description: Researches each audience of a product and writes profiles (who they are, numbers with sources, what the page must answer, what stops them, what makes them act, what is offered today), derives each profile's user tasks from them, then draws a profiles board via diagram-maker.
---

# User profiles

A step in `ux-process`; usable on its own. Follow the shared rules in `ux-process`. Starts the project if there isn't one (see `ux-process`).

**In:** the audiences the client names, the brief and the content table if they exist. **Out:** a profiles doc (Claude Docs), a user tasks doc derived from it, and a profiles board (`diagram-maker`).

## Steps

1. **Confirm the audiences first.** Write each audience in one line and check it with Sandy before research. Don't narrow an audience to its most visible group: a support service's seekers may come from many countries, and not only newcomers but anyone in a hard stretch (job loss, burnout, people who can't pay for therapy).
2. **Research each audience separately**, with web search and real sources: who they are, what they need, what stops them, how they look for help, which device. Prefer surveys and studies with numbers (KFF, APA, Give.org, M+R Benchmarks); open each page you take a number from.
3. **Read the product for each audience**: what it offers them today, word for word, and what is missing.
4. **Write the profiles doc**, one section per profile, same headings in the same order:
   - who they are (bullets, no invented names);
   - what the research says (numbers with source links);
   - questions the page must answer without a click (numbered);
   - what stops them;
   - what makes them act;
   - what the product offers them today (a table where there are several services).
   Then one table: what each profile needs on each page. Then sources. No invented values: an amount or a count not in a source is left out or marked [to confirm].
5. **User tasks doc**, derived from the profiles: for each profile, what this person comes to do, one short line each in the product's own words (book a call, join a group, donate), the main ones marked **Main**. Each task names the line of its profile it comes from; nothing is invented. It is short on purpose: every design step takes its tasks from it as written, and the card sort takes its cards from the Main tasks, so each must be something a person looks for, not a page name.
6. **Profiles board** with `diagram-maker`, only after Sandy has approved the profiles doc, and drawn from its approved text alone: the profiles side by side, the same rows for each (main tasks first, then who, numbers, path from arrival to action with its choices as diamonds, page must answer, stops them, makes them act, offered today), a legend and the sources in the caption. Use the diagram style saved in the brief.

End with the two docs and the board, the open questions, and the next step from the stages.

## Checks before handing over

Run with the shared checks in `ux-process`:
- The breadth of each audience was confirmed with Sandy before research.
- Every number has a source link that was opened.
- No invented names or values; "offered today" is word for word from the product.
- Every profile has the same headings in the same order.

## Lessons

- 2026-12-02 · nonprofit site · "It is not necessarily Ukrainian" and "there can be other support seekers". *Confirm the breadth of each audience before researching it.*
- 2026-12-02 · nonprofit site · Profiles were written before the site's own text was collected, so they missed detail the site already had. *Run product-audit first when a product exists.*
- 2026-12-02 · all · The card sort needs cards, and the profiles had questions and needs but no task list. *Each profile's tasks are derived into a tasks list, main ones marked; the main ones become the cards.*
- 2026-12-02 · all · Tasks sat sixth in the profile. *Tasks come first wherever they appear (the board's first row): they are what the next steps look for.*
- 2026-12-02 · all · Tasks were a section inside the profile. *They are their own deliverable, derived from the profiles: research stays readable, and design has one clean list.*
- 2026-12-04 · application · The board was drawn and patched while the profiles content was still unapproved: "the content of these profile board was not approved". *Approve the profiles doc first; the board takes only its approved text.*

## Changelog

- 2026-12-02 · First version, written while redesigning a nonprofit support site.
- 2026-12-02 · Checks before handing over, run by a separate reviewer.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Changelog moved into the skill as its last section · tight-ship rule 2: every skill has a Changelog as its last section.
- 2026-12-04 · Board only after the profiles doc is approved · a board was built on unapproved content and rejected.