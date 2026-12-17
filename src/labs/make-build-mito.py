s=open('build-osmo.py').read()
def R(a,b):
    global s
    assert s.count(a)>=1,a[:60];s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
def line(prefix,new,offset=0):
    global s
    L=s.split('\n');i=next(k for k,l in enumerate(L) if l.startswith(prefix));L[i+offset]=new;s='\n'.join(L)
R("<title>Water Potential Lab</title>","<title>Mitosis Lab</title>")
L=s.split('\n');i=next(k for k,l in enumerate(L) if l.startswith("head=re.sub(r'<meta name=\"claude:search\""));L[i]="head=re.sub(r'<meta name=\"claude:search\" content=\"[^\"]*\">','<meta name=\"claude:search\" content=\"A playable 3D school lab for AS Biology mitosis. Cut an onion root tip, warm it in hydrochloric acid, stain it with toluidine blue, squash it and look through a microscope at real photos to count dividing cells, work out the mitotic index and find prophase, metaphase, anaphase and telophase. A first-person root tip squash simulator with exam questions.\">',head)";s='\n'.join(L)
R("QUIZTOPLASM · 3D PRACTICAL 6 · CCEA 1.5.4</small><h1>Water potential: potato and onion</h1>","QUIZTOPLASM · 3D PRACTICAL 7 · CCEA 1.6.8</small><h1>Mitosis: root tip squash</h1>")
R("0 / 12 steps</span>","0 / 13 steps</span>")
R("AS-style questions on water potential.","AS-style questions on mitosis.")
a=s.index('<p class="credit">3D models:');b=s.index('</p>',a)
s=s[:a]+'<p class="credit">3D models: microscope, lab bench, fume hood, fridge, eye wash, skeleton, anatomical heart, DNA and glucose by vinish.dev (CC BY 4.0); onion by ScanWOW.com, beaker by itschemistry2, metal tray by silvershieldassets, amber dropper bottle by 1catalogue, scalpel by Judith Solomon, mounted needle recoloured from an awl by mnardia1996mor (all Sketchfab, CC BY 4.0); onion roots from Open 3D Models (CC BY 4.0); gloves, goggles, water bath, lab coat and salt lattice from mint.gg (CC0). Photos: root tip squash taken by Adrianna Kelly at school; prepared slide “Onion root mitosis” by staticd (Wikimedia Commons, CC BY-SA 3.0). Tile, slide, coverslip, filter paper and water drawn in code.'+s[b:]
R("⏱ 24 hours later…","⏱ 5 minutes later…")
cut('data=r"""','"""\nrender=seg','data=r"""'+open('mito-data.js').read())
line('render=re.sub(r"let bench,glove',open('mito-render-line.txt').read().rstrip('\n'),1)
R("assert 's-potato' in render","assert 's-beaker' in render")
a=s.index("\"['ψ = ψs + ψp'");b=s.index('40,470)")',a)+len('40,470)")')
s=s[:a]+"\"['Interphase → Prophase → Metaphase','→ Anaphase → Telophase','Mitotic index =','   cells in mitosis ÷ total cells'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Hot HCl: wear goggles!',40,470)\")"+s[b:]
R("g.fillText('Water potential',40,80)","g.fillText('Mitosis',40,80)")
R("assert 'Water potential' in render","assert 'Mitosis' in render")
R("render.replace('const NMOD=16;','const NMOD=23;')","render.replace('const NMOD=16;','const NMOD=19;')")
cut('bench=r"""','"""\nsafety=seg','bench=r"""'+open('mito-bench.js').read())
R("place(gogG,.172,TOP,.127,-.4)","place(gogG,.271,TOP,.262,-.4)");R("tag('Goggles',.172,TOP+.07,.127,","tag('Goggles',.271,TOP+.07,.262,");R("assert '.172,TOP,.127' in safety","assert '.271,TOP,.262' in safety")
cut('ui=r"""','"""\ntail=seg','ui=r"""'+open('mito-ui.js').read())
line('tail=re.sub(r"window',open('mito-lab-line.txt').read().rstrip('\n'))
line("assert 'gclick' in tail","assert 'stg:' in tail")
R("open(S+'/lab-osmo/index.html','w').write(out)","open(S+'/lab-mito/index.html','w').write(out)")
open('build-mito.py','w').write(s);print('generated')
