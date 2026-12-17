"""Add CCEA spec references to the 3D lab cards and a 'best on a computer or tablet' note (Quiztoplasm home + front page). Idempotent."""
import re
SPEC={'food':'AS1 1.1.8 · Iodine, Benedict’s, glucose-specific and Biuret tests for carbohydrates and protein',
 'chrom':'AS1 1.1.9 · Run a paper chromatogram of amino acids and calculate Rf values',
 'micro':'AS1 1.4.7 · Stain cells, then use an eyepiece graticule and stage micrometer to measure cell length',
 'osmo':'AS1 1.5.4 · Water potential of potato by weighing, and solute potential of onion cells at incipient plasmolysis',
 'mito':'AS1 1.6.8 · Prepare and stain a root tip squash, then identify the stages of mitosis',
 'heart':'AS2 2.1.19 · Dissect a mammalian heart to find the chambers, valves and blood vessels'}
DEV='💻 Works best on a laptop, PC or tablet such as an iPad. Phones work too, but the bench is small and the bigger labs take longer to load.'
def cards(s,prefix,cls):
    for k,t in SPEC.items():
        s=re.sub(r'(<a href="%slabs/%s/">.*?</b>)(?!<small)'%(re.escape(prefix),k),lambda m:m.group(1)+'<small class="%s">%s</small>'%(cls,t),s,count=1,flags=re.S)
    return s
p='quiztoplasm/index.html';s=open(p).read()
s=cards(s,'','lab3d-spec')
if 'lab3d-dev' not in s:
    a='Each lab ends with exam questions.</p>';assert s.count(a)==1;s=s.replace(a,a+'<p class="lab3d-dev">'+DEV+'</p>')
    a='.lab3d-cards{display:grid;grid-template-columns:repeat(6,1fr);';assert s.count(a)==1;s=s.replace(a,'.lab3d-spec{display:block;padding:0 4px 4px;font-size:12px;font-weight:600;line-height:1.35;opacity:.78}.lab3d-dev{font-size:13px;opacity:.85;margin:8px 0 0}.lab3d-cards{display:grid;grid-template-columns:repeat(3,1fr);')
open(p,'w').write(s)
p='index.html';s=open(p).read()
s=cards(s,'/quiztoplasm/','lab3d-spec')
if 'lab3d-dev' not in s:
    a='answer exam-style questions at the end.</p>';assert s.count(a)==1,s.count(a);s=s.replace(a,a+'\n  <p class="lab3d-dev">'+DEV+'</p>')
    a='.lab3d-row{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}';assert s.count(a)==1;s=s.replace(a,'.lab3d-row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.lab3d-row .lab3d-spec{display:block;padding:0 11px 12px;margin-top:-6px;font-size:12.5px;line-height:1.4;color:var(--muted)}.labs3d .lab3d-dev{font-size:14px;color:var(--muted)}')
open(p,'w').write(s)
for p in ['quiztoplasm/index.html','index.html']:print(p,open(p).read().count('lab3d-spec">'))
