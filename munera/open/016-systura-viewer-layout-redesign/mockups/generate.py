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
INOUT = {'VIEW-R1':(19,0),'VIEW-R2':(3,1),'VIEW-R9':(3,1),'VIEW-R11':(4,1),'VIEW-D18':(0,3)}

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
    <div class="body">{graph(420, 240)}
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
      <div class="body" style="border-left:1px solid var(--line)">{graph(460, 200)}<div style="margin-top:6px">{reltable()}</div></div></div></section>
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
(OUT/'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Task 016 layout mockups</title>
<link rel="stylesheet" href="mockup.css"><style>body{{overflow:auto;height:auto;display:block;padding:16px 24px;max-width:1100px}} td,th{{vertical-align:top;padding:4px 8px;border-top:1px solid var(--line);text-align:left}} table{{border-collapse:collapse}}</style></head><body>
<h1 style="font-size:18px">Task 016 — Systura viewer layout mockups</h1>
<p>Static HTML. Same data in each (VIEW-R2 selected, entity filter <i>systura-viewer</i>). No behaviour, no product code. Open at ≥1280&nbsp;px width.</p>
<ul>{CUR}</ul>
<table>
<tr><th>Option</th><th>Shape</th><th>Strong for</th><th>Costs / risks</th></tr>
<tr><td><a href="a-workbench.html">A — Workbench</a></td><td>Global bars; list | definition | links+graph; findings bottom drawer</td><td>Everything visible at once; small change from current two columns; links next to text</td><td>Three panes need ≥1280&nbsp;px; drawer competes for height</td></tr>
<tr><td><a href="b-graph-first.html">B — Graph-first</a></td><td>Global bars; list | big graph + detail tabs | findings panel</td><td>Navigation by graph; overview intent (VIEW-R2) strongest</td><td>Definition hidden behind a tab; graph quality matters more; VIEW-D18 must change most</td></tr>
<tr><td><a href="c-document-margins.html">C — Document + margins</a></td><td>Explore/Findings top-level views; list drawer | incoming | definition | outgoing</td><td>Reading and following links; direction is spatial (in left, out right); titles natural</td><td>Many links (VIEW-R1 has 19 incoming) make a long margin; findings not visible while exploring</td></tr>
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
