import re
S='/tmp/claude-0/s/271588687082/scratchpad'
src=open(S+'/lab-food/index.html').read()
L=src.split('\n')
def seg(a,b):
    i=next(k for k,l in enumerate(L) if l.startswith(a)); j=next(k for k,l in enumerate(L) if k>i and l.startswith(b)); return '\n'.join(L[i:j])
head='\n'.join(L[:next(k for k,l in enumerate(L) if l.startswith('// ---------- data'))])
head=head.replace('<title>Food Tests Lab</title>','<title>Chromatography Lab</title>')
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="A playable 3D school lab for AS Biology paper chromatography of amino acids. Draw a pencil origin line, spot the samples, run the chromatogram, spray ninhydrin in the fume cupboard, heat it in the oven and calculate Rf values.">',head)
head=head.replace('QUIZTOPLASM · 3D PRACTICAL 1 · CCEA 1.1.8</small><h1>Biochemical tests</h1>','QUIZTOPLASM · 3D PRACTICAL 2 · CCEA 1.1.9</small><h1>Paper chromatography: amino acids</h1>')
head=head.replace('<span class="chip" id="c-res">0 / 30 results</span>','<span class="chip" id="c-res">0 / 11 steps</span>')
head=head.replace('<button id="b-res">Results table</button><button id="b-id">Identify samples</button>','<button id="b-res">My results</button><button id="b-id">Exam questions</button>')
head=re.sub(r'<div class="ov" id="ov-res".*?</div></div>\n','<div class="ov" id="ov-res" hidden><div class="card"><h2>My results</h2><div id="rt"></div><p style="margin-top:12px"><button class="go" data-close>Back to the bench</button></p></div></div>\n<div class="ov" id="ov-g" hidden><div class="card"><h2>Plot your results</h2><p id="gtxt" style="margin:0 0 8px"></p><canvas id="gcv" width="680" height="430" style="width:100%;max-width:680px;touch-action:none;cursor:crosshair;background:#fff;border-radius:10px;display:block"></canvas><div id="gacts" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px"></div><div id="gtab"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p></div></div>\n',head,flags=re.S)
head=re.sub(r'<div class="ov" id="ov-id".*?</div></div>\n','<div class="ov" id="ov-id" hidden><div class="card"><h2>Exam questions</h2><p style="color:var(--muted);margin:0 0 6px">AS-style questions on paper chromatography. Choose an answer to see if you are right.</p><div id="exam"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p>\n<p class="credit">3D models: lab bench, fume hood, fridge, eye wash, skeleton, microscope, beaker set, Bunsen burner, centrifuge, flammables cabinet, hot plate stirrer, analytical balance, anatomical heart, DNA and glucose by vinish.dev (CC BY 4.0); biosafety cabinet, gloves, goggles and lab coat from mint.gg (CC0); drying oven by GokouFG, calculator by niilo.poutanen, pencil by FallenBranches, mist spray bottle by maqfab, amber bottle by 1catalogue, island bench by its_amdk, lab cabinet by tboiston, wall cupboard by ChelseaM, glass cabinet by nakedsingularity, whiteboards by Reflex_Entertainment and EwanLejkowski, lab stools by conndavis20, fire extinguisher by loichuet1 (all Sketchfab, CC BY 4.0). Tank, paper, capillary tubes, ruler and wall posters drawn in code.</p></div></div>\n',head,flags=re.S)
head=head.replace('#tools{display:flex;gap:6px;','#tools{display:flex;flex-wrap:wrap;gap:6px;')
css=r"""#hud,#panel{z-index:5}#toast{z-index:6}.ov{z-index:8}
#eye{position:fixed;z-index:3;left:calc((100vw - 470px)/2);top:50%;width:min(70vh,calc(100vw - 520px),560px);aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;overflow:hidden;background:#000;box-shadow:0 0 0 10px #10202f,0 0 0 13px #3b4b5b,0 0 0 100vmax rgba(5,12,20,.86);touch-action:none;cursor:pointer}
#eye canvas{position:absolute;inset:0;width:100%;height:100%}
#eyecap{position:fixed;z-index:4;left:calc((100vw - 470px)/2);transform:translateX(-50%);top:calc(50% + min(35vh,calc(50vw - 260px),280px) + 18px);background:#0b1622;border:1px solid var(--acc);color:#fff;border-radius:999px;padding:5px 14px;font-weight:800;font-size:13px;white-space:nowrap}
.mrow{display:flex;flex-wrap:wrap;gap:6px;align-items:center;width:100%}.mrow b{font-size:12px;color:var(--muted);min-width:62px}
.mrow button.on{background:var(--acc);color:#0b1622}
#panel,#eye{user-select:none;-webkit-user-select:none}
#rt table,#gtab table{border-collapse:collapse;width:100%;font-size:13px}#rt td,#rt th,#gtab td,#gtab th{border-bottom:1px solid #24405e;padding:5px 6px;text-align:left}
#gtab,#why{overflow-x:auto}#gtab table{min-width:520px}
#wait{position:fixed;inset:0;z-index:7;display:grid;place-items:center;background:rgba(5,12,20,.82);color:#fff;font:800 26px Inter,sans-serif;text-align:center}
@media(max-width:700px){#eye{left:50%;top:calc(14px + env(safe-area-inset-top,0px));transform:translateX(-50%);width:min(84vw,42vh)}#eyecap{left:50%;top:calc(14px + env(safe-area-inset-top,0px) + min(84vw,42vh) + 12px)}body.eyeon #hud,body.eyeon #tools{display:none}body.eyeon #panel{max-height:calc(100vh - min(84vw,42vh) - 80px);overflow:auto}body.eyeon .mrow b{min-width:0}body.eyeon #toast{top:auto;bottom:calc(100vh - min(84vw,42vh) - 70px)}}
"""
head=head.replace('.credit{',css+'.credit{',1)
head=head.replace('<div id="vig"></div>','<div id="vig"></div><div id="eye" hidden><canvas id="ev-s" width="600" height="600"></canvas></div><div id="eyecap" hidden></div><div id="wait" hidden><div>⏱ 5 minutes later…</div></div>')

data=r"""// ---------- data ----------
const STEPS=[['line','Pencil origin line drawn 2 cm from the bottom','Pencil is used because graphite does not dissolve in the solvent, so the line stays put. Ink would dissolve and run up the paper. You held the paper only by its top edge, wearing gloves, because amino acids from your skin would show up as extra spots.'],
 ['spot','Samples spotted on the line','A fine capillary tube makes small, concentrated spots. Each spot is left to dry before more is added, so it stays small. Large spots spread out and overlap.'],
 ['tank','Paper stood in the tank and lid put on','The solvent must be below the origin line, otherwise the amino acids would dissolve into the solvent in the tank instead of moving up the paper. The lid keeps the air in the tank saturated with solvent vapour, so the solvent does not evaporate from the paper.'],
 ['run','Solvent ran up the paper','The solvent moves up the paper by capillary action. Each amino acid moves a different distance, depending on how soluble it is in the solvent and how strongly it sticks to the paper.'],
 ['front','Solvent front marked in pencil','The paper is taken out before the solvent reaches the top, and the solvent front is marked straight away, because it evaporates and disappears. You need it to work out Rf values.'],
 ['spray','Sprayed with ninhydrin in the fume cupboard','Amino acids are colourless, so ninhydrin is sprayed on to show them. Ninhydrin is toxic and an irritant, so it is sprayed in a fume cupboard while wearing gloves and goggles.'],
 ['heat','Heated in the drying oven','Heating to about 100 °C for a few minutes speeds up the reaction between ninhydrin and the amino acids, so purple spots appear.'],
 ['circle','Spots circled in pencil','The spots are circled straight away because the colour fades over time. Pencil again, so nothing runs or smudges.'],
 ['measure','Distances measured','Measure from the origin line to the centre of each spot, and from the origin line to the solvent front.'],
 ['rf','Rf values calculated','Rf = distance moved by the spot ÷ distance moved by the solvent front. It is always less than 1 and has no units.'],
 ['ident','Amino acids identified','Match the Rf values of the unknown spots with the known amino acids, which were run on the same paper in the same solvent.']];
// chromatogram (paper 11 × 15.4 cm, 40 px per cm on the texture)
const PX=40,PW=11,PH=15.4,ORIG=2,FRONT=8.0;
const LANES=[['A','glycine',2,[2.0]],['B','leucine',4.33,[6.0]],['C','lysine',6.67,[1.2]],['U','unknown mixture',9,[2.0,6.0]]];
const AA_RF={glycine:.25,leucine:.75,lysine:.15};
const QS=[["Why is the origin line drawn in pencil and not ink?",["Graphite does not dissolve in the solvent, but ink would dissolve and run up the paper","Pencil is easier to see after spraying","Ink reacts with ninhydrin"],0],
 ["Why must the solvent level be below the origin line?",["So the amino acids do not dissolve into the solvent in the tank","So the paper does not fall over","So the solvent front is easier to see"],0],
 ["Why is the paper only held by its top edge, wearing gloves?",["Amino acids from skin would contaminate the paper and give extra spots","To stop the paper tearing","To keep the paper warm"],0],
 ["Why is ninhydrin sprayed in a fume cupboard?",["It is toxic and an irritant, so its vapour must not be breathed in","It has to be kept at 100 °C","It reacts with oxygen in the air"],0],
 ["Why is a lid put on the chromatography tank?",["To keep the air saturated with solvent vapour, so the solvent does not evaporate from the paper","To stop the amino acids escaping","To keep light out"],0],
 ["A spot moved 3.6 cm. The solvent front moved 9.0 cm. What is the Rf value?",["0.40","2.5","0.36"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,done:{},busy:0,meas:null};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,a:st.a,b:st.b,done:st.done}));
"""
render=seg('// ---------- renderer','// ---------- bench objects')
render=re.sub(r"let bench,glove,.*?;\ntry\{\[bench.*?\]=await Promise\.all\(\[.*?\]\.map\(load\)\)\}",
 "let bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,drop,pencil,spray,oven,rackM,calc,cabM,wcupM,gcabM,wbWall,wbMob,flam,bsc,ext,isl,bset,hps,cent,abal,stool,bun;\ntry{[bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,drop,pencil,spray,oven,rackM,calc,cabM,wcupM,gcabM,wbWall,wbMob,flam,bsc,ext,isl,bset,hps,cent,abal,stool,bun]=await Promise.all(['v-lab-bench','m-disposable-nitrile-glove','m-lab-safety-goggles','v-fume-hood','v-lab-fridge','v-eyewash-station','m-white-lab-coat','anatomical-human-heart','salt-crystal-lattice-model','dna-double-helix-model','glucose-molecule-model','hanging-classroom-skeleton','v-microscope','s-amber-dropper','s-pencil','s-mist-sprayer','m-lab-oven','v-test-tube-rack','s-calculator','s-lab-cabinet','s-wall-cupboard','s-glass-cabinet','s-whiteboard-wall','s-whiteboard-mobile','v-flammables-cabinet','m-biosafety-cabinet','s-fire-extinguisher','s-island-bench','v-beaker-set','v-hot-plate-stirrer','m-benchtop-lab-centrifuge','v-analytical-balance','s-lab-stool','v-bunsen-burner'].map(load))}",render,flags=re.S)
assert 's-pencil' in render
# spec-gloss models (the potato): use their first texture
a="const g=await new Promise((ok,no)=>L.parse(toGLB(j),'',ok,no));"
assert a in render
render=render.replace(a,"const sg=(j.extensionsUsed||[]).includes('KHR_materials_pbrSpecularGlossiness');"+a+"if(sg){try{const t=await g.parser.getDependency('texture',0);t.colorSpace=THREE.SRGBColorSpace;t.flipY=false;g.scene.traverse(o=>{if(o.isMesh)o.material=new THREE.MeshStandardMaterial({map:t,roughness:.8})})}catch(e){}}")
render=render.replace("['Benedict’s: blue → green → yellow →','              orange → brick red','Biuret: blue → lilac','Iodine: yellow-brown → blue-black','Emulsion: clear → milky'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Always include a water control!',40,500)",
 "['Interphase → Prophase → Metaphase','→ Anaphase → Telophase','Mitotic index =','   cells in mitosis ÷ total cells'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Hot HCl: wear goggles!',40,470)")
render=render.replace("g.fillText('Food tests',40,80)","g.fillText('Chromatography',40,80)")
render=render.replace('wbm.rotation.y=Math.PI/2;S.add(wbm)}','wbm.rotation.y=Math.PI/2}')
render=render.replace('wall(14,3.2,3.4,3,-Math.PI/2);','wall(14,3.2,3.4,3,-Math.PI/2);wall(14,3.2,.1,5.9,Math.PI);')
assert 'wall(14,3.2,.1,5.9' in render
assert 'Chromatography' in render
render=render.replace('const NMOD=16;','const NMOD=34;')
render=render.replace("R.setPixelRatio(Math.min(devicePixelRatio,2));","R.autoClear=false;R.setPixelRatio(Math.min(devicePixelRatio,2));",1)

bench=r"""const LIB={},LIBNAMES={};
// ---------- wall posters (drawn in code, original content) ----------
const POSTER=(w,h,draw)=>{const c=document.createElement('canvas');const S2=1100;c.width=Math.round(S2*w);c.height=Math.round(S2*h);const x=c.getContext('2d');x.fillStyle='#fbfaf6';x.fillRect(0,0,c.width,c.height);draw(x,c.width,c.height);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;
 const g=new THREE.Group();const fr=new THREE.Mesh(new THREE.BoxGeometry(w+.02,h+.02,.012),new THREE.MeshStandardMaterial({color:0x2b2f36,roughness:.6}));fr.position.set(0,h/2+.01,-.006);g.add(fr);const p=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:t,roughness:.75}));p.position.set(0,h/2+.01,.0005);g.add(p);return g};
const TT=(x,txt,px,py,sz,col='#111',wt=800,al='center')=>{x.fillStyle=col;x.font=`${wt} ${sz}px Inter,Arial,sans-serif`;x.textAlign=al;x.textBaseline='middle';x.fillText(txt,px,py)};
const HEAD=(x,W,txt,bg)=>{x.fillStyle=bg;x.fillRect(0,0,W,W*.13);TT(x,txt,W/2,W*.068,W*.07,'#fff',900)};
const PT_SYM='H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split(' ');
const ptPos=z=>{if(z===1)return[1,1,'s'];if(z===2)return[18,1,'n'];const rows=[[3,10,2],[11,18,3],[19,36,4],[37,54,5],[55,86,6],[87,118,7]];for(const[a,b,r]of rows){if(z<a||z>b)continue;const i=z-a;if(r<=3){if(i<2)return[i+1,r,'s'];return[i+11,r,z===b?'n':'p']}if(r<=5){const g=i+1;return[g,r,g<=2?'s':g<=12?'d':g===18?'n':'p']}if(i<2)return[i+1,r,'s'];if(i<17)return[i+1,r+3,'f'];const g=i-14;return[g+1,r,g+1<=12?'d':g+1===18?'n':'p']}};
const LIBP={
 pTable:()=>POSTER(1.2,.74,(x,W,H)=>{HEAD(x,W,'THE PERIODIC TABLE','#1e3a8a');const cw=W/19.2,ch=(H-W*.15)/9.6,ox=cw*.6,oy=W*.15;const col={s:'#fca5a5',p:'#fde68a',d:'#93c5fd',f:'#86efac',n:'#c4b5fd'};
  for(let z=1;z<=118;z++){let[g,r,b]=ptPos(z);let yy=r;if(r>=9)yy=r-.6;const px=ox+(g-1)*cw,py=oy+(yy-1)*ch;x.fillStyle=col[b];x.fillRect(px+1,py+1,cw-2,ch-2);TT(x,String(z),px+cw*.18,py+ch*.2,ch*.2,'#334155',600,'left');TT(x,PT_SYM[z-1],px+cw/2,py+ch*.6,ch*.42,'#111',800)}
  [['s-block',col.s],['p-block',col.p],['d-block',col.d],['f-block',col.f],['noble gases',col.n]].forEach(([t,c],i)=>{const px=ox+cw*(3+i*2.6),py=oy+ch*.3;x.fillStyle=c;x.fillRect(px,py,cw*.6,ch*.5);TT(x,t,px+cw*.7,py+ch*.25,ch*.3,'#111',700,'left')})}),
 pRules:()=>POSTER(.5,.7,(x,W,H)=>{HEAD(x,W,'LAB RULES','#b91c1c');['Wear goggles, a lab coat and gloves','No eating or drinking in the lab','Tie long hair back','Report spills and breakages straight away','Use the fume cupboard for harmful vapours','Never point a heated tube at anyone','Know where the eye wash and exits are','Wash your hands before you leave'].forEach((r,i)=>{const py=W*.24+i*H*.1;x.fillStyle='#b91c1c';x.beginPath();x.arc(W*.1,py,W*.04,0,7);x.fill();TT(x,String(i+1),W*.1,py,W*.045,'#fff',900);const words=r.split(' ');let line='',ly=py;x.font=`700 ${W*.048}px Inter,Arial`;for(const w of words){if(x.measureText(line+w).width>W*.74){TT(x,line,W*.18,ly,W*.048,'#111',700,'left');line='';ly+=W*.06}line+=w+' '}TT(x,line,W*.18,ly,W*.048,'#111',700,'left')})}),
 pHazard:()=>POSTER(.55,.75,(x,W,H)=>{HEAD(x,W,'HAZARD SYMBOLS','#111827');const L=[['Flammable','flame'],['Harmful / irritant','ex'],['Corrosive','cor'],['Toxic','skull'],['Health hazard','health'],['Environment','env']];
  L.forEach(([t,k],i)=>{const cx=W*(i%2?.73:.27),cy=W*.36+Math.floor(i/2)*H*.27,r=W*.15;x.save();x.translate(cx,cy);x.rotate(Math.PI/4);x.fillStyle='#fff';x.strokeStyle='#dc2626';x.lineWidth=r*.16;x.fillRect(-r*.75,-r*.75,r*1.5,r*1.5);x.strokeRect(-r*.75,-r*.75,r*1.5,r*1.5);x.restore();x.fillStyle='#111';x.strokeStyle='#111';x.lineWidth=r*.09;const s=r*.5;
   if(k==='flame'){x.beginPath();x.moveTo(cx,cy-s);x.bezierCurveTo(cx+s*.9,cy-s*.1,cx+s*.6,cy+s*.7,cx,cy+s*.7);x.bezierCurveTo(cx-s*.6,cy+s*.7,cx-s*.8,cy,cx-s*.2,cy-s*.4);x.bezierCurveTo(cx-s*.1,cy,cx+s*.1,cy-s*.3,cx,cy-s);x.fill();x.fillRect(cx-s*.7,cy+s*.75,s*1.4,s*.15)}
   if(k==='ex'){x.fillRect(cx-s*.13,cy-s*.75,s*.26,s*1);x.beginPath();x.arc(cx,cy+s*.55,s*.15,0,7);x.fill()}
   if(k==='cor'){x.fillRect(cx-s*.7,cy-s*.7,s*.3,s*.6);x.fillRect(cx+s*.3,cy-s*.7,s*.3,s*.6);[[-.55,-.05],[.45,-.05]].forEach(([a,b])=>{x.beginPath();x.arc(cx+a*s,cy+b*s,s*.1,0,7);x.fill()});x.fillRect(cx-s*.8,cy+s*.35,s*.7,s*.25);x.fillRect(cx+s*.1,cy+s*.4,s*.7,s*.2)}
   if(k==='skull'){x.beginPath();x.arc(cx,cy-s*.25,s*.42,0,7);x.fill();x.fillRect(cx-s*.22,cy,s*.44,s*.25);x.fillStyle='#fff';[-.16,.16].forEach(a=>{x.beginPath();x.arc(cx+a*s,cy-s*.27,s*.1,0,7);x.fill()});x.beginPath();x.moveTo(cx-s*.7,cy+s*.35);x.lineTo(cx+s*.7,cy+s*.75);x.moveTo(cx+s*.7,cy+s*.35);x.lineTo(cx-s*.7,cy+s*.75);x.stroke()}
   if(k==='health'){x.beginPath();x.arc(cx,cy-s*.55,s*.2,0,7);x.fill();x.beginPath();x.moveTo(cx-s*.55,cy+s*.75);x.lineTo(cx-s*.45,cy-s*.25);x.lineTo(cx+s*.45,cy-s*.25);x.lineTo(cx+s*.55,cy+s*.75);x.fill();x.fillStyle='#fff';x.beginPath();for(let j=0;j<10;j++){const a=j*Math.PI/5-Math.PI/2,rr=j%2?s*.1:s*.25;x.lineTo(cx+Math.cos(a)*rr,cy+s*.2+Math.sin(a)*rr)}x.fill()}
   if(k==='env'){x.fillRect(cx-s*.5,cy-s*.1,s*.08,s*.6);x.beginPath();x.moveTo(cx-s*.46,cy-s*.75);x.lineTo(cx-s*.8,cy);x.lineTo(cx-s*.12,cy);x.fill();x.beginPath();x.ellipse(cx+s*.3,cy+s*.45,s*.35,s*.15,0,0,7);x.fill();x.beginPath();x.moveTo(cx+s*.62,cy+s*.45);x.lineTo(cx+s*.8,cy+s*.3);x.lineTo(cx+s*.8,cy+s*.6);x.fill();x.fillRect(cx-s*.8,cy+s*.72,s*1.6,s*.06)}
   TT(x,t,cx,cy+r*1.25,W*.04,'#111',800)})}),
 pCell:()=>POSTER(.5,.7,(x,W,H)=>{HEAD(x,W,'THE ANIMAL CELL','#047857');const cx=W*.5,cy=H*.48;x.fillStyle='#fde2e4';x.strokeStyle='#be185d';x.lineWidth=W*.012;x.beginPath();x.ellipse(cx,cy,W*.4,H*.27,0,0,7);x.fill();x.stroke();
  x.fillStyle='#c4b5fd';x.strokeStyle='#5b21b6';x.beginPath();x.arc(cx-W*.05,cy,W*.12,0,7);x.fill();x.stroke();x.fillStyle='#5b21b6';x.beginPath();x.arc(cx-W*.03,cy+W*.02,W*.04,0,7);x.fill();
  x.strokeStyle='#2563eb';x.lineWidth=W*.008;for(let i=0;i<4;i++){x.beginPath();x.arc(cx-W*.05,cy,W*.15+i*W*.02,-1.2,1.2);x.stroke()}
  [[.2,-.12,.3],[.26,.12,-.4],[-.28,.12,.2]].forEach(([a,b,r])=>{x.save();x.translate(cx+a*W,cy+b*H);x.rotate(r);x.fillStyle='#fdba74';x.strokeStyle='#c2410c';x.lineWidth=W*.008;x.beginPath();x.ellipse(0,0,W*.06,W*.028,0,0,7);x.fill();x.stroke();x.beginPath();x.moveTo(-W*.04,0);for(let k=0;k<6;k++)x.lineTo(-W*.04+k*W*.016,(k%2?1:-1)*W*.015);x.stroke();x.restore()});
  for(let i=0;i<14;i++){x.fillStyle='#334155';x.beginPath();x.arc(cx+Math.cos(i*2.3)*W*.3,cy+Math.sin(i*1.7)*H*.18,W*.008,0,7);x.fill()}
  [['Nucleus',cx-W*.12,cy-W*.06,W*.05,H*.17],['Nucleolus',cx-W*.03,cy+W*.02,W*.56,H*.17],['Mitochondrion',cx+W*.2,cy-H*.12,W*.6,H*.82],['Rough ER',cx+W*.1,cy+W*.02,W*.6,H*.89],['Ribosomes',cx-W*.25,cy+H*.12,W*.05,H*.82],['Cell surface membrane',cx-W*.33,cy+H*.15,W*.05,H*.89]].forEach(([t,tx,ty,lx,ly])=>{x.strokeStyle='#111';x.lineWidth=W*.004;x.fillStyle='#111';x.beginPath();x.moveTo(lx+W*.15,ly+(ly<H*.5?W*.03:-W*.03));x.lineTo(tx,ty);x.stroke();x.beginPath();x.arc(tx,ty,W*.008,0,7);x.fill();TT(x,t,lx,ly,W*.042,'#111',800,'left')})}),
 pMitosis:()=>POSTER(.55,.75,(x,W,H)=>{HEAD(x,W,'STAGES OF MITOSIS','#7c2d12');const st=['Prophase','Metaphase','Anaphase','Telophase'];st.forEach((t,i)=>{const cx=W*(i%2?.74:.26),cy=W*.4+Math.floor(i/2)*H*.4,r=W*.18;x.fillStyle='#fef3c7';x.strokeStyle='#92400e';x.lineWidth=W*.008;x.beginPath();if(i===3){x.ellipse(cx,cy,r*1.15,r*.9,0,0,7)}else x.arc(cx,cy,r,0,7);x.fill();x.stroke();x.strokeStyle='#1d4ed8';x.lineWidth=W*.014;x.lineCap='round';
   const X=(a,b,s=.05)=>{x.beginPath();x.moveTo(a-W*s*.5,b-W*s);x.lineTo(a+W*s*.5,b+W*s);x.moveTo(a+W*s*.5,b-W*s);x.lineTo(a-W*s*.5,b+W*s);x.stroke()};
   if(i===0){x.setLineDash([W*.012,W*.01]);x.strokeStyle='#92400e';x.lineWidth=W*.005;x.beginPath();x.arc(cx,cy,r*.6,0,7);x.stroke();x.setLineDash([]);x.strokeStyle='#1d4ed8';x.lineWidth=W*.014;X(cx-W*.04,cy-W*.03);X(cx+W*.05,cy+W*.02);X(cx-W*.01,cy+W*.06,.035)}
   if(i===1){x.strokeStyle='#9ca3af';x.lineWidth=W*.003;for(let k=-3;k<=3;k++){x.beginPath();x.moveTo(cx,cy-r*.85);x.lineTo(cx+k*W*.02,cy);x.lineTo(cx,cy+r*.85);x.stroke()}x.strokeStyle='#1d4ed8';x.lineWidth=W*.014;[-.06,0,.06].forEach(k=>{x.beginPath();x.moveTo(cx-W*.03,cy+k*W);x.lineTo(cx+W*.03,cy+k*W);x.stroke()})}
   if(i===2){[-1,1].forEach(sg=>[-.06,0,.06].forEach(k=>{x.beginPath();x.moveTo(cx+k*W-W*.02,cy+sg*W*.03);x.lineTo(cx+k*W,cy+sg*W*.09);x.lineTo(cx+k*W+W*.02,cy+sg*W*.03);x.stroke()}))}
   if(i===3){x.strokeStyle='#92400e';x.lineWidth=W*.005;[-1,1].forEach(sg=>{x.beginPath();x.arc(cx+sg*r*.55,cy,r*.38,0,7);x.stroke()});x.strokeStyle='#1d4ed8';x.lineWidth=W*.01;[-1,1].forEach(sg=>{for(let k=0;k<3;k++){x.beginPath();x.moveTo(cx+sg*r*.55-W*.03,cy-W*.03+k*W*.03);x.quadraticCurveTo(cx+sg*r*.55,cy-W*.05+k*W*.03,cx+sg*r*.55+W*.03,cy-W*.02+k*W*.03);x.stroke()}})}
   TT(x,t,cx,cy+r*1.25,W*.05,'#7c2d12',900)});TT(x,'Interphase → prophase → metaphase → anaphase → telophase → cytokinesis',W/2,H*.96,W*.026,'#444',600)}),
 pAmino:()=>POSTER(.55,.75,(x,W,H)=>{HEAD(x,W,'AMINO ACIDS','#6d28d9');const cx=W*.5,cy=H*.3,b=W*.12;x.strokeStyle='#111';x.lineWidth=W*.006;const ln=(a,c,d,e)=>{x.beginPath();x.moveTo(a,c);x.lineTo(d,e);x.stroke()};
  TT(x,'C',cx,cy,W*.07);ln(cx-W*.04,cy,cx-b,cy);ln(cx+W*.04,cy,cx+b,cy);ln(cx,cy-W*.045,cx,cy-b*.8);ln(cx,cy+W*.045,cx,cy+b*.8);TT(x,'H₂N',cx-b-W*.07,cy,W*.06,'#1d4ed8');TT(x,'COOH',cx+b+W*.1,cy,W*.06,'#b91c1c');TT(x,'R',cx,cy-b-W*.02,W*.07,'#047857');TT(x,'H',cx,cy+b+W*.02,W*.06);
  TT(x,'amine group',cx-b-W*.07,cy+W*.07,W*.032,'#1d4ed8',700);TT(x,'carboxyl group',cx+b+W*.1,cy+W*.07,W*.032,'#b91c1c',700);TT(x,'R group (differs in each amino acid)',cx,cy-b-W*.08,W*.032,'#047857',700);
  TT(x,'Two amino acids join by a condensation reaction,',W/2,H*.53,W*.034,'#111',600);TT(x,'forming a peptide bond and releasing water.',W/2,H*.57,W*.034,'#111',600);
  x.fillStyle='#ede9fe';x.fillRect(W*.06,H*.64,W*.88,H*.28);TT(x,'Paper chromatography',W/2,H*.68,W*.045,'#6d28d9',900);TT(x,'Rf =',W*.17,H*.78,W*.045,'#111',900);TT(x,'distance moved by spot',W*.58,H*.75,W*.038,'#111',800);x.fillStyle='#111';x.fillRect(W*.27,H*.778,W*.62,W*.005);TT(x,'distance moved by solvent front',W*.58,H*.81,W*.038,'#111',800);TT(x,'Compare Rf values with known amino acids',W/2,H*.875,W*.032,'#444',600)})};
Object.assign(LIB,LIBP);Object.assign(LIBNAMES,{pTable:'Poster: periodic table',pRules:'Poster: lab rules',pHazard:'Poster: hazard symbols',pCell:'Poster: animal cell',pMitosis:'Poster: stages of mitosis',pAmino:'Poster: amino acids & chromatography'});

// ---------- bench objects ----------
const clickable=[];const reg=(o,id)=>{o.userData.id=id;clickable.push(o);return o};
const layFlat=(o,len,x,z,ry)=>{let s=size(o);if(s.x<=s.y&&s.x<=s.z)o.rotation.z=Math.PI/2;else if(s.z<=s.y&&s.z<=s.x)o.rotation.x=Math.PI/2;o.updateMatrixWorld(true);s=size(o);o.scale.multiplyScalar(len/Math.max(s.x,s.z));o.traverse(m=>{if(m.isMesh)m.castShadow=true});const g=new THREE.Group();g.add(o);return place(g,x,TOP,z,ry)};
const G=(m,len,x,z,ry=0,y=TOP)=>{fitMax(m,len);const g=new THREE.Group();g.add(m);return place(g,x,y,z,ry)};
// Studio-style placement: fit, centre on its footprint, rotate about that centre, scale from the floor point
const centre=o=>{o.updateMatrixWorld(true);const b=box(o);const g=new THREE.Group();o.position.x-=(b.min.x+b.max.x)/2;o.position.z-=(b.min.z+b.max.z)/2;o.position.y-=b.min.y;g.add(o);return g};
const PXo=(m,len,x,z,ry,lift,s=1,flat)=>{const c=m.clone(true);if(flat){const q=size(c);if(q.x<=q.y&&q.x<=q.z)c.rotation.z=Math.PI/2;else if(q.z<=q.y&&q.z<=q.x)c.rotation.x=Math.PI/2;c.updateMatrixWorld(true)}if(len)fitMax(c,len);const g=centre(c);g.position.set(x,TOP+lift,z);g.rotation.y=ry;g.scale.setScalar(s);g.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});S.add(g);return g};
const glassM=()=>new THREE.MeshStandardMaterial({color:0xeaf6ff,roughness:.05,transparent:true,opacity:.3,side:THREE.DoubleSide,depthWrite:false});
// ---- the rest of the room (from the Studio layout) ----
const bench2=PXo(bench,null,3.077,2.997,-1.571,-.89);
// drying oven with two hinged doors (the model comes with them open, so close them first)
const OVD=[];const ovenG=(()=>{const m=oven;m.updateMatrixWorld(true);const body=m.getObjectByName('body_low'),B=box(body),cx=(B.min.x+B.max.x)/2,w=B.max.x-B.min.x,dp=B.max.z-B.min.z;
 ['door1_low','door2_low'].forEach(n=>{const d=m.getObjectByName(n);if(!d)return;const left=box(d).getCenter(new THREE.Vector3()).x<cx;const pv=new THREE.Group();pv.position.set(left?B.min.x:B.max.x,0,B.max.z);m.add(pv);pv.updateMatrixWorld(true);pv.attach(d);
  let best=0,bs=1e9;for(let a=-Math.PI;a<=Math.PI;a+=.01){pv.rotation.y=a;pv.updateMatrixWorld(true);const b=box(d);let sc=b.max.z-b.min.z;if(b.min.x<B.min.x-w*.06||b.max.x>B.max.x+w*.06)sc+=10;if(b.min.z<B.max.z-dp*.25)sc+=10;if(sc<bs){bs=sc;best=a}}
  OVD.push({pv,shut:best,open:best+(left?-1.75:1.75)});pv.rotation.y=best});
 m.updateMatrixWorld(true);fitMax(m,.32);const g=centre(m);g.position.set(3.029,TOP,2.64);g.rotation.y=-1.085;g.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});S.add(g);return g})();
reg(ovenG,'oven');ovenG.updateMatrixWorld(true);const ovB=box(ovenG);const OVENP=ovB.getCenter(new THREE.Vector3());const OVFRONT=new THREE.Vector3(Math.sin(-1.085),0,Math.cos(-1.085));tag('Drying oven',OVENP.x,ovB.max.y+.06,OVENP.z,'#fde68a',.8);
const ovenDoors=(open,ms=700)=>Promise.all(OVD.map(d=>{const a=d.pv.rotation.y,b=open?d.open:d.shut;return tween(ms,t=>{d.pv.rotation.y=a+(b-a)*ease(t)})}));
[[gcabM,1.9,-2.661,4.19,1.571,-.89],[cabM,.95,-2.994,2.595,1.571,-.89],[wcupM,.8,-2.991,2.602,1.571,.57],[wbWall,1.5,-3.148,1.147,1.309,.05],[stool,.72,2.364,3.797,-1.047,-.89],[stool,.72,2.319,2.287,-1.833,-.89],[bset,.18,-3.002,2.395,.785,-.16],[bun,.3,-2.966,2.718,1.571,-.16,1.21],
 [flam,1.1,-1.745,5.582,3.142,-.89,1.773],[wbMob,1.5,2.226,5.093,3.666,-.89,1.002],[bsc,1.6,-.166,5.546,3.142,-.89,1.1],[ext,.55,.72,5.741,3.142,-.89,1.21],[isl,1.8,.1,3,0,-.89],[micro,.32,.211,2.454,1.833,-.026,1.034],[bset,.18,-.113,2.706,3.142,-.026],[hps,.22,.04,3.049,4.713,-.026,1.21],[cent,.28,.206,3.396,1.833,-.026,1.001],[abal,.3,.094,3.707,4.713,-.026],
 [stool,.72,-.55,2.5,1.571,-.89],[stool,.72,-.55,3.35,1.709,-.89],[stool,.72,.732,2.457,-1.347,-.89],[stool,.72,.694,3.467,1.247,-.89]].forEach(([m,l,x,z,ry,lf,s])=>PXo(m,l,x,z,ry,lf,s||1));
[['pTable',3.396,3.002,-1.571,.66,1.949],['pRules',.97,5.883,3.142,.39,1.773],['pHazard',2.417,5.804,3.142,.425,1.611],['pMitosis',-3.168,4.154,1.571,1.125,1.101],['pAmino',-3.197,3.202,1.571,1.125,1.1],['pCell',-3.184,5.16,1.571,1.12,1.21]].forEach(([k,x,z,ry,lf,s])=>{const g=LIB[k]();g.position.set(x,TOP+lf,z);g.rotation.y=ry;g.scale.setScalar(s);S.add(g)});
// fume cupboard work surface height
const HOODY=(()=>{const h=new THREE.Raycaster(new THREE.Vector3(-2.35,TOP+.3,-.1),new THREE.Vector3(0,-1,0)).intersectObject(hood,true)[0];return h?h.point.y:TOP})();
const HOODP=new THREE.Vector3(-2.35,HOODY+.002,-.12);
// ---- bench 1: chromatography kit ----
const TKX=-.207,TKZ=-.063,TKS=1.21;const tankG=new THREE.Group();const LIDM=glassM();{const gm=glassM();const W=.13,H=.17,D=.07;[[W,H,.002,0,H/2,D/2],[W,H,.002,0,H/2,-D/2],[.002,H,D,W/2,H/2,0],[.002,H,D,-W/2,H/2,0],[W,.003,D,0,.0015,0]].forEach(([a,b,c,x,y,z])=>{const m=new THREE.Mesh(new THREE.BoxGeometry(a,b,c),gm);m.position.set(x,y,z);tankG.add(m)});const sv=new THREE.Mesh(new THREE.BoxGeometry(W-.004,.012,D-.004),new THREE.MeshStandardMaterial({color:0xfef9c3,transparent:true,opacity:.35}));sv.position.y=.009;tankG.add(sv)}
tankG.scale.setScalar(TKS);tankG.position.set(TKX,TOP,TKZ);S.add(reg(tankG,'tank'));
const lid=new THREE.Mesh(new THREE.BoxGeometry(.14,.004,.08),LIDM);lid.scale.setScalar(TKS);const LIDON=new THREE.Vector3(TKX,TOP+.172*TKS,TKZ),LIDOFF=new THREE.Vector3(TKX-.13,TOP+.003,TKZ+.06);lid.position.copy(LIDON);S.add(lid);
tag('Tank + solvent',TKX,TOP+.24,TKZ,'#fef9c3',.75);
// chromatography paper with a live chromatogram texture
const PC=document.createElement('canvas');PC.width=PW*PX;PC.height=Math.round(PH*PX);const pg=PC.getContext('2d');const ptex=new THREE.CanvasTexture(PC);ptex.colorSpace=THREE.SRGBColorSpace;ptex.anisotropy=8;
const PS={line:0,spots:0,wet:0,front:0,dev:0,circ:0,ninh:0};
const cy=d=>PC.height-(ORIG+d)*PX;// y on texture for a height above the origin line (cm)
const drawPaper=()=>{const W=PC.width,H=PC.height;pg.fillStyle='#fbfaf5';pg.fillRect(0,0,W,H);
 if(PS.wet>0){const top=H-(ORIG+PS.wet)*PX;pg.fillStyle='rgba(150,160,175,.22)';pg.fillRect(0,Math.max(0,top),W,H-top);pg.fillStyle='rgba(120,130,150,.25)';pg.fillRect(0,Math.max(0,top)-3,W,4)}
 if(PS.ninh){pg.fillStyle='rgba(250,240,200,.25)';pg.fillRect(0,0,W,H)}
 if(PS.line){pg.strokeStyle='#4b5563';pg.lineWidth=2;pg.beginPath();pg.moveTo(16,cy(0));pg.lineTo(W-16,cy(0));pg.stroke();pg.fillStyle='#4b5563';pg.font='600 22px Inter,Arial';pg.textAlign='center';LANES.forEach(([l,,x])=>pg.fillText(l,x*PX,cy(0)+34))}
 LANES.forEach(([l,,x,ds],i)=>{if(i<PS.spots&&!PS.wet){pg.fillStyle='rgba(120,110,90,.35)';pg.beginPath();pg.arc(x*PX,cy(0),7,0,7);pg.fill()}
  if(PS.dev)ds.forEach(d=>{const g=pg.createRadialGradient(x*PX,cy(d),2,x*PX,cy(d),16);g.addColorStop(0,'rgba(109,40,217,.95)');g.addColorStop(.7,'rgba(126,34,206,.6)');g.addColorStop(1,'rgba(126,34,206,0)');pg.fillStyle=g;pg.beginPath();pg.ellipse(x*PX,cy(d),17,14,0,0,7);pg.fill();
   if(PS.circ){pg.strokeStyle='#374151';pg.lineWidth=2;pg.beginPath();pg.ellipse(x*PX,cy(d),21,18,0,0,7);pg.stroke()}})});
 if(PS.front){pg.strokeStyle='#4b5563';pg.lineWidth=2;pg.setLineDash([10,6]);pg.beginPath();pg.moveTo(16,cy(FRONT));pg.lineTo(W-16,cy(FRONT));pg.stroke();pg.setLineDash([])}
 ptex.needsUpdate=true};
const paper=new THREE.Mesh(new THREE.PlaneGeometry(PW/100,PH/100),new THREE.MeshStandardMaterial({map:ptex,roughness:.95,side:THREE.DoubleSide}));paper.castShadow=true;paper.receiveShadow=true;
const PAPERHOME=new THREE.Vector3(-.019,TOP+.0008,.226);const flatPaper=p=>{paper.rotation.set(-Math.PI/2,0,0);paper.position.copy(p)};flatPaper(PAPERHOME);S.add(reg(paper,'paper'));drawPaper();
const paperTag=tag('Chromatography paper',-.019,TOP+.03,.31,'#f1f5f9',.7);
const pw=(px,py,base=PAPERHOME)=>new THREE.Vector3(base.x+(px/PC.width-.5)*PW/100,base.y+.002,base.z+(py/PC.height-.5)*PH/100);// texture px to world (paper lying flat)
// pencil, ruler, calculator
const PEN=layFlat(pencil,.09,.09,.253,-.485);reg(PEN,'pencil');const PENHOME=PEN.position.clone(),PENQ0=PEN.quaternion.clone();
// find the sharpened end (the narrower end) so the pencil can stand on its tip when writing
const {PENQUP,PENOFF}=(()=>{const pos0=PEN.position.clone(),q0=PEN.quaternion.clone();PEN.position.set(0,0,0);PEN.quaternion.identity();PEN.updateMatrixWorld(true);const pts=[],v=new THREE.Vector3();
 PEN.traverse(o=>{if(!o.isMesh)return;const p=o.geometry.attributes.position;const st=Math.max(1,Math.floor(p.count/4000));for(let i=0;i<p.count;i+=st)pts.push(v.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld).clone())});
 const bb=new THREE.Box3().setFromPoints(pts),sz=bb.getSize(new THREE.Vector3()),ax=sz.x>=sz.z?'x':'z',oth=ax==='x'?'z':'x',L=sz[ax],lo=bb.min[ax],hi=bb.max[ax],mid=(bb.min[oth]+bb.max[oth])/2,midY=(bb.min.y+bb.max.y)/2;
 const end=f=>{const sel=pts.filter(p=>f(p[ax]));const r=sel.reduce((s,p)=>s+Math.hypot(p[oth]-mid,p.y-midY),0)/Math.max(1,sel.length);return r};
 const rLo=end(c=>c<lo+L*.08),rHi=end(c=>c>hi-L*.08);const tipAtHi=rHi<rLo;
 const tip=new THREE.Vector3(),tail=new THREE.Vector3();tip[ax]=tipAtHi?hi:lo;tail[ax]=tipAtHi?lo:hi;tip[oth]=tail[oth]=mid;tip.y=tail.y=midY;
 const u=tail.clone().sub(tip).normalize(),w=new THREE.Vector3(.32,.92,.22).normalize();const q=new THREE.Quaternion().setFromUnitVectors(u,w);
 const off=tip.clone().applyQuaternion(q).negate();PEN.position.copy(pos0);PEN.quaternion.copy(q0);PEN.updateMatrixWorld(true);return {PENQUP:q,PENOFF:off}})();tag('Pencil',.1,TOP+.03,.3,'#e0f2fe',.7);
const rulerG=new THREE.Group();{const m=new THREE.Mesh(new THREE.BoxGeometry(.16,.002,.025),M(0xf8fafc,{roughness:.5}));rulerG.add(m);for(let i=0;i<=15;i++){const t=new THREE.Mesh(new THREE.BoxGeometry(.0008,.0005,i%5?.006:.011),M(0x111111));t.position.set(-.075+i*.01,.0012,-.0125+(i%5?.003:.0055));rulerG.add(t)}}rulerG.position.set(-.138,TOP+.001,.25);rulerG.rotation.y=-1.309;S.add(reg(rulerG,'ruler'));
const CALC=layFlat(calc,.165,-.33,.2,.25);reg(CALC,'calc');tag('Calculator',-.33,TOP+.03,.2,'#e0f2fe',.7);
// capillary tubes in a dish; one tube does the spotting
const capG=new THREE.Group();{const d=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.008,28,1,true),glassM());d.position.y=.004;capG.add(d);const b=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.001,28),glassM());capG.add(b);for(let i=0;i<4;i++){const t=new THREE.Mesh(new THREE.CylinderGeometry(.0009,.0009,.075,8),glassM());t.rotation.z=Math.PI/2;t.position.set(0,.002+i*.0005,-.012+i*.006);capG.add(t)}}
capG.position.set(.1,TOP,.106);S.add(reg(capG,'cap'));tag('Capillary tubes',.1,TOP+.03,.106,'#e0f2fe',.7);
const capT=new THREE.Mesh(new THREE.CylinderGeometry(.0011,.0011,.075,8),new THREE.MeshStandardMaterial({color:0xdbeafe,roughness:.05,transparent:true,opacity:.6}));capT.visible=false;S.add(capT);
// amino acid samples in the rack
const rackG=G(rackM,.21,.08,-.06);reg(rackG,'rack');const rkB=box(rackG);tag('Amino acids A B C U',.08,rkB.max.y+.04,-.06,'#ede9fe',.75);
const RACKT=LANES.map((l,i)=>new THREE.Vector3(rkB.min.x+(rkB.max.x-rkB.min.x)*(.2+i*.2),rkB.max.y-.01,(rkB.min.z+rkB.max.z)/2));
// solvent bottle, ninhydrin spray
const solv=drop.clone(true);fitMax(solv,.075);const solvG=new THREE.Group();solvG.add(solv);place(solvG,.197,TOP,.044,0);tag('Solvent',.197,TOP+.11,.044,'#fef9c3',.7);
const SPR=G(spray,.121,-.083,.014);reg(SPR,'spray');const SPRHOME=SPR.position.clone();const sprTag=tag('Ninhydrin spray',-.083,TOP+.15,.014,'#fecaca',.75);
"""
safety=seg('// safety kit: goggles','// ---------- camera framing')
safety=safety.replace("place(gogG,-.184,TOP,.252,.25)","place(gogG,.231,TOP,.226,-.4)").replace("tag('Goggles',-.184,TOP+.07,.252,'#fde68a')","tag('Goggles',.231,TOP+.07,.226,'#fde68a')")
assert '.231,TOP,.226' in safety
safety=safety.replace("const RH=hand(1),LH=hand(-1);","const RH=hand(1),LH=hand(-1);const L1=o=>o.traverse(m=>m.layers.set(1));L1(RH);L1(LH);S.traverse(o=>{if(o.isLight)o.layers.enableAll()});")
camera=seg('// ---------- camera framing','// ---------- tweens')
camera=camera.replace("let view='Standing';","let view='Close';")
tweens=seg('// ---------- tweens','// ---------- UI')
tweens=re.sub(r"const OFFR=.*?(?=const reach=)","",tweens,flags=re.S)
tweens=re.sub(r"const reach=async obj=>\{.*?HOME_R,ease\(t\)\)\)\};","",tweens)

ui=r"""let EYE=false;
// ---------- UI ----------
const toast=t=>{const e=$('toast');e.textContent=word(t);e.classList.add('on');clearTimeout(toast.h);toast.h=setTimeout(()=>e.classList.remove('on'),3400)};
const nres=()=>Object.keys(st.done).length;let keepWhy='';
const wrapA=a=>{while(a>Math.PI)a-=2*Math.PI;while(a<-Math.PI)a+=2*Math.PI;return a};
const aim=(p,label)=>{setArrow(label);arrow.position.copy(p).add(new THREE.Vector3(0,.035,0));arrow.userData.y=arrow.position.y;arrow.visible=true;
 C.updateMatrixWorld();const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(C.projectionMatrix,C.matrixWorldInverse));if(!fr.containsPoint(arrow.position)){const fy=yaw,fp=pitch,dx=p.x-P0.x,dz=p.z-P0.z,dy=p.y-.05-P0.y;const ty=wrapA(Math.atan2(-dx,-dz)-BYAW),tp=Math.atan2(-dy,Math.hypot(dx,dz));if(Math.abs(ty)>1.2)return;tween(700,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})}};
const NAMES={coat:'▼ Lab coat',gloves:'▼ Gloves',goggles:'▼ Goggles',pencil:'▼ Pencil',cap:'▼ Capillary tubes',tank:'▼ Tank',spray:'▼ Ninhydrin spray',oven:'▼ Drying oven',paper:'▼ Your chromatogram',calc:'▼ Calculator'};
const pointAt=id=>{const o=clickable.find(c=>c.userData.id===id);if(!o){arrow.visible=false;return}const b=box(o);aim(new THREE.Vector3((b.min.x+b.max.x)/2,b.max.y,(b.min.z+b.max.z)/2),NAMES[id]||'▼ here')};
const done=id=>{if(st.done[id])return;st.done[id]=1;const s=STEPS.find(x=>x[0]===id);toast('✓ '+s[1]);keepWhy=s[2]};
const ASTEP=[['pencil','Hold the chromatography paper by its <b>top edge only</b>. Tap the <b>pencil</b> to draw the origin line <b>2 cm</b> from the bottom.','Draw the origin line'],
 ['cap','Tap the <b>capillary tubes</b>. Spot each known amino acid (<b>A</b> glycine, <b>B</b> leucine, <b>C</b> lysine) and the unknown mixture <b>U</b> on the line.','Spot the samples'],
 ['tank','Tap the <b>tank</b> to stand the paper in the solvent and put the lid on. The solvent must be <b>below</b> the pencil line.','Paper into the tank'],
 ['tank','Leave the solvent to rise up the paper. Tap the <b>tank</b> to wait.','Wait for the solvent'],
 ['pencil','Take the paper out before the solvent reaches the top, and tap the <b>pencil</b> to mark the <b>solvent front</b> straight away.','Mark the solvent front'],
 ['spray','Amino acids are colourless. Take your paper and the <b>ninhydrin spray</b> to the <b>fume cupboard</b>. Tap the spray.','Go to the fume cupboard'],
 ['oven','Now take the paper to the <b>drying oven</b> on the side bench to heat it.','Walk to the oven'],
 ['pencil','Back at your bench. Tap the <b>pencil</b> and circle the purple spots before they fade.','Circle the spots']];
const ui=()=>{['coat','gog','glo'].forEach(k=>$('c-'+k).classList.toggle('ok',!!st[k]));$('c-res').textContent=nres()+' / 11 steps';$('c-res').classList.toggle('ok',nres()>=11);
 const acts=$('acts');let html='';$('why').textContent='';arrow.visible=false;const S1=$('step');
 if(!st.coat){S1.innerHTML='Safety first. Tap the <b>lab coat</b> hanging on the wall to put it on.';html=`<button class="go" data-a="coat">Put on lab coat</button>`;pointAt('coat')}
 else if(!st.glo){S1.innerHTML='Tap the <b>glove box</b> to put on gloves. Gloves stop amino acids from your skin getting onto the paper, and protect you from ninhydrin.';html=`<button class="go" data-a="gloves">Put on gloves</button>`;pointAt('gloves')}
 else if(!st.gog){S1.innerHTML='Tap the <b>safety goggles</b>. You will be using a solvent and ninhydrin spray.';html=`<button class="go" data-a="goggles">Put on goggles</button>`;pointAt('goggles')}
 else if(st.phase==='safety'){st.phase='A';st.a=0;return ui()}
 else if(st.phase==='A'){const P=ASTEP[st.a];S1.innerHTML=`Step ${st.a+1} of 8 · `+P[1];html=`<button class="go" data-a="${P[0]}">${P[2]}</button>`;if(st.a!==6)pointAt(P[0])}
 else if(st.phase==='B'){html=`<div class="mrow"><button data-a="look">${PV?'Hide the paper':'Look at the paper'}</button><button data-a="calc">Calculator</button></div>`;
  if(st.b===0){S1.innerHTML='Use the ruler to measure, in <b>cm</b>, from the <b>origin line</b> to the <b>solvent front</b>, and to the <b>centre</b> of each spot in lane <b>U</b>. Measure to the nearest mm (0.1 cm). Tap the close-up to place a guide line.';html=`<div class="mrow"><label>Solvent front <input id="in-f" type="number" step="0.1" inputmode="decimal" placeholder="cm"></label></div><div class="mrow"><label>U lower spot <input id="in-u1" type="number" step="0.1" inputmode="decimal" placeholder="cm"></label><label>U upper spot <input id="in-u2" type="number" step="0.1" inputmode="decimal" placeholder="cm"></label></div><div class="mrow"><button class="go" data-a="measure">Check</button></div>`+html}
  else if(st.b===1){const [f,u1,u2]=st.meas;S1.innerHTML=`Solvent front = <b>${f} cm</b>, U spots = <b>${u1} cm</b> and <b>${u2} cm</b>. Work out the <b>Rf value</b> of each U spot, to 2 decimal places.`;html=`<div class="mrow"><label>Rf lower <input id="in-r1" type="number" step="0.01" inputmode="decimal" placeholder="0.00"></label><label>Rf upper <input id="in-r2" type="number" step="0.01" inputmode="decimal" placeholder="0.00"></label><button class="go" data-a="rf">Check</button></div>`+html}
  else if(st.b===2){S1.innerHTML='Compare your Rf values with the known amino acids A, B and C. Which amino acid is each spot in <b>U</b>?';const opt='<option value="">choose…</option>'+Object.keys(AA_RF).map(k=>`<option>${k}</option>`).join('');html=`<div class="mrow"><label>Lower spot <select id="in-i1">${opt}</select></label><label>Upper spot <select id="in-i2">${opt}</select></label><button class="go" data-a="ident">Check</button></div>`+html}}
 else if(st.phase==='done'){S1.innerHTML='Practical complete! The unknown mixture contained <b>glycine</b> and <b>leucine</b>. Put the spray back, wash your hands, then try the exam questions.';html=`<button class="go" data-a="exam">Exam questions</button><button data-a="results">My results</button><button data-a="look">${PV?'Hide the paper':'Look at the paper'}</button>`}
 acts.innerHTML=html;S1.innerHTML=word(S1.innerHTML)};
// ---------- the paper close-up, with a ruler ----------
const PVD=document.createElement('div');PVD.id='pview';PVD.hidden=true;PVD.innerHTML='<canvas id="pv-c" width="430" height="640"></canvas><p id="pv-cap">Your chromatogram · ruler in cm, 0 on the origin line</p>';document.body.appendChild(PVD);
const PVS=document.createElement('style');PVS.textContent='#pview{position:fixed;left:max(12px,env(safe-area-inset-left));top:50%;transform:translateY(-50%);z-index:30;background:rgba(11,22,34,.92);border-radius:16px;padding:10px;box-shadow:0 14px 40px rgba(0,0,0,.5)}#pview canvas{display:block;height:min(72vh,640px);width:auto;border-radius:8px}#pview p{margin:6px 2px 0;color:#cbd5e1;font-size:12px}#calcw{position:fixed;right:max(12px,env(safe-area-inset-right));bottom:max(12px,env(safe-area-inset-bottom));z-index:31;background:#1f2937;border-radius:16px;padding:10px;width:220px;box-shadow:0 14px 40px rgba(0,0,0,.5)}#calcw .d{background:#c7d2b8;color:#111;font:700 22px ui-monospace,monospace;text-align:right;padding:8px 10px;border-radius:8px;min-height:30px;overflow:hidden}#calcw .k{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:8px}#calcw button{padding:10px 0;border-radius:8px;border:0;background:#374151;color:#fff;font:700 16px Inter,sans-serif;cursor:pointer}#calcw button.o{background:#f59e0b;color:#111}#calcw .x{position:absolute;top:-10px;right:-10px;width:28px;height:28px;padding:0;border-radius:50%;background:#ef4444}@media(max-width:700px){#pview{top:auto;bottom:max(10px,env(safe-area-inset-bottom));transform:none}#pview canvas{height:min(42vh,420px)}}';document.head.appendChild(PVS);
let PV=false;const pvc=$('pv-c').getContext('2d');
const drawPV=()=>{const K=35,ox=70,oy=22,W=PW*K,H=PH*K;pvc.fillStyle='#0b1622';pvc.fillRect(0,0,430,640);pvc.drawImage(PC,ox,oy,W,H);
 // ruler: 0 at the origin line, going up
 const rx=8,y0=oy+H-ORIG*K;pvc.fillStyle='#fef9c3';pvc.fillRect(rx,oy-6,52,H+12);pvc.strokeStyle='#111';pvc.fillStyle='#111';pvc.font='700 12px Inter,Arial';pvc.textAlign='right';
 for(let mm=-15;mm<=130;mm++){const y=y0-mm*K/10;if(y<oy-4||y>oy+H+4)continue;const L=mm%10===0?20:mm%5===0?13:7;pvc.lineWidth=mm%10===0?1.6:1;pvc.beginPath();pvc.moveTo(rx+52,y);pvc.lineTo(rx+52-L,y);pvc.stroke();if(mm%10===0&&mm>=0)pvc.fillText(String(mm/10),rx+30,y+4)}
 pvc.strokeStyle='rgba(250,204,21,.7)';pvc.setLineDash([4,4]);pvc.beginPath();pvc.moveTo(rx+52,y0);pvc.lineTo(ox+W,y0);pvc.stroke();pvc.setLineDash([]);
 if(GUIDE!=null){pvc.strokeStyle='#22d3ee';pvc.lineWidth=2;pvc.beginPath();pvc.moveTo(rx,GUIDE);pvc.lineTo(ox+W,GUIDE);pvc.stroke();pvc.lineWidth=1}};
let GUIDE=null;$('pv-c').addEventListener('click',e=>{const r=e.target.getBoundingClientRect();GUIDE=(e.clientY-r.top)*640/r.height;drawPV()});
const openPV=v=>{PV=v;PVD.hidden=!v;if(v)drawPV();ui()};
// ---------- calculator ----------
const CW=document.createElement('div');CW.id='calcw';CW.hidden=true;CW.innerHTML='<button class="x" data-k="close">×</button><div class="d" id="cd">0</div><div class="k">'+['7','8','9','÷','4','5','6','×','1','2','3','−','0','.','=','+','C','(',')','⌫'].map(k=>`<button data-k="${k}" class="${'÷×−+='.includes(k)?'o':''}">${k}</button>`).join('')+'</div>';document.body.appendChild(CW);
let cexp='';CW.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;if(k==='close'){CW.hidden=true;return}
 if(k==='C')cexp='';else if(k==='⌫')cexp=cexp.slice(0,-1);else if(k==='='){try{const v=Function('"use strict";return ('+cexp.replace(/÷/g,'/').replace(/×/g,'*').replace(/−/g,'-')+')')();cexp=String(Math.round(v*10000)/10000)}catch(_){cexp='Error'}}else{if(cexp==='Error')cexp='';cexp+=k}
 $('cd').textContent=cexp||'0'});
// ---------- hands, carrying, leaning ----------
const RHOFF=new THREE.Vector3(.035,-.015,.1);const handTo=(p,o=RHOFF)=>{if(RH.visible)RH.position.copy(C.worldToLocal(p.clone()).add(o))};
const LHOFF=new THREE.Vector3(-.05,.004,.1);const lhTo=p=>{if(LH.visible)LH.position.copy(C.worldToLocal(p.clone()).add(LHOFF))};
const handHome=()=>{const f=RH.position.clone(),g=LH.position.clone();tween(350,t=>LH.position.lerpVectors(g,HOME_L,ease(t)));return tween(350,t=>RH.position.lerpVectors(f,HOME_R,ease(t)))};
const carry=async(o,to,ms=600,lift=.05,H='R')=>{const ht=H==='R'?handTo:lhTo,HH=H==='R'?RH:LH,OFF=H==='R'?RHOFF:LHOFF;if(HH.visible){const h0=HH.position.clone(),h1=C.worldToLocal(o.position.clone()).add(OFF);if(h0.distanceTo(h1)>.01)await tween(Math.min(420,200+h0.distanceTo(h1)*900),t=>HH.position.lerpVectors(h0,h1,ease(t)))}const from=o.position.clone();return tween(ms,t=>{const e=ease(t);o.position.lerpVectors(from,to,e);o.position.y+=Math.sin(Math.PI*e)*lift;ht(o.position)})};
const leanTo=(tg,k,ms)=>{const fy=yaw,fp=pitch,k0=LEANK;const off=new THREE.Vector3(.03,.13,.15).applyAxisAngle(new THREE.Vector3(0,1,0),BYAW);LEANT.copy(tg).add(off);return tween(ms,t=>{const e=ease(t);LEANK=k0+(k-k0)*e;frame();if(k>0){const d2=tg.clone().sub(P0);yaw=fy+(wrapA(Math.atan2(-d2.x,-d2.z)-BYAW)-fy)*e;pitch=fp+(Math.atan2(-d2.y,Math.hypot(d2.x,d2.z))-fp)*e;frame()}})};
const goHome=()=>{const fy=yaw,fp=pitch;const tp=Math.atan2(P0.y-TOP,OZ+.02);return tween(600,t=>{yaw=fy+(0-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})};
// ---------- walking between stations (route avoids the benches, island and stools) ----------
const EYE_Y=1.6;const stationCam=(base,b)=>{const V=VIEWS[view],port=innerWidth<innerHeight;return new THREE.Vector3(base.x+Math.sin(b)*OZ,TOP+(port?V[0]+.1:V[0]),base.z+Math.cos(b)*OZ)};
const HOLD=[];const hold=(o,local)=>{C.attach(o);o.position.copy(local);HOLD.push(o)};const unhold=o=>{S.attach(o);HOLD.splice(HOLD.indexOf(o),1)};
const walk=async(pts,base,b)=>{arrow.visible=false;LEANK=0;const start=P0.clone();WALKP=start.clone();const a0=BYAW+yaw;BYAW=a0;yaw=0;const p0=pitch;
 const path=[start,...pts.map(([x,z])=>new THREE.Vector3(x,EYE_Y,z)),stationCam(base,b)];
 const turn=(to,ms,pt)=>{const f=BYAW,d=wrapA(to-f),pp=pitch;return tween(ms,t=>{BYAW=f+d*ease(t);if(pt!=null)pitch=pp+(pt-pp)*ease(t);frame()})};
 for(let i=0;i<path.length-1;i++){const A=path[i],B=path[i+1],dx=B.x-A.x,dz=B.z-A.z,dist=Math.hypot(dx,dz);
  if(dist>.05)await turn(Math.atan2(-dx,-dz),Math.min(700,250+Math.abs(wrapA(Math.atan2(-dx,-dz)-BYAW))*350),.22);
  await tween(Math.max(300,dist/1.2*1000),t=>{const e=i===0||i===path.length-2?ease(t):t;WALKP.lerpVectors(A,B,e);WALKP.y+=Math.sin(t*Math.PI*Math.max(1,Math.round(dist/.6)))*.012;frame()})}
 await turn(b,600,Math.atan2(path[path.length-1].y-TOP,OZ+.02));BASE.copy(base);BYAW=b;yaw=0;WALKP=null;frame()};
const ST_BENCH=new THREE.Vector3(0,0,0),ST_HOOD=new THREE.Vector3(-2.35,0,-.15),ST_OVEN=new THREE.Vector3(3.077,0,2.64);
const R_HOOD=[[0,.95],[-1.6,.95],[-2.35,.95]],R_OVEN=[[-2.35,1.1],[1.95,1.3],[1.95,2.64]],R_BACK=[[1.95,2.64],[1.95,1.3],[0,1.3],[0,.95]];
// ---------- actions ----------
const penTo=(p,ms=350)=>{const f=PEN.position.clone();return tween(ms,t=>{PEN.position.lerpVectors(f,p,ease(t));handTo(PEN.position)})};
const penUpright=()=>{const q=PEN.quaternion.clone();return tween(220,t=>PEN.quaternion.slerpQuaternions(q,PENQUP,ease(t)))};
const penHome=async()=>{await carry(PEN,PENHOME,500,.03);const q=PEN.quaternion.clone();await tween(200,t=>PEN.quaternion.slerpQuaternions(q,PENQ0,ease(t)))};
const penUp=p=>p.clone().add(PENOFF).add(new THREE.Vector3(0,.0004,0));// group position that puts the pencil tip on p
const waitCard=async(txt,ms,fn)=>{$('wait').firstElementChild.textContent=txt;$('wait').hidden=false;await tween(ms,t=>fn&&fn(t));$('wait').hidden=true};
const act=async(id)=>{if(st.busy)return;st.busy=1;keepWhy='';try{
 if(id==='coat'){if(!st.coat){await moveTo(coatG,C.position.clone().add(new THREE.Vector3(0,-.6,0)),800,.05);coatG.visible=false;coatTag.visible=false;st.coat=1;toast('Lab coat on and buttoned up')}}
 else if(id==='gloves'){if(!st.coat){toast('Lab coat first!')}else if(!st.glo){st.glo=1;[RH,LH].forEach(h=>{h.visible=true;const to=h.position.clone();h.position.y-=.3;moveTo(h,to,700,0)});toast('Gloves on')}}
 else if(id==='goggles'){if(!st.glo){toast('Gloves before goggles!')}else if(!st.gog){await moveTo(gogG,C.position.clone().add(new THREE.Vector3(0,-.05,-.1)),700,.05);gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on');st.gog=1;toast('Goggles on. Let’s run a chromatogram!');goHome()}}
 else if(!st.gog&&!['exam','results','calc'].includes(id)){toast('Finish the safety steps first')}
 else if(id==='calc'){CW.hidden=!CW.hidden}
 else if(id==='look'){openPV(!PV)}
 else if(st.phase==='A'&&st.a===0&&(id==='pencil'||id==='paper')){arrow.visible=false;paperTag.visible=false;leanTo(PAPERHOME,.6,600);const a=pw(16,cy(0)),b=pw(PC.width-16,cy(0));
  await penUpright();await carry(PEN,penUp(a),600,.04);await tween(1100,t=>{PEN.position.lerpVectors(penUp(a),penUp(b),t);handTo(PEN.position)});PS.line=1;drawPaper();
  await penHome();await handHome();await leanTo(PAPERHOME,0,500);goHome();done('line');st.a=1}
 else if(st.phase==='A'&&st.a===1&&(id==='cap'||id==='rack')){arrow.visible=false;leanTo(PAPERHOME.clone().add(new THREE.Vector3(.04,0,-.12)),.35,600);capT.position.copy(capG.position).add(new THREE.Vector3(0,.04,0));capT.visible=true;
  for(let i=0;i<4;i++){const T=RACKT[i];await carry(capT,T.clone().add(new THREE.Vector3(0,.06,0)),i?450:650,.03);await tween(260,t=>{capT.position.y=T.y+.06-.05*Math.sin(Math.PI*t);handTo(capT.position)});
   const S2=pw(LANES[i][2]*PX,cy(0)).add(new THREE.Vector3(0,.038,0));await carry(capT,S2.clone().add(new THREE.Vector3(0,.02,0)),550,.03);for(let k=0;k<2;k++)await tween(200,t=>{capT.position.y=S2.y+.02-.02*Math.sin(Math.PI*t);handTo(capT.position)});PS.spots=i+1;drawPaper()}
  capT.visible=false;await handHome();await leanTo(PAPERHOME,0,500);goHome();done('spot');keepWhy=STEPS[1][2]+' A clean capillary tube is used for each sample, so they do not mix.';st.a=2}
 else if(st.phase==='A'&&st.a===2&&(id==='tank'||id==='paper')){arrow.visible=false;await carry(lid,LIDOFF,600,.06,'L');await handHome();
  const IN=new THREE.Vector3(TKX,TOP+.004*TKS+.005+PH/200,TKZ),ABOVE=IN.clone().add(new THREE.Vector3(0,.14,0));const r0=paper.rotation.x;await carry(paper,ABOVE,800,.05);await tween(400,t=>{paper.rotation.x=r0*(1-ease(t));handTo(paper.position)});
  await carry(paper,IN,700,0);await handHome();await carry(lid,LIDON,600,.06,'L');await handHome();goHome();done('tank');st.a=3}
 else if(st.phase==='A'&&st.a===3&&(id==='tank'||id==='paper')){arrow.visible=false;leanTo(new THREE.Vector3(TKX,TOP+.08,TKZ),.45,700);let last=0;
  await waitCard('⏱ About 40 minutes later…',3200,t=>{PS.wet=(FRONT+.2)*t;if(t-last>.03||t===1){last=t;drawPaper()}});await leanTo(new THREE.Vector3(TKX,TOP+.08,TKZ),0,500);goHome();done('run');st.a=4}
 else if(st.phase==='A'&&st.a===4&&(id==='pencil'||id==='tank'||id==='paper')){arrow.visible=false;await carry(lid,LIDOFF,600,.06,'L');await handHome();const IN=paper.position.clone();
  await carry(paper,IN.clone().add(new THREE.Vector3(0,.14,0)),600,0);await tween(350,t=>{paper.rotation.x=-Math.PI/2*ease(t);handTo(paper.position)});await carry(paper,PAPERHOME,700,.03);await handHome();
  PS.wet=FRONT;drawPaper();leanTo(PAPERHOME,.6,600);const a=pw(16,cy(FRONT)),b=pw(PC.width-16,cy(FRONT));await penUpright();await carry(PEN,penUp(a),500,.04);await tween(900,t=>{PEN.position.lerpVectors(penUp(a),penUp(b),t);handTo(PEN.position)});PS.front=1;drawPaper();
  await penHome();await handHome();await carry(lid,LIDON,500,.05,'L');await handHome();await leanTo(PAPERHOME,0,500);await tween(900,t=>{PS.wet=FRONT*(1-t);drawPaper()});PS.wet=0;drawPaper();goHome();done('front');st.a=5}
 else if(st.phase==='A'&&st.a===5&&(id==='spray'||id==='paper')){arrow.visible=false;sprTag.visible=false;
  await carry(paper,paper.position.clone().add(new THREE.Vector3(0,.05,0)),300,0);hold(paper,new THREE.Vector3(.1,-.2,-.38));paper.rotation.set(-1.15,0,0);RH.position.copy(HOME_R);
  await carry(SPR,SPR.position.clone().add(new THREE.Vector3(0,.05,0)),300,0,'L');hold(SPR,new THREE.Vector3(-.12,-.2,-.36));SPR.rotation.set(0,0,0);
  await walk(R_HOOD,ST_HOOD,0);
  unhold(paper);flatPaper(paper.position.clone());await carry(paper,HOODP,600,.03);await handHome();
  unhold(SPR);const nozzle=HOODP.clone().add(new THREE.Vector3(-.09,.13,.05));leanTo(HOODP,.4,600);await carry(SPR,nozzle,600,.03,'L');SPR.rotation.z=-.5;
  const mm=new THREE.MeshBasicMaterial({color:0xf5f3ff,transparent:true,opacity:.5,depthWrite:false});const drops=[];for(let i=0;i<40;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.0018,6,4),mm);d.visible=false;S.add(d);drops.push([d,Math.random()*.6,new THREE.Vector3((Math.random()-.5)*.1,0,(Math.random()-.5)*.13)])}
  const top=box(SPR);const N0=new THREE.Vector3(top.max.x,top.max.y-.01,(top.min.z+top.max.z)/2);
  for(let k=0;k<3;k++){await tween(650,t=>{drops.forEach(([d,o,tg])=>{const u=(t-o*.5)/.5;d.visible=u>0&&u<1;if(d.visible){d.position.lerpVectors(N0,HOODP.clone().add(tg),u);mm.opacity=.5*(1-u*.5)}});lhTo(SPR.position)});PS.ninh=Math.min(1,PS.ninh+.34);drawPaper()}
  drops.forEach(([d])=>S.remove(d));PS.ninh=1;drawPaper();SPR.rotation.z=0;await carry(SPR,HOODP.clone().add(new THREE.Vector3(-.2,-.002,-.05)),600,.03,'L');await handHome();await leanTo(HOODP,0,500);goHome();done('spray');st.a=6}
 else if(st.phase==='A'&&st.a===6&&(id==='oven'||id==='paper')){arrow.visible=false;
  await carry(paper,HOODP.clone().add(new THREE.Vector3(0,.05,0)),300,0);hold(paper,new THREE.Vector3(.1,-.2,-.38));paper.rotation.set(-1.15,0,0);RH.position.copy(HOME_R);
  await walk(R_OVEN,ST_OVEN,-Math.PI/2);
  unhold(paper);const front=OVENP.clone().add(OVFRONT.clone().multiplyScalar(.26));leanTo(OVENP,.3,600);await ovenDoors(true);await carry(paper,front,600,.03);paper.rotation.set(-Math.PI/2,0,0);await carry(paper,OVENP.clone().add(new THREE.Vector3(0,-.01,0)),700,0);await handHome();await ovenDoors(false);
  await waitCard('⏱ 5 minutes at 100 °C…',1800);PS.dev=1;drawPaper();await ovenDoors(true);await carry(paper,front,600,0);ovenDoors(false);await leanTo(OVENP,0,400);done('heat');
  hold(paper,new THREE.Vector3(.1,-.2,-.38));paper.rotation.set(-1.15,0,0);RH.position.copy(HOME_R);toast('Purple spots! Back to your bench to circle them');
  await walk(R_BACK,ST_BENCH,0);unhold(paper);flatPaper(paper.position.clone());await carry(paper,PAPERHOME,700,.03);await handHome();goHome();st.a=7}
 else if(st.phase==='A'&&st.a===7&&(id==='pencil'||id==='paper')){arrow.visible=false;leanTo(PAPERHOME,.6,600);
  const spots=[];LANES.forEach(([,,x,ds])=>ds.forEach(d=>spots.push(pw(x*PX,cy(d)))));
  await penUpright();for(const c of spots){await carry(PEN,penUp(c.clone().add(new THREE.Vector3(.006,0,0))),350,.02);await tween(520,t=>{const a=t*Math.PI*2;PEN.position.copy(penUp(c.clone().add(new THREE.Vector3(Math.cos(a)*.006,0,Math.sin(a)*.005))));handTo(PEN.position)})}
  PS.circ=1;drawPaper();await penHome();await handHome();await leanTo(PAPERHOME,0,500);goHome();done('circle');st.phase='B';st.b=0;openPV(true)}
 else if(id==='measure'){const f=parseFloat($('in-f').value),u1=parseFloat($('in-u1').value),u2=parseFloat($('in-u2').value);
  if([f,u1,u2].some(isNaN))toast('Fill in all three distances in cm');else if(Math.abs(f-FRONT)>.2)toast('Check the solvent front: measure from the origin line (0) to the dashed pencil line');else{const [a,b]=[u1,u2].sort((x,y)=>x-y);if(Math.abs(a-2.0)>.2||Math.abs(b-6.0)>.2)toast('Check the U spots: measure from the origin line (0) to the centre of each circled spot');else{st.meas=[f,a,b];done('measure');st.b=1}}}
 else if(id==='rf'){const [f,a,b]=st.meas,r1=parseFloat($('in-r1').value),r2=parseFloat($('in-r2').value);const ok=(r,d)=>Math.abs(r-d/f)<=.015||Math.abs(r-d/FRONT)<=.02;
  if(isNaN(r1)||isNaN(r2))toast('Type both Rf values');else if(r1>1||r2>1)toast('Rf is always less than 1: divide the spot distance by the solvent front distance');else if(!ok(r1,a))toast(`Lower spot: ${a} ÷ ${f} = ?`);else if(!ok(r2,b))toast(`Upper spot: ${b} ÷ ${f} = ?`);else{done('rf');keepWhy=`Rf = ${a} ÷ ${f} = ${(a/f).toFixed(2)} and ${b} ÷ ${f} = ${(b/f).toFixed(2)}. `+STEPS[9][2];st.b=2}}
 else if(id==='ident'){const i1=$('in-i1').value,i2=$('in-i2').value;if(!i1||!i2)toast('Choose an amino acid for each spot');else if(i1!=='glycine')toast('Lower spot: which known amino acid travelled the same distance? Look at lanes A, B and C');else if(i2!=='leucine')toast('Upper spot: compare it with lanes A, B and C');else{done('ident');keepWhy='Lower spot Rf 0.25 matches A (glycine); upper spot Rf 0.75 matches B (leucine). '+STEPS[10][2];st.phase='done'}}
 else if(['pencil','cap','rack','tank','spray','oven','paper'].includes(id)){if(st.phase==='B'||st.phase==='done'){if(id==='paper')openPV(!PV);else toast('Your chromatogram is finished: use the paper close-up')}else toast('Not yet: follow the method card')}
 else if(id==='exam'){drawExam();$('ov-id').hidden=false}
 else if(id==='results'){drawRes();$('ov-res').hidden=false}
 }finally{st.busy=0;const k=keepWhy;ui();if(k&&!$('why').textContent)$('why').textContent=k}};
$('acts').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||st.busy)return;act(b.dataset.a)});
$('acts').addEventListener('keydown',e=>{if(e.key!=='Enter')return;const m={'in-f':'measure','in-u1':'measure','in-u2':'measure','in-r1':'rf','in-r2':'rf'}[e.target.id];if(m)act(m)});
// raycast taps
const ray=new THREE.Raycaster(),mv=new THREE.Vector2();
let down=null;R.domElement.addEventListener('pointerdown',e=>{down={x:e.clientX,y:e.clientY,yaw,pitch,drag:false};R.domElement.setPointerCapture?.(e.pointerId)});
R.domElement.addEventListener('pointermove',e=>{if(!down||WALKP)return;const dx=e.clientX-down.x,dy=e.clientY-down.y;if(Math.hypot(dx,dy)>8)down.drag=true;if(down.drag){yaw=down.yaw+dx/innerWidth*2.2;pitch=down.pitch-dy/innerHeight*1.6;frame()}});
R.domElement.addEventListener('pointerup',e=>{const d=down;down=null;if(!d||d.drag)return;mv.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight)*2+1);ray.setFromCamera(mv,C);const hit=ray.intersectObjects(clickable.filter(o=>o.visible),true)[0];if(!hit)return;let o=hit.object;while(o&&!o.userData.id)o=o.parent;if(!o)return;act(o.userData.id)});
// results + exam
const drawRes=()=>{$('rt').innerHTML=(st.meas?`<p style="margin:0 0 10px"><b>Your results:</b> solvent front ${st.meas[0]} cm · U spots ${st.meas[1]} cm and ${st.meas[2]} cm · Rf ${(st.meas[1]/st.meas[0]).toFixed(2)} and ${(st.meas[2]/st.meas[0]).toFixed(2)}</p>`:'')+'<div class="scroll"><table><tr><th></th><th>Step</th><th>Why it matters</th></tr>'+STEPS.map(r=>{const f=st.done[r[0]];return `<tr><td>${f?'✅':'⬜'}</td><td>${r[1]}</td><td>${f?r[2]:'<span style="color:#64748b">Not done yet</span>'}</td></tr>`}).join('')+'</table></div>'};
const drawExam=()=>{$('exam').innerHTML=QS.map(([q,o],i)=>`<div class="q" data-q="${i}"><p>${i+1}. ${q}</p>${o.map((x,j)=>`<button data-j="${j}">${x}</button>`).join('')}</div>`).join('')};
$('b-res').onclick=()=>{drawRes();$('ov-res').hidden=false};$('b-id').onclick=()=>{drawExam();$('ov-id').hidden=false};
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{b.closest('.ov').hidden=true;ui()});
$('exam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const q=b.closest('.q');const i=+q.dataset.q;q.querySelectorAll('button').forEach((x,j)=>{x.disabled=true;if(j===QS[i][2])x.classList.add('right')});if(+b.dataset.j!==QS[i][2])b.classList.add('wrong')});
$('b-view').onclick=goHome;$('b-cam').textContent='View: '+view;$('b-cam').onclick=()=>{const ks=Object.keys(VIEWS);view=ks[(ks.indexOf(view)+1)%ks.length];$('b-cam').textContent='View: '+view;frame();goHome()};
const setVis=()=>{HOLD.slice().forEach(unhold);Object.assign(PS,{line:0,spots:0,wet:0,front:0,dev:0,circ:0,ninh:0});paper.visible=true;flatPaper(PAPERHOME);drawPaper();lid.position.copy(LIDON);SPR.position.copy(SPRHOME);SPR.rotation.set(0,0,0);sprTag.visible=true;paperTag.visible=true;capT.visible=false;
 PEN.position.copy(PENHOME);PEN.quaternion.copy(PENQ0);OVD.forEach(d=>d.pv.rotation.y=d.shut);BASE.set(0,0,0);BYAW=0;WALKP=null;LEANK=0;yaw=0;frame()};
const resetAll=()=>{openPV(false);CW.hidden=true;st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,done:{},busy:0,meas:null};gogG.visible=true;gogTag.visible=true;coatG.visible=true;coatTag.visible=true;place(coatG,2.099,TOP-.34,-.55,0);place(gogG,.231,TOP,.226,-.4);$('vig').classList.remove('on');RH.visible=LH.visible=false;setVis();goHome();ui()};
$('b-reset').onclick=resetAll;
// restore saved progress (the run restarts from the first step, safety kept)
if(st.coat){coatG.visible=false;coatTag.visible=false}if(st.gog){gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on')}if(st.glo){RH.visible=LH.visible=true}
if(st.phase!=='safety'){st.phase='A';st.a=0;st.b=0;st.done={};st.meas=null}setVis();
ui();$('load').hidden=true;window.READY=1;setTimeout(()=>toast(TOUCH?'Drag to look around the lab':'Click and drag to look around the lab'),700);
"""
tail=seg('// ---------- loop','</script>')
tail=tail.replace("R.render(S,C)})();","R.clear();C.layers.set(0);R.render(S,C);if(!EYE){R.clearDepth();const bg=S.background;S.background=null;C.layers.set(1);R.render(S,C);S.background=bg;C.layers.set(0)}})();")
assert 'clearDepth' in tail
tail=re.sub(r"window\.LAB=\{.*?\};","window.LAB={look:(y,p)=>{yaw=y;pitch=p;frame()},act,st:()=>st,ui,PS,openPV,walkState:()=>({BASE,BYAW,P0,WALKP})};",tail,flags=re.S)
assert 'openPV' in tail
rest='\n'.join(L[next(k for k,l in enumerate(L) if l.startswith('</script>')):])
out='\n'.join([head,data,render,bench,safety,camera,tweens,ui,tail,rest])
import os
out=out.replace('EDGE0',os.environ.get('EDGE','Math.PI/2'))
open(S+'/lab-chrom/index.html','w').write(out)
print(len(out))
