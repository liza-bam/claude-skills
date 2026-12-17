"""Turn a board page into a Claude Design artboard (.dc.html). usage: todc.py board.html size.json title out.dc.html"""
import sys, re, json
src, size, title, out = sys.argv[1:5]
s = open(src).read(); z = json.load(open(size))
css = re.search(r"<style>(.*?)</style>", s, re.S).group(1)
css = re.sub(r"@font-face\{[^}]*\}", "", css)
board_css = open("board.css").read()
body = re.search(r"<body>(.*)</body>", s, re.S).group(1)
body = re.sub(r"<script.*?</script>", "", body, flags=re.S)
open(out, "w").write(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Inter+Tight:wght@600;700;800&amp;display=swap">
<style>
{board_css}
{css}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{z["w"]},"height":{z["h"]}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
""")
print(out, z)
