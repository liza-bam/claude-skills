---
name: "tight-ship"
description: "Keeps Sandy's skills in sync across her account, the skills repo and each skill's changelog. Use whenever a skill is created or changed, or when asked to check her skills."
---

# Tight ship

Every skill exists in three places that must say the same thing: her Claude account (what actually runs), the skills repo `liza-bam/claude-skills` on `main`, and the skill's own changelog. This skill runs alongside any other work that creates or changes a skill.

## Rules

1. **A skill isn't done until it's in her account.** A proposal card or a sent `.skill` file is not saved. Say "proposed" until the skill shows in the account's skill list; never "saved" or "updated" before that.
2. **Every skill has a Changelog** as its last section: one line per change, `date · what changed · why`. A change without a changelog line is not finished.
3. **Lessons go where they apply, in the same turn:** in the step skill they concern, or in `ux-process` when they hold for every step. Never only in chat or memory.
4. **The repo matches the account.** After a change is saved, the same text goes to the repo on `main`. Attach the repo only with Sandy's yes; ask once, in one line.
5. **No client names in the repo.** Describe the client ("a seed startup with three products").
6. **Every UX skill starts the project when there isn't one yet** (`start-design-project`).
7. **Read before changing.** Read the skill's current text in the account (the synced copy, or the skill itself) before proposing edits; propose changes as edits, not a rewrite.
8. **Check your own work before showing it.** Constant awareness: before anything reaches Sandy (a page, a board, a card, a text), go through her rules against it yourself: no all-caps labels, space between heading and text, no holes, plain titles, facts kept apart from assumptions, nothing said twice, looked at full size. Fix what fails first; never wait for her to find it.

## Steps when a skill changes

1. Read the current text.
2. Make the change, with its changelog line, and any lesson in the skill it concerns.
3. Check every skill that names this one (the umbrella's step list, "In" and "Out" lines, the files table) still matches; propose those edits in the same card.
4. Propose all of it in one review card (at most three skills a card; another card for the rest).
5. After Sandy saves: update the repo on `main`, then report.

## Drift check

When asked to check, or at the start of skill work, compare three lists and report every difference:
- the skills in her account;
- the skill folders in the repo;
- the skills other skills name (a step listed in `ux-process` that doesn't exist, a skill in the account missing from the repo).

For each skill also check: it has a Changelog section; its last changelog line matches the repo's.

## Report

End with one line per skill touched: account (proposed or saved), repo (updated or not yet, and why), changelog (added). Nothing reported as done that isn't.

## Lessons

- 2026-12-04 · all · `ux-process` named a `discovery` skill that didn't exist; a `user-journeys` rule used on a project never reached the skill; a sent `.skill` file was never saved. *Check the account, not the conversation, before calling a skill done.*

## Changelog

- 2026-12-04 · First version · Sandy asked for a tight ship: account, repo and changelog kept matched.
- 2026-12-04 · Rule 8, check your own work before showing it · result cards went out with all-caps titles, no spacing and holes, found by Sandy ("we need some proactivity here, constant awareness").