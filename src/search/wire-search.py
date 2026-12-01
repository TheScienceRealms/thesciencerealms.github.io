import json,shutil,os
R='/home/user/thesciencerealms.github.io/'
S=R+'src/search/'
BASE='''
.sx-wrap{position:relative;z-index:5;margin:4px 0 2px;scroll-margin:120px}
.sx-box{display:flex;align-items:center;gap:10px;border-radius:14px;padding:4px 14px 4px 16px;border:2px solid var(--sx-ac);background:var(--sx-bg);color:var(--sx-ac);box-shadow:0 10px 26px -16px rgba(0,0,0,.55);cursor:text}
.sx-box:focus-within{box-shadow:0 0 0 4px var(--sx-ring),0 10px 26px -16px rgba(0,0,0,.55)}
.sx-box svg{flex:none}.sx-box input{flex:1;min-width:0;border:0;outline:0;background:transparent;color:var(--sx-fg);font-family:inherit;font-size:17px;font-weight:600;line-height:1.2;padding:12px 0}
.sx-box input::placeholder{color:var(--sx-mut);font-weight:500;opacity:1}.sx-box input{color-scheme:var(--sx-cs,light)}
.sx-box kbd{font:600 12px ui-monospace,monospace;color:var(--sx-mut);border:1px solid var(--sx-line);border-radius:6px;padding:2px 7px}
.sx-vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.sx-res{margin-top:6px;background:var(--sx-bg);border:1.5px solid var(--sx-line);border-radius:14px;overflow:hidden;box-shadow:0 18px 40px -18px rgba(0,0,0,.55)}
.sx-res ul{list-style:none;margin:0;padding:0;max-height:430px;overflow:auto}
.sx-row{display:flex;gap:12px;align-items:center;padding:11px 16px;border-top:1px solid var(--sx-line);color:var(--sx-fg);cursor:pointer}.sx-row:first-child{border-top:0}
.sx-row.on,.sx-row:hover{background:var(--sx-on)}
.sx-t{flex:1;min-width:0;display:grid;gap:2px}.sx-t b{font-size:15.5px;line-height:1.3}.sx-t small{font-size:13px;color:var(--sx-mut);line-height:1.35}
.sx-t mark{background:var(--sx-mk);color:var(--sx-mkfg);border-radius:3px;padding:0 2px}
.sx-k{flex:none;font:700 11.5px ui-monospace,monospace;letter-spacing:.03em;border-radius:999px;padding:4px 10px;background:var(--sx-chip);color:var(--sx-chipfg);white-space:nowrap}
.sx-none{padding:14px 16px;color:var(--sx-mut)}
.sx-foot{padding:8px 16px;font-size:12.5px;color:var(--sx-mut);border-top:1px solid var(--sx-line)}.sx-foot:empty{display:none}
.sx-fab{position:fixed;right:18px;bottom:18px;z-index:60;width:54px;height:54px;border-radius:50%;border:2px solid var(--sx-ac);background:var(--sx-bg);color:var(--sx-ac);display:grid;place-content:center;box-shadow:0 10px 24px -8px rgba(0,0,0,.55);cursor:pointer;opacity:0;transform:translateY(12px) scale(.9);pointer-events:none;transition:opacity .2s,transform .2s}
.sx-fab.show{opacity:1;transform:none;pointer-events:auto}
@media (max-width:560px){.sx-row{padding:10px 12px;gap:8px}.sx-k{font-size:10.5px;padding:3px 8px}.sx-box kbd{display:none}.sx-fab{right:14px;bottom:76px}}
@media (prefers-reduced-motion:reduce){.sx-fab{transition:none}}
'''
THEME={
 'quiztoplasm':':root{--sx-bg:#132a1b;--sx-fg:#eaf5ec;--sx-mut:#a7c4ad;--sx-ac:#6cc070;--sx-line:rgba(108,192,112,.28);--sx-on:#1d3d27;--sx-ring:rgba(108,192,112,.35);--sx-mk:#e3b33b;--sx-mkfg:#1c291e;--sx-chip:#24492f;--sx-chipfg:#9fe0a3;--sx-cs:dark}',
 'chemquest':':root{--sx-bg:#ffffff;--sx-fg:#0f2742;--sx-mut:#5b6b7d;--sx-ac:#0b6aa2;--sx-line:#dbe7f1;--sx-on:#e0f2fe;--sx-ring:rgba(11,106,162,.25);--sx-mk:#fde68a;--sx-mkfg:#0f2742;--sx-chip:#e0f2fe;--sx-chipfg:#0b6aa2}',
 'psycheverse':':root{--sx-bg:#f5f0ff;--sx-fg:#2a1650;--sx-mut:#6b5a8e;--sx-ac:#6d28d9;--sx-line:#e2d6fb;--sx-on:#ebe2ff;--sx-ring:rgba(109,40,217,.25);--sx-mk:#fde68a;--sx-mkfg:#2a1650;--sx-chip:#e4d9fd;--sx-chipfg:#5b21b6}'}
CFG={
 'quiztoplasm':dict(name="Quiztoplasm",ph="Search Quiztoplasm: topics, labs, games, essays…",eg="osmosis or enzymes",after='#hub section.game[aria-labelledby="g-w2"]',hub="hub"),
 'chemquest':dict(name="ChemQuest",ph="Search ChemQuest: topics, practicals, quizzes…",eg="titration or alkenes",after="#hub .worlds",hub="hub"),
 'psycheverse':dict(name="The Psycheverse",ph="Search The Psycheverse: approaches, studies, debates…",eg="Milgram or sampling",after="#hub .worlds",hub="hub")}
js=open(S+'search.js',encoding='utf-8').read()
for r in CFG:
    F=R+r+'/index.html';s=open(F,encoding='utf-8').read()
    shutil.copy(F,'/tmp/claude-0/-home-user-thesciencerealms-github-io/22117770-6d9a-5f64-adda-5a0ecca8ce37/scratchpad/eh/'+r+'-before-search.html')
    assert 'SX_CFG' not in s
    cfg=dict(CFG[r]);cfg['idx']=json.load(open(S+'index-'+r+'.json',encoding='utf-8'))
    block='<script>\nwindow.SX_CFG='+json.dumps(cfg,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';\n'+js+'</script>\n'
    i=s.rfind('</body>')
    s=(s[:i]+block+s[i:]) if i>0 else s.rstrip()+'\n'+block
    s=s.replace('</style>',BASE+THEME[r]+'\n</style>',1)
    open(F,'w',encoding='utf-8').write(s)
print('ok')
