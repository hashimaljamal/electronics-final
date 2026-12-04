import re, json, base64, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from questions import Q
from content import LESSONS, SUMMARY, CHEAT, EQ
B = os.path.dirname(os.path.abspath(__file__)) + '/'
IMG = {}
for f in sorted(os.listdir(B + 'img')):
    k, ext = os.path.splitext(f)
    mime = 'image/png' if ext == '.png' else 'image/jpeg'
    IMG[k] = f'data:{mime};base64,' + base64.b64encode(open(B + 'img/' + f, 'rb').read()).decode()

def figs(html):
    html = re.sub(r'\{\{fig:(\w+)\|([^}]*)\}\}', lambda m: f'<figure class="ph" data-f="{m[1]}"><figcaption>{m[2]}</figcaption></figure>', html)
    html = re.sub(r'<img class="eqi" src="\{\{src:(\w+)\}\}"[^>]*>', lambda m: f'<figure class="ph eqf" data-f="{m[1]}"></figure>', html)
    html = re.sub(r'\[\[(\w+)\|([^\]]*)\]\]', lambda m: f'<a href="#" class="ql" data-q="{m[1]}">{m[2]}</a>', html)
    return html

keys = {q['k'] for q in Q}
for m in re.findall(r'\[\[(\w+)\|', LESSONS): assert m in keys, m
for q in Q:
    for i in q['img']:
        if i not in IMG: print('note: no original image for', i)
used = {i for q in Q for i in q['img']} | set(re.findall(r'\{\{(?:fig|src):(\w+)', LESSONS + EQ))
IMG = {k: v for k, v in IMG.items() if k in used}

css = open(B + 'style.css').read()
extra = '''<style>
figure.ph{margin:10px 0;padding:8px;background:var(--card);border:1px solid var(--line);border-radius:10px}
figure.ph svg.dg{display:block;width:100%;height:auto;margin:0 auto;padding:4px}
figure.ph img.orig{display:none;width:100%;height:auto;max-width:640px;margin:0 auto;background:#fff;border-radius:6px}
body.orig figure.ph svg.dg{display:none}body.orig figure.ph.noorig svg.dg{display:block}body.orig figure.ph img.orig,figure.ph.only img.orig{display:block}
figure.ph figcaption{font-size:13px;color:var(--mut);margin-top:6px;text-align:center}
.ls .tx figure.ph{display:inline-block;vertical-align:top;width:calc(50% - 8px);margin-right:8px}
@media(max-width:760px){.ls .tx figure.ph{width:100%;margin-right:0}}
.qd figure.ph{margin:0 0 10px}
.eqb figure.eqf{margin:6px 0;padding:4px}
figure.ph{position:relative}
.ftg{position:absolute;top:6px;right:6px;z-index:2;font:600 11.5px system-ui;padding:4px 10px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--mut);cursor:pointer;opacity:.9}
.ftg:hover,.ftg:focus-visible{color:var(--acc);border-color:var(--acc);opacity:1}
body.orig .ftg{color:var(--acc);border-color:var(--acc)}
.fst{position:absolute;top:6px;left:8px;z-index:2;font:700 11.5px system-ui;color:var(--org);background:color-mix(in srgb,var(--org) 12%,var(--card));border-radius:999px;padding:3px 9px}
body.orig .fst{display:none}
.dg [data-s].dm{opacity:.22}
.dg g.nw .f{fill:var(--org)!important}
.dg g.nw text{font-weight:700}
.qd figure.ph{transition:opacity .2s}.qd figure.fdim{opacity:.4}
.qb.noimg{grid-template-columns:1fr}
.qtext table{margin:10px 0}
.chips .c3{background:transparent;border:1px dashed var(--line);color:var(--mut)}
.pq{margin-top:12px}.pq a.ql{display:inline-block;margin:3px 6px 3px 0;padding:3px 10px;border:1px solid var(--acc);border-radius:999px;color:var(--acc);text-decoration:none;font-size:14px}
.pq a.ql:hover{background:var(--acc);color:var(--on)}
.res{border:2px solid var(--acc);border-radius:12px;padding:6px 16px;margin:12px 0}
.cs section.nos{background:color-mix(in srgb,#d97706 10%,var(--card));border-color:color-mix(in srgb,#d97706 50%,transparent)}
.cs section.nos h3{color:#b45309}
:root[data-theme=dark] .cs section.nos h3{color:#fbbf24}
.qno{color:var(--mut,#8a8f98);font-weight:500;margin-right:.15em}
.eqs .eqr{font-size:15px}.eqp{margin:12px 0 4px;font-size:14px}h4.eqt{font:600 17px system-ui;text-transform:none;letter-spacing:0;color:var(--ink);margin:4px 0 8px}
.eqinv figure{margin:8px 0 0}
.eqb figure.eqf svg.dg{max-width:300px!important}.eqb figure.eqf svg.dg text{font-size:12px}.eqb figure.eqf img.orig{max-width:300px}
ul.chk{list-style:none;padding-left:0}ul.chk li:before{content:"☐ ";color:var(--acc)}
</style>'''
kcss = open(B + 'katex_css.html').read()
kjs = open(B + 'katex_js.html').read()
app = open(B + 'draw.js').read() + '\n' + open(B + 'app.js').read()

head = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0f766e"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="ELE241 Final"><meta name="description" content="ELE 241 final exam study guide: MOSFET amplifiers, CMOS logic and the CMOS inverter."><title>ELE 241 Final study guide</title>'''
body = f'''</head><body>
<div id="pg"></div><header><div class="hrow"><div class="ttl"><h1>Final: Amplifiers and CMOS</h1><span class="by">by Hashim AlJamal</span></div><nav class="tabs"><button data-t="t1">Lessons</button><button data-t="t2">Practice</button><button data-t="t3">Summary</button><button data-t="t4">Cheat sheet</button></nav><div class="offw" id="offw" hidden><button id="offb" aria-haspopup="true" aria-expanded="false" title="Use this guide without internet"><span>⤓</span><span class="tgl"> Save offline</span></button><div class="offm" id="offm" hidden><b>Use it without internet</b><button id="offdl"><span>⤓</span><span><strong>Download the file</strong><small>One HTML file. Open it in any browser, best on laptops.</small></span></button><button id="offin"><span>⊕</span><span><strong>Install as an app</strong><small id="offins">Adds it to your home screen or apps and works offline.</small></span></button><p class="offok" id="offok" hidden>✓ Ready offline on this device.</p></div></div><button id="tg" aria-label="Toggle light or dark mode"></button></div></header>\n<svg class="dg" width="0" height="0" style="position:absolute"><defs><marker id="ar" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L7 3.5L0 7z" class="f"/></marker></defs></svg>
<main><div id="t1" class="tab" hidden>{figs(LESSONS)}</div>
<div id="t2" class="tab">
<div class="qnav"><details class="qfil" id="qfil"><summary><span class="qft">Filters</span><span id="qsum"></span><span class="qfb" title="Questions marked Got it"><i id="qfp"></i></span><span class="qfn" id="qfn" title="Questions marked Got it"></span></summary><div class="qbar" id="qbar"></div></details><div class="seg" id="qmode" role="group" aria-label="Mode"><button data-m="p">Practice</button><button data-m="s">Solution</button></div><select id="qsel" aria-label="Choose a question"></select><div class="qarr"><button id="qshuf" aria-pressed="false" aria-label="Shuffle questions" title="Shuffle: random order">⤨</button><button id="qprev" aria-label="Previous question">‹</button><span id="qcnt"></span><button id="qnext" aria-label="Next question">›</button></div></div>
<article id="qv" class="qv"></article></div>
<div id="t3" class="tab" hidden>{figs(SUMMARY)}</div>
<div id="t4" class="tab" hidden>{figs(CHEAT)}</div>
</main>
<footer>Sources: lecture recordings 18–24, Lecture 8 and 9 slides, HW5, ADS Assignment 4 and the previous final. Practice tab: ← → step through the working (the figure highlights each step), Shift + ← → change question, E opens the equation sheet. The ◨ Original button on any figure shows the source images.</footer>
<button id="eqtab" aria-controls="eq" aria-expanded="false" title="Equation sheet (E)"><span class="es">Σ</span><span class="et">Equations</span></button>
<aside id="eq" aria-label="Equation sheet" aria-hidden="true"><div class="eqh"><div><b>Electronics I (ELE 241) Final Exam Equations</b><span>Given in the final<span class="eqk"> · press E to toggle</span></span></div><button class="eqx" aria-label="Close equation sheet">×</button></div><div class="eqb">{figs(EQ)}</div></aside>
'''
data = '<script>const QS=' + json.dumps(sorted(Q,key=lambda q:q['part']), ensure_ascii=False) + ';const IMG=' + json.dumps(IMG) + ';</script>'
html = head + css + extra + kcss + body + kjs + data + '<script>' + app + '</script></body></html>'

open(B + '../index.html', 'w').write(html)
print(len(html), len(Q), 'questions', len(IMG), 'images')
