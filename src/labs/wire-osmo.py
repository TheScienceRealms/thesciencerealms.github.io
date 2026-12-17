"""Add the water potential lab to the Quiztoplasm home page cards, the 1.5 topic card and the sitemap (idempotent)."""
p='quiztoplasm/index.html';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
if '"osmo"' not in s:
    R('const LAB3D={m:[["food","Biochemical tests"]],','const LAB3D={m:[["food","Biochemical tests"]],p:[["osmo","Water potential: potato and onion"]],')
if 'labs/osmo/' not in s.split('lab3d-cards')[1][:3000]:
    R('<a href="labs/heart/"><img src="labs/img/heart.jpg"','<a href="labs/osmo/"><img src="labs/img/osmo.jpg" alt="Gloved hand pushing a cork borer into a potato" width="240" height="150" loading="lazy"><b>🥔 Water potential</b></a><a href="labs/heart/"><img src="labs/img/heart.jpg"')
    R('.lab3d-cards{display:grid;grid-template-columns:repeat(3,1fr);','.lab3d-cards{display:grid;grid-template-columns:repeat(4,1fr);')
    R('@media(max-width:620px){.lab3d-cards{grid-template-columns:1fr}}','@media(max-width:900px){.lab3d-cards{grid-template-columns:repeat(2,1fr)}}@media(max-width:620px){.lab3d-cards{grid-template-columns:1fr}}')
    R('focus a microscope and calibrate the graticule, and dissect a heart with a scalpel.','focus a microscope and calibrate the graticule, find the water potential of potato, and dissect a heart with a scalpel.')
open(p,'w').write(s)
m='sitemap.xml';t=open(m).read()
if 'labs/osmo' not in t:t=t.replace('</urlset>','  <url><loc>https://thesciencerealms.github.io/quiztoplasm/labs/osmo/</loc><lastmod>2026-12-17</lastmod></url>\n</urlset>')
open(m,'w').write(t);print('ok')
