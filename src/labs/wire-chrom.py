"""Add the chromatography lab to Quiztoplasm (home cards, 1.1 topic card), the front page, search and the sitemap (idempotent)."""
import json
def edit(p,pairs):
    s=open(p).read()
    for a,b,guard in pairs:
        if guard in s:continue
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
card='<a href="labs/chrom/"><img src="labs/img/chrom.jpg" alt="Chromatogram with purple amino acid spots next to a ruler" width="240" height="150" loading="lazy"><b>📏 Chromatography</b></a>'
edit('quiztoplasm/index.html',[
 ('const LAB3D={m:[["food","Biochemical tests"]],','const LAB3D={m:[["food","Biochemical tests"],["chrom","Paper chromatography of amino acids"]],','["chrom","Paper'),
 ('<div class="lab3d-cards"><a href="labs/food/"><img src="labs/img/food.jpg" alt="Gloved hand dripping iodine into a test tube" width="240" height="150" loading="lazy"><b>🧪 Biochemical tests</b></a>','<div class="lab3d-cards"><a href="labs/food/"><img src="labs/img/food.jpg" alt="Gloved hand dripping iodine into a test tube" width="240" height="150" loading="lazy"><b>🧪 Biochemical tests</b></a>'+card,'labs/chrom/"><img'),
 ('.lab3d-cards{display:grid;grid-template-columns:repeat(5,1fr);','.lab3d-cards{display:grid;grid-template-columns:repeat(6,1fr);','repeat(6,1fr)'),
 ('drip the reagents into test tubes, focus','drip the reagents into test tubes, run a paper chromatogram of amino acids, focus','paper chromatogram of amino acids')])
fcard='<a href="/quiztoplasm/labs/chrom/"><img src="/quiztoplasm/labs/img/chrom.jpg" alt="Chromatogram with purple amino acid spots next to a ruler" width="320" height="200" loading="lazy"><b>📏 Chromatography</b></a>'
edit('index.html',[('<a href="/quiztoplasm/labs/micro/">',fcard+'\n   <a href="/quiztoplasm/labs/micro/">','/quiztoplasm/labs/chrom/'),
 ('.lab3d-row{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}','.lab3d-row{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}','repeat(6,1fr);gap:12px')])
x=json.load(open('src/search/extra-quiztoplasm.json'))
if not any(e['h']=='labs/chrom/' for e in x):
    x.insert(1,{"h":"labs/chrom/","t":"3D lab: Paper chromatography","k":"3D lab","s":"Biological molecules · Practical 2","w":"3d practical lab paper chromatography amino acids origin line pencil capillary tube spot solvent front ninhydrin fume cupboard drying oven rf value calculate identify glycine leucine lysine"})
    json.dump(x,open('src/search/extra-quiztoplasm.json','w'),ensure_ascii=False,indent=0)
m='sitemap.xml';t=open(m).read()
if 'labs/chrom' not in t:t=t.replace('</urlset>','  <url><loc>https://thesciencerealms.github.io/quiztoplasm/labs/chrom/</loc><lastmod>2026-12-17</lastmod></url>\n</urlset>')
open(m,'w').write(t);print('ok')
