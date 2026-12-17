---
name: "card-sort"
description: "Runs card sorts in discovery, for a product's navigation: a user sort through a UXtweak link and simulated sorters built from the profiles; reads the results back and turns them into proposed categories and labels."
---

# Card sort

A step in `ux-process`, in discovery, after `user-profiles` (its cards are the profiles' main tasks); usable on its own. Its navigation proposal feeds `task-priorities`, the first design step. Follow the shared rules in `ux-process`. No FigJam: users sort in UXtweak, and everything else lives in the navigation proposal doc. Starts the project if there isn't one (see `ux-process`).

**In:** the user tasks (the cards), the profiles (who sorts) and the brief. **Out:** a navigation proposal (Claude Docs) with the simulated sorts, the results and the proposed labels, with its PDF copy in the Discovery folder. The labels stay in the proposal; `content-table` takes them from there in design.

## Kinds of sort, each in its own place

| Sort | Who | Where | Why there |
|---|---|---|---|
| Users | real people from the audiences | UXtweak, one link | Works on a phone, each person sorts alone without seeing others, UXtweak counts who finished. |
| Panel | people who agreed, at the end of an earlier user sort, to take part again | UXtweak, one link | They already said yes; used for later rounds (a closed sort, navigation checks, wireframe tests). |
| Simulated | sorters built from the profiles | the navigation proposal doc | A baseline when there is nobody yet; always kept apart. |

## Start: one question

Show one question as a form in the chat, in the form's standard layout (one question per line, nothing placed side by side); where the chat can't show a form, ask it in one line:
- **Who sorts?** (one or more): Users by link · Panel (only once a panel exists) · Simulate.

Nothing else: the end date is set in UXtweak. Everything is in the product's main language until the operator asks for more.

## Cards

**Rule: cards come only from the profiles' main tasks, at most about 20, the same set for every sort.**

Main tasks are the tasks marked **Main** in the user tasks doc, as written there. Tasks that are part of another (a sub-group, a waitlist) or not live yet stay out; list them with the reason in the hand-over.

Example (a nonprofit support site): book a call, get a free consultation, join a group, find upcoming sessions, call the emergency number, become a warmline navigator, see open roles, join as a partner, make a donation, contact the team.

## Simulated sorters

- **Who:** one for each distinct kind of person in a profile's "who they are", up to three per profile, each with a line saying who they are and their device, taken from the profile only.
- **How:** each sorts alone, as a separate subagent that sees only their profile and the cards, not the product's menu and not the other sorts. They name groups in their own words and leave a card unsorted when that person wouldn't know where it goes. Every group gets a one-line note on what in the profile it rests on.
- **Where:** the navigation proposal doc, each sorter under a heading "Simulated: <who>".
- Results based on them are labelled "simulated" and stay hypotheses until people sort.

## User sort through a UXtweak link

UXtweak is the one tool for user sorts. Its free plan: 20 cards and 10 responses per study, 15 responses a month, 1 active study, results visible for 14 days, no export. With more than 20 cards or 10 people, the operator needs a paid plan.

1. **Prepare:** the cards, the instruction, the optional last question, and an invitation text the operator can paste anywhere (messenger groups, newsletter, social). The invitation says [date] where the end date goes.
2. **The operator signs up** at https://www.uxtweak.com with their own account. With their OK, Claude sets the study up in its own browser; nothing is launched.
3. **Set up, in this order:**
   - New study: Card Sorting, Unmoderated, Open.
   - General: the study name; devices Desktop and Mobile. Claude sets these and tells the operator each reason, so they learn it:
     - **Respondent identification: Anonymous** for a public link. Asking everyone for an email before they start makes people leave, above all people in a hard time; those who want to help again leave an email in the optional last question, saved with their sort. The cost: someone sorting twice isn't caught, so watch for two near-identical sorts in a row. **Email address** only for a known list (partners, for example).
     - **Closing rule: Closing date.** The operator picks the date (a few days to a week); the results must be read within 14 days of it. The same date goes in the invitation. Not Respondent limit: the free plan stops at 10 anyway.
     - No password, video recording off.
   - Cards: type each label, press Enter and wait a second before typing the next (typing straight on runs the labels into one card). After the last label, click outside the field instead of Enter, or it isn't saved. Keep "Randomize the order of cards" on and "Require respondents to sort all cards" off, so people can leave a card out.
   - Messages: turn on "Privacy information & Consent". Replace the Instructions text with ours (its keyboard select-all doesn't work: select the editor's contents in a script, delete, type, then turn bold off).
   - Questionnaire: turn on Pre-study questions; Q1 "Which describes you best?", Radio button, Answer required on, one option per profile in the person's words (for example: I'm looking for support for myself or someone close · I volunteer or want to · I donate or want to) plus "Something else". It tells who sorted, so the result isn't read as one audience's when it's another's; it doesn't split the result (with 10 responses each profile would have about 3). Word it for where people are: they open the study from a link, not the product. Then turn on Post-study questions; Q1 is the optional question, single line text, Answer required off. Tick "Questions in this study collect personal data" and pick Q1.
   - Read every field back after a reload.
4. **Preview, then launch** only with the operator's yes. After launch the setup is locked: to change anything, clone the study (study actions, Clone study), fix the clone, finish the original, and launch the clone, which gets a new link. **Adding people** means sending the link; UXtweak counts who finished. Offer to set a reminder on the closing date to read the results.
5. **What reading the results needs:** the operator looks at nothing. Claude needs the operator's UXtweak sign-in, saved in Claude's browser from the setup (it stays until UXtweak signs them out; then they sign in once more), and the Claude desktop app open on their computer while Claude reads, since that browser runs inside it. The emails of those who agreed to help again go into the client's own system (their CRM or mailing list) as a research panel; Claude keeps none of them.

**Panel rounds:** a later round sends the link to the panel the client keeps (recorded in the brief).

## Read-back and analysis

- **Users:** when the operator says "analyse the study" (any time, or at the closing date), read UXtweak's Analysis tab as page text in Claude's own browser, before the 14 days are up; never the answers one by one. Read three views: Questionnaire (who sorted), Similarity matrix (how often each pair of cards was put together, as a table) and Categories (the names people gave). The Dendrogram is a chart, and its text gives only the card order. No re-analysis in code: add only what the tool doesn't give, the profile mix and the navigation proposal. Then, in one reply written for a person (plain sentences, no symbols, fractions or "+"): what the study shows, how many people sorted and who they were, and, with fewer than 10 real sorters, the "Which way?" question below.
- **Analyse the simulated sorts in code, never added together with users:** how often each pair of cards ends up in the same group; clusters with each category's agreement; the labels people gave each cluster; contested cards, split between groups, which need a way in from two sides.
- **Write** the navigation proposal doc: one section per proposed category with its cards, agreement and candidate labels, then the contested cards and open decisions. End it with the proposed labels, each marked as new wording for the client to approve.

## When the evidence is inconclusive

How many sorters it takes: 5 sorters match the final result only at a correlation of 0.75; 15 reach 0.90 and 30 reach 0.95 (Tullis and Wood, via Nielsen Norman Group: https://www.nngroup.com/articles/card-sorting-how-many-users-to-test/). About 10 to 15 already estimate the similarity matrix well (Journal of Classification: https://doi.org/10.1007/s00357-018-9292-8), and a small, simple card set needs fewer than a large one (UXtweak research: https://arxiv.org/abs/2509.03232). So fewer than 10 real sorters is inconclusive, and 10 (the free plan's cap) gives a draft, not a final structure.

When it's inconclusive, ask the operator one question, as a form in the chat: **Which way?** (one or more)
- **Simulate:** Claude goes forward right away: simulated sorts next to the real ones, labelled "simulated", never added into the count.
- **Comparable websites and the client:** Claude looks at sites of organizations serving the same people (each finding marked with its source) and drafts the questions for the client, then stops until the operator brings the client's answers.
- **Repeat the study:** exactly the same cards and settings, so the rounds can be pooled (two rounds of 10 make 20). Claude stops until the operator says the new round has closed.

Only Simulate goes on by itself; every other way is a stop, and Claude waits for the operator.

Every finding says how many sorted and who (for example: both sorters, one support seeker and one volunteer), and a reading taken before the study closes carries its date and is replaced, not added to, at closing.

## Checks before handing over

Run with the shared checks in `ux-process`:
- At most about 20 cards, the same set in every sort, each from a profile's main task; dropped items listed with reasons.
- The form asked only who sorts.
- No emails collected, stored or sent by Claude; panel emails stay in the client's system.
- Simulated and user sorts are analysed separately; simulated results are labelled "simulated".
- Each simulated sorter sorted alone, described from the profile only.
- The number of sorters of each kind is stated; with fewer than 10 users the result is called inconclusive, and 10 gives a draft.
- Proposed labels come from the words people used, or are marked as ours.

## Lessons

- 2026-12-02 · nonprofit site · Claude chose "simulate" itself and skipped the operator's form. *When testing a skill, run it as the operator will see it, from the first step.*
- 2026-12-02 · nonprofit site · Three ways to add a person (chat, file, rerun) were offered. *One way per action, in the tool the people already use.*
- 2026-12-02 · nonprofit site · A per-person email list and Gmail drafts made the flow heavy, and emails on a shared board would expose everyone's address. *Let the tool's link do the inviting.*
- 2026-12-02 · nonprofit site · Users were going to sort on the shared board. *They'd see others' sorts and can't drag cards on a phone: users sort through a card-sorting tool's link.*
- 2026-12-02 · nonprofit site · 38 cards were drawn from every item on the site. *Cards come from the profiles' main tasks, about 20 at most.*
- 2026-12-02 · nonprofit site · Languages were added to the first form. *One language until the operator asks for more.*
- 2026-12-02 · nonprofit site · Two questions were placed side by side and broke the form's layout. *Standard layout, one question per line.*
- 2026-12-02 · nonprofit site · The form asked where the board goes and the deadline. *Don't ask what the tool already handles: the end date is set in the card-sorting tool.*
- 2026-12-02 · nonprofit site · First-time users are worth keeping. *End the user sort with an optional "help us again" question; the client keeps the panel.*
- 2026-12-02 · nonprofit site · kardSort was recommended without checking; its free plan stopped at 10 cards after the operator had signed up. *Check the free plan's limits against the study before recommending a tool.*
- 2026-12-02 · nonprofit site · Several tools were offered. *One tool for user sorts, UXtweak; no list of alternatives.*
- 2026-12-02 · nonprofit site · Labels typed one after another ran into a single card in UXtweak. *Press Enter and wait a second before the next label; read the cards back.*
- 2026-12-02 · nonprofit site · UXtweak's message editor ignored select-all and kept the old text bold. *Select its contents in a script, delete, type, turn bold off, read it back.*
- 2026-12-02 · nonprofit site · The optional question asks for an email. *Turn on the consent screen and mark the question as personal data.*
- 2026-12-02 · nonprofit site · UXtweak's free plan has no export and shows results for 14 days. *Read the results in the browser into a file before day 14.*
- 2026-12-02 · nonprofit site · The operator asked whether Anonymous was right. *Anonymous for a public link, Email address only for a known list; explain each setting's reason to the operator as you set it up.*
- 2026-12-02 · nonprofit site · The operator asked what to put in Closing rule, then chose 3 days. *Closing date is the operator's pick; the same date in the invitation; no respondent limit on the free plan.*
- 2026-12-02 · nonprofit site · The operator asked whether she must look at the screen or stay signed in all the time. *Say it plainly up front: Claude reads the results as text; she keeps nothing open except the desktop app on the reading day.*
- 2026-12-02 · nonprofit site · The last card's label wasn't saved, and Launch stopped on "Issue with card 18". *Click outside the field after the last label; reload and read every card back before Launch.*
- 2026-12-02 · nonprofit site · The study launched with no way to tell which profile a sorter belonged to. *Ask "Which describes you best?" first, required, one option per profile; it tells who sorted, it doesn't split the result.*
- 2026-12-02 · nonprofit site · The first wording, "What brings you to <product>?", didn't fit: people come to the study from a link, not to the site. *Word questions for where the person is.*
- 2026-12-02 · nonprofit site · A launched study couldn't be edited. *Clone, fix, finish the original, launch the clone; set every question before the first launch.*
- 2026-12-02 · nonprofit site · Claude read each answer and re-ran the grouping in code. *UXtweak's Analysis tab already does it: read that, large study or small; never the answers one by one.*
- 2026-12-02 · nonprofit site · The dendrogram read as text gave only the card order. *Read the Similarity matrix, Categories and Questionnaire views; they come through as text.*
- 2026-12-02 · nonprofit site · Thresholds for "enough sorters" were given from memory. *Ground every number in research and cite it.*
- 2026-12-02 · nonprofit site · Testing the draft menu was proposed as a fix for thin evidence. *Not in this step: there is no menu or wireframe yet. Use simulated sorts, comparable websites, the client, and a repeat round.*
- 2026-12-02 · nonprofit site · Claude set the order of the ways forward itself. *Ask the operator which way; Simulate goes on, the others stop and wait for the operator.*
- 2026-12-02 · nonprofit site · The "Which way?" question came with no analysis before it. *It starts from the operator's words ("analyse the study"): read, report with counts, then ask.*
- 2026-12-02 · nonprofit site · The first report read like notes ("2 of 2", "+"). *Write the findings in plain sentences a person can read.*
- 2026-12-02 · nonprofit site · All 9 simulated sorters put a volunteer-roles card with volunteering; both real people read it as job openings. *Simulated sorters don't misread labels the way people do: they can't stand in for real sorts on wording.*
- 2026-12-02 · nonprofit site · Answers were given for the project only, in chat. *We are writing the skill: every answer that would hold for the next project goes into the skill too.*
- 2026-12-02 · nonprofit site · FigJam stayed in the skill after we agreed not to use it. *No FigJam: users sort in UXtweak; the simulated sorts and the results live in the navigation proposal doc. A decision goes into the skill the moment it's made.*
- 2026-12-02 · nonprofit site · The labels were to go into the content table, which doesn't exist yet at this step. *Labels go into the navigation proposal; the content table takes them from there.*

## Changelog

- 2026-12-02 · First version: FigJam card sort with an editable participants list, invitations, reminders, read-back and analysis.
- 2026-12-02 · Simulated sorters built from the profiles, for when there is nobody to ask yet; kept apart from real sorts.
- 2026-12-02 · Team sort in FigJam, user sort through a card-sorting tool link, simulated sorters; cards from the profiles' main tasks, about 20 at most; no participants list or emails.
- 2026-12-02 · One-question start form; research panel from the user sort, kept by the client.
- 2026-12-03 · Starts the project if there isn't one (start-design-project first).
- 2026-12-04 · Changelog moved into the skill as its last section · tight-ship rule 2: every skill has a Changelog as its last section.
- 2026-12-05 · Renamed from navigation-sort and moved into the discovery stage, after user-profiles; its files go to the Discovery folder · Sandy: card sorting belongs in discovery.
- 2026-12-05 · Checked for plain English and logic: cards are tasks only, results are read in one place, fewer than 10 users is inconclusive throughout · Sandy asked for a check of the done skills.