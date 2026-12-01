import shutil
R='/home/user/thesciencerealms.github.io/'
S=R+'src/hall/'
BK='/tmp/claude-0/-home-user-thesciencerealms-github-io/22117770-6d9a-5f64-adda-5a0ecca8ce37/scratchpad/eh/'
rd=lambda f:open(S+f,encoding='utf-8').read()
CSS='''
.hl-intro p{margin:0;line-height:1.55}.hl-h{margin:0;font-size:20px}.hl-u{margin:6px 0 0;font-size:16px}.hl-note{margin:0;font-size:14px;color:var(--muted);line-height:1.5}
.hl-dh{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.hl-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}
.hl-card{background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:12px 14px;display:grid;gap:8px;align-content:start}
.hl-top{display:flex;justify-content:space-between;gap:8px;align-items:center;flex-wrap:wrap}
.hl-tag{font:700 12px var(--mono);background:var(--hl-soft);color:var(--hl-ac);border-radius:999px;padding:3px 10px}.hl-mk{font:700 12px var(--mono);color:var(--muted)}
.hl-q{margin:0;line-height:1.45;font-weight:600}.hl-m{font:700 12px var(--mono);color:var(--hl-ac);white-space:nowrap}.hl-sm{margin:0;font-size:13px;color:var(--muted);line-height:1.45}
.hl-btns{display:flex;flex-wrap:wrap;gap:6px}.hl-b{display:inline-flex;gap:5px;align-items:center;font-size:13px;font-weight:700;text-decoration:none;color:var(--hl-ac);border:1.5px solid var(--line);border-radius:999px;padding:5px 11px;background:#fff}
.hl-b.p{background:var(--hl-ac);color:#fff;border-color:var(--hl-ac)}.hl-b:hover{border-color:var(--hl-ac)}.hl-st{color:#c9960c;letter-spacing:-1px}
.hl-qbox .hl-q{font-size:17px}.hl-tabs{display:flex;gap:6px;flex-wrap:wrap}
.hl-tab{text-decoration:none;font-weight:700;font-size:14px;border-radius:10px;padding:8px 13px;background:var(--panel);color:var(--hl-ac);border:1.5px solid transparent}.hl-tab.on{background:var(--hl-ac);color:#fff}
.hl-ph{margin:4px 0 0;font-size:17px}.hl-pts{margin:0;padding-left:24px;display:grid;gap:5px;line-height:1.45}.hl-pts li::marker{font-weight:700;color:var(--hl-ac)}
.hl-no{list-style:none;padding:0;margin:0;display:grid;gap:6px}.hl-no li{display:grid;gap:2px;border-left:4px solid #b3261e;background:#fbe4e2;color:#3b0d0a;padding:5px 10px;border-radius:0 8px 8px 0}.hl-no s{color:#b3261e}.hl-no span{font-size:14px}
.hl-go .primary{text-decoration:none}
.hl-hud{display:flex;justify-content:space-between;font:700 13px var(--mono);color:var(--muted)}.hl-prog{height:8px;border-radius:6px;background:var(--line);overflow:hidden}.hl-prog i{display:block;height:100%;background:var(--hl-ac);transition:width .3s}
.hl-stmt{font-size:20px;font-weight:700;line-height:1.4;text-align:center;margin:16px auto 4px;max-width:640px}.hl-tfb{justify-content:center}
.hl-tf{min-width:140px;font:800 17px var(--body);border-radius:12px;padding:12px 18px;border:2px solid var(--line);background:#fff;color:var(--ink,#111);cursor:pointer}
.hl-tf.right{background:#e1f2e6;border-color:#1f7a4d}.hl-tf.wrong{background:#fbe4e2;border-color:#b3261e}
.hl-bank{display:flex;flex-wrap:wrap;gap:8px;padding:12px;border:2px dashed var(--line);border-radius:12px;min-height:52px;background:#fff;position:sticky;top:6px;z-index:2}
.hl-chip{font:700 15px var(--body);border:2px solid var(--hl-ac);background:#fff;color:var(--hl-ac);border-radius:999px;padding:6px 13px;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none}.hl-chip.sel{background:var(--hl-ac);color:#fff}
.hl-gaps{display:grid;gap:10px;padding-left:22px;margin:0;line-height:1.9}
.hl-gap{display:inline-block;min-width:110px;min-height:30px;vertical-align:middle;border:2px dashed var(--muted);border-radius:8px;background:#fff;color:var(--ink,#111);font:800 15px var(--body);padding:0 10px;margin:0 3px;cursor:pointer;touch-action:none}
.hl-gap.full{border-style:solid;border-color:var(--hl-ac);background:var(--hl-soft)}.hl-gap.over{border-color:#1f7a4d;background:#e1f2e6}.hl-gap.ok{border-color:#1f7a4d;background:#e1f2e6}.hl-gap.bad{border-color:#b3261e;background:#fbe4e2}
.hl-fix{font-style:normal;font-weight:700;color:#1f7a4d}
.hl-ghost{position:fixed;z-index:9999;pointer-events:none;transform:translate(-50%,-60%);font-weight:800;background:var(--hl-ac);color:#fff;border-radius:999px;padding:6px 14px;box-shadow:0 8px 20px -6px rgba(0,0,0,.5)}
.hl-list{display:grid;gap:6px}.hl-row{display:flex;gap:10px;align-items:flex-start;text-align:left;font:inherit;color:var(--ink,#111);background:#fff;border:1.5px solid var(--line);border-radius:10px;padding:9px 12px;cursor:pointer;line-height:1.4}
.hl-row small{display:block;font-size:13px;margin-top:3px;font-weight:700}.hl-row.on{border-color:var(--hl-ac)}
.hl-cb{flex:none;width:22px;height:22px;border:2px solid var(--muted);border-radius:6px;display:grid;place-content:center;font-weight:900}.hl-row.on .hl-cb{background:var(--hl-ac);border-color:var(--hl-ac);color:#fff}
.hl-row.ok{background:#e1f2e6;border-color:#1f7a4d}.hl-row.ok small{color:#1f7a4d}.hl-row.bad{background:#fbe4e2;border-color:#b3261e}.hl-row.bad small{color:#b3261e}
.hl-row.miss{border-style:dashed;border-color:#c9960c}.hl-row.miss small{color:#8a6500}.hl-row.skip{opacity:.75}.hl-row.skip small{color:#1f7a4d}.hl-row[disabled]{cursor:default}
.hl-score{display:flex;gap:18px;align-items:center;flex-wrap:wrap}.hl-score>div{display:grid;gap:4px}.hl-score p{margin:0;font-weight:700;font-size:17px;max-width:420px}
.hl-home .tqhome-ic{background:var(--hl-soft)}
@media (max-width:560px){.hl-grid{grid-template-columns:1fr}.hl-stmt{font-size:18px}.hl-tf{min-width:0;flex:1}}
'''
def wire(realm,data,anchor,route_old,route_new,extra,theme,home):
    F=R+realm+'/index.html';s=open(F,encoding='utf-8').read();shutil.copy(F,BK+realm+'-before-hall.html')
    assert 'const Hall=' not in s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(realm,a[:60],s.count(a));s=s.replace(a,b)
    rep(anchor,data+rd('hall.js')+extra+anchor)
    if route_old:rep(route_old,route_new)
    rep(home[0],home[1]+home[0])
    s=s.replace('</style>',CSS+theme+'\n</style>',1)
    open(F,'w',encoding='utf-8').write(s)
# ---- ChemQuest
chem_extra='''
const _rrHall=realmRoute;realmRoute=function(h,show){if(_rrHall(h,show))return true;if(Hall.ok(h)){show(false);Hall.route(h);return true}return false};
const _raHall=realmActs;realmActs=function(code){let s=_raHall(code);const L=HALL_ITEMS.filter(e=>e.topic.startsWith(code+" "));return s+L.map(e=>`<a class="act" href="#sixmark/${e.id}"><span>6-marker: ${e.kind==="pp"?e.unit+" "+e.ser:"practice"}<small>${esc((e.parts[0].ask).slice(0,70))}…</small></span><span class="sc">Six-Mark Lab</span></a>`).join("")};
'''
chem_home=('      <section class="tqhome" aria-labelledby="tqhome-h">','''      <section class="tqhome hl-home" aria-labelledby="hlhome-h">
        <div class="tqhome-ic" aria-hidden="true">🧪</div>
        <div><div class="kk2">Quality of written communication</div><h2 id="hlhome-h">Six-Mark Lab</h2>
          <p>Every CCEA 6-mark question from 2022–2026 and the specimen papers, plus practice 6-markers on the practicals and topics that come up. Learn the mark scheme points with true or false, drag the key words, and an examiner game.</p></div>
        <div class="tqhome-b"><a class="tq-btn" href="#sixmark" style="justify-content:center">Open the Six-Mark Lab →</a></div>
      </section>

''')
wire('chemquest',rd('chem-sixmark.js'),'\n/* ================= THE BONDING WORKSHOP (1.3) and THE FORCE FIELD (1.4) ================= */',None,None,chem_extra,
     ':root{--hl-ac:#0b4f7a;--hl-soft:#e0f2fe}\n.tqhome.hl-home{background:#e3f4ff;border-color:#8ec9ee}.tqhome.hl-home .tqhome-ic{background:#fff3bf}',chem_home)
# ---- Psycheverse
psy_home=('      <section class="tqhome" aria-labelledby="tqhome-h">','''      <section class="tqhome hl-home" aria-labelledby="hlhome-h">
        <div class="tqhome-ic" aria-hidden="true">⚖️</div>
        <div><div class="kk2">Unit 2 Section A · 20 marks</div><h2 id="hlhome-h">The Debate Chamber</h2>
          <p>All five contemporary debates with every WJEC debate question since 2016. Learn the AO1 evidence and AO3 evaluation with true or false, drag the key words, and an examiner game that marks your answer.</p></div>
        <div class="tqhome-b"><a class="tq-btn" href="#chamber" style="justify-content:center">Enter the Debate Chamber →</a></div>
      </section>

''')
wire('psycheverse',rd('psych-debates.js')+rd('psych-build.js'),'\nfunction route(){\n  G=null;const h=location.hash.slice(1);let m,ok=true;',
     '  else if((m=h.match(/^essay-(\\w+)$/))&&DEBATES.some(d=>d.id===m[1])){show(false);renderEssay(m[1])}',
     '  else if((m=h.match(/^essay-(\\w+)$/))&&DEBATES.some(d=>d.id===m[1])){show(false);renderEssay(m[1])}\n  else if(Hall.ok(h)){show(false);Hall.route(h)}','',
     ':root{--hl-ac:#5b21b6;--hl-soft:#ede9fe}\n.tqhome.hl-home{background:#f8ecff;border-color:#dcb6f2}.tqhome.hl-home .tqhome-ic{background:#ffd9ec}',psy_home)
print('ok')
