"""Check a board before showing it: overlaps, gaps, edges, lines through cards or text (hand-drawn lines too), contrast, margins.

    python3 check.py board.html

Prints every problem and exits with 1 if there are any. The board must load board.js.
Needs: pip install playwright (and a Chrome, or `playwright install chromium`; CHROME=/path/to/chrome).
"""
import os, sys, urllib.parse
from playwright.sync_api import sync_playwright

src = sys.argv[1]
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROME") or None)
    pg = br.new_page(viewport={"width": 1200, "height": 800})
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto("file://" + urllib.parse.quote(os.path.abspath(src)))
    pg.evaluate("document.fonts.ready")
    w, h = pg.evaluate("[board.offsetWidth, board.offsetHeight]")
    pg.set_viewport_size({"width": w + 200, "height": h + 200})  # the whole board, not a corner
    try:
        pg.wait_for_function("document.documentElement.dataset.dgReady === '1'", timeout=10000)
    except Exception:
        sys.exit('board.js did not run: put <script src="board.js"></script> before </body>, next to board.css.')
    problems = errors + pg.evaluate("window.dgCheck()")
    # Lines drawn by hand (any <svg> path that board.js did not draw) must not cross text.
    problems += pg.evaluate("""(() => {
      const out = [], texts = [], walker = document.createTreeWalker(board, NodeFilter.SHOW_TEXT);
      for (let n; (n = walker.nextNode());) {
        if (!n.textContent.trim() || n.parentElement.closest('svg, .dg-label')) continue;
        const r = document.createRange(); r.selectNodeContents(n);
        for (const q of r.getClientRects()) texts.push([q, n.textContent.trim().slice(0, 30)]);
      }
      for (const p of board.querySelectorAll('svg path')) {
        if (p.closest('svg.dg-arrow, defs, marker')) continue;
        const m = p.getScreenCTM(), len = p.getTotalLength(), hit = new Set();
        for (let d = 0; d <= len; d += 4) {
          const pt = p.getPointAtLength(d), x = m.a * pt.x + m.c * pt.y + m.e, y = m.b * pt.x + m.d * pt.y + m.f;
          for (const [q, t] of texts) if (x > q.left + 2 && x < q.right - 2 && y > q.top + 2 && y < q.bottom - 2) hit.add(t);
        }
        for (const t of hit) out.push('A line crosses text: "' + t + '"');
      }
      return [...new Set(out)];
    })()""")
    br.close()
print("\n".join(problems) if problems else "No problems found.")
sys.exit(1 if problems else 0)
