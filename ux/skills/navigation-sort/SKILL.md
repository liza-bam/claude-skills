---
name: navigation-sort
description: Runs a card sort for a product's navigation in FigJam: builds the cards and three hypothesis sorts, sets up a board with an area per participant from an editable list, drafts the invitations, reads the board back and turns the sorts into proposed categories and labels.
---

# Navigation sort

A step in `ux-process`, after `task-priorities`; usable on its own. Follow the shared rules in `ux-process`. The board lives in FigJam, through the Figma connector: load `figma-use` and `figma-use-figjam` before the first `use_figma` call.

**In:** the content table, the profiles, the task priorities, `ux/brief.md`, and the participants list. **Out:** the FigJam board, a navigation proposal (Claude Docs), new labels proposed in the content table, and the planned site map (`site-map`).

## The participants list

Whoever runs the skill (the operator) decides who takes part. Keep the list in the project as `ux/participants.md`, one row per person:

| Name | Email | Role | Language | Area on board | Invited | Sorted |
|---|---|---|---|---|---|---|
| (operator fills) | (operator fills) | sorts / reviews | en, uk, … | (skill fills) | (skill fills: date) | (skill fills: yes / no) |

- **Sorts**: gets an area on the board and an invitation to sort. **Reviews**: gets the board link to look and comment, no area.
- The operator adds people by editing the file or by saying so in chat ("add Anna, anna@example.org, sorts, Ukrainian"); write the row for them.
- **Adding people later:** every run reads the list again, adds an area only for new sorters, and drafts invitations only for rows not yet invited. Existing areas and sent invitations are never touched.
- If the list is empty, ask for it in one short message: names, emails, role, language, the deadline, and whether sorting is on their own time, in a live session, or both.

## Steps

1. **Cards.** One card per thing people look for: each group, service, page, role and main action, from the content table. A card shows the short label in the product's own words, in every language the brief names (one line each). Aim for 30–60 cards; with more, sort one part of the product at a time and say which.
2. **Three hypothesis sorts**, one per profile. Group the cards the way that person would look for them, and name each group in their words (how they search and ask, not the product's menu). Give every group a one-line note on what it is based on. These are hypotheses and are labelled so on the board.
3. **The board.** Create a FigJam file where the brief says (team and project), else in the operator's drafts, and record its link in the brief. Sections, left to right:
   - **How to sort**: three short lines in each language. Drag each card into a group. Rename a group, or add one for anything that doesn't fit. Leave a card in the pile if you aren't sure.
   - **Card pile**: every card once.
   - **Hypotheses**: one area per profile, with its groups as named sections and the notes.
   - **One area per sorter**, titled with their name: their own copy of the pile and eight empty sections called "New group".
   - **Results**: empty until the read-back.
   Every card is a sticky that carries its key in plugin data (`setPluginData('key', …)`), so a renamed or moved card is still recognised.
4. **Sharing.** The connector can't change who has access. Ask the operator to set the link to "anyone with the link can edit", or to open a 24-hour open session for people without Figma accounts, and wait for their yes. Offer to do it in the browser with their OK.
5. **Invitations.** Draft one email per participant through Gmail, in their language: what the project is, what to do and how long it takes (about 15 minutes), the board link, their area's name, the deadline, and who to ask. Reviewers get a shorter email. Send only after the operator's yes, then write the date in Invited. A live session is a Google Calendar event with the link, sent the same way.
6. **Reminders.** With a deadline, offer one scheduled task for the day before: read the board, find the sorters whose area still holds the untouched pile, and draft reminders. A scheduled run never sends: it leaves the drafts and reports.
7. **Read-back** (when the operator says "read the board", or at the deadline). For each sorter's area and each hypothesis: which section every card sits in, the section's name, and comments. Cards left outside a section count as "not sure". Match cards by their key. Write Sorted = yes for each area that changed.
8. **Analysis**, in code:
   - how often each pair of cards ends up in the same group, across the people's sorts, and separately across the hypotheses;
   - clusters of cards that belong together, with each category's agreement;
   - the labels people actually gave each cluster;
   - contested cards: split between groups. These need a way in from two sides (for example by topic and by language).
   Write it back to Results: one section per proposed category with its cards, its agreement and its candidate labels, then a list of contested cards and open decisions.
9. **Hand over:** the navigation proposal doc, new labels proposed in the content table (marked as new wording for the client to approve), and the planned site map through `site-map`.

## Checks before handing over

Run with the shared checks in `ux-process`:
- Every card on the board carries a key; every card of the content table that should be sorted is on the board.
- Every sorter in the list has an area; every area holds the full pile.
- No email or invite went out without the operator's yes.
- Read-back counts add up: in each area, sorted plus "not sure" equals the number of cards.
- Hypotheses and people's sorts are never mixed in the analysis.
- The number of sorters is stated; with fewer than five, the result is called indicative only.
- Proposed labels come from the words people used, or are marked as ours.

## Lessons

(none yet)
