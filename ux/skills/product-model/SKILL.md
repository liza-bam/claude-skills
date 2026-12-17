---
name: product-model
description: "Builds an application's product model from the profiles, tasks and to-be journeys: objects, relationships, actions by role, ranked attributes, screen templates and flows, in one JSON file with a check script and a board. The step between journeys and wireframes for apps."
---

# Product model

The step that turns research into an application's structure. For applications only; websites have their own process. Usable on its own. Follow the shared rules in `ux-process` (word for word, no invented facts, literal instructions, Sandy's yes at the end).

Method: ORCA, Objects, Relationships, Calls to action, Attributes (Sophia Prater, Object-Oriented UX, https://ooux.com), on a conceptual model (Jeff Johnson and Austin Henderson, *Conceptual Models: Core to the Design of Interactive Applications*).

**In:** the profiles and roles, the user tasks (as written, main ones marked), the task × device table, the to-be journeys and their blueprints. **Out:** `model/product-model.json` in the project's repo `<project>-wireframes` (created with Sandy's yes), the model board on the project's diagrams canvas, its PDF in Drive, all linked in the brief.

Do the steps in this order. Each step is done when its last line holds.

## 1. Read the inputs

- Read the brief, the profiles, the tasks, the task × device table, and every to-be journey and blueprint.
- Copy the roles and the tasks into the file as written. Never reword a task.

Done when every role and task is in the file with its source.

## 2. Objects

- Collect every noun from the tasks, the journey steps and the blueprints' frontstage lines.
- A noun is an object only if it passes all three: it has many instances, it has its own attributes, users look for it by name. Otherwise it is an attribute of an object ("Status" belongs to Ticket).
- Give each object a one-line definition in the users' words.

Done when every noun is an object, an attribute or dropped with a reason.

## 3. Relationships

- For each pair of objects ask: can X have Y, and how many? Record one-to-one, one-to-many or many-to-many.
- Every relationship becomes a nested object on a detail screen and a path between them.

Done when every pair has been asked and the answers are in `relationships`.

## 4. Actions by role

- Take each verb from the tasks and the blueprints' backstage lines and put it on the object it acts on ("assign ticket" belongs to Ticket, not Agent).
- Sweep every object for create, view, edit, delete so none is forgotten.
- Fill each role's cell: `yes`, `no` or `own` (only their own instances).
- Link each action to the tasks it serves.

Done when every task is served by an action and every cell is filled.

## 5. Attributes

- List each object's attributes from the journeys' "what do I need to see to decide" moments.
- Type each one: `core` (the content), `metadata` (sorts and filters), `nested` (another object).
- Rank them per role that can view the object, using the task priorities. The top three make the card; the full list makes the detail.

Done when every role that views an object has a ranking for it.

## 6. Screens

Mechanical, no new decisions:
- Every object gets `list`, `card` and `detail`; `create-edit` if any role can create it.
- Nested objects are sections of the detail; actions sit on the object they act on.
- Every screen has five states: `full`, `empty`, `loading`, `error`, `no-permission`.
- Top-level objects go in `nav`; the system screens are `home`, `search`, `settings`.

Done when `scripts/check_model.py` reports no screen problems.

## 7. Flows

- One flow per main task, per role that does it, from the to-be journeys.
- Each journey step becomes a screen, a state and an action. A backstage step becomes an `event` (a notification, a status change, an item in someone else's queue). A step outside the app becomes `offApp` with its channel (email, phone).
- A step that fits no screen is a gap: add it to the model or mark it off-app, and say which in `questions`.

Done when every step of every main task's journey is in a flow.

## 8. Check

- Run `python3 scripts/check_model.py model/product-model.json`. Fix until it reports nothing.

Done when the script reports nothing.

## 9. Draw the board

- Draw the object map with `model-diagrams` (an object model: each object with its ranked attributes and actions by role, relationships as labelled lines), and a data model beside it when the fields are known.
- Call `diagram-maker` for the relationship matrix and the role × action matrix, on the same diagrams canvas.
- Every item marked `assumption` is shown as one; `questions` is listed beside the board.

Done when the board is on the canvas and its PDF is in Drive.

## 10. Review, then Sandy's corrections

- A fresh agent checks the file and the board against the inputs, the checks below and the shared checks in `ux-process`. Fix every failed check.
- Sandy corrects the board. Every correction goes into the JSON first, then the board is redrawn from it; rerun the check script.

Done when Sandy says yes.

## The file

Every role, object, attribute, relationship and action has a `source` (the profile, task, journey step or blueprint line it comes from) or `"assumption": true`.

```json
{
  "builtOn": "brief version N (date): sections used",
  "roles": [{ "id": "agent", "name": "Agent", "source": "profile: ..." }],
  "tasks": [{ "id": "t1", "text": "task as written", "main": true }],
  "objects": [{
    "id": "ticket", "name": "Ticket", "definition": "...", "source": "task t1",
    "attributes": [{ "id": "status", "name": "Status", "type": "metadata", "rank": { "agent": 1 }, "source": "journey step ..." }]
  }],
  "relationships": [{ "from": "ticket", "to": "agent", "cardinality": "many-to-one", "source": "..." }],
  "actions": [{ "id": "assign-ticket", "name": "Assign", "object": "ticket", "kind": "edit", "tasks": ["t1"], "roles": { "agent": "yes" }, "source": "..." }],
  "nav": ["ticket"],
  "screens": [{ "id": "ticket-detail", "object": "ticket", "view": "detail", "states": ["full", "empty", "loading", "error", "no-permission"] }],
  "flows": [{ "task": "t1", "role": "agent", "steps": [
    { "journeyStep": "...", "screen": "ticket-detail", "state": "full", "action": "assign-ticket" },
    { "journeyStep": "...", "event": "requester notified" },
    { "journeyStep": "...", "offApp": "phone" }
  ] }],
  "questions": ["..."]
}
```

`kind` is `create`, `view`, `edit`, `delete` or `other`. System screens have `"object": null` and `view` `home`, `search` or `settings`.

## Checks before handing over

- Every task's verb is an action on some object.
- Every journey step lands on a screen, an event or off-app.
- Every object can be reached from the navigation.
- Every role × action cell is filled.
- Nothing without a source unless marked as an assumption; every assumption is on the board.
- `check_model.py` reports nothing.

## Lessons

## Changelog

- 2026-12-04 · First version, the step between journeys and wireframes for applications · the application recipe in ux-process needed it.
- 2026-12-05 · The object map is drawn with `model-diagrams` · Sandy approved the hand-placed model boards and asked for them as a separate skill.