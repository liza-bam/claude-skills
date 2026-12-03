"""Measure wireframes for overflow and holes at every page and breakpoint.

usage: python3 measure.py <index.html> <query> [<query> ...]
  each query is the URL part that opens one page at one breakpoint, e.g. "page=home&dev=phone"
  options: --root "#site"   the element that holds the page (default #site)
           --click "#site [data-lang=uk]"   also measure after this click (e.g. the other language)

Reports, per view: anything outside the page, and any row of a grid or flex row whose
cells differ in height by more than 100 px and 25% (a hole). Prints nothing else when clean.
"""
import sys, argparse
from playwright.sync_api import sync_playwright

CHECK = """(root)=>{const site=document.querySelector(root);const sr=site.getBoundingClientRect();const out=[];
 for(const e of site.querySelectorAll('*')){const r=e.getBoundingClientRect();if(!r.width)continue;
   if(r.right>sr.right+1||r.left<sr.left-1)out.push('outside: '+(e.className||e.tagName));}
 for(const e of site.querySelectorAll('*')){const cs=getComputedStyle(e);if(!(cs.display==='grid'||cs.display==='flex'))continue;
   const kids=[...e.children].filter(k=>k.getBoundingClientRect().height>0);if(kids.length<2)continue;
   const rows={};for(const k of kids){const t=Math.round(k.getBoundingClientRect().top);(rows[t]=rows[t]||[]).push(k)}
   for(const t in rows){const hs=rows[t].map(k=>k.getBoundingClientRect().height);if(hs.length<2)continue;const mx=Math.max(...hs),mn=Math.min(...hs);
     if(mx-mn>100&&mn<mx*0.75)out.push('hole: '+(e.className||e.tagName)+' '+hs.map(Math.round).join('/'))}}
 return [...new Set(out)].slice(0,6)}"""

a = argparse.ArgumentParser(); a.add_argument("index"); a.add_argument("queries", nargs="+")
a.add_argument("--root", default="#site"); a.add_argument("--click")
o = a.parse_args()
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1500, "height": 900})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    for q in o.queries:
        for clicked in ([False, True] if o.click else [False]):
            pg.goto(f"file://{o.index}?{q}"); pg.wait_for_timeout(100)
            if clicked: pg.click(o.click, timeout=3000); pg.wait_for_timeout(100)
            r = pg.evaluate(CHECK, o.root)
            if r: bad += 1; print(q, "(after click)" if clicked else "", r)
    b.close()
print(f"{len(o.queries) * (2 if o.click else 1)} views, {bad} with problems, script errors: {errs[:3]}")
sys.exit(1 if bad or errs else 0)
