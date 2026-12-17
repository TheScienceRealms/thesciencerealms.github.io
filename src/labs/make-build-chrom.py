V=[('bench','v-lab-bench'),('glove','m-disposable-nitrile-glove'),('gogM','m-lab-safety-goggles'),('hood','v-fume-hood'),('fridge','v-lab-fridge'),('eyeW','v-eyewash-station'),('coatM','m-white-lab-coat'),('dHeart','anatomical-human-heart'),('dSalt','salt-crystal-lattice-model'),('dDna','dna-double-helix-model'),('dGlu','glucose-molecule-model'),('dSkel','hanging-classroom-skeleton'),
('micro','v-microscope'),('drop','s-amber-dropper'),('pencil','s-pencil'),('spray','s-mist-sprayer'),('oven','m-lab-oven'),('rackM','v-test-tube-rack'),('calc','s-calculator'),('cabM','s-lab-cabinet'),('wcupM','s-wall-cupboard'),('gcabM','s-glass-cabinet'),('wbWall','s-whiteboard-wall'),('wbMob','s-whiteboard-mobile'),('flam','v-flammables-cabinet'),('bsc','m-biosafety-cabinet'),('ext','s-fire-extinguisher'),('isl','s-island-bench'),('bset','v-beaker-set'),('hps','v-hot-plate-stirrer'),('cent','m-benchtop-lab-centrifuge'),('abal','v-analytical-balance'),('stool','s-lab-stool'),('bun','v-bunsen-burner')]
vs=','.join(v for v,_ in V);fs=','.join("'%s'"%f for _,f in V)
open('chrom-render-line.txt','w').write(' "let %s;\\ntry{[%s]=await Promise.all([%s].map(load))}",render,flags=re.S)\n'%(vs,vs,fs))
open('chrom-models.txt','w').write('\n'.join(f for _,f in V))
s=open('build-mito.py').read()
def R(a,b):
    global s
    assert a in s,a[:70];s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
R("<title>Mitosis Lab</title>","<title>Chromatography Lab</title>")
L=s.split('\n');i=next(k for k,l in enumerate(L) if l.startswith("head=re.sub(r'<meta name=\"claude:search\""));L[i]="head=re.sub(r'<meta name=\"claude:search\" content=\"[^\"]*\">','<meta name=\"claude:search\" content=\"A playable 3D school lab for AS Biology paper chromatography of amino acids. Draw a pencil origin line, spot the samples, run the chromatogram, spray ninhydrin in the fume cupboard, heat it in the oven and calculate Rf values.\">',head)";s='\n'.join(L)
R("QUIZTOPLASM · 3D PRACTICAL 7 · CCEA 1.6.8</small><h1>Mitosis: root tip squash</h1>","QUIZTOPLASM · 3D PRACTICAL 2 · CCEA 1.1.9</small><h1>Paper chromatography: amino acids</h1>")
R("0 / 13 steps</span>","0 / 11 steps</span>")
R("AS-style questions on mitosis.","AS-style questions on paper chromatography.")
a=s.index('class="credit">3D models:');b=s.index('</p>',a)
s=s[:a]+'class="credit">3D models: lab bench, fume hood, fridge, eye wash, skeleton, microscope, beaker set, Bunsen burner, centrifuge, flammables cabinet, hot plate stirrer, analytical balance, anatomical heart, DNA and glucose by vinish.dev (CC BY 4.0); biosafety cabinet, gloves, goggles and lab coat from mint.gg (CC0); drying oven by GokouFG, calculator by niilo.poutanen, pencil by FallenBranches, mist spray bottle by maqfab, amber bottle by 1catalogue, island bench by its_amdk, lab cabinet by tboiston, wall cupboard by ChelseaM, glass cabinet by nakedsingularity, whiteboards by Reflex_Entertainment and EwanLejkowski, lab stools by conndavis20, fire extinguisher by loichuet1 (all Sketchfab, CC BY 4.0). Tank, paper, capillary tubes, ruler and wall posters drawn in code.'+s[b:]
cut('data=r"""','"""\nrender=seg','data=r"""'+open('chrom-data.js').read())
L=s.split('\n');i=next(k for k,l in enumerate(L) if l.startswith('render=re.sub(r"let bench,glove'));L[i+1]=open('chrom-render-line.txt').read().rstrip('\n');s='\n'.join(L)
R("assert 's-beaker' in render","assert 's-pencil' in render")
R("render=render.replace(\"g.fillText('Food tests',40,80)\",\"g.fillText('Mitosis',40,80)\")","render=render.replace(\"g.fillText('Food tests',40,80)\",\"g.fillText('Chromatography',40,80)\")\nrender=render.replace('wbm.rotation.y=Math.PI/2;S.add(wbm)}','wbm.rotation.y=Math.PI/2}')\nrender=render.replace('wall(14,3.2,3.4,3,-Math.PI/2);','wall(14,3.2,3.4,3,-Math.PI/2);wall(14,3.2,.1,5.9,Math.PI);')\nassert 'wall(14,3.2,.1,5.9' in render")
R("assert 'Mitosis' in render","assert 'Chromatography' in render")
R("render.replace('const NMOD=16;','const NMOD=19;')","render.replace('const NMOD=16;','const NMOD=34;')")
P=open('posters.js').read()
cut('bench=r"""','"""\nsafety=seg','bench=r"""'+"const LIB={},LIBNAMES={};\n"+P+"\n"+open('chrom-bench.js').read())
R("place(gogG,.271,TOP,.262,-.4)","place(gogG,.231,TOP,.226,-.4)");R("tag('Goggles',.271,TOP+.07,.262,","tag('Goggles',.231,TOP+.07,.226,");R("assert '.271,TOP,.262' in safety","assert '.231,TOP,.226' in safety")
cut('ui=r"""','"""\ntail=seg','ui=r"""'+open('chrom-ui.js').read())
L=s.split('\n');i=next(k for k,l in enumerate(L) if l.startswith('tail=re.sub(r"window'));L[i]='tail=re.sub(r"window\\.LAB=\\{.*?\\};","window.LAB={look:(y,p)=>{yaw=y;pitch=p;frame()},act,st:()=>st,ui,PS,openPV,walkState:()=>({BASE,BYAW,P0,WALKP})};",tail,flags=re.S)';s='\n'.join(L)
R("assert 'stg:' in tail","assert 'openPV' in tail")
R("open(S+'/lab-mito/index.html','w').write(out)","open(S+'/lab-chrom/index.html','w').write(out)")
open('build-chrom.py','w').write(s);print('generated')
