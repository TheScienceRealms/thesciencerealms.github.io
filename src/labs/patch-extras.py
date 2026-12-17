"""Add lab-extras (hide panels, calculator, overlay order) and the looser answer checks to built lab pages. Idempotent.
Usage: python3 src/labs/patch-extras.py file.html [file.html ...]"""
import sys,re,os
X=open(os.path.join(os.path.dirname(__file__),'lab-extras.html')).read()
FIX=[("Math.abs(a-80)>3){toast(a>83?","Math.abs(a-80)>6){toast(a>86?"),
 ("Math.abs(b-a*2.5)>1.5)","Math.abs(b-a*2.5)>Math.max(3,a*2.5*.03))"),
 ("Math.abs(y-y0)>40)","Math.abs(y-y0)>70)"),
 ("if(GX>=.27&&GX<=.35)","if(GX>=.24&&GX<=.38)"),
 ("toast(GX<.27?","toast(GX<.24?"),
 ("Math.abs(v-mi)<=.006)","(Math.abs(v-mi)<=.02||Math.abs(v-mi)/mi<=.1))"),
 ("else if(nd>n/3)toast(","else if(nd>n/2)toast(")]
for f in sys.argv[1:]:
    s=open(f).read();o=s
    for a,b in FIX:s=s.replace(a,b)
    s=re.sub(r'<!-- lab-extras:.*?<!-- /lab-extras -->\n?','',s,flags=re.S)
    s=s.replace('</body>',X+'</body>') if '</body>' in s else s+X
    open(f,'w').write(s);print(f,'changed' if s!=o else 'same')
