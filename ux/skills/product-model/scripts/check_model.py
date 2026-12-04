"""Check a product model: python3 check_model.py product-model.json"""
import json
import sys

STATES = {"full", "empty", "loading", "error", "no-permission"}
SYSTEM = {"home", "search", "settings"}

m = json.load(open(sys.argv[1]))
problems = []
say = problems.append

roles = {r["id"] for r in m["roles"]}
tasks = {t["id"] for t in m["tasks"]}
objects = {o["id"]: o for o in m["objects"]}
actions = {a["id"]: a for a in m["actions"]}
screens = {s["id"]: s for s in m["screens"]}

# Sources
items = m["roles"] + m["objects"] + m["relationships"] + m["actions"]
items += [a for o in m["objects"] for a in o.get("attributes", [])]
for i in items:
    if not i.get("source") and not i.get("assumption"):
        say(f"no source or assumption: {i.get('id') or i}")

# Actions: objects, tasks, role cells
served = set()
for a in actions.values():
    if a["object"] not in objects:
        say(f"action {a['id']}: unknown object {a['object']}")
    served |= set(a.get("tasks", []))
    for t in a.get("tasks", []):
        if t not in tasks:
            say(f"action {a['id']}: unknown task {t}")
    if set(a["roles"]) != roles:
        say(f"action {a['id']}: roles filled {sorted(a['roles'])}, expected {sorted(roles)}")
for t in tasks - served:
    say(f"task {t}: no action serves it")

# Relationships and reachability from nav
links = {o: set() for o in objects}
for r in m["relationships"]:
    if r["from"] not in objects or r["to"] not in objects:
        say(f"relationship {r['from']}-{r['to']}: unknown object")
        continue
    links[r["from"]].add(r["to"])
    links[r["to"]].add(r["from"])
seen, todo = set(), [o for o in m["nav"] if o in objects]
while todo:
    o = todo.pop()
    if o not in seen:
        seen.add(o)
        todo += links[o]
for o in set(objects) - seen:
    say(f"object {o}: not reachable from the navigation")

# Attribute ranks: every role that can view the object
for o in objects.values():
    viewers = {r for a in actions.values() if a["object"] == o["id"]
               for r, v in a["roles"].items() if v != "no"}
    for at in o.get("attributes", []):
        missing = viewers - set(at.get("rank", {}))
        if missing:
            say(f"attribute {o['id']}.{at['id']}: no rank for {sorted(missing)}")

# Screens
views = {(s["object"], s["view"]) for s in screens.values()}
for o in objects:
    need = {"list", "card", "detail"}
    if any(a["object"] == o and a["kind"] == "create" and set(a["roles"].values()) - {"no"}
           for a in actions.values()):
        need.add("create-edit")
    for v in need - {v for ob, v in views if ob == o}:
        say(f"object {o}: no {v} screen")
for v in SYSTEM - {v for ob, v in views if ob is None}:
    say(f"no {v} screen")
for s in screens.values():
    if set(s["states"]) != STATES:
        say(f"screen {s['id']}: states {sorted(s['states'])}")

# Flows
flowed = {f["task"] for f in m["flows"]}
for t in m["tasks"]:
    if t.get("main") and t["id"] not in flowed:
        say(f"main task {t['id']}: no flow")
for f in m["flows"]:
    for n, st in enumerate(f["steps"], 1):
        where = f"flow {f['task']}/{f['role']} step {n}"
        if st.get("event") or st.get("offApp"):
            continue
        s = screens.get(st.get("screen"))
        if not s:
            say(f"{where}: unknown screen {st.get('screen')}")
            continue
        if st.get("state") not in s["states"]:
            say(f"{where}: state {st.get('state')} not on {s['id']}")
        a = actions.get(st.get("action"))
        if st.get("action") and not a:
            say(f"{where}: unknown action {st['action']}")
        elif a:
            if a["object"] != s["object"] and a["object"] not in links.get(s["object"], ()):
                say(f"{where}: action {a['id']} is not on {s['id']} or its nested objects")
            if a["roles"].get(f["role"], "no") == "no":
                say(f"{where}: role {f['role']} cannot {a['id']}")

assumptions = sum(1 for i in items if i.get("assumption"))
print("\n".join(problems) or "No problems.")
print(f"{assumptions} assumptions, {len(m.get('questions', []))} questions")
sys.exit(1 if problems else 0)
