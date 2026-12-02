"""Put the icons a board needs next to it, from any icon set.

    python3 icons.py default people/guest-booking things/website      # writes people-guest-booking.png ...
    python3 icons.py simple person storefront smartphone               # writes person.svg ...
    python3 icons.py simple --find phone                               # lists the names that contain "phone"

Sets: default, red-blue, textured-print (pictures on a sheet: PNG, 256 px) and simple
(Material Symbols: SVG, in the ink colour; --color "#hex" for another). --out sets the folder.
"""
import argparse, json, os, sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon-styles")
p = argparse.ArgumentParser()
p.add_argument("set", choices=["default", "red-blue", "textured-print", "simple"])
p.add_argument("names", nargs="*")
p.add_argument("--find")
p.add_argument("--out", default=".")
p.add_argument("--color", default="#333638")
a = p.parse_args()

ix = json.load(open(os.path.join(HERE, a.set + ".json")))
names = ix["icons"]
if a.find:
    print("\n".join(n for n in names if a.find.lower().replace(" ", "_") in n.lower().replace(" ", "_").replace("-", "_")))
    sys.exit()
os.makedirs(a.out, exist_ok=True)
missing = [n for n in a.names if n not in names]
if missing:
    sys.exit("Not in " + a.set + ": " + ", ".join(missing) + ". Find names with --find.")
if a.set == "simple":
    for n in a.names:
        open(os.path.join(a.out, n + ".svg"), "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{ix["viewBox"]}" width="96" height="96"><path fill="{a.color}" d="{names[n]}"/></svg>')
        print(os.path.join(a.out, n + ".svg"))
else:
    from PIL import Image
    sheet, c = Image.open(os.path.join(HERE, a.set + ".webp")), ix["cell"]
    for n in a.names:
        col, row = names[n]
        f = os.path.join(a.out, n.replace("/", "-") + ".png")
        sheet.crop((col * c, row * c, (col + 1) * c, (row + 1) * c)).save(f)
        print(f)
