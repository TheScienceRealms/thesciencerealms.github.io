"""Turn a lab page built in the scratch/artifact layout into the live Quiztoplasm version.
Usage: python3 src/labs/golive.py <built index.html> <quiztoplasm/labs/NAME/index.html>"""
import re,sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
s=s.replace("fetch('mj/'","fetch('../models/'").replace("fetch('mjx/'","fetch('../models/'").replace('"./vendor/','"../vendor/')
s=s.replace('<meta name="robots" content="noindex,nofollow">\n','')
desc=re.search(r'<meta name="claude:search" content="([^"]*)">',s)
head=['<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">']
if desc: head.append('<meta name="description" content="%s">'%desc.group(1))
head.append('<script data-goatcounter="https://thesciencerealms.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>')
if not s.startswith('<!doctype html>'): s='<!doctype html>\n'+s
s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n'+'\n'.join(head),1)
s=s.replace('<small>QUIZTOPLASM','<a class="qback" href="../../">← Quiztoplasm</a><small>QUIZTOPLASM',1)
s=s.replace('.credit{','.qback{display:block;width:max-content;font-size:12px;font-weight:800;color:#9fd3ff;text-decoration:none;margin-bottom:4px}.qback:hover{text-decoration:underline}.credit{',1)
s=re.sub(r'(<p class="credit">.*?)</p>',r'\1<br>An educational project by Adrianna Kelly · 2026 · Independent project, not affiliated with CCEA or WJEC · Anonymous visit stats, no cookies</p>',s,count=1,flags=re.S)
for need in ['qback','goatcounter','Adrianna Kelly']: assert need in s,need
open(dst,'w').write(s);print(dst,len(s))
