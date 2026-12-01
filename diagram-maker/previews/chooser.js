/* Diagram maker: the panel shown in the chat before drawing. Loaded from jsDelivr by previews/chooser.html,
   which sets window.CFG (the topic and the questions) and holds <div id="dm"></div>.
   Layout as approved: questions, then style, icons, font and colours; a summary card on the right. Dense. */
(function () {
  const CFG = window.CFG, root = document.getElementById('dm');
  const SPRITE = document.currentScript.src.replace(/[^/]*$/, '') + 'chooser.webp';  // 1440 x 436: three style crops 480 x 364, then 12 icons 72 px
  const STYLES = [['1', 'Default'], ['2', 'Blueprint'], ['3', 'Neo-brutalism']];
  const ICONS = [['1', 'Default'], ['2', 'Lilac ink'], ['3', 'Red and blue'], ['4', 'Textured print']];
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'})[c]);

  const fonts = document.createElement('link');
  fonts.rel = 'stylesheet';
  fonts.href = 'https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600&family=Source+Serif+4:opsz,wght@8..60,600&display=swap';
  document.head.appendChild(fonts);
  const css = document.createElement('style');
  css.textContent = `
.dmw{display:grid;grid-template-columns:minmax(0,1fr) 210px;gap:14px;padding:4px 6px;align-items:start}
.dmw .lab{font-size:13px;color:var(--text-secondary);margin:0 0 5px}
.dmw .row{display:grid;gap:6px;margin:0 0 11px}
.dmw button.b,.dmw label.cl{-webkit-appearance:none;appearance:none;margin:0;box-sizing:border-box;position:relative;display:flex;align-items:center;justify-content:center;gap:6px;width:100%;min-height:34px;padding:4px 6px;border-radius:8px;border:0.5px solid var(--border-strong);background:var(--surface-2);color:var(--text-primary);font:inherit;font-size:15px;line-height:1.2;text-align:center;cursor:pointer}
.dmw button.b:hover,.dmw label.cl:hover{border-color:var(--border-stronger)}
.dmw button.b:focus-visible,.dmw label.cl:focus-within,.dmw #go:focus-visible{outline:none;box-shadow:var(--focus-shadow)}
.dmw button.b[aria-pressed=true]{border-color:var(--border-accent);background:var(--bg-accent);color:var(--text-accent);box-shadow:0 0 0 1px var(--border-accent)}
.dmw button.s{flex-direction:column;padding:4px 4px 5px;gap:3px}
.dmw .sp{display:block;background-image:url(${SPRITE});background-repeat:no-repeat}
.dmw .st{width:100%;aspect-ratio:480/364;border-radius:5px;background-size:300% auto}
.dmw .ic{width:26px;height:26px;background-size:520px 157.4px;flex:none}
.dmw .aa{font-size:21px;line-height:1}
.dmw .sw{width:20px;height:20px;border-radius:50%;border:0.5px solid var(--border-strong);flex:none}
.dmw label.cl{justify-content:flex-start;gap:5px;padding:4px 6px;font-size:13px;overflow:hidden;white-space:nowrap}
.dmw label.cl input{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;min-height:0!important;margin:0!important;padding:0!important;border:0!important;opacity:0!important;cursor:pointer}
.dmw .pv{background:var(--bg-neutral);border-radius:12px;padding:8px}
.dmw .card{background:var(--surface-2);border:0.5px solid var(--border);border-radius:10px;overflow:hidden}
.dmw .big{width:100%;aspect-ratio:480/364;background-size:300% auto}
.dmw .ir{display:flex;align-items:center;gap:6px;padding:6px 10px;border-top:0.5px solid var(--border);font-size:13px;color:var(--text-secondary)}
.dmw .pal i{display:inline-block;width:14px;height:14px;border-radius:3px;margin-right:3px;border:0.5px solid var(--border);vertical-align:middle}
.dmw .meta{padding:2px 10px 10px}
.dmw .ttl{font-size:15px;font-weight:500;color:var(--text-primary);margin:6px 0 6px;line-height:1.3}
.dmw .tags{display:flex;flex-wrap:wrap;gap:4px;margin:0 0 8px}
.dmw .tag{font-size:12px;padding:2px 7px;border-radius:5px;background:var(--bg-neutral);color:var(--text-secondary)}
.dmw #go{-webkit-appearance:none;appearance:none;margin:0;width:100%;height:36px;border:none;border-radius:8px;background:var(--fill-primary);color:var(--on-primary);font:inherit;font-size:15px;cursor:pointer}
.dmw #go:hover{background:var(--fill-primary-hover)}
.dmw #err{font-size:13px;color:var(--text-danger);margin:4px 0 0}
.dmw #err:empty{display:none}
@media (max-width:560px){.dmw{grid-template-columns:1fr}}`;
  document.head.appendChild(css);

  const icons = (set) => [0, 1, 2].map((k) => `<span class="sp ic" style="background-position:${-((set - 1) * 3 + k) * 26}px -131.4px"></span>`).join('');
  const styleAt = (v) => `${(v - 1) * 50}% 0`;
  root.innerHTML = `<h2 class="sr-only">Choose what the diagram shows, its style, icons, font and colours, then draw it.</h2>
<div class="dmw"><div>
<div id="qs"></div>
<p class="lab">Style</p>
<div class="row" style="grid-template-columns:repeat(3,minmax(0,1fr))" data-g="style">${STYLES.map(([v, n], i) =>
    `<button class="b s" aria-pressed="${i === 0}" data-v="${v}" data-n="${n}"><span class="sp st" style="background-position:${styleAt(v)}"></span>${n}</button>`).join('')}</div>
<p class="lab">Icons</p>
<div class="row" style="grid-template-columns:repeat(4,minmax(0,1fr))" data-g="icons">${ICONS.map(([v, n], i) =>
    `<button class="b" aria-pressed="${i === 0}" aria-label="${n} icons" data-v="${v}" data-n="${n}">${icons(+v)}</button>`).join('')}</div>
<p class="lab">Font and colours</p>
<div class="row" style="grid-template-columns:repeat(4,minmax(0,1fr));margin:0">
<span style="display:contents" data-g="font">
<button class="b" aria-pressed="true" aria-label="Sans" data-v="sans" data-n="Sans"><span class="aa" style="font-family:'Inter Tight',Inter,sans-serif;font-weight:600">Aa</span></button>
<button class="b" aria-pressed="false" aria-label="Serif" data-v="serif" data-n="Serif"><span class="aa" style="font-family:'Source Serif 4',Georgia,serif;font-weight:600">Aa</span></button></span>
<label class="cl"><span class="sw" id="s1"></span><input type="color" id="c1" value="#4a7fd0" aria-label="Primary colour">Primary</label>
<label class="cl"><span class="sw" id="s2"></span><input type="color" id="c2" value="#7a8088" aria-label="Secondary colour">Secondary</label>
</div></div>
<div class="pv"><div class="card">
<span class="sp big" id="pbig"></span>
<div class="ir" id="pic"></div>
<div class="ir"><span class="pal" id="pal"></span><span id="paln"></span></div>
<div class="meta"><p class="ttl" id="pt"></p><div class="tags" id="ptags"></div><button id="go">Draw it</button><p id="err"></p></div>
</div></div></div>`;

  const look = {style: {v: '1', n: 'Default'}, icons: {v: '1', n: 'Default'}, font: {v: 'sans', n: 'Sans'}};
  const $ = (id) => document.getElementById(id), c1 = $('c1'), c2 = $('c2'), ans = {};
  const tint = (h, t) => '#' + [1, 3, 5].map((i) => Math.round(parseInt(h.substr(i, 2), 16) * t + 255 * (1 - t)).toString(16).padStart(2, '0')).join('');

  CFG.questions.forEach((q) => {
    ans[q.id] = [...(q.selected || [q.options[0]])];
    $('qs').insertAdjacentHTML('beforeend', `<p class="lab">${esc(q.label)}</p><div class="row" style="grid-template-columns:repeat(${Math.min(q.options.length, 3)},minmax(0,1fr))" data-q="${esc(q.id)}">` +
      q.options.map((o) => `<button class="b" aria-pressed="${ans[q.id].includes(o)}" data-v="${esc(o)}">${esc(o)}</button>`).join('') + '</div>');
    const row = $('qs').lastElementChild;
    row.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => {
      if (q.type === 'one') { row.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', 'false')); b.setAttribute('aria-pressed', 'true'); ans[q.id] = [b.dataset.v]; }
      else { const on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', String(on)); ans[q.id] = on ? [...ans[q.id], b.dataset.v] : ans[q.id].filter((x) => x !== b.dataset.v); }
      $('err').textContent = ''; upd();
    }));
  });

  function upd() {
    const first = CFG.questions.find((q) => q.type === 'one');
    $('pt').textContent = CFG.topic + (first ? ': ' + ans[first.id][0].toLowerCase() : '');
    $('pbig').style.backgroundPosition = styleAt(look.style.v);
    $('pic').innerHTML = icons(+look.icons.v) + `<span>${look.icons.n} icons</span>`;
    $('s1').style.background = c1.value; $('s2').style.background = c2.value;
    $('pal').innerHTML = [c1.value, tint(c1.value, .1), c2.value, tint(c2.value, .08)].map((c) => `<i style="background:${c}"></i>`).join('');
    $('paln').textContent = look.font.n + ' type';
    $('ptags').innerHTML = [...CFG.questions.filter((q) => q.type === 'many').flatMap((q) => ans[q.id]), look.style.n + ' style'].map((x) => `<span class="tag">${esc(x)}</span>`).join('');
  }
  root.querySelectorAll('[data-g]').forEach((g) => g.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => {
    g.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', 'false')); b.setAttribute('aria-pressed', 'true');
    look[g.dataset.g] = {v: b.dataset.v, n: b.dataset.n}; upd();
  })));
  [c1, c2].forEach((c) => c.addEventListener('input', upd));
  $('go').addEventListener('click', () => {
    const empty = CFG.questions.find((q) => !ans[q.id].length);
    if (empty) { $('err').textContent = 'Pick at least one: ' + empty.label.toLowerCase(); return; }
    sendPrompt(CFG.topic + ' diagram: ' + CFG.questions.map((q) => q.label.toLowerCase() + ': ' + ans[q.id].join(', ')).join('; ') +
      `; style ${look.style.v} (${look.style.n}), icons ${look.icons.v} (${look.icons.n}), font ${look.font.v}, colours primary ${c1.value} and secondary ${c2.value}`);
  });
  upd();
})();
