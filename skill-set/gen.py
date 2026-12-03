#!/usr/bin/env python3
# Builds board.html: Sandy's skill set, from starting a project to wireframes,
# with each step's deliverables and where each one is kept.
UX, DISC, DIAG, SANDY, REC, USER = '#e3eefb', '#dcf5ee', '#fde6da', '#edf2f8', '#fff3c4', '#f9fafa'
L, U, S, M, D, O = (40, 520), (710, 600), (1720, 600), (2540, 380), (3120, 380), (3720, 440)
ULANE = (680, 660)  # the users lane: frame left and width
W = O[0] + O[1] + 40
GAP, PAD, LH = 150, 24, 40

def logo(name):
    return f'<img src="{name}" alt="" style="width:36px;height:36px;vertical-align:-7px;margin-right:8px">'

CL, GD, TA, CO = logo('logo-claude.svg'), logo('logo-googledrive.svg'), logo('touch_app.svg'), logo('code.svg')
NOT = '<span style="color:#5f6468">Not written yet</span>'
REG = '<span style="font-family:Inter,sans-serif;font-weight:400">{}</span>'

def height(lines, dels):
    top = 2 * 18 + (1 + len(lines)) * LH + 5
    return top + (2 * 12 + (1 + len(dels)) * LH + 2.5 if dels else 0)

def card(id, col, top, h, fill, icon, name, lines, dels=(), planned=False):
    x, w = col
    dash = 'dashed' if planned else 'solid'
    body = f'<b style="font-weight:600">{name}</b>' + ''.join('<br>' + REG.format(l) for l in lines)
    th = 2 * 18 + (1 + len(lines)) * LH
    bg, strip = fill, ''
    if dels:
        bg = f'linear-gradient(to bottom,{fill} 0,{fill} {th}px,#333638 {th}px,#333638 {th + 2.5}px,{REC} {th + 2.5}px)'
        strip = (f'<div style="margin:0 12px;padding:14px 0 12px 0;font-family:Inter,sans-serif;font-weight:400;line-height:{LH}px">'
                 f'<b style="font-family:\'Inter Tight\',Inter,sans-serif;font-weight:600">Deliverables</b>'
                 + ''.join(f'<br>{d}' for d in dels) + '</div>')
    top_h = f'height:{th}px;' if dels else 'flex:1;'
    return (f'<div class="dg-card" id="{id}" style="position:absolute;left:{x}px;top:{top}px;width:{w}px;'
            f'height:{h}px;background:{bg};border-style:{dash};display:flex;flex-direction:column;overflow:hidden">'
            f'<div style="{top_h}box-sizing:border-box;margin:0 12px;display:flex;align-items:center;gap:10px;padding:18px 0">'
            f'<img src="{icon}" alt="" style="width:72px;height:72px;flex:none"><div style="line-height:{LH}px">{body}</div></div>'
            f'{strip}</div>')

def link(a, z, label, **kw):
    attrs = ''.join(f' data-{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<i class="dg-link" data-from="{a}" data-to="{z}" data-label="{label}"{attrs}></i>'

def band(id, top, h):
    x, w = S[0] - PAD, M[0] + M[1] + PAD - (S[0] - PAD)
    return (f'<svg id="{id}" style="position:absolute;left:{x}px;top:{top - PAD}px" width="{w}" height="{h + 2 * PAD}">'
            f'<rect width="100%" height="100%" rx="10" fill="#f2f3f3"/></svg>')

# Content, from the skills
C = {
 'ux': ('route.svg', 'ux-process', ['Picks the stages,', 'keeps the rules'], []),
 'start': ('create_new_folder.svg', 'start-design-project', ['Folders, brief, case study'],
           [f'{GD}Project folder, a folder per stage', f'{CL}Brief, a doc tab', f'{CL}Case study, a doc tab', f'{GD}Brief PDF, in Discovery']),
 'disc': ('travel_explore.svg', 'discovery', ['Stakeholders, competitors,', 'the problem'],
          [f'{GD}Findings, in Discovery']),
 'audit': ('fact_check.svg', 'product-audit', ['Collects what exists'],
           [f'{GD}Content table', f'{CL}Findings, in the brief']),
 'mapnow': ('account_tree.svg', 'site-map', ['Maps the', 'current site'], [f'{GD}Current site map']),
 'prof': ('groups.svg', 'user-profiles', ['Profiles of each audience,', 'then their tasks'],
          [f'{GD}Profiles', f'{GD}User tasks, main ones marked', f'{GD}Profiles board']),
 'nav': ('style.svg', 'navigation-sort', ['Reads the card sort,', 'proposes the navigation'],
         [f'{GD}Navigation proposal, with labels']),
 'tasks': ('devices.svg', 'task-priorities', ['Each task at each breakpoint,', 'page by page'], [f'{GD}Task priorities']),
 'jour': ('directions_walk.svg', 'user-journeys', ['As-is, one per profile,', 'before, on and after the site'], [f'{GD}As-is journey maps']),
 'blue': ('schema.svg', 'service-blueprint', ['As-is, the layer', 'under each journey'], [f'{GD}As-is blueprints']),
 'tojour': ('directions_walk.svg', 'user-journeys', ['To-be, from profiles, prioritized', 'tasks and as-is journeys'], [f'{GD}To-be journey maps']),
 'tobe': ('schema.svg', 'service-blueprint', ['To-be, the layer', 'under each journey'], [f'{GD}To-be blueprints']),
 'mapnew': ('account_tree.svg', 'site-map', ['Maps the planned site'], [f'{GD}Planned site map']),
 'flows': ('flowchart.svg', 'process-flows', ['One per main task'], [f'{GD}Process flows']),
 'content': ('table_view.svg', 'content-table', ['Every text, every key,', 'for each breakpoint'], [f'{GD}Content table']),
 'wire': ('web.svg', 'wireframes', ['Template in code,', 'at four breakpoints'], [f'{CO}Wireframes, a repo and a page']),
 'cdesign': ('logo-claude.svg', 'Claude Design', ['The wireframes as artboards,', 'for layout, flow and UX'], [f'{CL}Wireframes canvas']),
 'dm': ('draw.svg', 'diagram-maker', ['Draws every', 'diagram'], []),
 # what users do, in their own lane
 'iv': ('record_voice_over.svg', 'Interviews', ['Real people, about', 'their needs'], []),
 'cs': ('dashboard_customize.svg', 'Card sort', ['Cards from the main tasks,', 'sorters from the profiles'], [f'{TA}User card sort, a UXtweak study']),
 'ct': ('ink_highlighter.svg', 'Content test', ['Key texts marked', 'clear or confusing'], []),
 'wt': ('ads_click.svg', 'Wireframe testing', ['Tasks from the journeys,', 'on the wireframes'], []),
 'pt': ('preview.svg', 'Prototype testing', ['Per feature, from the flows', 'and the wireframe results'], []),
 'uat': ('verified.svg', 'UAT', ['On the built site,', 'before launch'], []),
}
H = {k: height(v[2], v[3]) for k, v in C.items()}

y = 40
def row(h, pad=0):
    global y
    y += pad; top = y; y += h + GAP + pad; return top

r0 = row(184); r1 = row(H['ux']); r2 = row(H['start']); rd = row(H['disc']); r3 = row(220)
h4 = max(H['audit'], H['mapnow']); r4 = row(h4, PAD)
r5 = row(H['prof'])
y += PAD; rj = row(H['jour']); rb = row(H['blue']); y += PAD
r6 = row(H['nav']); r7 = row(H['tasks'])
y += PAD; rtj = row(H['tojour']); rt = row(H['tobe']); y += PAD
y += PAD; rm = row(H['mapnew']); rf = row(H['flows']); y += PAD
rc = row(H['content']); r9 = row(H['wire']); r10 = row(H['cdesign']); r11 = row(H['uat'])

def vband(id, top, bottom):
    x, w = S[0] - PAD, S[1] + 2 * PAD
    return (f'<svg id="{id}" style="position:absolute;left:{x}px;top:{top - PAD}px" width="{w}" height="{bottom - top + 2 * PAD}">'
            f'<rect width="100%" height="100%" rx="10" fill="#f2f3f3"/></svg>')

def c(id, col, top, h, fill, planned=False):
    ic, nm, ln, dl = C[id]
    return card(id, col, top, h, fill, ic, nm, ln, dl, planned)

def rec(id, top, icon, lines):
    h = 2 * 18 + len(lines) * LH
    body = f'<b style="font-weight:600">{lines[0]}</b>' + ''.join('<br>' + REG.format(l) for l in lines[1:])
    return (f'<div class="dg-card" id="{id}" style="position:absolute;left:{O[0]}px;top:{top}px;width:{O[1]}px;height:{h}px;'
            f'background:{REC};display:flex;align-items:center;gap:10px;padding:0 14px 0 10px">'
            f'<img src="{icon}" alt="" style="width:72px;height:72px;flex:none"><div style="line-height:{LH}px">{body}</div></div>'), h

dtop, dbot = r4, rf + H['flows']
mid = (dtop + dbot) // 2
cv, hc = rec('canvas', 0, 'logo-claude.svg', ['Every diagram, live', 'on one Claude Design', 'canvas'])
cv = cv.replace('top:0px', f'top:{mid - 40 - hc}px')
dr, hd = rec('drive', mid + 40, 'logo-googledrive.svg', ['One PDF each', 'in the Drive folder'])

STEP = '<div class="dg-step" style="position:absolute;left:{x}px;top:{y}px;width:{w}px"><b>{t}</b><span>{s}</span></div>'
nx = L[0] + L[1] // 2; ny0 = r3 + 110; ny1 = r5 + H['prof'] // 2
NO = (f'<svg class="dg-arrow dg-arrow--system" style="position:absolute;left:0;top:0;overflow:visible" width="1" height="1">'
      f'<path d="M{S[0]} {ny0} L{nx} {ny0} L{nx} {ny1} L{S[0] - 9} {ny1}" fill="none" stroke="#333638" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
      f'<path d="M{S[0] - 13} {ny1 - 7} L{S[0] - 1} {ny1} L{S[0] - 13} {ny1 + 7} Z" fill="#333638"/></svg>'
      f'<div class="dg-label" style="position:absolute;left:{nx - 60}px;top:{(ny0 + ny1) // 2 - 24}px;width:120px">No</div>')
heads = [STEP.format(x=L[0], y=rd - 200, w=L[1], t='Discovery', s='Every project. Research people read.'),
         STEP.format(x=L[0], y=r6, w=L[1], t='Design', s='Takes the tasks as written.')]

cards = [
    f'<div class="dg-card dg-person" id="sandy" style="position:absolute;left:{S[0] + 150}px;top:{r0}px;width:300px;background:{SANDY}"><img src="person.svg" alt="">Sandy</div>',
    c('ux', S, r1, H['ux'], UX), c('start', S, r2, H['start'], UX), c('disc', S, rd, H['disc'], DISC),
    f'<div class="dg-decision" id="fit" style="position:absolute;left:{S[0]}px;top:{r3}px;width:{S[1]}px;height:220px">'
    f'<svg viewBox="0 0 100 100" preserveAspectRatio="none"><polygon points="50,0 100,50 50,100 0,50"/></svg>'
    f'<span>Something existing<br>to fit into?</span></div>',
    c('audit', S, r4, h4, UX), c('mapnow', M, r4, h4, UX),
    c('prof', S, r5, H['prof'], UX), c('jour', S, rj, H['jour'], UX), c('blue', S, rb, H['blue'], UX),
    c('nav', S, r6, H['nav'], UX), c('tasks', S, r7, H['tasks'], UX), c('tojour', S, rtj, H['tojour'], UX), c('tobe', S, rt, H['tobe'], UX),
    c('mapnew', S, rm, H['mapnew'], UX), c('flows', S, rf, H['flows'], UX),
    c('content', S, rc, H['content'], UX), c('wire', S, r9, H['wire'], UX), c('cdesign', S, r10, H['cdesign'], UX),
    c('dm', D, dtop, dbot - dtop, DIAG), cv, dr,
    rec('prefs', r9 + (H['wire'] - 3 * LH - 36) // 2, 'logo-claude.svg', ['Design preferences', 'from the client,', 'in the brief']).__getitem__(0).replace(f'left:{O[0]}px', f'left:{M[0]}px').replace(f'width:{O[1]}px', f'width:{L[1] - 60}px'),
    c('iv', U, rd, H['iv'], USER), c('cs', U, r6, H['cs'], USER), c('ct', U, rc, H['ct'], USER),
    c('wt', U, r9, H['wt'], USER), c('pt', U, r10, H['pt'], USER), c('uat', U, r11, H['uat'], USER),
] + heads

# the users lane: what users do, beside the step it serves
LT = rd - 130
lane = (f'<div class="dg-lane dg-lane--people" style="position:absolute;left:{ULANE[0]}px;top:{LT}px;width:{ULANE[1]}px;height:{r11 + H["uat"] + 40 - LT}px;background-color:#E3F8D2">'
        f'<div class="dg-lane-title" style="position:absolute;left:41px;top:39px">Users</div></div>')
def pair(main, user, top, go, back):  # one arrow each way, inside the user card's height
    return [link(main, user, go, kind='people', at=top + 45, label_width=300),
            link(user, main, back, kind='people', at=top + 116, label_width=300)]

YES = ''
links = [
    link('sandy', 'ux', "Let's make a design project", label_width=300),
    link('ux', 'start', 'Starts every project', kind='system'),
    link('start', 'disc', YES),
    link('disc', 'fit', YES),
    link('fit', 'stepA', 'Yes, audit it', kind='system', label_width=230),
    link('stepA', 'prof', YES),
    link('prof', 'stepJ', YES),
    link('jour', 'blue', 'The layer underneath', kind='system', label_width=300, label_class='dg-label--in-lane'),
    link('stepJ', 'nav', YES),
    link('nav', 'tasks', YES),
    link('tasks', 'stepT', YES),
    link('tojour', 'tobe', 'The layer underneath', kind='system', label_width=300, label_class='dg-label--in-lane'),
    link('stepT', 'stepM', YES),
    link('stepM', 'content', YES),
    link('content', 'wire', YES),
    link('wire', 'cdesign', YES),
    link('prefs', 'wire', 'Feeds', kind='system', label_width=120),
    link('audit', 'mapnow', 'Current site', kind='system', label_width=150, label_class='dg-label--in-lane'),
    link('mapnow', 'dm', 'The map', kind='system', label_width=150),
    link('prof', 'dm', 'Profiles board', kind='system', label_width=260),
    link('jour', 'dm', 'As-is journeys', kind='system', label_width=260),
    link('blue', 'dm', 'As-is blueprints', kind='system', label_width=260),
    link('tojour', 'dm', 'To-be journeys', kind='system', label_width=260),
    link('tobe', 'dm', 'To-be blueprints', kind='system', label_width=260),
    link('mapnew', 'dm', 'The planned map', kind='system', label_width=260),
    link('flows', 'dm', 'Flows', kind='system', label_width=260),
    link('dm', 'canvas', 'Live original', kind='system', label_width=150),
    link('dm', 'drive', 'PDF', kind='system', label_width=150),
] + pair('disc', 'iv', rd, 'Questions', 'What people said') + pair('nav', 'cs', r6, 'Cards and sorters', 'Results') \
  + pair('content', 'ct', rc, 'Key texts', 'Clear or confusing') + pair('wire', 'wt', r9, 'The wireframes', 'What to fix') \
  + pair('cdesign', 'pt', r10, 'Prototypes', 'What to fix') + [link('pt', 'uat', 'After the build', kind='people', label_width=300, label_class='dg-label--users')]

# Legend, in the empty corner beside the last two steps
gx, gy, ch = 40, 24, 100
sw = lambda fill, border='2.5px solid #333638': f'<span style="width:64px;height:64px;background:{fill};border:{border};border-radius:10px;box-sizing:border-box;flex:none"></span>'
im = lambda src: f'<img src="{src}" alt="" style="width:56px;height:56px;flex:none">'
arrow = lambda col: f'<svg width="64" height="20" style="flex:none"><path d="M2 10 L50 10" stroke="{col}" stroke-width="4" stroke-linecap="round"/><path d="M50 3 L62 10 L50 17 Z" fill="{col}"/></svg>'
cells = [
    (sw(UX), 'UX family'), (sw(DISC), 'Discovery family'),
    (sw(DIAG), 'Diagrams family'), (sw(REC), 'Deliverables'),
    (sw('#f2f3f3', '2.5px solid #7f8487'), 'Made together'), (sw('#E3F8D2', '2.5px dashed #07498f'), 'Done by users'),
    (arrow('#4a7fd0'), 'Sandy or users at one end'), (arrow('#333638'), 'Between skills'),
    (im('logo-claude.svg'), 'Claude Docs, Claude Design'),
    (im('logo-googledrive.svg'), 'Google Drive'), (im('touch_app.svg'), 'UXtweak (no logo)'),
    (im('code.svg'), 'Code, published page'),
]
LX, LW, cols = 2440, W - 40 - 2440, 3
cw = (LW - 64 - (cols - 1) * gx) // cols
rowsn = -(-len(cells) // cols)
lh = 32 + 46 + 24 + rowsn * ch + (rowsn - 1) * gy + 32
leg = [f'<div class="dg-lane dg-lane--legend" style="position:absolute;left:{LX}px;top:{r11 + H["uat"] + 40 - lh}px;width:{LW}px;height:{lh}px">',
       '<div class="dg-legend-title" style="position:absolute;left:32px;top:32px">Legend:</div>']
for i, (pic, word) in enumerate(cells):
    x0, y0 = 32 + (i % cols) * (cw + gx), 32 + 46 + 24 + (i // cols) * (ch + gy)
    leg.append(f'<div class="dg-legend-text" style="position:absolute;left:{x0}px;top:{y0}px;width:{cw}px;height:{ch}px;'
               f'display:flex;align-items:center;gap:20px;white-space:nowrap">{pic}<span style="color:#333638">{word}</span></div>')
leg.append('</div>')
HT = r11 + H['uat'] + 40 + 40

html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Sandy's skill set</title>
<link rel="stylesheet" href="board.css">
<style>body{{margin:0;background:#fff}} .dg-label--users{{background:#E3F8D2}}</style></head><body>
<div class="dg-board" id="board" style="width:{W}px;height:{HT}px">
{lane}
{band('stepA', r4, h4)}
{vband('stepJ', rj, rb + H['blue'])}
{vband('stepT', rtj, rt + H['tobe'])}
{vband('stepM', rm, rf + H['flows'])}
{chr(10).join(links)}
{NO}
{chr(10).join(cards)}
{chr(10).join(leg)}
</div>
<p class="dg-caption" style="margin:24px 40px;width:{W - 80}px">How Sandy's skills run a design project. Discovery, for every project: discovery, an audit when something exists, profiles and their tasks, and as-is journeys with a blueprint under each. Design: the navigation from the card sort, task priorities, to-be journeys with a blueprint under each, the planned site map with process flows, the content table, and wireframes, which also take the client's design preferences from the brief; once published, the wireframes go into Claude Design. Users, in their own lane: interviews in discovery, the card sort, a content test, wireframe testing, prototype testing per feature, and UAT on the built site. diagram-maker draws every map; each step lists its deliverables and where each is kept. Any step can be skipped.</p>
<script src="board.js"></script>
</body></html>'''
open('board.html', 'w').write(html)
print(W, HT)
