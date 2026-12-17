"""Helpers for writing a hand layout. In your layout.py:

    from layout_kit import *
    POS = dict(company=(1120, 130), account=(1120, 930), ...)       # top-left corner of each card
    use(POS)
    PAD = dict(base=(60, 130, 60, 60), bank=(100, 130, 60, 60), ...)  # left, top, right, bottom around an area's cards
    ROUTES = {
        ("company", "account"): path(bot("company", 1500), top("account", 1500)),
        ("account", "line"): path(west("account", 400), ("h", 990), ("v", row("line", "account")), west_row("line", "account")),
    }
    save(POS, PAD, ROUTES, areas_top=800)

A route is a list of points from the parent to the child: start on the parent's edge, then ("v", y) to move up or down,
("h", x) to move left or right, and a last point on the child's edge that lines up with the one before it.
Keys are (parent, child); add a third item when two links join the same pair (the FK name in a data model)."""
import json, sys
MODEL = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "model.json"))
M = json.load(open("measure.json"))
W = M["cardWidth"]
H = {n: v["h"] for n, v in M["nodes"].items()}
ROWS = {n: v["rows"] for n, v in M["nodes"].items()}
AREA_OF = {n["id"]: n["area"] for n in MODEL["nodes"]}
_POS = {}

def _p(n):
    return _POS[n]
def X(n): return _p(n)[0]                                  # card's left edge
def Y(n): return _p(n)[1]                                  # card's top edge
def top(n, x): return (x, _p(n)[1])                       # a point on the top edge, at x
def bot(n, x): return (x, _p(n)[1] + H[n])                # on the bottom edge, at x
def west(n, dy): return (_p(n)[0], _p(n)[1] + dy)         # on the left edge, dy below the card's top
def east(n, dy): return (_p(n)[0] + W, _p(n)[1] + dy)     # on the right edge
def row(n, field): return _p(n)[1] + ROWS[n][field]       # y of a field row (data model)
def west_row(n, field): return (_p(n)[0], row(n, field))  # left edge at a field row: where an FK line enters
def east_row(n, field): return (_p(n)[0] + W, row(n, field))

def path(start, *moves):
    p = [start]
    for m in moves:
        if isinstance(m[0], str):
            x, y = p[-1]
            p.append((x, m[1]) if m[0] == "v" else (m[1], y))
        else:
            assert abs(m[0] - p[-1][0]) < .5 or abs(m[1] - p[-1][1]) < .5, f"not lined up: {p[-1]} then {m}"
            p.append(m)
    return p

def use(POS):
    _POS.clear(); _POS.update(POS)

def save(POS, PAD, ROUTES, areas_top=800, base="base", out="layout.json"):
    """Areas from their cards plus padding; every area but the base one starts at areas_top; the base area spans all."""
    use(POS)
    areas = {}
    for a in PAD:
        ns = [n for n in POS if AREA_OF[n] == a]
        l, t, r, b = PAD[a]
        ax = min(POS[n][0] for n in ns) - l
        ay = min(POS[n][1] for n in ns) - t if a == base else areas_top
        areas[a] = [ax, ay, max(POS[n][0] + W for n in ns) + r - ax, max(POS[n][1] + H[n] for n in ns) + b - ay]
    if base in areas:
        L = min(v[0] for v in areas.values()); R = max(v[0] + v[2] for v in areas.values())
        areas[base][0], areas[base][2] = L, R - L
    routes = []
    for e in MODEL["edges"]:
        keys = [(e["parent"], e["child"], e.get("fk")), (e["parent"], e["child"], e.get("label")), (e["parent"], e["child"])]
        k = next((k for k in keys if k in ROUTES), None)
        assert k, f"no route for {e['parent']} -> {e['child']} {e.get('fk') or e.get('label') or ''}"
        routes.append(ROUTES[k])
    json.dump({"positions": POS, "areas": areas, "routes": routes}, open(out, "w"))
    print(out, len(routes), "routes")
