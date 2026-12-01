"""Refresh the embedded search index in each realm after running crawl-index.js and build-index.js."""
import json
R='/home/user/thesciencerealms.github.io/'
S=R+'src/search/'
exec(open(S+'wire-search.py',encoding='utf-8').read().split("js=open(")[0])  # loads CFG
for r in CFG:
    F=R+r+'/index.html';s=open(F,encoding='utf-8').read()
    a=s.index('window.SX_CFG=');b=s.index(';\n\n/* ================= SITE SEARCH',a)
    cfg=dict(CFG[r]);cfg['idx']=json.load(open(S+'index-'+r+'.json',encoding='utf-8'))
    s=s[:a]+'window.SX_CFG='+json.dumps(cfg,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+s[b:]
    open(F,'w',encoding='utf-8').write(s);print(r,len(cfg['idx']))
