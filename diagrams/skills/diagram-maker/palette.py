"""Make a diagram's colours from two choices, primary and secondary, and set its font.

    python3 palette.py --primary "#4a7fd0" --secondary "#7a8088" --font serif

Writes look.css next to the board (run it in the board's folder). Link it last, after board.css
and the style: <link rel="stylesheet" href="look.css">. It prints every contrast it checked.

Primary colours the people lane, the people arrows and the lane titles; secondary the system lane
and its border. The eight category colours (style.md, Colour coding) start with primary and
secondary and go on with the fixed order, skipping hues too close to them. Every colour is
darkened where needed to pass WCAG AA: text 4.5:1, lines 3:1.
--font serif sets Source Serif 4 for every word on the board; --font sans sets Inter Tight and Inter. Leave --font out to keep the style's own type.
"""
import argparse, colorsys, sys

p = argparse.ArgumentParser()
p.add_argument("--primary", default="#4a7fd0")
p.add_argument("--secondary", default="#7a8088")
p.add_argument("--font", choices=["sans", "serif"])
p.add_argument("--out", default="look.css")
p.add_argument("--paper", help="the board colour of a dark style, such as Blueprint's #1b4c88")
a = p.parse_args()

ORDER = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]


def rgb(h):
    h = h.strip().lstrip("#"); h = "".join(x * 2 for x in h) if len(h) == 3 else h
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hexc(c):
    return "#%02x%02x%02x" % c


def lum(c):
    v = [x / 255 for x in c]
    v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contrast(x, y):
    x, y = sorted([lum(x), lum(y)], reverse=True)
    return (x + 0.05) / (y + 0.05)


def mix(x, y, t):  # t of x, the rest y
    return tuple(round(x[i] * t + y[i] * (1 - t)) for i in range(3))


def darken_to(c, bg, k):  # same hue, darker, until it reaches contrast k on bg
    t = 1.0
    while contrast(c, bg) < k and t > 0.02:
        t -= 0.02; c = mix(c, (0, 0, 0), 0.98)
    return c


def lighten_to(c, bg, k):  # same hue, lighter, until it reaches contrast k on a dark bg
    while contrast(c, bg) < k and c != (255, 255, 255):
        c = mix(c, (255, 255, 255), 0.95)
    return c


def hue(c):
    h, l, s = colorsys.rgb_to_hls(*[x / 255 for x in c]); return h * 360, s


W = (255, 255, 255)
pri, sec = rgb(a.primary), rgb(a.secondary)
if a.paper:  # a dark board: the colours go to the arrows and frames, light enough to read on it; the paper stays
    paper = rgb(a.paper)
    people, border = lighten_to(pri, paper, 3), lighten_to(sec, paper, 3)
    css = f"/* Colours from primary {hexc(pri)} and secondary {hexc(sec)} on dark paper {hexc(paper)}, made by palette.py. */\n" + \
        ('@import url("https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&display=swap");\n' if a.font == "serif" else "") + \
        ":root{\n" + f"  --arrow-people:{hexc(people)};\n  --people-blue:{hexc(people)};\n  --lane-system-border:{hexc(border)};\n" + \
        ('  --font-heading:"Source Serif 4", Georgia, serif;\n  --font-body:"Source Serif 4", Georgia, serif;\n' if a.font == "serif" else "") + "}\n"
    open(a.out, "w").write(css)
    print(f"Wrote {a.out}")
    for what, fg, need in [("people arrows on the paper", people, 3), ("frames on the paper", border, 3)]:
        print(f"  ok   {what}: {contrast(fg, paper):.1f}:1 (needs {need})")
    sys.exit()
lane_people = mix(pri, W, 0.10)
lane_system = mix(sec, W, 0.08)
people = darken_to(pri, lane_people, 3)          # people arrows: 3:1 on their lane (and so on white)
deep = darken_to(pri, lane_people, 4.5)          # people lane title: text
border = darken_to(sec, lane_system, 3)          # system lane border
label = darken_to((95, 100, 104), lane_system, 4.5)

cats = [pri, sec]
for h in map(rgb, ORDER):  # the rest of the fixed order, skipping hues within 30 degrees of the chosen ones
    if len(cats) == 8:
        break
    hh, s = hue(h)
    if all(min(abs(hh - hue(c)[0]), 360 - abs(hh - hue(c)[0])) > 30 or hue(c)[1] < 0.15 for c in cats):
        cats.append(h)
cats += [rgb(x) for x in ORDER if rgb(x) not in cats][: 8 - len(cats)]

lines = [f"  --people-blue:{hexc(people)};", f"  --people-blue-deep:{hexc(deep)};", f"  --information:{hexc(people)};",
         f"  --lane-people:{hexc(lane_people)};", f"  --lane-system:{hexc(lane_system)};", f"  --lane-system-border:{hexc(border)};",
         f"  --label:{hexc(label)};"]
for i, c in enumerate(cats, 1):  # strong hue for stripes and dots, a line colour at 3:1, a light tint
    lines += [f"  --c{i}:{hexc(c)};", f"  --c{i}-line:{hexc(darken_to(c, W, 3))};", f"  --c{i}-tint:{hexc(mix(c, W, 0.14))};"]
font = ""
if a.font == "sans":  # back to the default sans, as on Print, whose own type is serif
    lines += ['  --font-heading:"Inter Tight", Inter, sans-serif;', "  --font-body:Inter, sans-serif;"]
elif a.font == "serif":
    font = '@import url("https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,500;8..60,600;8..60,700;8..60,800&display=swap");\n'
    lines += ['  --font-heading:"Source Serif 4", Georgia, serif;', '  --font-body:"Source Serif 4", Georgia, serif;']

css = f"/* Colours from primary {hexc(pri)} and secondary {hexc(sec)}" + (f", {a.font} type" if a.font else "") + ", made by palette.py. Link it after the style. */\n" + font + ":root{\n" + "\n".join(lines) + "\n}\n"
open(a.out, "w").write(css)

checks = [("people arrows on white", people, W, 3), ("people arrows on their lane", people, lane_people, 3), ("lane title on its lane", deep, lane_people, 4.5),
          ("system lane border", border, lane_system, 3), ("labels on the board", label, W, 4.5), ("labels in the system lane", label, lane_system, 4.5)]
print(f"Wrote {a.out}")
bad = 0
for what, fg, bg, need in checks:
    k = contrast(fg, bg); bad += k < need
    print(f"  {'ok  ' if k >= need else 'LOW '} {what}: {k:.1f}:1 (needs {need})")
print("  Category colours: " + ", ".join(hexc(c) for c in cats))
sys.exit(1 if bad else 0)
