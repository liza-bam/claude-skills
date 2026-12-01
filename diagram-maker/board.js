/* Diagram maker: draws a board's arrows from their two ends, then checks the board.

   An arrow is declared, not drawn:
     <i class="dg-link" data-from="guest" data-to="site" data-label="I'd like to book this house"></i>
   data-from / data-to   ids of the two cards (or diamonds)
   data-kind             "people" (blue) or "system" (black); default: people if either end is a .dg-person
   data-route            "straight" (default when the cards face each other), "hv" (across, then down) or "vh"
   data-at               fixes the line's x (vertical) or y (horizontal), for parallel arrows
   data-label-width      wraps the label at this width; data-label-x / data-label-y move its centre
   data-label-class      extra class for the label, such as dg-label--in-lane
   data-dash             a dashed line
   Arrows go where the dg-link stands (after frames, before cards); labels go before the marks.

   Checks: window.dgCheck() returns a list of problems; check.py runs it on a file. */
(function () {
  const B = () => document.getElementById('board');
  const rect = (e) => { const b = B().getBoundingClientRect(), r = e.getBoundingClientRect(); return {l: r.left - b.left, t: r.top - b.top, r: r.right - b.left, b: r.bottom - b.top, w: r.width, h: r.height, cx: r.left - b.left + r.width / 2, cy: r.top - b.top + r.height / 2}; };
  const SVG = 'http://www.w3.org/2000/svg';
  let n = 0;

  function route(link) {
    const a = document.getElementById(link.dataset.from), z = document.getElementById(link.dataset.to);
    if (!a || !z) throw new Error('dg-link: no card with id ' + (a ? link.dataset.to : link.dataset.from));
    const A = rect(a), Z = rect(z), at = link.dataset.at !== undefined ? +link.dataset.at : null;
    const dia = (e) => e.classList.contains('dg-decision');
    const sw = parseFloat(getComputedStyle(B()).getPropertyValue('--stroke-arrow')) || 4;
    let p;
    const across = A.t < Z.b && Z.t < A.b, down = A.l < Z.r && Z.l < A.r, mode = link.dataset.route || (across || down ? 'straight' : 'hv');
    if (mode === 'straight' && across) {
      const y = at ?? (dia(a) ? A.cy : dia(z) ? Z.cy : (Math.max(A.t, Z.t) + Math.min(A.b, Z.b)) / 2);
      p = A.cx < Z.cx ? [[A.r, y], [Z.l - 1, y]] : [[A.l, y], [Z.r + 1, y]];
    } else if (mode === 'straight') {
      const x = at ?? (dia(a) ? A.cx : dia(z) ? Z.cx : (Math.max(A.l, Z.l) + Math.min(A.r, Z.r)) / 2);
      p = A.cy < Z.cy ? [[x, A.b], [x, Z.t - 1]] : [[x, A.t], [x, Z.b + 1]];
    } else if (mode === 'hv') {
      const y = at ?? A.cy, x0 = Z.cx > A.cx ? A.r : A.l;
      p = [[x0, y], [Z.cx, y], [Z.cx, Z.cy > y ? Z.t - 1 : Z.b + 1]];
    } else {
      const x = at ?? A.cx, y0 = Z.cy > A.cy ? A.b : A.t;
      p = [[x, y0], [x, Z.cy], [Z.cx > x ? Z.l - 1 : Z.r + 1, Z.cy]];
    }
    // the line stops twice the stroke short of the tip; the head covers the rest
    const [q, e] = [p[p.length - 2], p[p.length - 1]], L = Math.hypot(e[0] - q[0], e[1] - q[1]) || 1;
    const line = p.slice(0, -1).concat([[e[0] - 2 * sw * (e[0] - q[0]) / L, e[1] - 2 * sw * (e[1] - q[1]) / L]]);
    return {a, z, p, line};
  }

  function path(q) {  // straight segments; with --arrow-radius, the bends are rounded
    const r0 = parseFloat(getComputedStyle(B()).getPropertyValue('--arrow-radius')) || 0, f = (p) => p[0].toFixed(1) + ' ' + p[1].toFixed(1);
    let d = 'M' + f(q[0]);
    for (let i = 1; i < q.length - 1; i++) {
      const [a, b, c] = [q[i - 1], q[i], q[i + 1]], l1 = Math.hypot(b[0] - a[0], b[1] - a[1]), l2 = Math.hypot(c[0] - b[0], c[1] - b[1]), r = Math.min(r0, l1 / 2, l2 / 2);
      if (!r) { d += ' L' + f(b); continue; }
      d += ' L' + f([b[0] - (b[0] - a[0]) * r / l1, b[1] - (b[1] - a[1]) * r / l1]) + ' Q' + f(b) + ' ' + f([b[0] + (c[0] - b[0]) * r / l2, b[1] + (c[1] - b[1]) * r / l2]);
    }
    return d + ' L' + f(q[q.length - 1]);
  }

  function draw(link) {
    const {a, z, p, line} = route(link);
    const kind = link.dataset.kind || (a.classList.contains('dg-person') || z.classList.contains('dg-person') ? 'people' : 'system');
    const colour = kind === 'people' ? 'var(--arrow-people, var(--people-blue))' : 'var(--arrow-system, var(--ink))', id = 'dg-head-' + (++n);
    const svg = document.createElementNS(SVG, 'svg');
    svg.setAttribute('class', 'dg-arrow dg-arrow--' + kind);
    svg.setAttribute('role', 'img');
    svg.setAttribute('aria-label', (a.textContent.trim() + ' to ' + z.textContent.trim() + ': ' + (link.dataset.label || '')).replace(/\s+/g, ' '));
    svg.setAttribute('style', 'position:absolute;left:0;top:0;width:1px;height:1px');
    svg.innerHTML = `<defs><marker id="${id}" markerWidth="7.5" markerHeight="7.5" refX="4.67" refY="3.33" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L6.67 3.33 L0 6.67 Z" style="fill:${colour}" stroke="none"/></marker></defs>` +
      `<path d="${path(line)}" marker-end="url(#${id})"${link.hasAttribute('data-dash') ? ' stroke-dasharray="12 8"' : ''}/>`;
    svg.dgEnds = [a, z]; svg.dgPoints = p;
    link.replaceWith(svg);
    if (!link.dataset.label) return;
    let best = 0, mid = p[0], flat = false;  // the label sits on the longest segment
    for (let i = 1; i < p.length; i++) { const d = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); if (d > best) { best = d; mid = [(p[i][0] + p[i - 1][0]) / 2, (p[i][1] + p[i - 1][1]) / 2]; flat = p[i][1] === p[i - 1][1]; } }
    const lab = document.createElement('div');
    lab.className = 'dg-label ' + (link.dataset.labelClass || '');
    lab.textContent = link.dataset.label;
    lab.style.cssText = 'position:absolute;' + (link.dataset.labelWidth ? `width:${link.dataset.labelWidth}px` : 'width:max-content');
    const marks = B().querySelector('.dg-icon');
    marks ? B().insertBefore(lab, marks) : B().appendChild(lab);
    const r = lab.getBoundingClientRect(), short = flat && best < r.width + 48;  // on a short arrow the label goes above the line
    const cx = link.dataset.labelX !== undefined ? +link.dataset.labelX : mid[0];
    const cy = link.dataset.labelY !== undefined ? +link.dataset.labelY : short ? mid[1] - r.height / 2 - 6 : mid[1];
    lab.style.left = Math.round(cx - r.width / 2) + 'px'; lab.style.top = Math.round(cy - r.height / 2) + 'px';  // whole pixels: no soft edge
    lab.dgArrow = svg; svg.dgLabel = lab;
  }

  function drawAll() { document.querySelectorAll('#board .dg-link').forEach(draw); document.documentElement.dataset.dgReady = '1'; }
  document.fonts.ready.then(() => requestAnimationFrame(drawAll));

  // ---------- checks

  const lum = (c) => { const v = (c.match(/[\d.]+/g) || [0, 0, 0]).slice(0, 3).map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  const solid = (c) => { const m = c.match(/[\d.]+/g); return m && (m[3] === undefined || +m[3] > 0.5); };
  const behind = (e) => { for (e = e.parentElement; e; e = e.parentElement) { const s = getComputedStyle(e); if (solid(s.backgroundColor)) return s.backgroundColor; if (e.id === 'board') break; } return 'rgb(255,255,255)'; };
  const meet = (p, q, g = 0) => p.l < q.r + g && q.l < p.r + g && p.t < q.b + g && q.t < p.b + g;
  const name = (e) => (e.id ? '#' + e.id + ' ' : '') + '"' + (e.textContent.trim() || e.getAttribute('alt') || e.className).replace(/\s+/g, ' ').slice(0, 30) + '"';
  const segHits = (s, q, inset = 3) => {  // does a straight segment cross a box?
    const [x0, y0, x1, y1] = [Math.min(s[0][0], s[1][0]), Math.min(s[0][1], s[1][1]), Math.max(s[0][0], s[1][0]), Math.max(s[0][1], s[1][1])];
    return x0 < q.r - inset && x1 > q.l + inset && y0 < q.b - inset && y1 > q.t + inset;
  };

  window.dgCheck = function () {
    const out = [], b = B(), W = b.offsetWidth, H = b.offsetHeight;
    const nodes = [...b.querySelectorAll('.dg-card, .dg-decision')], labels = [...b.querySelectorAll('.dg-label')];
    const texts = [...b.querySelectorAll('.dg-label, .dg-lane-title, .dg-legend-title, .dg-step, .dg-legend-text')];
    const all = [...nodes, ...labels, ...b.querySelectorAll('.dg-icon, .dg-step, .dg-lane-title')];
    for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) {
      const p = all[i], q = all[j];
      if (p.contains(q) || q.contains(p)) continue;
      const P = rect(p), Q = rect(q), badge = (e) => e.classList.contains('dg-icon') && e.getBoundingClientRect().width <= 60;
      if (meet(P, Q)) { if (!badge(p) && !badge(q)) out.push('Overlap: ' + name(p) + ' and ' + name(q)); }
      else if (nodes.includes(p) && nodes.includes(q) && meet(P, Q, 23.5)) out.push('Closer than 24px: ' + name(p) + ' and ' + name(q));
    }
    for (const e of b.querySelectorAll('.dg-card, .dg-decision, .dg-label, .dg-icon, .dg-step')) {
      const r = rect(e);
      if (r.l < 0 || r.t < 0 || r.r > W || r.b > H) out.push('Past the board edge: ' + name(e));
      const lane = e.closest('.dg-lane') ? null : [...b.querySelectorAll('.dg-lane')].find((l) => meet(rect(l), r) && !(r.l >= rect(l).l && r.r <= rect(l).r && r.t >= rect(l).t && r.b <= rect(l).b));
      if (lane && nodes.includes(e)) out.push('Half in, half out of a lane: ' + name(e));
      if (e.scrollWidth > e.clientWidth + 1) out.push('Text wider than its box: ' + name(e));
    }
    for (const svg of b.querySelectorAll('svg.dg-arrow')) {
      const pts = svg.dgPoints; if (!pts) continue;
      for (let i = 1; i < pts.length; i++) {
        const s = [pts[i - 1], pts[i]];
        for (const e of nodes) if (!svg.dgEnds.includes(e) && !e.contains(svg.dgEnds[0]) && !e.contains(svg.dgEnds[1]) && segHits(s, rect(e))) out.push('Line through a card: ' + svg.getAttribute('aria-label') + ' crosses ' + name(e));
        for (const e of texts) if (e !== svg.dgLabel && segHits(s, rect(e))) out.push('Line through text: ' + svg.getAttribute('aria-label') + ' crosses ' + name(e));
      }
      const t = pts[pts.length - 1], head = {l: t[0] - 16, r: t[0] + 16, t: t[1] - 16, b: t[1] + 16};
      for (const e of labels) if (e !== svg.dgLabel && meet(head, rect(e))) out.push('Label over an arrowhead: ' + name(e));
    }
    for (const e of b.querySelectorAll('*')) {
      if (![...e.childNodes].some((c) => c.nodeType === 3 && c.textContent.trim())) continue;
      const s = getComputedStyle(e), dia = e.closest('.dg-decision'), bg = solid(s.backgroundColor) ? s.backgroundColor : dia ? getComputedStyle(dia.querySelector('polygon')).fill : behind(e), k = ratio(s.color, bg);
      if (k < 4.5) out.push(`Text contrast ${k.toFixed(1)}:1, needs 4.5: ` + name(e));
    }
    for (const e of nodes) {
      if (!e.classList.contains('dg-card')) continue;
      const s = getComputedStyle(e), k = Math.max(ratio(s.borderTopColor, behind(e)), ratio(s.backgroundColor, behind(e)));
      if (k < 3) out.push(`Shape contrast ${k.toFixed(1)}:1, needs 3: ` + name(e));
      const r = rect(e), kids = [...e.children].map(rect), text = [...e.childNodes].filter((c) => c.nodeType === 3 && c.textContent.trim()).map((c) => { const g = document.createRange(); g.selectNodeContents(c); const q = g.getBoundingClientRect(), o = b.getBoundingClientRect(); return {l: q.left - o.left, r: q.right - o.left, t: q.top - o.top, b: q.bottom - o.top}; });
      const inner = kids.concat(text); if (!inner.length) continue;
      const m = Math.min(...inner.map((q) => Math.min(q.l - r.l, r.r - q.r)));
      if (m < 8) out.push(`Margin inside the card ${Math.round(m)}px: ` + name(e));
    }
    return [...new Set(out)];
  };
})();
