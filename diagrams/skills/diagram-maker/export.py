"""Export a board as an editable PPTX, an SVG, a transparent PNG at 2x and a one-page PDF.

    python3 export.py board.html [out_dir]

The board is the element with id="board". Needs: pip install playwright python-pptx pillow
(and a Chrome or `playwright install chromium`). Set CHROME=/path/to/chrome to use an installed one.
"""
import base64, io, json, os, sys, urllib.parse, urllib.request
from PIL import Image
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

# Reads every visible part of the board in paint order, in board pixels.
COLLECT = r"""() => {
const B = document.getElementById('board'), O = B.getBoundingClientRect(), out = [];
const rgba = c => { const m = (c || '').match(/[\d.]+/g); return m && m.length >= 3 && (m[3] === undefined || +m[3] > 0) ? [+m[0], +m[1], +m[2], m[3] === undefined ? 1 : +m[3]] : null; };
const op = e => { let o = 1; for (; e && e !== B.parentElement; e = e.parentElement) o *= +getComputedStyle(e).opacity; return o; };
const P = (x, y) => [x - O.left, y - O.top];
const paints = s => !!(rgba(s.backgroundColor) || (parseFloat(s.borderTopWidth) > 0 && s.borderTopStyle !== 'none' && rgba(s.borderTopColor)));
const pseudos = e => ['::before', '::after'].map(w => getComputedStyle(e, w)).filter(s => s.content !== 'none' && s.position === 'absolute' && paints(s));
const boxed = e => paints(getComputedStyle(e)) || pseudos(e).length > 0;
const leaf = new Set([...B.querySelectorAll('*')].filter(e => !(e instanceof SVGElement) && boxed(e) && ![...e.querySelectorAll('*')].some(d => !(d instanceof SVGElement) && boxed(d))));
const group = e => { for (; e && e !== B; e = e.parentElement) if (leaf.has(e)) return [...leaf].indexOf(e); return null; };
const visible = e => { const s = getComputedStyle(e); return s.display !== 'none' && s.visibility !== 'hidden'; };
function pts(el) {  // points of a path or polygon, on the page
  const m = el.getScreenCTM(), tp = (x, y) => { const p = new DOMPoint(x, y).matrixTransform(m); return P(p.x, p.y); };
  if (el.tagName === 'polygon' || el.tagName === 'polyline') return [...el.points].map(p => tp(p.x, p.y));
  const d = el.getAttribute('d') || '';
  if (/[^MLHVZmlhvz\d\s,.\-e]/.test(d)) { const n = el.getTotalLength(), r = []; for (let i = 0; i <= n; i += 6) { const p = el.getPointAtLength(i); r.push(tp(p.x, p.y)); } const p = el.getPointAtLength(n); r.push(tp(p.x, p.y)); return r; }
  const t = d.match(/[MLHVZmlhvz]|-?[\d.]+(?:e-?\d+)?/g) || [], r = []; let c = 'M', x = 0, y = 0, i = 0;
  while (i < t.length) {
    if (/[A-Za-z]/.test(t[i])) c = t[i++];
    if (c === 'Z' || c === 'z') { if (r.length) r.push(r[0]); continue; }
    const rel = c === c.toLowerCase(), C = c.toUpperCase();
    if (C === 'H') x = (rel ? x : 0) + +t[i++]; else if (C === 'V') y = (rel ? y : 0) + +t[i++];
    else { x = (rel ? x : 0) + +t[i++]; y = (rel ? y : 0) + +t[i++]; if (C === 'M') c = rel ? 'l' : 'L'; }
    r.push([x, y]);
  }
  return r.map(([a, b]) => tp(a, b));
}
function walk(e) {
  if (!visible(e)) return;
  const s = getComputedStyle(e), g = group(e), o = op(e);
  if (e instanceof SVGElement) {
    if (e.tagName === 'svg' || e.tagName === 'g') { for (const k of e.children) walk(k); return; }
    if (!(e instanceof SVGGeometryElement)) return;  // defs, markers, filters, text
    const k = e.getScreenCTM().a, sw = parseFloat(s.strokeWidth) * (s.vectorEffect === 'non-scaling-stroke' ? 1 : k);
    const base = {g, fill: rgba(s.fill), stroke: s.stroke !== 'none' ? rgba(s.stroke) : null, sw, dash: s.strokeDasharray === 'none' ? null : s.strokeDasharray.split(/[\s,]+/).map(v => parseFloat(v) * (s.vectorEffect === 'non-scaling-stroke' ? 1 : k)), op: o * +s.opacity};
    if (e.tagName === 'path' || e.tagName === 'polygon' || e.tagName === 'polyline' || e.tagName === 'line') {
      let p = e.tagName === 'line' ? (() => { const m = e.getScreenCTM(), f = (x, y) => { const q = new DOMPoint(x, y).matrixTransform(m); return P(q.x, q.y); }; return [f(+e.getAttribute('x1'), +e.getAttribute('y1')), f(+e.getAttribute('x2'), +e.getAttribute('y2'))]; })() : pts(e);
      const closed = e.tagName === 'polygon' || /[Zz]\s*$/.test(e.getAttribute('d') || '');
      out.push({t: closed ? 'poly' : 'line', p, head: s.markerEnd !== 'none' && !!s.markerEnd, ...base, fill: closed ? base.fill : null});
    } else if (e.tagName === 'rect' || e.tagName === 'circle' || e.tagName === 'ellipse') {
      const r = e.getBoundingClientRect(), [x, y] = P(r.left, r.top);
      out.push({t: e.tagName === 'rect' ? 'box' : 'oval', x, y, w: r.width, h: r.height, r: (parseFloat(e.getAttribute('rx')) || 0) * k, ...base});
    }
    return;
  }
  const r = e.getBoundingClientRect(), [x, y] = P(r.left, r.top);
  const box = (s, x, y, w, h) => {
    const sh = [];
    for (const m of (s.boxShadow === 'none' ? [] : s.boxShadow.split(/,(?![^(]*\))/))) {
      const c = rgba(m), n = m.replace(/rgba?\([^)]*\)/, '').match(/-?[\d.]+px/g) || [];
      if (c && n.length >= 3 && parseFloat(n[2]) === 0) sh.push({c, dx: parseFloat(n[0]), dy: parseFloat(n[1]), sp: parseFloat(n[3] || 0)});
    }
    out.push({t: 'box', g, x, y, w, h, r: parseFloat(s.borderTopLeftRadius) || 0, fill: rgba(s.backgroundColor),
      stroke: parseFloat(s.borderTopWidth) > 0 && s.borderTopStyle !== 'none' ? rgba(s.borderTopColor) : null, sw: parseFloat(s.borderTopWidth), dash: s.borderTopStyle === 'dashed' ? 'dashed' : s.borderTopStyle === 'dotted' ? 'dotted' : null, op: o, sh: sh.reverse()});
  };
  if (e !== B) {
    for (const ps of pseudos(e)) {  // shapes drawn by ::before / ::after, placed inside the padding box
      const bl = parseFloat(s.borderLeftWidth), bt = parseFloat(s.borderTopWidth), pw = e.clientWidth, ph = e.clientHeight;
      const L = parseFloat(ps.left), T = parseFloat(ps.top), R = parseFloat(ps.right), Bm = parseFloat(ps.bottom);
      const w = isNaN(R) ? parseFloat(ps.width) : pw - L - R, h = isNaN(Bm) ? parseFloat(ps.height) : ph - T - Bm;
      box(ps, x + bl + L, y + bt + T, w, h);
    }
    if (paints(s)) box(s, x, y, r.width, r.height);
  }
  if (e.tagName === 'IMG' && e.complete && e.naturalWidth) {
    const k = Math.min(r.width / e.naturalWidth, r.height / e.naturalHeight), fit = s.objectFit === 'contain' ? [e.naturalWidth * k, e.naturalHeight * k] : [r.width, r.height];
    out.push({t: 'img', g, src: e.currentSrc, x: x + (r.width - fit[0]) / 2, y: y + (r.height - fit[1]) / 2, w: fit[0], h: fit[1], op: o});
  }
  const lines = [];
  for (const n of e.childNodes) {
    if (n.nodeType !== 3 || !n.textContent.trim()) continue;
    const re = /\S+/g; let m;
    while ((m = re.exec(n.textContent))) {
      const rg = document.createRange(); rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length);
      const b = rg.getBoundingClientRect(), [wx, wy] = P(b.left, b.top), last = lines[lines.length - 1];
      if (last && Math.abs(last.y - wy) < b.height / 2) { last.text += ' ' + m[0]; last.w = wx + b.width - last.x; }
      else lines.push({text: m[0], x: wx, y: wy, w: b.width, h: b.height});
    }
  }
  if (lines.length) {
    let txt = lines.map(l => l.text);
    if (s.textTransform === 'uppercase') txt = txt.map(t => t.toUpperCase());
    lines.forEach((l, i) => l.text = txt[i]);
    out.push({t: 'text', g, lines, font: s.fontFamily.split(',')[0].replace(/["']/g, '').trim(), size: parseFloat(s.fontSize), weight: +s.fontWeight,
      color: rgba(s.color), align: s.textAlign, lh: parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2, ls: parseFloat(s.letterSpacing) || 0, op: o});
  }
  for (const k of e.children) walk(k);
}
const bs = getComputedStyle(B), bg = rgba(bs.backgroundColor);
if (bg && !(bg[0] === 255 && bg[1] === 255 && bg[2] === 255) || bs.backgroundImage !== 'none') out.push({t: 'box', g: null, x: 0, y: 0, w: B.offsetWidth, h: B.offsetHeight, r: 0, fill: bg || [255, 255, 255, 1], stroke: null, sw: 0, dash: null, op: 1, sh: []});
walk(B);
return {w: B.offsetWidth, h: B.offsetHeight, items: out};
}"""

WEIGHTS = {100: "Thin", 200: "ExtraLight", 300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 900: "Black"}


def head(p, sw):
    """Tip and the two back corners of an arrowhead whose line ends at p[-1] (component Arrow)."""
    (ax, ay), (bx, by) = p[-2], p[-1]
    L = ((bx - ax) ** 2 + (by - ay) ** 2) ** .5 or 1
    dx, dy = (bx - ax) / L, (by - ay) / L
    tip = (bx + 2 * sw * dx, by + 2 * sw * dy)
    base = (tip[0] - 6.67 * sw * dx, tip[1] - 6.67 * sw * dy)
    return tip, (base[0] - 3.33 * sw * dy, base[1] + 3.33 * sw * dx), (base[0] + 3.33 * sw * dy, base[1] - 3.33 * sw * dx)


RASTER = {}  # SVG pictures drawn to PNG in the browser, for PowerPoint


def read(src):
    return urllib.request.urlopen(src).read() if not src.startswith("data:") else base64.b64decode(src.split(",", 1)[1])


def is_svg(data):
    return data.lstrip()[:5] in (b"<?xml", b"<svg ") or b"<svg" in data[:300]


def image_bytes(src):
    """PNG bytes of a picture, whatever its format."""
    if src in RASTER:
        return RASTER[src]
    data = read(src)
    im = Image.open(io.BytesIO(data))
    if im.format == "PNG":
        return data
    buf = io.BytesIO(); im.convert("RGBA").save(buf, "PNG"); return buf.getvalue()


def dash_svg(d, sw):
    """stroke-dasharray for a CSS border style or an SVG dash list."""
    if not d:
        return ""
    if d == "dotted":
        return f' stroke-dasharray="0.1 {2 * sw:.1f}" stroke-linecap="round"'
    if d == "dashed":
        return f' stroke-dasharray="{3 * sw:.1f} {2 * sw:.1f}"'
    return ' stroke-dasharray="' + " ".join(f"{v:.1f}" for v in d) + '"'


def dash_pptx(d, sw):
    if d == "dotted" or (isinstance(d, list) and d and d[0] <= sw):
        return MSO_LINE_DASH_STYLE.ROUND_DOT
    return MSO_LINE_DASH_STYLE.DASH


def hexc(c):
    return "#%02x%02x%02x" % tuple(int(v) for v in c[:3])


# ---------- SVG

def to_svg(b):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{b["w"]}" height="{b["h"]}" viewBox="0 0 {b["w"]} {b["h"]}">']
    paint = lambda k, c, op=1: f' {k}="{hexc(c)}"' + (f' {k}-opacity="{c[3] * op:.3g}"' if c[3] * op < 1 else "") if c else f' {k}="none"'
    for i in b["items"]:
        op, t = i.get("op", 1), i["t"]
        if t in ("box", "oval"):
            for s in i.get("sh", []):
                o.append(f'<rect x="{i["x"] + s["dx"] - s["sp"]:.1f}" y="{i["y"] + s["dy"] - s["sp"]:.1f}" width="{i["w"] + 2 * s["sp"]:.1f}" height="{i["h"] + 2 * s["sp"]:.1f}" rx="{i["r"]}"{paint("fill", s["c"], op)}/>')
            sw = i["sw"] if i["stroke"] else 0
            dash = dash_svg(i["dash"], sw)
            if t == "oval":
                o.append(f'<ellipse cx="{i["x"] + i["w"] / 2:.1f}" cy="{i["y"] + i["h"] / 2:.1f}" rx="{(i["w"] - sw) / 2:.1f}" ry="{(i["h"] - sw) / 2:.1f}"{paint("fill", i["fill"], op)}{paint("stroke", i["stroke"], op)} stroke-width="{sw}"{dash}/>')
            else:  # CSS borders sit inside the box
                o.append(f'<rect x="{i["x"] + sw / 2:.1f}" y="{i["y"] + sw / 2:.1f}" width="{i["w"] - sw:.1f}" height="{i["h"] - sw:.1f}" rx="{max(i["r"] - sw / 2, 0):.1f}"{paint("fill", i["fill"], op)}{paint("stroke", i["stroke"], op)} stroke-width="{sw}"{dash}/>')
        elif t == "img":
            data = read(i["src"])
            href = "data:image/svg+xml;base64," + base64.b64encode(data).decode() if is_svg(data) else "data:image/png;base64," + base64.b64encode(image_bytes(i["src"])).decode()
            o.append(f'<image x="{i["x"]:.1f}" y="{i["y"]:.1f}" width="{i["w"]:.1f}" height="{i["h"]:.1f}" opacity="{op:.3g}" xlink:href="{href}"/>')
        elif t in ("line", "poly"):
            d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in i["p"]) + (" Z" if t == "poly" else "")
            dash = dash_svg(i["dash"], i["sw"])
            o.append(f'<path d="{d}"{paint("fill", i["fill"], op)}{paint("stroke", i["stroke"], op)} stroke-width="{i["sw"]:.2f}" stroke-linecap="round" stroke-linejoin="round"{dash}/>')
            if i.get("head") and i["stroke"] and len(i["p"]) > 1:  # drawn triangle, not a marker
                o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in head(i["p"], i["sw"]))}"{paint("fill", i["stroke"], op)}/>')
        elif t == "text":
            fam = i["font"]
            ps = fam.replace(" ", "") + "-" + WEIGHTS.get(round(i["weight"] / 100) * 100, "Regular")
            for l in i["lines"]:
                y = l["y"] + l["h"] / 2 + i["size"] * 0.36
                txt = l["text"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                ls = f' letter-spacing="{i["ls"]}"' if i["ls"] else ""
                o.append(f'<text x="{l["x"]:.1f}" y="{y:.1f}" font-family="{ps}, \'{fam}\', sans-serif" font-size="{i["size"]}" font-weight="{i["weight"]}"{ls}{paint("fill", i["color"], op)}>{txt}</text>')
    o.append("</svg>")
    return "\n".join(o)


# ---------- PPTX

def to_pptx(b, path):
    prs = Presentation()
    SW, SH = 12192000, 6858000  # one 16:9 slide, 13.33 x 7.5 in, so it pastes into any deck
    k = min(SW / b["w"], SH / b["h"])  # EMU per board pixel; the board is fitted and centred
    ox, oy = (SW - b["w"] * k) / 2, (SH - b["h"] * k) / 2
    prs.slide_width, prs.slide_height = Emu(SW), Emu(SH)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    E = lambda v: Emu(int(round(v * k)))  # sizes
    X = lambda v: Emu(int(round(v * k + ox)))  # positions
    Y = lambda v: Emu(int(round(v * k + oy)))
    groups = {}

    def shapes(i):
        g = i.get("g")
        if g is None:
            return slide.shapes
        if g not in groups:
            groups[g] = slide.shapes.add_group_shape()
            sp = groups[g]._element.grpSpPr; sp.append(sp.makeelement(qn("a:effectLst"), {}))  # no shadow
        return groups[g].shapes

    def color(fmt, c, op=1):
        fmt.solid(); fmt.fore_color.rgb = RGBColor(*[int(v) for v in c[:3]])
        if c[3] * op < 1:
            clr = fmt._xPr.find(qn("a:solidFill"))[0]
            a = clr.makeelement(qn("a:alpha"), {"val": str(int(c[3] * op * 100000))}); clr.append(a)

    def line(sh, c, sw, dash, op=1):
        if not c:
            sh.line.fill.background(); return
        color(sh.line.fill, c, op); sh.line.width = E(sw)
        if dash:
            sh.line.dash_style = dash_pptx(dash, sw)

    def rect(sh_list, x, y, w, h, r, fill, stroke, sw, dash, op):
        kind = MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE
        s = sh_list.add_shape(kind, X(x + sw / 2), Y(y + sw / 2), E(w - sw), E(h - sw))
        if r:
            s.adjustments[0] = min(r / max(min(w, h), 1), .5)
        color(s.fill, fill, op) if fill else s.fill.background()
        line(s, stroke, sw, dash, op); s.shadow.inherit = False
        s.text_frame.text = ""
        return s

    for i in b["items"]:
        t, op = i["t"], i.get("op", 1)
        if t in ("box", "oval"):
            for s in i.get("sh", []):
                rect(shapes(i), i["x"] + s["dx"] - s["sp"], i["y"] + s["dy"] - s["sp"], i["w"] + 2 * s["sp"], i["h"] + 2 * s["sp"], i["r"], s["c"], None, 0, False, op)
            sw = i["sw"] if i["stroke"] else 0
            if t == "oval":
                s = shapes(i).add_shape(MSO_SHAPE.OVAL, X(i["x"] + sw / 2), Y(i["y"] + sw / 2), E(i["w"] - sw), E(i["h"] - sw))
                color(s.fill, i["fill"], op) if i["fill"] else s.fill.background(); line(s, i["stroke"], sw, i["dash"], op); s.shadow.inherit = False
            else:
                rect(shapes(i), i["x"], i["y"], i["w"], i["h"], i["r"], i["fill"], i["stroke"], sw, i["dash"], op)
        elif t == "img":
            shapes(i).add_picture(io.BytesIO(image_bytes(i["src"])), X(i["x"]), Y(i["y"]), E(i["w"]), E(i["h"]))
        elif t in ("line", "poly"):
            p = [list(q) for q in i["p"]]
            if len(p) < 2:
                continue
            if i.get("head"):
                p[-1] = list(head(p, i["sw"])[0])  # the line runs to the tip; PowerPoint draws the head
            ff = shapes(i).build_freeform(X(p[0][0]), Y(p[0][1]), scale=1.0)
            ff.add_line_segments([(X(x), Y(y)) for x, y in p[1:]], close=(t == "poly"))
            s = ff.convert_to_shape()
            color(s.fill, i["fill"], op) if (t == "poly" and i["fill"]) else s.fill.background()
            line(s, i["stroke"], i["sw"], i["dash"], op); s.shadow.inherit = False
            ln = s.line._get_or_add_ln()
            ln.set("cap", "rnd")
            if i.get("head"):
                ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "lg", "len": "lg"}))
        elif t == "text":
            ls = i["lines"]
            x0 = min(l["x"] for l in ls); x1 = max(l["x"] + l["w"] for l in ls)
            y0 = ls[0]["y"]; y1 = ls[-1]["y"] + ls[-1]["h"]
            pad = i["size"] * .15  # room for PowerPoint's wider text
            tb = shapes(i).add_textbox(X(x0 - pad), Y(y0), E(x1 - x0 + 2 * pad), E(y1 - y0))
            tf = tb.text_frame
            tf.word_wrap = False; tf.auto_size = None; tf.vertical_anchor = MSO_ANCHOR.TOP
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
            for n, l in enumerate(ls):
                para = tf.paragraphs[0] if n == 0 else tf.add_paragraph()
                para.alignment = {"center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT, "end": PP_ALIGN.RIGHT}.get(i["align"], PP_ALIGN.LEFT)
                para.line_spacing = Pt(l["h"] * k / 12700)
                r = para.add_run(); r.text = l["text"]
                f = r.font; f.name = i["font"]; f.size = Pt(i["size"] * k / 12700); f.bold = i["weight"] >= 600
                if i["color"]:
                    color(f.fill, i["color"], op)
    for st in slide.shapes._spTree.iter(qn("p:style")):  # drop theme styles: no theme shadow, only our fills and lines
        st.getparent().remove(st)
    prs.save(path)


def main(src, out):
    os.makedirs(out, exist_ok=True)
    name = os.path.splitext(os.path.basename(src))[0]
    url = "file://" + urllib.parse.quote(os.path.abspath(src))
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=os.environ.get("CHROME") or None)
        def open_board(scale):
            pg = br.new_page(device_scale_factor=scale, viewport={"width": 1200, "height": 800})
            pg.goto(url); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
            try:  # board.js has drawn the arrows
                pg.wait_for_function("!document.querySelector('#board .dg-link')", timeout=10000)
            except Exception:
                sys.exit('The arrows were not drawn: put <script src="board.js"></script> before </body>, next to board.css.')
            return pg
        pg = open_board(2)
        w, h = pg.evaluate("[board.offsetWidth, board.offsetHeight]")
        if w * 2 > 8000:  # the PNG stays at most 8000 px wide, so the chat accepts it
            pg.close(); pg = open_board(8000 / w)
        pg.set_viewport_size({"width": w + 200, "height": h + 200}); pg.wait_for_timeout(300)
        board = pg.evaluate(COLLECT)
        for i in board["items"]:  # vector pictures become sharp PNGs for PowerPoint, 4x their size on the board
            if i["t"] == "img" and i["src"] not in RASTER and is_svg(read(i["src"])):
                q = br.new_page(device_scale_factor=4)
                data = "data:image/svg+xml;base64," + base64.b64encode(read(i["src"])).decode()
                q.set_content(f'<html><body style="margin:0;background:transparent"><img id="i" src="{data}" style="width:{i["w"]}px;height:{i["h"]}px;display:block"></body></html>')
                q.wait_for_timeout(200); RASTER[i["src"]] = q.locator("#i").screenshot(omit_background=True); q.close()
        pg.add_style_tag(content=f"@page{{size:{w}px {h}px;margin:0}} html,body{{margin:0;height:{h}px;overflow:hidden}}")
        pg.pdf(path=f"{out}/{name}.pdf", print_background=True, prefer_css_page_size=True)
        white = pg.evaluate("(() => { const s = getComputedStyle(board); return s.backgroundImage === 'none' && /^rgba?\\(255, 255, 255|rgba\\(0, 0, 0, 0\\)/.test(s.backgroundColor); })()")
        pg.add_style_tag(content="html,body" + (",#board" if white else "") + "{background:transparent!important}")  # transparent unless the style colours the board
        pg.locator("#board").screenshot(path=f"{out}/{name}.png", omit_background=True)
        br.close()
    open(f"{out}/{name}.svg", "w").write(to_svg(board))
    to_pptx(board, f"{out}/{name}.pptx")
    print(json.dumps({k: f"{out}/{name}.{k}" for k in ("pptx", "svg", "png", "pdf")}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "export")
