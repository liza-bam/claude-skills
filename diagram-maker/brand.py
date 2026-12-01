"""Make a diagram style from a brand: its accent colour, text colour and fonts.

    python3 brand.py acme --url https://acme.com
    python3 brand.py acme --accent "#e4572e" --ink "#1d1d1f" --font-heading "Poppins" --font-body "Inter"

Writes styles/acme/style.css next to the board (run it in the board's folder), a set of overrides for board.css like the other styles, and prints
what it took and every contrast it checked. With --url it reads the site's own colours and fonts
(needs Playwright and access to the site); any value given on the command line wins over the site's.
"""
import argparse, collections, os, re, sys

p = argparse.ArgumentParser()
p.add_argument("name")
p.add_argument("--url")
p.add_argument("--accent")
p.add_argument("--ink")
p.add_argument("--font-heading")
p.add_argument("--font-body")
a = p.parse_args()

# Reads the colours people actually see: text, links and buttons, weighted by how much of the page they cover.
READ = r"""() => {
const out = {text: {}, accent: {}, fh: {}, fb: {}};
const add = (m, k, w) => { if (k) m[k] = (m[k] || 0) + w; };
const fam = (s) => s.fontFamily.split(',')[0].replace(/["']/g, '').trim();
for (const e of document.querySelectorAll('body *')) {
  const s = getComputedStyle(e), r = e.getBoundingClientRect(), area = r.width * r.height;
  if (!area || s.visibility === 'hidden' || s.display === 'none') continue;
  const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
  if (own) { add(out.text, s.color, e.textContent.length); add(/^H[1-3]$/.test(e.tagName) ? out.fh : out.fb, fam(s), e.textContent.length); }
  if (e.matches('a, button, [role=button], .btn, .button')) { add(out.accent, s.backgroundColor, area); add(out.accent, s.color, area / 4); }
}
return out;
}"""


def rgb(c):
    if c.startswith("#"):
        c = c.lstrip("#"); c = "".join(x * 2 for x in c) if len(c) == 3 else c
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    v = [float(x) for x in re.findall(r"[\d.]+", c)]
    return None if len(v) > 3 and v[3] < 0.5 else tuple(int(x) for x in v[:3])


def hexc(c):
    return "#%02x%02x%02x" % c


def lum(c):
    v = [x / 255 for x in c]
    v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contrast(a, b):
    x, y = sorted([lum(a), lum(b)], reverse=True)
    return (x + 0.05) / (y + 0.05)


def mix(a, b, t):  # t of a, the rest b
    return tuple(round(a[i] * t + b[i] * (1 - t)) for i in range(3))


def darken_to(c, bg, k):  # the same hue, darkened until it reaches contrast k against bg
    t = 1.0
    while contrast(c, bg) < k and t > 0:
        t -= 0.02; c2 = mix(c, (0, 0, 0), t)
        if contrast(c2, bg) >= k:
            return c2
    return c if contrast(c, bg) >= k else (0, 0, 0)


def saturation(c):
    m, n = max(c), min(c)
    return 0 if m == 0 else (m - n) / m


site = {}
if a.url:
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            br = pw.chromium.launch(executable_path=os.environ.get("CHROME") or None)
            pg = br.new_page(viewport={"width": 1440, "height": 2000})
            pg.goto(a.url, wait_until="networkidle", timeout=30000); pg.wait_for_timeout(1000)
            site = pg.evaluate(READ); br.close()
    except Exception as e:
        sys.exit(f"Could not read {a.url} ({e.__class__.__name__}). Give the colours and fonts instead: --accent, --ink, --font-heading, --font-body.")

top = lambda m, ok=lambda k: True: next((k for k, _ in collections.Counter(m).most_common() if ok(k)), None)
ink = rgb(a.ink) if a.ink else rgb(top(site.get("text", {}), lambda k: rgb(k) and saturation(rgb(k)) < 0.35) or "#333638")
accent = rgb(a.accent) if a.accent else rgb(top(site.get("accent", {}), lambda k: rgb(k) and saturation(rgb(k)) > 0.35 and 0.03 < lum(rgb(k)) < 0.8) or "#4a7fd0")
fh = a.font_heading or top(site.get("fh", {})) or "Inter Tight"
fb = a.font_body or top(site.get("fb", {})) or "Inter"
if not (ink and accent):
    sys.exit("No usable colours found. Give them with --accent and --ink.")

W = (255, 255, 255)
ink = darken_to(ink, W, 7)                       # cards and titles
lane_people = mix(accent, W, 0.10)               # light tint of the brand colour
lane_system = mix(ink, W, 0.06)
blue = darken_to(accent, lane_people, 3)         # arrows with a person at one end: 3:1 on the lane and on white
deep = darken_to(accent, lane_people, 4.5)       # lane titles: text, 4.5:1
label = darken_to(mix(ink, W, 0.7), lane_system, 4.5)
border = darken_to(mix(ink, W, 0.75), lane_system, 3)
card = (255, 255, 255)
checks = [("text on cards", ink, card, 4.5), ("labels on the board", label, W, 4.5), ("labels in a grey lane", label, lane_system, 4.5),
          ("lane title on its lane", deep, lane_people, 4.5), ("people arrows on white", blue, W, 3), ("people arrows on their lane", blue, lane_people, 3),
          ("system lane border", border, lane_system, 3), ("card border on white", ink, W, 3)]

def google(f):  # is the family on Google Fonts? If Google Fonts can't be reached, assume it is
    import urllib.request, urllib.error
    try:
        urllib.request.urlopen("https://fonts.googleapis.com/css2?family=" + f.replace(" ", "+"), timeout=10); return True
    except urllib.error.HTTPError:
        return False
    except Exception:
        return True
families = "&".join("family=" + f.replace(" ", "+") + ":wght@400;500;600;700;800" for f in dict.fromkeys([fh, fb]) if google(f))
css = f"""/* {a.name}: a brand style made by brand.py{' from ' + a.url if a.url else ''}.
   Accent {hexc(accent)}, ink {hexc(ink)}, headings {fh}, text {fb}. Contrast checked to WCAG AA. */
{'@import url("https://fonts.googleapis.com/css2?' + families + '&display=swap");' if families else ''}
:root{{
  --board:#ffffff;
  --ink:{hexc(ink)};
  --card:{hexc(card)};
  --label:{hexc(label)};
  --people-blue:{hexc(blue)};
  --people-blue-deep:{hexc(deep)};
  --lane-people:{hexc(lane_people)};
  --lane-system:{hexc(lane_system)};
  --lane-system-border:{hexc(border)};
  --information:{hexc(blue)};
  --font-heading:"{fh}", "Inter Tight", Inter, sans-serif;
  --font-body:"{fb}", Inter, sans-serif;
}}
.dg-card,.dg-decision>span{{font-family:var(--font-body)}}  /* the brand's heading face on titles only; cards are read, so they take the text face */
"""
out = os.path.join("styles", re.sub(r"[^a-z0-9]+", "-", a.name.lower()).strip("-"), "style.css")  # next to the board, not in the skill
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w").write(css)

print(f"Wrote {out}")
print(f"Took: accent {hexc(accent)}, ink {hexc(ink)}, headings {fh}, text {fb}" + (f" (from {a.url})" if a.url else ""))
bad = 0
for what, fg, bg, need in checks:
    k = contrast(fg, bg); bad += k < need
    print(f"  {'ok  ' if k >= need else 'LOW '} {what}: {k:.1f}:1 (needs {need})")
for f in dict.fromkeys([fh, fb]):
    if not google(f):
        print(f"  {f} is not on Google Fonts: the board shows it only where it is installed, Inter elsewhere. Give --font-heading / --font-body to choose another.")
sys.exit(1 if bad else 0)
