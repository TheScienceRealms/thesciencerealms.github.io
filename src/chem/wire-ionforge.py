import shutil
R='/home/user/thesciencerealms.github.io/'
F=R+'chemquest/index.html'
shutil.copy(F,'/tmp/claude-0/-home-user-thesciencerealms-github-io/22117770-6d9a-5f64-adda-5a0ecca8ce37/scratchpad/eh/chemquest-before-ionforge.html')
s=open(F,encoding='utf-8').read();assert 'startIonF' not in s
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
anchor='const _rac2=realmAct;realmAct=function(a,k,t){const M={arch:archAct,road:roadAct,latt:lattAct,iso:isoAct,heist:heistAct};if(M[G.kind])return M[G.kind](a,k);return _rac2(a,k,t)};\n'
rep(anchor,anchor+open(R+'src/chem/ionforge.js',encoding='utf-8').read())
rep('["ionic", "Ionic Equation Builder", "as1", "1.1", "Formulae, equations and amounts of substance", 10],','["ionic", "Ionic Equation Builder", "as1", "1.1", "Formulae, equations and amounts of substance", 10], ["ionforge", "Ion Forge: molecular ions and formulae", "as1", "1.1", "Formulae, equations and amounts of substance", 8],')
css='''
.if-tab{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.if-col{display:grid;gap:6px;align-content:start}
.if-ch{font:800 14px var(--mono);text-align:center;background:var(--navy);color:#fff;border-radius:8px;padding:5px}
.if-ion{background:#fff;border:1.5px solid var(--line);border-radius:10px;padding:7px 10px;display:grid;gap:1px}.if-ion b{font-size:18px}.if-ion span{font-size:13px;color:var(--muted)}
.if-rules{display:grid;gap:6px;margin:12px 0;font-size:15px}.if-rules div{border-left:4px solid var(--cyan);background:#fff;padding:6px 12px;border-radius:0 8px 8px 0}
.if-big{font-size:26px}.if-opts .opt b{font-size:18px}
.if-pt{display:flex;gap:4px;margin:4px 0 10px}.if-pt span{flex:1;max-width:52px;text-align:center;font:700 13px var(--mono);border:1.5px solid var(--line);border-radius:6px;padding:6px 0;background:#fff;color:var(--muted)}.if-pt span.on{background:var(--cyan);border-color:var(--cyan);color:#fff}
.if-forge{display:grid;gap:14px;margin:6px 0 12px}.if-lab{margin:0 0 6px;font-weight:700}
.if-pick{font-family:var(--body);font-size:16px;padding:8px 14px}.if-pick.on{background:var(--navy);color:#fff}
.if-cnt{display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-size:20px}.if-cnt .cstep{display:inline-flex;gap:6px;align-items:center}.if-cnt .cstep b{min-width:22px;text-align:center}.if-cnt .csp{font-weight:800;margin-right:10px}
.if-bal{display:grid;gap:6px;margin-top:10px}.if-bal>div{display:flex;flex-wrap:wrap;gap:4px;align-items:center}.if-bal b{font:800 15px var(--mono);min-width:36px}
.if-bal i{font-style:normal;width:26px;height:26px;border-radius:50%;display:grid;place-content:center;font-weight:900;color:#fff}.if-bal i.p{background:#2563eb}.if-bal i.n{background:#dc2626}
.if-bal em{font-style:normal;font-weight:700;color:var(--bad,#b3261e)}.if-bal.ok em{color:var(--good,#1f7a4d)}
@media (max-width:620px){.if-tab{grid-template-columns:repeat(2,1fr)}}
'''
s=s.replace('</style>',css+'</style>',1)
open(F,'w',encoding='utf-8').write(s);print('ok')
