# Regenerate the task-016 static mockups: python3 generate.py (writes beside this file).
import html, pathlib
OUT = pathlib.Path(__file__).resolve().parent
E = html.escape

DEF = """# VIEW-R2 Explore Propositions Without Losing Context

Revision: 1

## Subject

Finding and navigating propositions in a loaded model.

## Required outcome or constraint

Provide a graph overview, a searchable list, and a proposition detail view.
Search by ID and title; filter by entity, proposition type, and lifecycle.
Include isolated and retired propositions in the available model. Show active
filters, visible and total counts, and a way to restore the full scope.

Preserve selected logical identity across views and support return to the prior
selection. Detail exposes ID, title, entity, type, revision, lifecycle, location,
and the selected definition content. Do not treat retired as deleted or approved.

## Rationale/source

Exploration refines VIEW-R1. The semantic-UI skill separates overview, list-item, and detail intent while preserving the domain identity.

## Satisfaction criterion

- Find an isolated proposition by ID and title, inspect it, and return to the
  prior selection after following a link.
- Select one proposition in each view; its identity and state agree in all views.
- Filter out retired records, observe the omitted count, then restore them.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
"""

PROPS = [
 ('VIEW-D13','Compose link evidence from separate public reads with an agreement check','dec'),
 ('VIEW-D14','Require explicit choice among same-revision occurrences','dec'),
 ('VIEW-D15','Compare basis and current target as labeled literal panes','dec'),
 ('VIEW-D16','Resolve representation by override, region default, then fallback','dec'),
 ('VIEW-D17','Keep structural and freshness findings as separate streams','dec'),
 ('VIEW-D18','Provide a model summary and a neighborhood diagram as the overview','dec'),
 ('VIEW-D19','Use one global state selector for model reads','dec'),
 ('VIEW-D20','Accept known-conflict files only at startup','dec'),
 ('VIEW-D21','Limit verification of prototype viewer tasks to a test budget','dec'),
 ('VIEW-D22','Inject nullable read infrastructure','dec'),
 ('VIEW-D8','Use Direct Semantic Inputs Before a Context Framework','dec'),
 ('VIEW-D9','Display Definition Content as Literal Text','dec'),
 ('VIEW-R1','Explore and Review Systura Models','req'),
 ('VIEW-R2','Explore Propositions Without Losing Context','req'),
 ('VIEW-R3','Inspect Directed Typed Relationships','req'),
 ('VIEW-R4','Identify Model State and Evidence Scope','req'),
 ('VIEW-R5','Distinguish Consistency Findings from Review Judgments','req'),
 ('VIEW-R6','Inspect the Evidence for a Local Link Review','req'),
 ('VIEW-R7','Confirm No Source Change for One Outdated Link','req'),
 ('VIEW-R8','Apply Review Updates to the Working Repository','req'),
 ('VIEW-R9','Adapt Representation to Semantic Context','req'),
 ('VIEW-R10','Prioritize Findings Without Hiding Their Meaning','req'),
 ('VIEW-R11','Support Accessible Exploration and Review','req'),
 ('VIEW-R12','Make Loading and Failure States Explicit','req'),
 ('VIEW-R13','Keep Local Repository Operations Safe','req'),
 ('VIEW-R14','Maintain Prototype Maturity','req'),
 ('VIEW-R15','Use the Systura CLI as the Graph Provider','req'),
]
FIND = {'VIEW-D13':5,'VIEW-D14':1,'VIEW-D15':3,'VIEW-D16':3,'VIEW-D17':4,'VIEW-D18':3,'VIEW-D19':1,'VIEW-D20':3,'VIEW-D21':2,'VIEW-D8':3,'VIEW-D9':3}
INOUT = {'VIEW-R1':(18,0),'VIEW-R2':(3,1),'VIEW-R9':(3,1),'VIEW-R11':(4,1),'VIEW-D18':(0,3)}

INC = [('VIEW-D18','Provide a model summary and a neighborhood diagram as the overview'),
       ('VIEW-D8','Use Direct Semantic Inputs Before a Context Framework'),
       ('VIEW-D9','Display Definition Content as Literal Text')]
OUTG = [('VIEW-R1','Explore and Review Systura Models')]

def banner(name, note):
    links = ' · '.join(f'<a href="{f}">{l}</a>' for f,l in
        [('index.html','index'),('a-workbench.html','A workbench'),('b-graph-first.html','B graph-first'),
         ('c-document-margins.html','C document + margins'),('d-table-split.html','D table + split')])
    return f'<div class="mock-banner"><span>Task 016 static mockup — <b>{name}</b></span><span>{note}</span><span class="spacer"></span><span>{links}</span></div>'

def topbar(extra=''):
    return f'''<div class="topbar" role="banner">
  <span class="brand">Systura viewer <small>read-only prototype</small></span>
  <button aria-label="Back">← Back</button>
  <span class="seg" role="group" aria-label="Model state"><button aria-pressed="true">Working</button><button aria-pressed="false">HEAD</button></span>
  <button>⟳ Refresh</button>
  {extra}
  <span class="spacer"></span>
  <span class="prov">repo <b>architecture</b> · HEAD <b>b8eeafb</b> · graph read <b>working</b> 14:02:11 · <a href="#">provenance</a></span>
</div>'''

def summary_chips():
    return '''<span class="facet">Entity <span class="chips">
    <span class="chip">kaos-skill <b>18</b></span><span class="chip">systura <b>38</b></span><span class="chip">systura-cli <b>18</b></span><span class="chip on">systura-viewer <b>42</b></span><span class="chip">task-010 <b>10</b></span><span class="chip">task-012 <b>16</b></span></span></span>
  <span class="facet">Type <span class="chips"><span class="chip">decisions <b>59</b></span><span class="chip">qualities <b>5</b></span><span class="chip">requirements <b>78</b></span></span></span>
  <span class="facet">Lifecycle <span class="chips"><span class="chip">active <b>134</b></span><span class="chip">retired <b>8</b></span></span></span>
  <span class="facet">Pending <span class="chips"><span class="chip">index <b>0</b></span><span class="chip">working <b>0</b></span></span></span>'''

def filterbar():
    return f'''<div class="filterbar" role="search">
  <input type="search" placeholder="Search ID or title" aria-label="Search ID or title">
  {summary_chips()}
  <span class="spacer"></span>
  <span class="count">Showing <b>42</b> of 142 · hidden by entity: 100</span> <button>Clear filters</button>
</div>'''

def plist(selected='VIEW-R2', meta=True, grouped=True):
    rows = []
    cur = None
    for pid, title, t in PROPS:
        g = 'Decisions' if t=='dec' else 'Requirements'
        if grouped and g != cur:
            rows.append(f'<li class="group">{g}</li>'); cur = g
        sel = ' class="sel" aria-current="true"' if pid==selected else ''
        m = ''
        if meta:
            f = FIND.get(pid)
            m = f'<span class="m">r1{" · <span class=\'badge b-warn\'>"+str(f)+" unassessed</span>" if f else ""}</span>'
        rows.append(f'<li{sel} tabindex="0"><span class="id">{pid}</span><span class="t" title="{E(title)}">{E(title)}</span>{m}</li>')
    return '<ul class="plist" aria-label="Propositions">' + ''.join(rows) + '</ul>'

def dhead():
    return '''<div class="dhead"><span class="id">VIEW-R2</span><span class="title">Explore Propositions Without Losing Context</span>
  <span class="badge b-type">requirement</span><span class="badge b-ok">active</span><span class="badge b-none">not pending</span></div>
<div class="meta"><span>entity <b>systura-viewer</b></span><span>revision <b>1</b></span><span>committed <b>VIEW-R2@1</b></span>
  <span>location <b>systura/systura-viewer/requirements/VIEW-R2-explore-…-context.md</b></span><span class="stale-ok">node read working 14:02:12 · <a href="#">provenance</a></span></div>'''

def defpre():
    return f'<pre>{E(DEF)}</pre>'

def reltable(compact=False, split=True):
    def row(d, kind, pid, title, pin, cls, inspect):
        btn = '<button>Inspect evidence</button>' if inspect else ''
        t = '' if compact else f'<td class="ept">{E(title)}</td>'
        tt = f' title="{E(title)}"' if compact else ''
        return f'<tr><td class="dir">{d}</td><td class="kind">{kind}</td><td class="ep"><a href="#"{tt}>{pid}</a>{"<div class=\'ept\' style=\'font-weight:400\'>"+E(title)+"</div>" if compact else ""}</td>{t}<td><span class="badge {cls}">{pin}</span></td><td class="act">{btn}</td></tr>'
    inc = ''.join(row('←','addresses',p,t,'missing pin','b-warn',True) for p,t in INC)
    out = ''.join(row('→','refines',p,t,'not reviewable','b-none',False) for p,t in OUTG)
    if split:
        return f'''<h3>Incoming <span class="count">3</span></h3><table class="rel">{inc}</table>
<h3 style="margin-top:8px">Outgoing <span class="count">1</span></h3><table class="rel">{out}</table>'''
    return f'<table class="rel">{inc}{out}</table>'

def graph(w=520, h=230, titles=True, wrapw=None):
    # incoming left, center middle, outgoing right
    nw, nh = (150, 46) if titles else (84, 24)
    cx, cy = w/2, h/2
    cw, ch = (170, 64) if titles else (100, 40)
    lx = 10; rx = w - nw - 10
    ys = [h*0.18, h*0.5, h*0.82]
    parts = ['<defs><marker id="ar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path class="arrow" d="M0,0L10,5L0,10z"/></marker></defs>']
    def node(x, y, pid, title, center=False):
        lines = []
        if titles:
            words = title.split(); l1=''; l2=''
            for wd in words:
                if len(l1)+len(wd) < 24 and not l2: l1 = (l1+' '+wd).strip()
                else: l2 = (l2+' '+wd).strip()
            if len(l2) > 24: l2 = l2[:23]+'…'
            lines = [l1, l2]
        bw, bh = (cw, ch) if center else (nw, nh)
        tx = x + bw/2
        txt = f'<text class="nid" x="{tx}" y="{y+14}" text-anchor="middle">{pid}</text>'
        for i,l in enumerate(lines):
            txt += f'<text x="{tx}" y="{y+27+i*12}" text-anchor="middle">{E(l)}</text>'
        if center:
            txt += f'<text class="edge" x="{tx}" y="{y+bh-4}" text-anchor="middle">r1 · active · not pending</text>' if titles else ''
            return f'<g class="node center" aria-current="true"><rect x="{x}" y="{y}" width="{bw}" height="{bh}"/>{txt}<title>{pid} {E(title)} (selected)</title></g>'
        return f'<a class="node" href="#" aria-label="Open {pid}: {E(title)}"><rect x="{x}" y="{y}" width="{bw}" height="{bh}"/>{txt}<title>Open {pid}</title></a>'
    cxl = cx - cw/2; cyt = cy - ch/2
    for (pid, t), y in zip(INC, ys):
        y0 = y - nh/2
        parts.append(f'<path d="M{lx+nw},{y} C{(lx+nw+cxl)/2},{y} {(lx+nw+cxl)/2},{cy} {cxl},{cy}" marker-end="url(#ar)"/>')
        parts.append(f'<text class="edge" x="{lx+nw+6}" y="{y-4}">addresses · missing pin</text>')
        parts.append(node(lx, y0, pid, t))
    for (pid, t) in OUTG:
        parts.append(f'<path d="M{cxl+cw},{cy} L{rx},{cy}" marker-end="url(#ar)"/>')
        parts.append(f'<text class="edge" x="{(cxl+cw+rx)/2}" y="{cy-6}" text-anchor="middle">refines</text>')
        parts.append(node(rx, cy - nh/2, pid, t))
    parts.append(node(cxl, cyt, 'VIEW-R2', 'Explore Propositions Without Losing Context', center=True))
    return f'<div class="graph"><svg viewBox="0 0 {w} {h}" role="group" aria-label="Neighborhood of VIEW-R2: 3 incoming, 1 outgoing">{"".join(parts)}</svg></div>'

FROWS = [
 ('incomplete-pin','VIEW-D18','addresses','VIEW-R2','no reviewed pin'),
 ('incomplete-pin','VIEW-D18','addresses','VIEW-R9','no reviewed pin'),
 ('incomplete-pin','VIEW-D18','addresses','VIEW-R11','no reviewed pin'),
 ('incomplete-pin','VIEW-D8','addresses','VIEW-R2','no reviewed pin'),
 ('incomplete-pin','VIEW-D8','addresses','VIEW-R9','no reviewed pin'),
 ('incomplete-pin','VIEW-D9','addresses','VIEW-R2','no reviewed pin'),
 ('incomplete-pin','VIEW-D13','addresses','VIEW-R4','no reviewed pin'),
 ('incomplete-pin','KAOS-D3','addresses','KAOS-R5','no reviewed pin'),
 ('incomplete-pin','KAOS-D3','addresses','KAOS-R9','no reviewed pin'),
 ('incomplete-pin','CLI-D1','addresses','CLI-R17','no reviewed pin'),
]
def ftable(stream='structural', rows=10):
    if stream=='structural':
        head = '<tr><th>Code</th><th>Source</th><th>Kind</th><th>Target</th><th>Message</th><th></th></tr>'
        body = ''.join(f'<tr><td><span class="badge b-warn">{c}</span></td><td><a href="#">{s}</a></td><td>{k}</td><td><a href="#">{t}</a></td><td class="wrap">{m}</td><td><button>Inspect</button></td></tr>' for c,s,k,t,m in FROWS[:rows])
    else:
        head = '<tr><th>Status</th><th>Source</th><th>Kind</th><th>Target</th><th>Pin</th><th>Reason</th><th></th></tr>'
        body = ''.join(f'<tr><td><span class="badge b-warn">unassessed</span></td><td><a href="#">{s}</a></td><td>{k}</td><td><a href="#">{t}</a></td><td>—</td><td class="wrap">no revision pin</td><td><button>Inspect</button></td></tr>' for c,s,k,t,m in FROWS[:rows])
    return f'<table class="ftable">{head}{body}</table>'

def findings_cats(stream):
    if stream=='structural':
        return '<span class="chips"><span class="chip on">all <b>95</b></span><span class="chip">incomplete-pin <b>95</b></span></span>'
    return '<span class="chips"><span class="chip on">all <b>220</b></span><span class="chip">unassessed <b>95</b></span><span class="chip">fresh <b>125</b></span></span>'

def page(fname, title, note, body, css=''):
    (OUT/fname).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title} — task 016 mockup</title>
<link rel="stylesheet" href="mockup.css"><style>{css}</style></head>
<body>
{banner(title, note)}
{body}
</body></html>
''')

# ---------- A: workbench ----------
page('a-workbench.html', 'A — Workbench (three panes + findings drawer)',
 'Global bars span the width. List | definition | links. Findings in a bottom drawer.',
 f'''{topbar()}
{filterbar()}
<div class="wb">
  <section class="panel" aria-label="Propositions"><header><h2>Propositions</h2><span class="count">42 of 142</span></header><div class="body">{plist()}</div></section>
  <section class="panel" aria-label="Selected proposition"><header style="display:block">{dhead()}</header>
    <div class="body">{defpre()}
      <details style="margin-top:10px"><summary><b>Retained history</b> <span class="count">1 revision</span></summary><button>Load</button></details></div></section>
  <section class="panel" aria-label="Relationships"><header><h2>Relationships</h2><span class="count">3 in · 1 out</span><span class="spacer"></span><span class="stale-ok">click a node to open</span></header>
    <div class="body">{graph(560, 240)}
      <div style="margin-top:8px">{reltable(compact=True)}</div>
      <h3 style="margin-top:10px">Outgoing freshness <span class="count">status read 14:02:12</span></h3>
      <table class="rel"><tr><td class="dir">→</td><td class="kind">refines</td><td class="ep"><a href="#">VIEW-R1</a></td><td><span class="badge b-none">not reviewable</span></td></tr></table>
    </div></section>
</div>
<section class="drawer panel" aria-label="Findings">
  <div class="tabs"><a class="on" href="#">Structural <span class="count">95</span></a><a href="#">Freshness <span class="count">220</span></a><span class="spacer"></span>
    <span style="align-self:center">{findings_cats('structural')}</span>&nbsp;<button style="align-self:center">▾ Collapse</button></div>
  <div class="body">{ftable('structural', 6)}</div>
</section>''',
 css='''.wb { flex: 1; min-height: 0; display: grid; grid-template-columns: 340px minmax(0,1fr) 440px; gap: 8px; padding: 8px; }
.drawer { height: 210px; margin: 0 8px 8px; border-radius: 6px; }
.tabs .spacer { flex: 1; }''')

# ---------- B: graph first ----------
page('b-graph-first.html', 'B — Graph-first (neighborhood is the main surface)',
 'Large clickable neighborhood on top; detail as tabs below. Findings in a right side panel.',
 f'''{topbar('<button aria-pressed="true">Findings 95 · 220 ▸</button>')}
{filterbar()}
<div class="gf">
  <section class="panel" aria-label="Propositions"><header><h2>Propositions</h2><span class="count">42 of 142</span></header><div class="body">{plist(meta=False)}</div></section>
  <div class="main">
    <section class="panel" aria-label="Neighborhood"><header style="display:block">{dhead()}</header>
      <div class="body" style="display:flex;justify-content:center">{graph(860, 300)}</div></section>
    <section class="panel" style="flex:1">
      <div class="tabs"><a href="#">Definition</a><a class="on" href="#">Relationships <span class="count">4</span></a><a href="#">Freshness <span class="count">1</span></a><a href="#">History</a></div>
      <div class="body">{reltable()}</div></section>
  </div>
  <section class="panel" aria-label="Findings"><div class="tabs"><a class="on" href="#">Structural <span class="count">95</span></a><a href="#">Freshness <span class="count">220</span></a></div>
    <div class="body"><div style="margin-bottom:6px">{findings_cats('structural')}</div>
      <ul class="plist">{''.join(f'<li tabindex="0" style="grid-template-columns:1fr auto"><span class="t"><a href="#">{s}</a> {k} <a href="#">{t}</a></span><span class="badge b-warn">{c}</span></li>' for c,s,k,t,m in FROWS)}</ul></div></section>
</div>''',
 css='''.gf { flex: 1; min-height: 0; display: grid; grid-template-columns: 300px minmax(0,1fr) 320px; gap: 8px; padding: 8px; }
.gf .main { display: flex; flex-direction: column; gap: 8px; min-height: 0; }
.gf .graph { width: 100%; max-width: 900px; }''')

# ---------- C: document with marginal links ----------
page('c-document-margins.html', 'C — Document with link margins',
 'Definition in the centre; incoming links in the left margin, outgoing in the right (reads like the graph). List opens as a drawer. Findings are a top-level view.',
 f'''<div class="topbar" role="banner">
  <span class="brand">Systura viewer <small>read-only prototype</small></span>
  <nav class="tabs" style="border:0;padding:0"><a class="on" href="#">Explore</a><a href="#">Findings <span class="count">95 · 220</span></a></nav>
  <button aria-label="Back">← Back</button>
  <span class="seg" role="group" aria-label="Model state"><button aria-pressed="true">Working</button><button aria-pressed="false">HEAD</button></span>
  <button>⟳ Refresh</button>
  <span class="spacer"></span>
  <span class="prov">HEAD <b>b8eeafb</b> · graph <b>working</b> 14:02:11 · <a href="#">provenance</a></span>
</div>
{filterbar()}
<div class="doc">
  <section class="panel list" aria-label="Propositions"><header><h2>Propositions</h2><span class="count">42 of 142</span><span class="spacer"></span><button aria-label="Hide list">«</button></header><div class="body">{plist(meta=False)}</div></section>
  <aside class="margin in" aria-label="Incoming relationships"><h3>Incoming · 3</h3>
    {''.join(f'<a class="card" href="#"><span class="k">addresses ← <span class="badge b-warn">missing pin</span></span><b>{p}</b><span>{E(t)}</span><button>Inspect evidence</button></a>' for p,t in INC)}
  </aside>
  <article class="panel page" aria-label="Selected proposition"><header style="display:block">{dhead()}</header>
    <div class="body">{defpre()}<details style="margin-top:10px"><summary><b>Retained history</b></summary><button>Load</button></details></div></article>
  <aside class="margin out" aria-label="Outgoing relationships"><h3>Outgoing · 1</h3>
    {''.join(f'<a class="card" href="#"><span class="k">→ refines <span class="badge b-none">not reviewable</span></span><b>{p}</b><span>{E(t)}</span></a>' for p,t in OUTG)}
    <h3 style="margin-top:14px">Neighborhood</h3>{graph(300, 200, titles=False)}
  </aside>
</div>''',
 css='''.doc { flex: 1; min-height: 0; display: grid; grid-template-columns: 280px 250px minmax(0,1fr) 250px; gap: 10px; padding: 8px; }
.margin { overflow: auto; display: flex; flex-direction: column; gap: 6px; padding-top: 4px; }
.card { display: flex; flex-direction: column; gap: 2px; background: var(--panel); border: 1px solid var(--line); border-radius: 6px; padding: 6px 8px; color: var(--ink); }
.card:hover { border-color: var(--accent); text-decoration: none; }
.card .k { color: var(--muted); font-size: 11px; }
.card button { align-self: flex-start; margin-top: 3px; font-size: 11px; }
.margin.in .card { border-right: 3px solid #9aa6b5; }
.margin.out .card { border-left: 3px solid #9aa6b5; }
.page .body { max-width: 80ch; }''')

# ---------- D: table + split ----------
cols = ''.join(
  f'<tr{" class=sel" if p=="VIEW-R2" else ""} tabindex="0"><td class="id">{p}</td><td class="wrap">{E(t)}</td><td>{"decision" if k=="dec" else "requirement"}</td><td>systura-viewer</td><td>1</td><td>active</td><td>{INOUT.get(p,(1,2))[0]}</td><td>{INOUT.get(p,(1,2))[1]}</td><td>{"<span class=\'badge b-warn\'>"+str(FIND[p])+"</span>" if p in FIND else ""}</td></tr>'
  for p,t,k in PROPS)
page('d-table-split.html', 'D — Table with split detail',
 'Sortable proposition table on top (data-dense); detail split below into definition | links. Findings as a column and a tab.',
 f'''{topbar()}
{filterbar()}
<div class="split">
  <section class="panel" aria-label="Propositions">
    <div class="tabs"><a class="on" href="#">Propositions <span class="count">42</span></a><a href="#">Structural findings <span class="count">95</span></a><a href="#">Freshness findings <span class="count">220</span></a></div>
    <div class="body" style="padding:0"><table class="ftable ptable"><tr><th>ID ▴</th><th>Title</th><th>Type</th><th>Entity</th><th>Rev</th><th>Lifecycle</th><th>In</th><th>Out</th><th>Findings</th></tr>{cols}</table></div></section>
  <div class="resize" aria-hidden="true">⋯ drag to resize ⋯</div>
  <section class="panel lower" aria-label="Selected proposition"><header style="display:block">{dhead()}</header>
    <div class="cols"><div class="body">{defpre()}</div>
      <div class="body" style="border-left:1px solid var(--line)">{graph(560, 200)}<div style="margin-top:6px">{reltable()}</div></div></div></section>
</div>''',
 css='''.split { flex: 1; min-height: 0; display: grid; grid-template-rows: minmax(0,1fr) 12px minmax(0,1.3fr); padding: 8px; }
.resize { text-align: center; font-size: 9px; color: var(--muted); line-height: 12px; cursor: row-resize; }
.ptable tr.sel td { background: var(--accent-soft); }
.ptable td.id { font-weight: 600; }
.ptable tr { cursor: pointer; }
.lower .cols { flex: 1; min-height: 0; display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); grid-template-rows: minmax(0,1fr); }
.lower .cols > .body { min-height: 0; overflow: auto; padding: 8px 10px; }''')

# ---------- index ----------
CUR = '''<li><b>Current</b> (measured 1440×1000, VIEW-R2 selected): content capped at 1120&nbsp;px width; 142 list rows ≈ 214&nbsp;px each (30&nbsp;400&nbsp;px list);
relationship rows ≈ 200&nbsp;px each, ID only; neighborhood SVG below the lists and not clickable; findings start at y&nbsp;≈&nbsp;31&nbsp;400&nbsp;px; page height 251&nbsp;256&nbsp;px.</li>'''
def write_index(round2=''):
  (OUT/'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Task 016 layout mockups</title>
<link rel="stylesheet" href="mockup.css"><style>body{{overflow:auto;height:auto;display:block;padding:16px 24px;max-width:1100px}} td,th{{vertical-align:top;padding:4px 8px;border-top:1px solid var(--line);text-align:left}} table{{border-collapse:collapse}}</style></head><body>
<h1 style="font-size:18px">Task 016 — Systura viewer layout mockups</h1>
{round2}
<h2 style="margin-top:16px">Round 1 — four layout options</h2>
<p>Static HTML. Same data in each (VIEW-R2 selected, entity filter <i>systura-viewer</i>). No behaviour, no product code. Open at ≥1280&nbsp;px width.</p>
<ul>{CUR}</ul>
<table>
<tr><th>Option</th><th>Shape</th><th>Strong for</th><th>Costs / risks</th></tr>
<tr><td><a href="a-workbench.html">A — Workbench</a></td><td>Global bars; list | definition | links+graph; findings bottom drawer</td><td>Everything visible at once; small change from current two columns; links next to text</td><td>Three panes need ≥1280&nbsp;px; drawer competes for height</td></tr>
<tr><td><a href="b-graph-first.html">B — Graph-first</a></td><td>Global bars; list | big graph + detail tabs | findings panel</td><td>Navigation by graph; overview intent (VIEW-R2) strongest</td><td>Definition hidden behind a tab; graph quality matters more; VIEW-D18 must change most</td></tr>
<tr><td><a href="c-document-margins.html">C — Document + margins</a></td><td>Explore/Findings top-level views; list drawer | incoming | definition | outgoing</td><td>Reading and following links; direction is spatial (in left, out right); titles natural</td><td>Many links (VIEW-R1 has 18 incoming) make a long margin; findings not visible while exploring</td></tr>
<tr><td><a href="d-table-split.html">D — Table + split</a></td><td>Sortable table with counts on top; detail split below</td><td>Scanning and comparing many propositions; finding counts per row</td><td>Less room for definition text; table columns need care at narrow widths</td></tr>
</table>
<h2 style="margin-top:16px">Common to all options</h2>
<ul>
<li>Navigation (Back, state, Refresh, provenance) and model summary/filters span the full width.</li>
<li>List rows and relationship rows use one line; relationship rows show the endpoint title.</li>
<li>Neighborhood nodes are links (keyboard focusable); the lists stay as the non-spatial route (VIEW-R11).</li>
<li>Panels scroll independently; the page itself does not grow to 250&nbsp;000&nbsp;px.</li>
<li>Per-region provenance becomes a compact line with a disclosure, not a block.</li>
<li>At narrow widths (&lt;45rem), panes stack in one column (not shown).</li>
</ul>
</body></html>
''')
print('ok')


# =====================================================================
# Round 2: graph-first refinement (B2). Uses data/model-snapshot.json.
# =====================================================================
import json, collections
SNAP = json.loads((OUT/'data'/'model-snapshot.json').read_text())
NODES = {n['id']: n for n in SNAP['nodes']}
FRESH = {(f['source'], f['kind'], f['target']): f for f in SNAP['freshness']}
# Illustrative only: the current model has no stale links.
ILLUSTRATIVE_STALE = {('VIEW-D9', 'addresses', 'VIEW-R2')}

def edge_status(e):
    key = (e['source'], e['kind'], e['target'])
    if key in ILLUSTRATIVE_STALE: return 'stale'
    if not e['reviewable']: return 'none'
    f = FRESH.get(key)
    if not f: return 'none'
    return {'fresh': 'fresh', 'unassessed': 'nopin'}.get(f['status'], 'stale')

STATUS_LABEL = {'stale': ('b-stale', '⚠ stale — review'), 'nopin': ('b-warn', 'no reviewed pin'),
                'fresh': ('b-ok', 'fresh'), 'none': ('b-none', 'not reviewable')}
STATUS_RANK = {'stale': 0, 'nopin': 1, 'fresh': 2, 'none': 3}

def attention(pid):
    out = [e for e in SNAP['edges'] if e['source'] == pid]
    c = collections.Counter(edge_status(e) for e in out)
    return c['stale'], c['nopin']

TYPE_NAME = {'requirements': 'requirement', 'decisions': 'decision', 'qualities': 'quality'}

def banner2(name, note):
    pages = [('index.html','index'),('b2-neighborhood.html','B2 neighborhood'),('b2-findings-open.html','B2 findings open'),
             ('b2-large-neighborhood.html','B2 large bundled'),('b2-large-expanded.html','B2 large expanded'),('b2-top-level.html','B2 top level'),('b2-model-map.html','B2 model map'),('b2-model-map-wide.html','B2 model map widened')]
    links = ' · '.join(f'<a href="{f}">{l}</a>' for f,l in pages)
    return f'<div class="mock-banner"><span>Task 016 mockup, round 2 — <b>{name}</b></span><span>{note}</span><span class="spacer"></span><span>{links}</span></div>'

def list2(entity, selected, types=('requirements','decisions'), attn_only=False):
    items = sorted((n for n in SNAP['nodes'] if n['entity'] == entity),
                   key=lambda n: (n['type'], int(''.join(ch for ch in n['id'].split('-')[-1] if ch.isdigit()) or 0)))
    counts = collections.Counter(n['type'] for n in items)
    toggles = ''.join(f'<button class="toggle" aria-pressed="{"true" if t in types else "false"}">{TYPE_NAME[t].capitalize()}s {counts.get(t,0)}</button>'
                      for t in ('requirements','decisions','qualities'))
    toggles += f'<button class="toggle attn" aria-pressed="{"true" if attn_only else "false"}">⚠ Needs attention</button>'
    rows, cur, shown = [], None, 0
    for n in items:
        if n['type'] not in types: continue
        s, p = attention(n['id'])
        if attn_only and not (s or p): continue
        if n['type'] != cur:
            rows.append(f'<li class="group">{TYPE_NAME[n["type"]]}s</li>'); cur = n['type']
        sel = ' class="sel" aria-current="true"' if n['id'] == selected else ''
        att = (f'<span class="s">⚠{s} stale</span> ' if s else '') + (f'<span class="n">{p} no pin</span>' if p else '')
        rows.append(f'<li{sel} tabindex="0"><span class="id">{n["id"]}</span><span class="t" title="{E(n["title"])}">{E(n["title"])}</span><span class="att">{att}</span></li>')
        shown += 1
    hidden = [f'{counts[t]} {t}' for t in counts if t not in types]
    return f'''<section class="panel" aria-label="Propositions"><header><h2>Propositions</h2><span class="count">{shown} shown{" · hidden: " + ", ".join(hidden) if hidden else ""}</span></header>
<div class="sub" role="group" aria-label="Show proposition types">{toggles}</div>
<div class="body"><ul class="plist">{"".join(rows)}</ul></div></section>'''

def modes(on):
    labels = [('neighborhood','Neighborhood','b2-neighborhood.html'),('top','Top level','b2-top-level.html'),('map','Model map','b2-model-map.html')]
    return '<span class="modes" role="group" aria-label="Graph view">' + ''.join(
        f'<a href="{h}" class="{"on" if k==on else ""}" aria-current="{"true" if k==on else "false"}">{l}</a>' for k,l,h in labels) + '</span>'

def legend():
    def sw(cls): return f'<svg class="graph" width="26" height="8" style="display:inline;width:26px"><line class="{cls}" x1="0" y1="4" x2="26" y2="4"/></svg>'
    return f'''<span class="legend">{sw("e-stale")} ⚠ stale — review {sw("e-nopin")} no reviewed pin {sw("e-fresh")} fresh {sw("e-none")} not reviewable</span>'''

def wrap2(title, n):
    l1, l2 = '', ''
    for wd in title.split():
        if len(l1) + len(wd) < n and not l2: l1 = (l1 + ' ' + wd).strip()
        else: l2 = (l2 + ' ' + wd).strip()
    return [l1, l2 if len(l2) <= n else l2[:n-1] + '…']

def nb_graph(center, w=760, compact_over=8, bundle_over=6, expanded=()):
    """Neighborhood: incoming left, outgoing right.
    1. Attention first: stale and no-pin links are always individual nodes.
    3. Bundle by kind: other links of one kind above bundle_over collapse into one
       "+N kind" node, unless the kind is in `expanded`.
    2. Compact wrap: above compact_over items, a side uses two ID-only columns."""
    inc = sorted((e for e in SNAP['edges'] if e['target'] == center), key=lambda e: (STATUS_RANK[edge_status(e)], e['kind'], e['source']))
    out = sorted((e for e in SNAP['edges'] if e['source'] == center), key=lambda e: (STATUS_RANK[edge_status(e)], e['kind'], e['target']))
    c = NODES[center]
    def st(e): return e['status'] if e.get('bundle') else edge_status(e)
    def bundle(edges, left):
        keep = [e for e in edges if edge_status(e) in ('stale', 'nopin')]
        rest = collections.OrderedDict()
        for e in edges:
            if edge_status(e) not in ('stale', 'nopin'): rest.setdefault(e['kind'], []).append(e)
        for kind, group in rest.items():
            if len(group) > bundle_over and kind not in expanded:
                common = collections.Counter(edge_status(e) for e in group).most_common(1)[0][0]
                keep.append({'bundle': True, 'kind': kind, 'count': len(group), 'status': common,
                             'source': f'+{len(group)}', 'target': f'+{len(group)}'})
            else:
                keep += group
        return keep
    inc_all, out_all = inc, out
    inc, out = bundle(inc, True), bundle(out, False)
    def layout(edges, side):
        compact = len(edges) > compact_over
        nw, nh, gap = (78, 22, 6) if compact else (170, 40, 10)
        cols = 2 if compact else 1
        rows = -(-len(edges) // cols) if edges else 0
        return compact, nw, nh, gap, cols, rows
    L, R = layout(inc, 'in'), layout(out, 'out')
    # group labels per kind add a little height
    h = max(160, max(L[5]*(L[2]+L[3]), R[5]*(R[2]+R[3])) + 40)
    cw, ch = 190, 66
    cx, cy = w/2 - cw/2, h/2 - ch/2
    parts = ['<defs>' + ''.join(f'<marker id="ar-{s}" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" style="fill:{col};stroke:none"/></marker>'
             for s, col in [('stale','#c2410c'),('nopin','#a16207'),('fresh','#2f855a'),('none','#b8c0cc')]) + '</defs>']
    def node(x, y, nw, nh, pid, compact):
        n = NODES.get(pid, {'title': '(not in graph read)', 'type': ''})
        title = n['title']
        lines = []
        if not compact:
            l1, l2 = '', ''
            for wd in title.split():
                if len(l1) + len(wd) < 27 and not l2: l1 = (l1 + ' ' + wd).strip()
                else: l2 = (l2 + ' ' + wd).strip()
            if len(l2) > 27: l2 = l2[:26] + '…'
            lines = [l for l in (l1, l2) if l]
        t = f'<text class="nid" x="{x+nw/2}" y="{y+(14 if not compact else 15)}" text-anchor="middle">{pid}</text>'
        for i, l in enumerate(lines): t += f'<text x="{x+nw/2}" y="{y+26+i*11}" text-anchor="middle" style="font-size:10px">{E(l)}</text>'
        return f'<a class="node" href="#" aria-label="Open {pid}: {E(title)}"><rect x="{x}" y="{y}" width="{nw}" height="{nh}"/>{t}<title>{pid}: {E(title)}</title></a>'
    def bundle_node(x, y, nw, nh, e):
        return (f'<a class="node more" href="#" aria-label="Expand {e["count"]} {e["kind"]} links" aria-expanded="false">'
                f'<rect x="{x}" y="{y}" width="{nw}" height="{nh}"/>'
                f'<text class="nid" x="{x+nw/2}" y="{y+15}" text-anchor="middle">+{e["count"]} {e["kind"]}</text>'
                f'<text x="{x+nw/2}" y="{y+29}" text-anchor="middle" style="font-size:10px">expand ▸</text><title>Expand {e["count"]} {e["kind"]} links</title></a>')
    def side(edges, spec, left):
        compact, nw, nh, gap, cols, rows = spec
        total_h = rows * (nh + gap) - gap
        y0 = h/2 - total_h/2
        for i, e in enumerate(edges):
            col, row = (i % cols, i // cols) if compact else (0, i)
            x = (10 + col*(nw+8)) if left else (w - 10 - (cols-col)*(nw+8) + 8)
            y = y0 + row*(nh+gap)
            st_ = st(e)
            ny = y + nh/2
            if left:
                x1, x2 = x + nw, cx
                d = f'M{x1},{ny} C{(x1+x2)/2},{ny} {(x1+x2)/2},{h/2} {x2},{h/2}'
            else:
                x1, x2 = cx + cw, x
                d = f'M{x1},{h/2} C{(x1+x2)/2},{h/2} {(x1+x2)/2},{ny} {x2},{ny}'
            parts.append(f'<path class="e-{st_}" d="{d}" marker-end="url(#ar-{st_})"/>')
            if not compact:
                lx = x + nw + 6 if left else x - 6
                mark = '⚠ ' if st_ == 'stale' else ''
                parts.append(f'<text class="edge e-{st_}" x="{lx}" y="{ny-5}" text-anchor="{"start" if left else "end"}">{mark}{e["kind"]}</text>')
            parts.append(bundle_node(x, y, nw, nh, e) if e.get('bundle') else node(x, y, nw, nh, e['source'] if left else e['target'], compact))
        if compact:
            kinds = collections.Counter()
            for e in edges: kinds[e['kind']] += e.get('count', 1)
            label = ', '.join(f'{k} {v}' for k, v in kinds.items())
            parts.append(f'<text class="grouplabel" x="{10 if left else w-10}" y="{y0-8}" text-anchor="{"start" if left else "end"}">{"← incoming" if left else "outgoing →"}: {label}</text>')
    side(inc, L, True); side(out, R, False)
    stale_n = sum(1 for e in inc + out if st(e) == 'stale')
    cls = 'node center' + (' attn' if stale_n else '')
    parts.append(f'<g class="{cls}" aria-current="true"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}"/>'
                 f'<text class="nid" x="{cx+cw/2}" y="{cy+16}" text-anchor="middle">{center}</text>'
                 + ''.join(f'<text x="{cx+cw/2}" y="{cy+31+i*12}" text-anchor="middle" style="font-size:10px">{E(l)}</text>' for i, l in enumerate(wrap2(c["title"], 31))) +
                 f'<text class="edge" x="{cx+cw/2}" y="{cy+59}" text-anchor="middle">{len(inc_all)} in · {len(out_all)} out</text></g>')
    return f'<div class="graph"><svg viewBox="0 0 {w} {h}" role="group" aria-label="Neighborhood of {center}: {len(inc_all)} incoming, {len(out_all)} outgoing">{"".join(parts)}</svg></div>', inc_all, out_all

def links2(center, inc, out):
    rows = []
    def row(e, d):
        st = edge_status(e)
        pid = e['source'] if d == '←' else e['target']
        n = NODES.get(pid)
        cls, lab = STATUS_LABEL[st]
        btn = '<button>Inspect evidence</button>' if st in ('stale', 'nopin') else ''
        return (f'<tr class="{"needs" if st in ("stale","nopin") else ""}"><td class="dir">{d}</td><td class="kind">{e["kind"]}</td>'
                f'<td class="ep"><a href="#">{pid}</a><div class="ept" style="font-weight:400">{E(n["title"]) if n else "<i>title unavailable</i>"}</div></td>'
                f'<td><span class="badge {cls}">{lab}</span></td><td class="act">{btn}</td></tr>')
    allr = [(e, '←') for e in inc] + [(e, '→') for e in out]
    needs = [r for r in allr if edge_status(r[0]) in ('stale', 'nopin')]
    other = [r for r in allr if edge_status(r[0]) not in ('stale', 'nopin')]
    if needs:
        rows.append(f'<tr class="grp"><td colspan="5">Needs attention · {len(needs)}</td></tr>')
        rows += [row(*r) for r in sorted(needs, key=lambda r: STATUS_RANK[edge_status(r[0])])]
    rows.append(f'<tr class="grp"><td colspan="5">Other links · {len(other)}</td></tr>')
    rows += [row(*r) for r in other]
    return f'<table class="rel">{"".join(rows)}</table>'

def dhead2(pid, illustrative_rev=None):
    n = NODES[pid]
    rev = illustrative_rev or n['revision']
    return (f'<div class="dhead"><span class="id">{pid}</span><span class="title">{E(n["title"])}</span>'
            f'<span class="badge b-type">{TYPE_NAME[n["type"]]}</span><span class="badge b-ok">{n["lifecycle"]}</span><span class="badge b-none">not pending</span></div>'
            f'<div class="meta"><span>entity <b>{n["entity"]}</b></span><span>revision <b>{rev}</b></span>'
            f'<span class="stale-ok">node read working 14:02:12 · <a href="#">provenance</a></span></div>')

STRUCT_N = 95
def attention_summary():
    st = sum(1 for e in SNAP['edges'] if edge_status(e) == 'stale')
    np_ = sum(1 for e in SNAP['edges'] if edge_status(e) == 'nopin')
    return st, np_

def drawer(open_=False):
    st, np_ = attention_summary()
    bar = (f'<div class="dbar" role="region" aria-label="Findings drawer"><span class="attn-sum">Links needing attention <span class="count">(freshness read 14:02:11)</span>:</span>'
           f'<span class="badge b-stale">⚠ {st} stale — review</span><span class="badge b-warn">{np_} no reviewed pin</span>'
           f'<span class="count">· structural stream (validate): {STRUCT_N} findings, incomplete-pin {STRUCT_N}</span>'
           f'<span class="spacer"></span><a href="{"b2-neighborhood.html" if open_ else "b2-findings-open.html"}"><button>{"▾ Close findings" if open_ else "▴ Open findings"}</button></a></div>')
    if not open_: return bar
    needs = sorted((e for e in SNAP['edges'] if edge_status(e) in ('stale','nopin')), key=lambda e: (STATUS_RANK[edge_status(e)], e['source']))
    def frow(e):
        st = edge_status(e); cls, lab = STATUS_LABEL[st]
        f = FRESH.get((e['source'], e['kind'], e['target']), {})
        reason = 'pin 1, target revision 2 (illustrative)' if st == 'stale' else f.get('reason', '')
        return (f'<tr><td><span class="badge {cls}">{lab}</span></td><td><a href="#">{e["source"]}</a> <span class="count">{E(NODES[e["source"]]["title"][:38])}</span></td>'
                f'<td>{e["kind"]}</td><td><a href="#">{e["target"]}</a> <span class="count">{E(NODES[e["target"]]["title"][:38])}</span></td><td class="wrap">{reason}</td>'
                f'<td><button>Inspect evidence</button></td></tr>')
    table = ('<p class="count" style="margin:0 0 4px">From the freshness stream only (status --all, working, read 14:02:11). Structural findings stay in their own tab (VIEW-D17).</p><table class="ftable"><tr><th>Attention</th><th>Source</th><th>Kind</th><th>Target</th><th>Freshness reason</th><th></th></tr>'
             + ''.join(frow(e) for e in needs[:14]) + '</table>')
    return f'''{bar}<section class="panel" style="height:300px;margin:0 8px 8px" aria-label="Findings">
<div class="tabs"><a class="on" href="#">Needs attention <span class="count">{st + np_}</span></a><a href="#">Structural <span class="count">{STRUCT_N}</span></a><a href="#">Freshness <span class="count">{len(SNAP["freshness"])}</span></a>
<span class="spacer" style="flex:1"></span><span style="align-self:center" class="count">Group by: <select><option>status</option><option>source entity</option><option>proposition</option></select></span></div>
<div class="body">{table}</div></section>'''

B2CSS = '''.b2 { flex: 1; min-height: 0; display: grid; grid-template-columns: 330px minmax(0,1fr) 400px; gap: 8px; padding: 8px; }
.b2 .center { display: flex; flex-direction: column; gap: 8px; min-height: 0; }
.b2 .center > .gpanel { flex: 0 0 auto; max-height: 52%; }
.b2 .center > .gpanel.tall { max-height: 70%; }
.b2 .center > .dpanel { flex: 1; }
.b2 .gpanel header .spacer { flex: 1; }
.b2.wide { grid-template-columns: 34px minmax(0,1fr) 34px; }
.b2 [hidden] { display: none; }
.rail { writing-mode: vertical-rl; border: 1px solid var(--line); border-radius: 6px; background: var(--panel); padding: 10px 4px; text-align: start; color: var(--ink); }
.rail:hover, .rail:focus { border-color: var(--accent); }'''

def b2_page(fname, title, note, selected, graph_html, graph_label, links_html, center_tall=False, wide=False,
            drawer_open=False, types=('requirements','decisions'), attn_only=False, def_text=None, rev=None):
    defn = def_text if def_text is not None else f'<pre>{E(DEF)}</pre>'
    body = f'''{topbar()}
{filterbar()}
<div class="b2{" wide" if wide else ""}">
  {'<button class="rail" aria-expanded="false" aria-label="Show propositions list">▸ Propositions · 42 shown</button>' if wide else list2(NODES[selected]['entity'], selected, types, attn_only)}
  <div class="center">
    <section class="panel gpanel{" tall" if center_tall else ""}" aria-label="Graph"><header>{modes(graph_label)}<button aria-pressed="{"true" if wide else "false"}">{"⇥⇤ Restore panes" if wide else "⇤⇥ Widen graph"}</button><span class="spacer"></span>{legend()}</header>
      <div class="body">{graph_html}</div></section>
    <section class="panel dpanel" aria-label="Definition"><header style="display:block">{dhead2(selected, rev)}</header>
      <div class="body">{defn}</div></section>
  </div>
  {'<button class="rail" aria-expanded="false" aria-label="Show links pane">◂ Links · 4 · ⚠ 1 stale</button>' if wide else ''}
  <section class="panel" aria-label="Links"{" hidden" if wide else ""}><header><h2>Links</h2><span class="spacer" style="flex:1"></span><span class="stale-ok">titles and status from graph + status reads</span></header>
    <div class="body">{links_html}
      <details style="margin-top:10px"><summary><b>Retained history</b></summary><button>Load</button></details></div></section>
</div>
{drawer(drawer_open)}'''
    (OUT/fname).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title} — task 016 mockup</title>
<link rel="stylesheet" href="mockup.css"><style>{B2CSS}</style></head>
<body>
{banner2(title, note)}
{body}
</body></html>
''')

STALE_NOTE = '* The stale link VIEW-D9 → VIEW-R2 and VIEW-R2 revision 2 are illustrative; the current model has no stale links.'

g, inc, out = nb_graph('VIEW-R2')
b2_page('b2-neighborhood.html', 'B2 — Graph-first with definition', STALE_NOTE, 'VIEW-R2', g, 'neighborhood', links2('VIEW-R2', inc, out), rev='2*')
b2_page('b2-findings-open.html', 'B2 — Findings drawer open', 'Drawer opens on links that need attention, from the freshness stream. Structural findings keep their own tab and observation (VIEW-D17). ' + STALE_NOTE,
        'VIEW-R2', g, 'neighborhood', links2('VIEW-R2', inc, out), rev='2*', drawer_open=True)

# Large neighborhood: VIEW-R1 (18 incoming).
r1_def = None
R1_DEF = '<pre>' + E('# VIEW-R1 Explore and Review Systura Models\n\nRevision: 3\n\n(definition text …)') + '</pre>'
g, inc, out = nb_graph('VIEW-R1')
b2_page('b2-large-neighborhood.html', 'B2 — Large neighborhood, bundled (VIEW-R1, 18 incoming)',
        'Attention links stay individual; more than 6 other links of one kind collapse into one “+N kind” node. Select it to expand.',
        'VIEW-R1', g, 'neighborhood', links2('VIEW-R1', inc, out), def_text=R1_DEF)
g, inc, out = nb_graph('VIEW-R1', expanded=('refines',))
b2_page('b2-large-expanded.html', 'B2 — Large neighborhood, expanded',
        '“refines” bundle expanded: above 8 nodes on a side, compact two-column ID-only nodes (title on hover and focus).',
        'VIEW-R1', g, 'neighborhood', links2('VIEW-R1', inc, out), def_text=R1_DEF)

# Top level: refinement roots per entity.
refined_by = collections.defaultdict(list)
for e in SNAP['edges']:
    if e['kind'] == 'refines': refined_by[e['target']].append(e['source'])
def descendants(pid, seen=None):
    seen = seen if seen is not None else set()
    for c in refined_by[pid]:
        if c not in seen: seen.add(c); descendants(c, seen)
    return seen
roots = [n for n in SNAP['nodes'] if n['type'] == 'requirements' and n['lifecycle'] == 'active'
         and not any(e['source'] == n['id'] and e['kind'] == 'refines' for e in SNAP['edges'])]
by_entity = collections.defaultdict(list)
for n in roots:
    d = descendants(n['id']); scope = d | {n['id']}
    addr = [e for e in SNAP['edges'] if e['target'] in scope and e['kind'] in ('addresses', 'depends-on')]
    np_ = sum(1 for e in addr if edge_status(e) == 'nopin')
    by_entity[n['entity']].append((len(d), n, len({e['source'] for e in addr}), np_))
cards = ''
for ent in sorted(by_entity, key=lambda k: -len(by_entity[k])):
    items = sorted(by_entity[ent], key=lambda t: (-t[0], t[1]['id']))
    cards += f'<section><h3>{ent} · {len(items)} top-level</h3>' + ''.join(
        f'<a class="tlcard{" " if True else ""}" href="#" {"aria-current=true style=border-color:var(--accent)" if n["id"]=="VIEW-R1" else ""}><b>{n["id"]}</b>{E(n["title"])}'
        f'<span class="m">{dn} refining · {nd} decisions/links in scope{" · <span style=color:var(--nopin)>" + str(np_) + " no pin</span>" if np_ else ""}</span></a>'
        for dn, n, nd, np_ in items) + '</section>'
tl_html = f'<p class="count" style="margin:0 0 6px">Top level = active requirements that refine nothing. Sorted by number of refining requirements. Select a card to open its neighborhood.</p><div class="tl">{cards}</div>'
b2_page('b2-top-level.html', 'B2 — Top-level propositions', 'Top level = active requirement that refines nothing. Selecting a card selects it and switches to its neighborhood.',
        'VIEW-R1', tl_html, 'top', links2('VIEW-R1', *nb_graph('VIEW-R1')[1:]), center_tall=True,
        def_text=R1_DEF)

# Model map: deterministic cluster layout, no layout engine.
def model_map(selected, W=760):
    ents = sorted({n['entity'] for n in SNAP['nodes']}, key=lambda k: -sum(1 for n in SNAP['nodes'] if n['entity'] == k))
    depth = {}
    parent = {e['source']: e['target'] for e in SNAP['edges'] if e['kind'] == 'refines'}
    def dep(pid, k=0):
        return k if pid not in parent or k > 10 else dep(parent[pid], k + 1)
    pos, parts, boxes = {}, [], []
    cols = max(2, int(W // 440))
    cw, pw, ph, gx, gy = (W - 10 * (cols + 1)) / cols, 44, 13, 3, 4
    per_row = int((cw - 60) // (pw + gx))
    col_y = [10] * cols
    for i, ent in enumerate(ents):
        ci = col_y.index(min(col_y)); x0 = 10 + ci * (cw + 10); y = col_y[ci] + 16
        ns = [n for n in SNAP['nodes'] if n['entity'] == ent]
        groups = collections.OrderedDict()
        for n in sorted(ns, key=lambda n: n['id']):
            key = f'R depth {dep(n["id"])}' if n['type'] == 'requirements' else ('D' if n['type'] == 'decisions' else 'Q')
            groups.setdefault(key, []).append(n)
        order = sorted(groups, key=lambda k: (k[0] != 'R', k))
        y0 = y
        for key in order:
            label = {'D': 'decisions', 'Q': 'qualities'}.get(key, key.replace('R depth ', 'req L'))
            parts.append(f'<text class="rowlabel" x="{x0+4}" y="{y+9}">{label}</text>')
            for j, n in enumerate(groups[key]):
                px = x0 + 52 + (j % per_row) * (pw + gx); py = y + (j // per_row) * (ph + gy)
                pos[n['id']] = (px, py, n)
            y += (-(-len(groups[key]) // per_row)) * (ph + gy) + 3
        boxes.append(f'<rect class="cluster" x="{x0}" y="{y0-16}" width="{cw}" height="{y-y0+20}" rx="6"/><text class="clabel" x="{x0+6}" y="{y0-4}">{ent} · {len(ns)}</text>')
        col_y[ci] = y + 14
    H = max(col_y) + 4
    nbrs = {e['target'] for e in SNAP['edges'] if e['source'] == selected} | {e['source'] for e in SNAP['edges'] if e['target'] == selected}
    lines = []
    for e in SNAP['edges']:
        if e['source'] in pos and e['target'] in pos:
            a, b = pos[e['source']], pos[e['target']]
            hl = selected in (e['source'], e['target'])
            cls = f'e-{edge_status(e)}' if hl else 'faint'
            lines.append(f'<line class="{cls}" x1="{a[0]+pw/2}" y1="{a[1]+ph/2}" x2="{b[0]+pw/2}" y2="{b[1]+ph/2}"/>')
    hl_lines = [l for l in lines if 'faint' not in l]; faint = [l for l in lines if 'faint' in l]
    nodes = []
    for pid, (px, py, n) in pos.items():
        cls = ['mnode', {'decisions': 'dec', 'qualities': 'qual'}.get(n['type'], 'req')]
        if attention(pid)[1]: cls.append('nopin')
        if n['lifecycle'] == 'retired': cls.append('retired')
        if pid == selected: cls.append('sel')
        elif pid in nbrs: cls.append('nb')
        nodes.append(f'<a class="{" ".join(cls)}" href="#" aria-label="Open {pid}: {E(n["title"])}"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="3"/>'
                     f'<text x="{px+pw/2}" y="{py+9.5}" text-anchor="middle">{pid}</text><title>{pid}: {E(n["title"])}</title></a>')
    return (f'<div class="graph map"><svg viewBox="0 0 {W} {H}" role="group" aria-label="Model map: {len(pos)} propositions in {len(ents)} entities">'
            + ''.join(boxes) + ''.join(faint) + ''.join(nodes) + ''.join(hl_lines) + '</svg></div>')
mm = model_map('VIEW-R2')
MAP_INTRO = ('<p class="count" style="margin:0 0 4px">Clusters = entities. Rows = requirement refinement level, then decisions, then qualities. '
      'Faint lines = all links; coloured lines = links of the selected proposition; amber border = has links without a reviewed pin. '
      'Positions are deterministic (no layout engine).</p>')
mm = MAP_INTRO + mm
g, inc, out = nb_graph('VIEW-R2')
b2_page('b2-model-map.html', 'B2 — Whole-model map', 'Built from the existing graph read. Selecting a node selects it and stays in the map. ' + STALE_NOTE,
        'VIEW-R2', mm, 'map', links2('VIEW-R2', inc, out), center_tall=True, rev='2*')
mmw = MAP_INTRO + model_map('VIEW-R2', W=1360)
b2_page('b2-model-map-wide.html', 'B2 — Whole-model map, widened', 'Widen graph collapses the list and links panes to rails; definition stays below. ' + STALE_NOTE,
        'VIEW-R2', mmw, 'map', links2('VIEW-R2', inc, out), center_tall=True, rev='2*', wide=True)
write_index('''<h2>Round 2 — B2: graph-first with definition (selected)</h2>
<p><b>Round-2 answers:</b> B2 selected; graph area modes: neighborhood, top level, and model map (all in task 016);
large neighborhoods use attention-first order, kind bundles, and compact wrap; type toggles filter the list and the graph.</p>
<p>Feedback on round 1: graph-first preferred, but it needs a definition area; findings in a drawer, with clear marking of links that need attention;
interest in a whole-model map or a top-level view; ask for large-neighborhood options; type toggles in the list.</p>
<table>
<tr><th>Page</th><th>Shows</th></tr>
<tr><td><a href="b2-neighborhood.html">Neighborhood</a></td><td>List with type toggles | graph above definition | links (needs-attention first). Findings drawer closed: attention summary bar.</td></tr>
<tr><td><a href="b2-findings-open.html">Findings open</a></td><td>Drawer open on “Needs attention”: freshness-stream links that are stale or have no reviewed pin. Structural findings keep their own tab (VIEW-D17).</td></tr>
<tr><td><a href="b2-large-neighborhood.html">Large neighborhood, bundled</a></td><td>VIEW-R1 with 18 incoming links: attention links individual; 17 “refines” links in one “+17 refines” node.</td></tr>
<tr><td><a href="b2-large-expanded.html">Large neighborhood, expanded</a></td><td>Bundle expanded: compact two-column ID-only nodes, kind summary label.</td></tr>
<tr><td><a href="b2-top-level.html">Top level</a></td><td>Refinement roots per entity, with scope size and attention counts. Selecting a card switches to its neighborhood.</td></tr>
<tr><td><a href="b2-model-map.html">Model map</a></td><td>All 142 propositions, clustered by entity, deterministic positions, links of the selection highlighted.</td></tr>
<tr><td><a href="b2-model-map-wide.html">Model map, widened</a></td><td>“Widen graph” collapses the list and links panes to rails, so the map uses the full width.</td></tr>
</table>
<p>Link status marking uses line style and text, not colour only: <b>⚠ stale — review</b> (thick solid), <b>no reviewed pin</b> (dashed), fresh (thin solid), not reviewable (dotted).
The one stale link shown is illustrative; the current model has none. Data: <code>data/model-snapshot.json</code>.</p>''')
print('round 2 ok')
