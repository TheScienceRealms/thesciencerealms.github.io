"""Refresh the embedded search index in each realm after running crawl-index.js and build-index.js."""
import json
R='/home/user/thesciencerealms.github.io/'
S=R+'src/search/'
exec(open(S+'wire-search.py',encoding='utf-8').read().split("js=open(")[0])  # loads CFG
for r in CFG:
    F=R+r+'/index.html';s=open(F,encoding='utf-8').read()
    a=s.index('window.SX_CFG=');b=s.index(';\n\n/* ================= SITE SEARCH',a)
    cfg=dict(CFG[r]);cfg['idx']=json.load(open(S+'index-'+r+'.json',encoding='utf-8'))
    import os
    if os.path.exists(S+'extra-'+r+'.json'):
        ex=json.load(open(S+'extra-'+r+'.json',encoding='utf-8'));hs={e['h'] for e in ex};cfg['idx']=[e for e in cfg['idx'] if e['h'] not in hs]+ex
    s=s[:a]+'window.SX_CFG='+json.dumps(cfg,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+s[b:]
    open(F,'w',encoding='utf-8').write(s);print(r,len(cfg['idx']))
