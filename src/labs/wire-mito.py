"""Add the mitosis lab to the Quiztoplasm home page cards, the 1.6 topic card and the sitemap (idempotent)."""
p='quiztoplasm/index.html';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
if '"mito"' not in s:
    R('c:[["micro","Microscopy and calibration"]],','c:[["micro","Microscopy and calibration"]],d:[["mito","Mitosis: root tip squash"]],')
if 'labs/mito/' not in s.split('lab3d-cards')[1][:3000]:
    R('<a href="labs/heart/"><img src="labs/img/heart.jpg"','<a href="labs/mito/"><img src="labs/img/mito.jpg" alt="Onion root tip cells in mitosis under the microscope" width="240" height="150" loading="lazy"><b>🧅 Mitosis</b></a><a href="labs/heart/"><img src="labs/img/heart.jpg"')
    R('.lab3d-cards{display:grid;grid-template-columns:repeat(4,1fr);','.lab3d-cards{display:grid;grid-template-columns:repeat(5,1fr);')
    R('@media(max-width:900px){.lab3d-cards{grid-template-columns:repeat(2,1fr)}}','@media(max-width:1100px){.lab3d-cards{grid-template-columns:repeat(3,1fr)}}@media(max-width:900px){.lab3d-cards{grid-template-columns:repeat(2,1fr)}}')
    R('find the water potential of potato, and dissect','find the water potential of potato, squash a root tip to count cells in mitosis, and dissect')
open(p,'w').write(s)
m='sitemap.xml';t=open(m).read()
if 'labs/mito' not in t:t=t.replace('</urlset>','  <url><loc>https://thesciencerealms.github.io/quiztoplasm/labs/mito/</loc><lastmod>2026-12-17</lastmod></url>\n</urlset>')
open(m,'w').write(t);print('ok')
