"""Draws a data model or object model board from model.json and a hand layout.

  python3 render.py model.json --measure            writes measure.json: card heights, field-row centres, label sizes
  python3 render.py model.json layout.json [name]   writes name.html and name_size.json, prints crossings

Run in a folder holding board.css and board.js from diagram-maker, and node_modules with
@fontsource/inter and @fontsource/inter-tight (npm i @fontsource/inter @fontsource/inter-tight)."""
import json, sys, html, os
from playwright.sync_api import sync_playwright

MODEL = json.load(open(sys.argv[1]))
KIND = MODEL["kind"]                       # "er" (data model) or "obj" (object model)
W = MODEL.get("cardWidth", 760 if KIND == "er" else 860)
BM = 60
NODES = {n["id"]: n for n in MODEL["nodes"]}
EDGES = MODEL["edges"]
TYPES = MODEL["types"]
TYPE_FILL = {t["id"]: t["fill"] for t in TYPES}
ATITLE = {a["id"]: a["title"] for a in MODEL["areas"]}

FONTS = """
@font-face{font-family:Inter;font-weight:400;src:url(node_modules/@fontsource/inter/files/inter-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:600;src:url(node_modules/@fontsource/inter/files/inter-latin-600-normal.woff2)}
@font-face{font-family:'Inter Tight';font-weight:700;src:url(node_modules/@fontsource/inter-tight/files/inter-tight-latin-700-normal.woff2)}
"""
CSS = """
.t{position:absolute;box-sizing:border-box;width:%dpx;background:#f9fafa;border:2.5px solid #333638;border-radius:10px;overflow:hidden;color:#333638;white-space:normal;font-weight:400;padding:0;display:block;height:auto}
.th{padding:16px 24px;border-bottom:2.5px solid #333638;background:#fff;font-family:'Inter Tight',Inter,sans-serif;font-weight:700;font-size:40px;line-height:48px}
.d{padding:10px 24px 12px;border-bottom:1.5px solid #d9dcdd;background:#fff;font-family:Inter,sans-serif;font-size:30px;line-height:38px;color:#5f6468}
.f,.a{display:flex;gap:16px;align-items:flex-start;padding:8px 22px 8px 30px;border-top:1.5px solid #d9dcdd;font-family:Inter,sans-serif;font-size:32px;line-height:42px}
.th+.f,.d+.f{border-top:0}
.f .n{flex:1}
.f .k{flex:none;font-weight:600;color:#5f6468;min-width:48px;text-align:right}
.new{background:#e6eef9;box-shadow:inset 10px 0 0 #4a7fd0}
.ah{padding:14px 22px 6px 30px;border-top:2.5px solid #333638;font-family:'Inter Tight',Inter,sans-serif;font-weight:700;font-size:32px;line-height:40px;background:#fff}
.a{border-top:0;background:#fff;display:block}
.a b{font-weight:600}
.a.new{background:#e6eef9}
.lbl{position:absolute;box-sizing:border-box;font-family:Inter,sans-serif;font-size:30px;line-height:38px;color:#5f6468;background:#fff;padding:2px 8px;white-space:nowrap;text-align:center}
.ar{position:absolute;box-sizing:border-box;background:#f2f3f4;border-radius:14px}
.art{position:absolute;font-family:'Inter Tight',Inter,sans-serif;font-weight:700;font-size:40px;line-height:48px;color:#5f6468;white-space:nowrap}
.lgb{position:absolute;box-sizing:border-box;background:#f2f3f4;border-radius:10px}
.lgt{position:absolute;font-family:'Inter Tight',Inter,sans-serif;font-weight:700;font-size:36px;line-height:44px;letter-spacing:.04em;color:#333638}
.lg{position:absolute;font-family:Inter,sans-serif;font-size:32px;line-height:42px;color:#333638;white-space:nowrap}
.sw{display:inline-block;width:44px;height:30px;border:2px solid #333638;border-radius:6px;vertical-align:-6px;margin-right:14px}
.cap{position:absolute;font-family:Inter,sans-serif;font-size:32px;line-height:42px;color:#5f6468;white-space:nowrap}
""" % W + "".join(f".ty-{k} .th{{background:{v}}}\n" for k, v in TYPE_FILL.items())

def card(nid, x=0, y=0):
    n = NODES[nid]
    out = [f'<div class="t dg-card ty-{n["type"]}" id="t-{nid}" style="left:{x}px;top:{y}px"><div class="th">{html.escape(n["name"])}</div>'
           f'<div class="d">{html.escape(n["desc"])}</div>']
    if KIND == "er":
        for name, k, new in n["rows"]:
            out.append(f'<div class="f{" new" if new else ""}" data-f="{html.escape(name)}"><span class="n">{html.escape(name)}</span><span class="k">{k}</span></div>')
    else:
        for name, new in n["attrs"]:
            out.append(f'<div class="f{" new" if new else ""}"><span class="n">{html.escape(name)}</span></div>')
        out.append('<div class="ah">Actions</div>')
        for role, what, new in n["actions"]:
            out.append(f'<div class="a{" new" if new else ""}"><b>{html.escape(role)}:</b> {html.escape(what)}</div>')
    out.append('</div>')
    return "\n".join(out)

def page(body, w, h, script=True):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(MODEL["title"])}</title><link rel="stylesheet" href="board.css">'
            f'<style>{FONTS}body{{margin:0;background:#fff}}{CSS}</style></head>'
            f'<body><div class="dg-board" id="board" style="position:relative;width:{w}px;height:{h}px;background:#fff">{body}</div>'
            + ('<script src="board.js"></script>' if script else '') + '</body></html>')

# ---------- measure ----------
if sys.argv[2] == "--measure":
    body = "".join(card(nid, 0, i * 3000) for i, nid in enumerate(NODES))
    body += "".join(f'<div class="lbl" id="l{i}" style="left:0;top:{i*60}px">{html.escape(e.get("label", ""))}</div>' for i, e in enumerate(EDGES))
    open("measure.html", "w").write(page(body, W, len(NODES) * 3000, False))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto("file://" + os.getcwd() + "/measure.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        m = pg.evaluate("""()=>({nodes:Object.fromEntries([...document.querySelectorAll('.t')].map(t=>{const r=t.getBoundingClientRect();
          const rows={};t.querySelectorAll('.f[data-f]').forEach(f=>{const q=f.getBoundingClientRect();rows[f.dataset.f]=Math.round(q.top-r.top+q.height/2)});
          return [t.id.slice(2),{h:Math.ceil(r.height),rows}]})),
          labels:[...document.querySelectorAll('.lbl')].map(l=>[Math.ceil(l.getBoundingClientRect().width),Math.ceil(l.getBoundingClientRect().height)])})""")
        b.close()
    m["cardWidth"] = W
    json.dump(m, open("measure.json", "w"), indent=1)
    print("measure.json:", len(m["nodes"]), "cards")
    sys.exit()

# ---------- draw ----------
LAY = json.load(open(sys.argv[2]))
NAME = sys.argv[3] if len(sys.argv) > 3 else MODEL["kind"]
M = json.load(open("measure.json"))
POS = LAY["positions"]; AREAS = LAY["areas"]; ROUTES = LAY["routes"]
assert len(ROUTES) == len(EDGES), f"{len(ROUTES)} routes for {len(EDGES)} links"
H = {n: M["nodes"][n]["h"] for n in NODES}

allx = [a[0] for a in AREAS.values()] + [p[0] for r in ROUTES for p in r]
ally = [a[1] for a in AREAS.values()] + [p[1] for r in ROUTES for p in r]
ox, oy = BM - min(allx), BM - min(ally) + 40
G_W = int(max([a[0] + a[2] for a in AREAS.values()] + [p[0] for r in ROUTES for p in r]) + ox + BM)
G_H = int(max([a[1] + a[3] for a in AREAS.values()] + [p[1] for r in ROUTES for p in r]) + oy)
P = {i: [(x + ox, y + oy) for x, y in r] for i, r in enumerate(ROUTES)}
SEG = {i: list(zip(p, p[1:])) for i, p in P.items()}
V = lambda a, b: abs(a[0] - b[0]) < .5
Hz = lambda a, b: abs(a[1] - b[1]) < .5

def crosses(a, b, c, d):
    if V(a, b) and Hz(c, d):
        x, y = a[0], c[1]
        return min(a[1], b[1]) + 1 < y < max(a[1], b[1]) - 1 and min(c[0], d[0]) + 1 < x < max(c[0], d[0]) - 1
    if Hz(a, b) and V(c, d):
        return crosses(c, d, a, b)
    return False

pairs = [(i, j) for i in SEG for j in SEG if i < j and any(crosses(a, b, c, d) for a, b in SEG[i] for c, d in SEG[j])]
for i, j in pairs:
    print("crossing (drawn as a jump):", EDGES[i].get("label") or EDGES[i].get("fk"), EDGES[i]["parent"], "->", EDGES[i]["child"], "X",
          EDGES[j]["parent"], "->", EDGES[j]["child"])
for i, p in P.items():
    for a, b in zip(p, p[1:]):
        assert V(a, b) or Hz(a, b), f"route {i} has a slanted stretch {a} {b}"

def end_marks(pt, nxt, kind):
    (x0, y0), (x1, y1) = pt, nxt
    if abs(y0 - y1) < .5:
        d = 1 if x1 > x0 else -1
        A = lambda t, o: (x0 + d * t, y0 + o)
    else:
        d = 1 if y1 > y0 else -1
        A = lambda t, o: (x0 + o, y0 + d * t)
    seg = lambda p, q: f'<path d="M{p[0]} {p[1]} L{q[0]} {q[1]}"></path>'
    s, c = "", None
    if kind == "many":
        s += seg(A(30, 0), A(0, -16)) + seg(A(30, 0), A(0, 16)); c = A(46, 0)
    elif kind == "one":
        s += seg(A(14, -16), A(14, 16)) + seg(A(26, -16), A(26, 16))
    elif kind == "opt":
        s += seg(A(14, -16), A(14, 16)); c = A(34, 0)
    if c: s += f'<circle cx="{c[0]}" cy="{c[1]}" r="9" fill="#fff"></circle>'
    return s

def hop_path(i, p, r=18):
    """Square-cornered path; where it crosses another line, a small jump on its horizontal stretch."""
    out = [f"M{p[0][0]} {p[0][1]}"]
    for a, b in zip(p, p[1:]):
        if Hz(a, b) and not V(a, b):
            dr = 1 if b[0] > a[0] else -1
            xs = sorted({c[0] for j, q in P.items() if j != i for c, d in zip(q, q[1:])
                         if V(c, d) and min(c[1], d[1]) + 1 < a[1] < max(c[1], d[1]) - 1 and min(a[0], b[0]) + r + 2 < c[0] < max(a[0], b[0]) - r - 2},
                        key=lambda x: x * dr)
            for x in xs:
                out.append(f"L{x - dr * r} {a[1]} A{r} {r} 0 0 {1 if dr > 0 else 0} {x + dr * r} {a[1]}")
        out.append(f"L{b[0]} {b[1]}")
    return " ".join(out)

body = []
NR = [(x + ox, y + oy, x + ox + W, y + oy + H[n]) for n, (x, y) in POS.items()]
for aid, (ax, ay, aw, ah) in AREAS.items():           # areas, with their title in a band clear of lines
    tw = 23 * len(ATITLE[aid])
    for ty in (ay + oy + 40, ay + oy + ah - 88):
        xs = [x for x in range(int(ax + ox + 60), int(ax + ox + aw - tw - 40), 10)
              if not any(min(p[0], q[0]) - 16 < x + tw and max(p[0], q[0]) + 16 > x and min(p[1], q[1]) < ty + 50 and max(p[1], q[1]) > ty
                         for s in SEG.values() for p, q in s)]
        if xs: break
    tx = xs[0] if xs else ax + ox + 60
    if not xs: print("area title crosses a line:", aid)
    NR.append((tx - 10, ty - 10, tx + tw + 10, ty + 58))
    body.append(f'<div class="ar" style="left:{ax+ox}px;top:{ay+oy}px;width:{aw}px;height:{ah}px"></div>'
                f'<div class="art dg-label" style="left:{tx}px;top:{ty}px">{html.escape(ATITLE[aid])}</div>')

for i, e in enumerate(EDGES):
    p = P[i]
    if KIND == "er":
        marks = end_marks(p[-1], p[-2], e["childEnd"]) + end_marks(p[0], p[1], e["parentEnd"])
    else:
        marks = end_marks(p[-1], p[-2], e["many"]) + end_marks(p[0], p[1], "one")
    body.append(f'<svg class="dg-arrow er" aria-label="{e["parent"]} to {e["child"]}" data-pts="{json.dumps(p)}" data-ends="t-{e["parent"]} t-{e["child"]}" '
                f'style="position:absolute;left:0;top:0;overflow:visible" width="1" height="1"><g fill="none" stroke="#333638" stroke-width="3.5" stroke-linejoin="round">'
                f'<path d="{hop_path(i, p)}"></path>{marks}</g></svg>')

def hit(b, r, pad=6):
    return not (b[2] + pad < r[0] or b[0] - pad > r[2] or b[3] + pad < r[1] or b[1] - pad > r[3])
placed = []
for i, e in enumerate(EDGES):                          # verb labels beside their own line
    if not e.get("label"): continue
    lw, lh = M["labels"][i]
    def shared(a, b):
        return any(V(a, b) and V(c, d) and abs(a[0] - c[0]) < .5 and min(c[1], d[1]) < max(a[1], b[1]) and max(c[1], d[1]) > min(a[1], b[1])
                   or Hz(a, b) and Hz(c, d) and abs(a[1] - c[1]) < .5 and min(c[0], d[0]) < max(a[0], b[0]) and max(c[0], d[0]) > min(a[0], b[0])
                   for j in SEG if j != i for c, d in SEG[j])
    cands = []
    for a, b in SEG[i]:
        sh = shared(a, b)
        if V(a, b):
            y0, y1 = sorted((a[1], b[1]))
            for f in (0.5, 0.35, 0.65, 0.2, 0.8):
                for sd in (1, -1):
                    cands.append((sh, e.get("labelOnTop", False), -(y1 - y0), abs(f - .5), a[0] + sd * (lw / 2 + 12), y0 + (y1 - y0) * f))
        else:
            x0, x1 = sorted((a[0], b[0]))
            if x1 - x0 > lw + 60:
                for f in (0.5, 0.3, 0.7):
                    cands.append((sh, False, -(x1 - x0) / 3, abs(f - .5), x0 + (x1 - x0) * f, a[1] - lh / 2 - 8))
    cands.sort()
    box = None
    for c in cands:
        cx, cy = c[-2], c[-1]
        bx = (cx - lw / 2, cy - lh / 2, cx + lw / 2, cy + lh / 2)
        if any(hit(bx, r) for r in NR) or any(hit(bx, q) for q in placed): continue
        if any(hit(bx, (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), 4) for s in SEG.values() for a, b in s): continue
        if bx[0] < BM or bx[2] > G_W - BM: continue
        box = bx; break
    if box is None:
        print("label not placed clear:", e["label"]); cx, cy = cands[0][-2], cands[0][-1]; box = (cx - lw / 2, cy - lh / 2, cx + lw / 2, cy + lh / 2)
    placed.append(box)
    body.append(f'<div class="lbl dg-label" style="left:{box[0]:.0f}px;top:{box[1]:.0f}px;width:{lw}px">{html.escape(e["label"])}</div>')

for n, (x, y) in POS.items():
    body.append(card(n, x + ox, y + oy))

# legend
ly = G_H + 80
def lsvg(x, y, kind):
    return (f'<svg style="position:absolute;left:0;top:0;overflow:visible" width="1" height="1"><g fill="none" stroke="#333638" stroke-width="3.5">'
            f'<path d="M{x} {y} L{x+120} {y}"></path>{end_marks((x+120, y), (x, y), kind)}</g></svg>')
L1, x, legend = ly + 96, BM + 40, []
ends = [("one", "exactly one"), ("many", "zero, one or many"), ("opt", "zero or one")] if KIND == "er" else [("one", "one"), ("many", "many")]
for kind, txt in ends:
    legend.append(lsvg(x, L1 + 21, kind)); legend.append(f'<div class="lg dg-legend-text" style="left:{x+150}px;top:{L1}px">{txt}</div>'); x += 150 + len(txt) * 17 + 90
legend.append(f'<div class="lg dg-legend-text" style="left:{x}px;top:{L1}px">' + (
    "<b>PK</b> the record's own id &nbsp;&nbsp; <b>FK</b> the id of a record in another table: how they link" if KIND == "er"
    else html.escape(MODEL.get("labelNote", 'Words on a line: the upper object, then what it does to the lower one'))) + '</div>')
L2 = L1 + 70
legend.append(f'<div class="lg new dg-legend-text" style="left:{BM+40}px;top:{L2}px;padding:4px 20px 4px 30px">{html.escape(MODEL.get("newLabel", "To add: not there yet"))}</div>')
legend.append(f'<div class="lg dg-legend-text" style="left:{BM+700}px;top:{L2}px;padding:4px 20px;background:#fff;border:1.5px solid #d9dcdd">{html.escape(MODEL.get("oldLabel", "There today"))}</div>')
if MODEL.get("legendNote"):
    legend.append(f'<div class="lg dg-legend-text" style="left:{BM+1180}px;top:{L2+4}px">{html.escape(MODEL["legendNote"])}</div>')
L3, x = L2 + 70, BM + 40
for t in TYPES:
    legend.append(f'<div class="lg dg-legend-text" style="left:{x}px;top:{L3}px"><span class="sw" style="background:{t["fill"]}"></span>{html.escape(t["label"])}</div>')
    x += 110 + len(t["label"]) * 17 + 60
legend.append(f'<div class="lg dg-legend-text" style="left:{x}px;top:{L3}px"><span class="sw" style="background:#f2f3f4;border-color:#f2f3f4"></span>{html.escape(MODEL.get("areaNote", "Grey areas: records of one part of the work"))}</div>')
LH = 300
body.append(f'<div class="lgb" style="left:{BM}px;top:{ly}px;width:{G_W-2*BM}px;height:{LH}px"></div>')
body.append(f'<div class="lgt dg-legend-title" style="left:{BM+40}px;top:{ly+28}px">LEGEND:</div>')
body += legend
if MODEL.get("caption"):
    body.append(f'<div class="cap dg-caption" style="left:{BM}px;top:{ly+LH+36}px">{html.escape(MODEL["caption"])}</div>')
Ht = ly + LH + 36 + 42 + BM
body.append("""<script>document.querySelectorAll('svg.er').forEach(s=>{s.dgPoints=JSON.parse(s.dataset.pts);s.dgEnds=s.dataset.ends.split(' ').map(i=>document.getElementById(i));});</script>""")
open(f"{NAME}.html", "w").write(page("\n".join(body), G_W, Ht))
json.dump(dict(w=G_W, h=Ht, crossings=len(pairs)), open(f"{NAME}_size.json", "w"))
print(f"{NAME}.html {G_W}x{Ht}, crossings: {len(pairs)}")
