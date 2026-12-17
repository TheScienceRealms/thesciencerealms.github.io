import re
S='/tmp/claude-0/s/271588687082/scratchpad'
src=open(S+'/lab-food/index.html').read()
L=src.split('\n')
def seg(a,b):
    i=next(k for k,l in enumerate(L) if l.startswith(a)); j=next(k for k,l in enumerate(L) if k>i and l.startswith(b)); return '\n'.join(L[i:j])
head='\n'.join(L[:next(k for k,l in enumerate(L) if l.startswith('// ---------- data'))])
head=head.replace('<title>Food Tests Lab</title>','<title>Enzymes Lab</title>')
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="A playable 3D school lab for AS Biology enzymes. Find the effect of temperature on amylase with iodine and a spotting tile, calculate rates, find the optimum, use a colorimeter and immobilise an enzyme in alginate beads.">',head)
head=head.replace('QUIZTOPLASM · 3D PRACTICAL 1 · CCEA 1.1.8</small><h1>Biochemical tests</h1>','QUIZTOPLASM · 3D PRACTICAL 3 · CCEA 1.2.6</small><h1>Enzymes: temperature and amylase</h1>')
head=head.replace('<span class="chip" id="c-res">0 / 30 results</span>','<span class="chip" id="c-res">0 / 9 steps</span>')
head=head.replace('<button id="b-res">Results table</button><button id="b-id">Identify samples</button>','<button id="b-res">My results</button><button id="b-id">Exam questions</button>')
head=re.sub(r'<div class="ov" id="ov-res".*?</div></div>\n','<div class="ov" id="ov-res" hidden><div class="card"><h2>My results</h2><div id="rt"></div><p style="margin-top:12px"><button class="go" data-close>Back to the bench</button></p></div></div>\n<div class="ov" id="ov-g" hidden><div class="card"><h2>Plot your results</h2><p id="gtxt" style="margin:0 0 8px"></p><canvas id="gcv" width="680" height="430" style="width:100%;max-width:680px;touch-action:none;cursor:crosshair;background:#fff;border-radius:10px;display:block"></canvas><div id="gacts" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px"></div><div id="gtab"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p></div></div>\n',head,flags=re.S)
head=re.sub(r'<div class="ov" id="ov-id".*?</div></div>\n','<div class="ov" id="ov-id" hidden><div class="card"><h2>Exam questions</h2><p style="color:var(--muted);margin:0 0 6px">AS-style questions on enzymes. Choose an answer to see if you are right.</p><div id="exam"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p>\n<p class="credit">3D models: lab bench, fume hood, fridge, eye wash, skeleton, microscope, beaker set, Bunsen burner, centrifuge, flammables cabinet, hot plate stirrer, analytical balance, anatomical heart, DNA and glucose by vinish.dev (CC BY 4.0); biosafety cabinet, colorimeter (spectrophotometer), syringe, pipette, iodine bottle, water bath, stopwatch, thermometer, gloves, goggles and lab coat from mint.gg (CC0); drying oven by GokouFG, calculator by niilo.poutanen, island bench by its_amdk, lab cabinet by tboiston, wall cupboard by ChelseaM, glass cabinet by nakedsingularity, whiteboards by Reflex_Entertainment and EwanLejkowski, lab stools by conndavis20, fire extinguisher by loichuet1 (all Sketchfab, CC BY 4.0). Beaker by itschemistry2 (Sketchfab, CC BY 4.0). Test tubes, spotting tile, beads and wall posters drawn in code.</p></div></div>\n',head,flags=re.S)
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
const STEPS=[['equil','Tubes warmed in the water bath first','The starch and amylase are left in the water bath for 5 minutes so they are at the set temperature before they are mixed. Otherwise the reaction would start at room temperature.'],
 ['iodine','Iodine added to the spotting tile','Each well holds a drop of iodine. Iodine turns blue-black when starch is present, and stays orange-brown once all the starch has been broken down.'],
 ['mix','Mixed and stopwatch started','The stopwatch is started the moment the amylase is added to the starch, so every temperature is timed from the same point.'],
 ['sample','Sampled every 30 s until no starch was left','A drop of the mixture goes into a new well every 30 s. The end point is the first well that stays orange-brown: all the starch has been hydrolysed to maltose. The pipette is rinsed between samples and the same volume is used each time.'],
 ['temps','Repeated at 20, 30, 40, 50 and 60 °C','Only the temperature is changed. The starch and amylase concentrations, the volumes and the pH (a buffer) are kept the same so it is a fair test. Repeats at each temperature give a mean and make the results more reliable.'],
 ['rate','Rates calculated','Rate = 1000 ÷ time taken. A shorter time means a faster rate. At 60 °C there was no end point, so the rate is 0.'],
 ['opt','Optimum temperature found','The rate rises up to about 40 °C because the enzyme and substrate molecules have more kinetic energy and collide more often, forming more enzyme–substrate complexes. Above the optimum, bonds holding the tertiary structure break, the active site changes shape and the enzyme is denatured.'],
 ['col','Colorimeter readings taken','A colorimeter measures how much light the blue-black starch–iodine colour absorbs. As the amylase breaks down the starch, the absorbance falls. It gives a number instead of judging colours by eye, so it is more objective.'],
 ['beads','Enzyme immobilised in alginate beads','Dripping sodium alginate mixed with the enzyme into calcium chloride traps the enzyme in jelly beads. Immobilised enzymes can be reused, are more stable at higher temperatures and pH, and do not contaminate the product.']];
const TEMPS=[20,30,40,50,60],TIME={20:300,30:180,40:90,50:150,60:null};// time to end point (s); 60 °C: no end point (denatured)
const RATE=t=>TIME[t]?1000/TIME[t]:0;
const ABS=[[0,1.20],[1,0.86],[2,0.55],[3,0.31],[4,0.14],[5,0.06]];
const QS=[["Why are the starch and amylase left in the water bath for 5 minutes before mixing?",["So they are at the set temperature before the reaction starts","So the amylase can multiply","So the iodine works better"],0],
 ["Why does the rate fall above about 40 °C?",["Bonds in the tertiary structure break, the active site changes shape and the enzyme is denatured","The enzyme runs out of energy","The starch turns into iodine"],0],
 ["At 30 °C the time to the end point was 180 s. What is the rate (1000 ÷ time)?",["5.6","0.18","180"],0],
 ["Which of these must be kept the same in this investigation?",["The concentration of amylase","The temperature","The time taken to reach the end point"],0],
 ["Why is a colorimeter better than judging the colour by eye?",["It gives a quantitative, objective reading","It makes the reaction faster","It stops the enzyme being denatured"],0],
 ["Give one advantage of using an immobilised enzyme.",["It can be reused and does not contaminate the product","It always works faster than a free enzyme","It does not need a substrate"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,run:0,res:{},rates:null,done:{},busy:0};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,a:st.a,b:st.b,run:st.run,res:st.res,done:st.done}));
"""
render=seg('// ---------- renderer','// ---------- bench objects')
render=re.sub(r"let bench,glove,.*?;\ntry\{\[bench.*?\]=await Promise\.all\(\[.*?\]\.map\(load\)\)\}",
 "let bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,oven,rackM,calc,bathM,stopw,thermo,colm,syr,pip,iod,beakerM,cabM,wcupM,gcabM,wbWall,wbMob,flam,bsc,ext,isl,bset,hps,cent,abal,stool,bun;\ntry{[bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,oven,rackM,calc,bathM,stopw,thermo,colm,syr,pip,iod,beakerM,cabM,wcupM,gcabM,wbWall,wbMob,flam,bsc,ext,isl,bset,hps,cent,abal,stool,bun]=await Promise.all(['v-lab-bench','m-disposable-nitrile-glove','m-lab-safety-goggles','v-fume-hood','v-lab-fridge','v-eyewash-station','m-white-lab-coat','anatomical-human-heart','salt-crystal-lattice-model','dna-double-helix-model','glucose-molecule-model','hanging-classroom-skeleton','v-microscope','m-lab-oven','v-test-tube-rack','s-calculator','m-laboratory-water-bath','m-stopwatch','m-glass-lab-thermometer','m-lab-spectrophotometer','m-plastic-medical-syringe','m-laboratory-pipette','m-glass-dropper-bottle','s-beaker','s-lab-cabinet','s-wall-cupboard','s-glass-cabinet','s-whiteboard-wall','s-whiteboard-mobile','v-flammables-cabinet','m-biosafety-cabinet','s-fire-extinguisher','s-island-bench','v-beaker-set','v-hot-plate-stirrer','m-benchtop-lab-centrifuge','v-analytical-balance','s-lab-stool','v-bunsen-burner'].map(load))}",render,flags=re.S)
assert 'm-lab-spectrophotometer' in render
# spec-gloss models (the potato): use their first texture
a="const g=await new Promise((ok,no)=>L.parse(toGLB(j),'',ok,no));"
assert a in render
render=render.replace(a,"const sg=(j.extensionsUsed||[]).includes('KHR_materials_pbrSpecularGlossiness');"+a+"if(sg){try{const t=await g.parser.getDependency('texture',0);t.colorSpace=THREE.SRGBColorSpace;t.flipY=false;g.scene.traverse(o=>{if(o.isMesh)o.material=new THREE.MeshStandardMaterial({map:t,roughness:.8})})}catch(e){}}")
render=render.replace("['Benedict’s: blue → green → yellow →','              orange → brick red','Biuret: blue → lilac','Iodine: yellow-brown → blue-black','Emulsion: clear → milky'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Always include a water control!',40,500)",
 "['Interphase → Prophase → Metaphase','→ Anaphase → Telophase','Mitotic index =','   cells in mitosis ÷ total cells'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Hot HCl: wear goggles!',40,470)")
render=render.replace("g.fillText('Food tests',40,80)","g.fillText('Enzymes',40,80)")
render=render.replace('wbm.rotation.y=Math.PI/2;S.add(wbm)}','wbm.rotation.y=Math.PI/2}')
render=render.replace('wall(14,3.2,3.4,3,-Math.PI/2);','wall(14,3.2,3.4,3,-Math.PI/2);wall(14,3.2,.1,5.9,Math.PI);')
assert 'wall(14,3.2,.1,5.9' in render
assert 'Enzymes' in render
render=render.replace('const NMOD=16;','const NMOD=40;')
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
 m.updateMatrixWorld(true);fitMax(m,.45);const g=centre(m);g.position.set(3.0,TOP,2.64);g.rotation.y=-Math.PI/2;g.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});S.add(g);return g})();
reg(ovenG,'oven');ovenG.updateMatrixWorld(true);const ovB=box(ovenG);const OVENP=ovB.getCenter(new THREE.Vector3());const OVFRONT=new THREE.Vector3(-1,0,0);tag('Drying oven',OVENP.x,ovB.max.y+.06,OVENP.z,'#fde68a',.8);
const ovenDoors=(open,ms=700)=>Promise.all(OVD.map(d=>{const a=d.pv.rotation.y,b=open?d.open:d.shut;return tween(ms,t=>{d.pv.rotation.y=a+(b-a)*ease(t)})}));
[[gcabM,1.9,-2.661,4.19,1.571,-.89],[cabM,.95,-2.994,2.595,1.571,-.89],[wcupM,.8,-2.991,2.602,1.571,.57],[wbWall,1.5,-3.148,1.147,1.309,.05],[stool,.72,2.364,3.797,-1.047,-.89],[stool,.72,2.319,2.287,-1.833,-.89],[bset,.18,-3.002,2.395,.785,-.16],[bun,.3,-2.966,2.718,1.571,-.16,1.21],
 [flam,1.1,-1.745,5.582,3.142,-.89,1.773],[wbMob,1.5,2.226,5.093,3.666,-.89,1.002],[bsc,1.6,-.166,5.546,3.142,-.89,1.1],[ext,.55,.72,5.741,3.142,-.89,1.21],[isl,1.8,.1,3,0,-.89],[micro,.32,.211,2.454,1.833,-.026,1.034],[bset,.18,-.113,2.706,3.142,-.026],[hps,.22,.04,3.049,4.713,-.026,1.21],[cent,.28,.206,3.396,1.833,-.026,1.001],[abal,.3,.094,3.707,4.713,-.026],
 [stool,.72,-.55,2.5,1.571,-.89],[stool,.72,-.55,3.35,1.709,-.89],[stool,.72,.732,2.457,-1.347,-.89],[stool,.72,.694,3.467,1.247,-.89]].forEach(([m,l,x,z,ry,lf,s])=>PXo(m,l,x,z,ry,lf,s||1));
[['pTable',3.396,3.002,-1.571,.66,1.949],['pRules',.97,5.883,3.142,.39,1.773],['pHazard',2.417,5.804,3.142,.425,1.611],['pMitosis',-3.168,4.154,1.571,1.125,1.101],['pAmino',-3.197,3.202,1.571,1.125,1.1],['pCell',-3.184,5.16,1.571,1.12,1.21]].forEach(([k,x,z,ry,lf,s])=>{const g=LIB[k]();g.position.set(x,TOP+lf,z);g.rotation.y=ry;g.scale.setScalar(s);S.add(g)});

// ---- bench 1: enzymes kit (Studio layout) ----
const bathG=G(bathM,.19,-.3,-.08);const bB=box(bathG);reg(bathG,'bath');const BATHT=new THREE.Vector3((bB.min.x+bB.max.x)/2,bB.max.y,(bB.min.z+bB.max.z)/2);
const bathTagC=document.createElement('canvas');bathTagC.width=320;bathTagC.height=72;const bathTex=new THREE.CanvasTexture(bathTagC);bathTex.colorSpace=THREE.SRGBColorSpace;
const bathTag=new THREE.Sprite(new THREE.SpriteMaterial({map:bathTex,depthTest:false}));bathTag.scale.set(.16,.036,1);bathTag.position.set(BATHT.x,BATHT.y+.06,BATHT.z);bathTag.renderOrder=5;S.add(bathTag);
const setBath=t=>{const g=bathTagC.getContext('2d');g.clearRect(0,0,320,72);g.fillStyle='#fde68a';g.beginPath();g.roundRect(4,4,312,64,32);g.fill();g.fillStyle='#0b1622';g.font='800 32px Inter,system-ui,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('Water bath '+t+' °C',160,38);bathTex.needsUpdate=true};setBath(20);
const rackG=G(rackM,.21,-.03,-.08);const rkB=box(rackG);tag('Starch + amylase',-.03,rkB.max.y+.04,-.08,'#ede9fe',.75);
const RSLOT=i=>new THREE.Vector3(rkB.min.x+(rkB.max.x-rkB.min.x)*(.25+i*.18),rkB.max.y-.075,rkB.max.z-.012);
const mkTube=(col,lev)=>{const g=new THREE.Group();const t=new THREE.Mesh(new THREE.CylinderGeometry(.009,.009,.11,18,1,true),glassM());t.position.y=.055;g.add(t);const b=new THREE.Mesh(new THREE.SphereGeometry(.009,14,8,0,Math.PI*2,Math.PI/2,Math.PI/2),glassM());b.position.y=.0;g.add(b);
 const l=new THREE.Mesh(new THREE.CylinderGeometry(.0083,.0083,1,18),new THREE.MeshStandardMaterial({color:col,transparent:true,opacity:.75,roughness:.2}));l.geometry.translate(0,.5,0);l.scale.y=lev;l.position.y=.001;g.add(l);g.userData.liq=l;S.add(g);return g};
const TS=mkTube(0xf5f5f4,.045),TA=mkTube(0xfde68a,.02);const SHOME=RSLOT(1),AHOME=RSLOT(2);TS.position.copy(SHOME);TA.position.copy(AHOME);reg(TS,'rack');reg(TA,'rack');
const BIN=i=>BATHT.clone().add(new THREE.Vector3(-.035+i*.07,-.07,0));
// spotting tile with 12 wells (3 × 4)
const tileG=new THREE.Group();{const t=new THREE.Mesh(new THREE.BoxGeometry(.16,.012,.11),M(0xffffff,{roughness:.3}));t.position.y=.006;t.castShadow=true;t.receiveShadow=true;tileG.add(t)}
const WELLS=[];for(let i=0;i<12;i++){const w=new THREE.Mesh(new THREE.CircleGeometry(.011,24),new THREE.MeshStandardMaterial({color:0xe5e7eb,roughness:.25}));w.rotation.x=-Math.PI/2;w.position.set(-.06+(i%4)*.04,.0125,-.03+Math.floor(i/4)*.03);tileG.add(w);WELLS.push(w)}
tileG.position.set(0,TOP,.2);S.add(reg(tileG,'tile'));tag('Spotting tile',0,TOP+.04,.26,'#f1f5f9',.7);
const WCOL={empty:0xe5e7eb,iod:0xc2702a,blue:0x1e1b4b,mid:0x5b3a52};const setWell=(i,c)=>WELLS[i].material.color.set(WCOL[c]||c);const wellW=i=>tileG.localToWorld(WELLS[i].position.clone());
const IOD=G(iod,.07,.15,.12);reg(IOD,'iodine');tag('Iodine',.15,TOP+.1,.12,'#fde68a',.7);
const PIP=PXo(pip,.16,.154,.26,.924,0,1,1);reg(PIP,'pipette');const PIPHOME=PIP.position.clone(),PIPQ0=PIP.quaternion.clone();tag('Pipette',.17,TOP+.03,.3,'#e0f2fe',.7);
const SW=PXo(stopw,.07,.145,-.007,-.3,0);reg(SW,'stopwatch');const swB=box(SW);
const swC=document.createElement('canvas');swC.width=256;swC.height=72;const swTex=new THREE.CanvasTexture(swC);swTex.colorSpace=THREE.SRGBColorSpace;const swTag=new THREE.Sprite(new THREE.SpriteMaterial({map:swTex,depthTest:false}));swTag.scale.set(.09,.025,1);swTag.position.set(.145,swB.max.y+.035,-.007);swTag.renderOrder=5;S.add(swTag);
const setSW=sec=>{const g=swC.getContext('2d');g.clearRect(0,0,256,72);g.fillStyle='#0b1622';g.beginPath();g.roundRect(4,4,248,64,18);g.fill();g.fillStyle='#4ade80';g.font='700 40px ui-monospace,monospace';g.textAlign='center';g.textBaseline='middle';g.fillText(Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0'),128,38);swTex.needsUpdate=true};setSW(0);
PXo(thermo,.2,-.17,-.047,0,0);
const COL=PXo(colm,.3,.364,-.03,-.35,0);reg(COL,'col');const colB=box(COL);tag('Colorimeter',.364,colB.max.y+.04,-.03,'#e0f2fe',.8);
const SYR=PXo(syr,.12,-.146,.238,.2,0,1.1,1);reg(SYR,'syringe');const SYRHOME=SYR.position.clone(),SYRQ0=SYR.quaternion.clone();tag('Syringe: alginate + enzyme',-.146,TOP+.03,.29,'#dcfce7',.7);
const CAB=PXo(beakerM,.12,-.238,.114,0,0,.83);const cabB=box(CAB);const CAP=new THREE.Vector3((cabB.min.x+cabB.max.x)/2,cabB.max.y,(cabB.min.z+cabB.max.z)/2);tag('Calcium chloride',-.238,cabB.max.y+.04,.114,'#e0f2fe',.7);
const caw=new THREE.Mesh(new THREE.CylinderGeometry(.033,.033,.045,24),new THREE.MeshStandardMaterial({color:0xe0f2fe,transparent:true,opacity:.35}));caw.position.set(CAP.x,TOP+.026,CAP.z);S.add(caw);
const CALC=PXo(calc,.165,-.276,.257,.25,0,.911,1);reg(CALC,'calc');
const BEADS=[];
"""
safety=seg('// safety kit: goggles','// ---------- camera framing')
safety=safety.replace("place(gogG,-.184,TOP,.252,.25)","place(gogG,.3,TOP,.25,-.4)").replace("tag('Goggles',-.184,TOP+.07,.252,'#fde68a')","tag('Goggles',.3,TOP+.07,.25,'#fde68a')")
assert '.3,TOP,.25' in safety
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
const NAMES={coat:'▼ Lab coat',gloves:'▼ Gloves',goggles:'▼ Goggles',rack:'▼ Starch + amylase',iodine:'▼ Iodine',pipette:'▼ Pipette',col:'▼ Colorimeter',syringe:'▼ Syringe',calc:'▼ Calculator'};
const pointAt=id=>{const o=clickable.find(c=>c.userData.id===id);if(!o){arrow.visible=false;return}const b=box(o);aim(new THREE.Vector3((b.min.x+b.max.x)/2,b.max.y,(b.min.z+b.max.z)/2),NAMES[id]||'▼ here')};
const done=id=>{if(st.done[id])return;st.done[id]=1;const s=STEPS.find(x=>x[0]===id);toast('✓ '+s[1]);keepWhy=s[2]};
const ASTEP=[['rack','Your first run is at <b>20 °C</b>. Tap the <b>starch and amylase</b> tubes to stand them in the water bath for 5 minutes.','Warm the tubes'],
 ['iodine','Tap the <b>iodine</b> to put one drop in each well of the spotting tile.','Add iodine to the tile'],
 ['rack','Tap the tubes to pour the <b>amylase</b> into the <b>starch</b>, and start the stopwatch straight away.','Mix and start timing'],
 ['pipette','Every <b>30 s</b>, put a drop of the mixture into the next well. Stop when a well <b>stays orange-brown</b>. Tap the pipette.','Take samples']];
const ui=()=>{['coat','gog','glo'].forEach(k=>$('c-'+k).classList.toggle('ok',!!st[k]));$('c-res').textContent=nres()+' / 9 steps';$('c-res').classList.toggle('ok',nres()>=9);
 const acts=$('acts');let html='';$('why').textContent='';arrow.visible=false;const S1=$('step');const rv=`<button data-a="rv">${RV?'Hide results':'Results table'}</button><button data-a="calc">Calculator</button>`;
 if(!st.coat){S1.innerHTML='Safety first. Tap the <b>lab coat</b> hanging on the wall to put it on.';html=`<button class="go" data-a="coat">Put on lab coat</button>`;pointAt('coat')}
 else if(!st.glo){S1.innerHTML='Tap the <b>glove box</b> to put on gloves. Iodine stains skin, and amylase can irritate it.';html=`<button class="go" data-a="gloves">Put on gloves</button>`;pointAt('gloves')}
 else if(!st.gog){S1.innerHTML='Tap the <b>safety goggles</b>. Iodine and enzyme solutions must not get in your eyes.';html=`<button class="go" data-a="goggles">Put on goggles</button>`;pointAt('goggles')}
 else if(st.phase==='safety'){st.phase='A';st.a=0;return ui()}
 else if(st.phase==='A'&&st.a<4){const P=ASTEP[st.a];S1.innerHTML=`Step ${st.a+1} of 5 · `+P[1];html=`<button class="go" data-a="${P[0]}">${P[2]}</button>`;pointAt(P[0])}
 else if(st.phase==='A'){const T=TEMPS[st.run];S1.innerHTML=`Step 5 of 5 · Repeat the same method at <b>${T} °C</b>. Keep everything else the same: the same volumes and concentrations of starch and amylase, and the same pH.`;html=`<button class="go" data-a="repeat">Run at ${T} °C</button>`+rv}
 else if(st.phase==='B'&&st.b===0){S1.innerHTML='Work out the <b>rate</b> at each temperature: <b>rate = 1000 ÷ time</b> (to 1 decimal place). If there was no end point, the rate is 0.';
  html='<div class="mrow">'+TEMPS.map(t=>`<label>${t} °C (${TIME[t]?TIME[t]+' s':'no end point'}) <input id="in-r${t}" type="number" step="0.1" inputmode="decimal" placeholder="rate" style="width:70px"></label>`).join('')+'</div><div class="mrow"><button class="go" data-a="rates">Check</button></div>'+rv}
 else if(st.phase==='B'){S1.innerHTML='Look at your graph. What is the <b>optimum temperature</b> for this amylase?';html=`<div class="mrow"><select id="in-opt"><option value="">choose…</option>${TEMPS.map(t=>`<option>${t}</option>`).join('')}</select> °C <button class="go" data-a="opt">Check</button></div>`+rv}
 else if(st.phase==='C'&&!st.done.col&&st.b<3){S1.innerHTML='A <b>colorimeter</b> gives a number instead of judging colour by eye. At 40 °C, a sample mixed with iodine is put in the colorimeter every minute. Tap the <b>colorimeter</b>.';html=`<button class="go" data-a="col">Take colorimeter readings</button>`+rv;pointAt('col')}
 else if(st.phase==='C'){S1.innerHTML='The <b>absorbance</b> falls over time. Why?';html=`<div class="mrow" style="flex-direction:column;align-items:stretch">${CQ.map((o,i)=>`<button data-a="cq" data-i="${i}">${o}</button>`).join('')}</div>`+rv}
 else if(st.phase==='D'){S1.innerHTML='Finally, <b>immobilise</b> the enzyme. The syringe holds sodium alginate mixed with amylase. Tap the <b>syringe</b> to drip it into the calcium chloride.';html=`<button class="go" data-a="syringe">Make beads</button>`+rv;pointAt('syringe')}
 else if(st.phase==='done'){S1.innerHTML='Practical complete! The optimum temperature was about <b>40 °C</b>. Rinse the glassware and wash your hands, then try the exam questions.';html=`<button class="go" data-a="exam">Exam questions</button><button data-a="results">My results</button>`+rv}
 acts.innerHTML=html;S1.innerHTML=word(S1.innerHTML)};
const CQ0=[['The starch is being broken down, so there is less blue-black starch–iodine colour',1],['The amylase is being used up in the reaction',0],['The iodine evaporates from the cuvette',0]];const CQ=CQ0.map(x=>x[0]).sort(()=>Math.random()-.5);
// ---------- results card (table + graph) ----------
const RVD=document.createElement('div');RVD.id='pview';RVD.hidden=true;RVD.innerHTML='<canvas id="rv-c" width="700" height="560"></canvas>';document.body.appendChild(RVD);
const RVS=document.createElement('style');RVS.textContent='#pview{position:fixed;left:max(12px,env(safe-area-inset-left));top:50%;transform:translateY(-50%);z-index:20;background:rgba(11,22,34,.94);border-radius:16px;padding:10px;box-shadow:0 14px 40px rgba(0,0,0,.5)}#pview canvas{display:block;height:auto;width:min(46vw,700px);max-height:70vh;border-radius:8px}@media(max-width:700px){#pview{top:auto;bottom:max(10px,env(safe-area-inset-bottom));transform:none}#pview canvas{width:calc(100vw - 40px);max-height:40vh;object-fit:contain}}';document.head.appendChild(RVS);
let RV=false;const rvc=$('rv-c').getContext('2d');
const drawRV=()=>{const g=rvc;g.fillStyle='#fbfaf5';g.fillRect(0,0,700,560);g.fillStyle='#0b1622';g.font='800 20px Inter,Arial';g.textAlign='left';g.fillText('Effect of temperature on amylase',16,30);
 g.font='700 14px Inter,Arial';['Temp / °C','Time / s','Rate (1000 ÷ t)'].forEach((h,i)=>g.fillText(h,16+i*150,58));g.strokeStyle='#cbd5e1';g.beginPath();g.moveTo(14,66);g.lineTo(470,66);g.stroke();
 g.font='600 14px Inter,Arial';TEMPS.forEach((t,i)=>{const y=86+i*22;const has=t in st.res;g.fillStyle='#111';g.fillText(String(t),16,y);g.fillText(has?(st.res[t]?String(st.res[t]):'none (>360)'):'–',166,y);g.fillText(st.rates?String(st.rates[i]):'–',316,y)});
 // graph
 const X0=60,Y0=510,W=420,H=290,xm=70,ym=12;g.strokeStyle='#111';g.lineWidth=1.5;g.beginPath();g.moveTo(X0,Y0-H);g.lineTo(X0,Y0);g.lineTo(X0+W,Y0);g.stroke();g.font='600 12px Inter,Arial';g.fillStyle='#111';g.textAlign='center';
 for(let t=0;t<=70;t+=10){const x=X0+t/xm*W;g.fillText(String(t),x,Y0+16);g.strokeStyle='#e5e7eb';g.beginPath();g.moveTo(x,Y0);g.lineTo(x,Y0-H);g.stroke()}g.textAlign='right';for(let r=0;r<=12;r+=2){const y=Y0-r/ym*H;g.fillText(String(r),X0-6,y+4);g.strokeStyle='#e5e7eb';g.beginPath();g.moveTo(X0,y);g.lineTo(X0+W,y);g.stroke()}
 g.textAlign='center';g.fillText('Temperature / °C',X0+W/2,Y0+34);g.save();g.translate(18,Y0-H/2);g.rotate(-Math.PI/2);g.fillText('Rate (1000 ÷ time)',0,0);g.restore();
 if(st.rates){g.strokeStyle='#7c3aed';g.lineWidth=2.5;g.beginPath();TEMPS.forEach((t,i)=>{const x=X0+t/xm*W,y=Y0-st.rates[i]/ym*H;i?g.lineTo(x,y):g.moveTo(x,y)});g.stroke();g.fillStyle='#7c3aed';TEMPS.forEach((t,i)=>{const x=X0+t/xm*W,y=Y0-st.rates[i]/ym*H;g.beginPath();g.arc(x,y,5,0,7);g.fill()})}
 else{g.fillStyle='#64748b';g.font='600 14px Inter,Arial';g.fillText('Your graph appears when you have worked out the rates',X0+W/2,Y0-H/2)}
 if(st.done.col||st.phase==='C'&&st.b>=3){g.fillStyle='rgba(11,22,34,.92)';g.fillRect(500,40,190,190);g.fillStyle='#fff';g.textAlign='left';g.font='800 14px Inter,Arial';g.fillText('Colorimeter, 40 °C',512,64);g.font='600 13px Inter,Arial';g.fillText('Time / min',512,88);g.fillText('Absorbance',602,88);ABS.forEach(([m,a],i)=>{g.fillText(String(m),530,112+i*20);g.fillText(a.toFixed(2),620,112+i*20)})}};
const openRV=v=>{RV=v;RVD.hidden=!v;if(v)drawRV();ui()};
// ---------- hands, carrying, leaning ----------
const RHOFF=new THREE.Vector3(.035,-.015,.1);const handTo=(p,o=RHOFF)=>{if(RH.visible)RH.position.copy(C.worldToLocal(p.clone()).add(o))};
const LHOFF=new THREE.Vector3(-.05,.004,.1);const lhTo=p=>{if(LH.visible)LH.position.copy(C.worldToLocal(p.clone()).add(LHOFF))};
const handHome=()=>{const f=RH.position.clone(),g=LH.position.clone();tween(350,t=>LH.position.lerpVectors(g,HOME_L,ease(t)));return tween(350,t=>RH.position.lerpVectors(f,HOME_R,ease(t)))};
const carry=async(o,to,ms=600,lift=.05,H='R')=>{const ht=H==='R'?handTo:lhTo,HH=H==='R'?RH:LH,OFF=H==='R'?RHOFF:LHOFF;if(HH.visible){const h0=HH.position.clone(),h1=C.worldToLocal(o.position.clone()).add(OFF);if(h0.distanceTo(h1)>.01)await tween(Math.min(420,200+h0.distanceTo(h1)*900),t=>HH.position.lerpVectors(h0,h1,ease(t)))}const from=o.position.clone();return tween(ms,t=>{const e=ease(t);o.position.lerpVectors(from,to,e);o.position.y+=Math.sin(Math.PI*e)*lift;ht(o.position)})};
const leanTo=(tg,k,ms)=>{const fy=yaw,fp=pitch,k0=LEANK;const off=new THREE.Vector3(.03,.13,.15).applyAxisAngle(new THREE.Vector3(0,1,0),BYAW);LEANT.copy(tg).add(off);return tween(ms,t=>{const e=ease(t);LEANK=k0+(k-k0)*e;frame();if(k>0){const d2=tg.clone().sub(P0);yaw=fy+(wrapA(Math.atan2(-d2.x,-d2.z)-BYAW)-fy)*e;pitch=fp+(Math.atan2(-d2.y,Math.hypot(d2.x,d2.z))-fp)*e;frame()}})};
const goHome=()=>{const fy=yaw,fp=pitch;const tp=Math.atan2(P0.y-TOP,OZ+.02);return tween(600,t=>{yaw=fy+(0-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})};

// ---------- the experiment ----------
const tipInfo=(obj,w)=>{const p0=obj.position.clone(),q0=obj.quaternion.clone();obj.position.set(0,0,0);obj.quaternion.identity();obj.updateMatrixWorld(true);const pts=[],v=new THREE.Vector3();
 obj.traverse(o=>{if(!o.isMesh)return;const p=o.geometry.attributes.position;const s2=Math.max(1,Math.floor(p.count/4000));for(let i=0;i<p.count;i+=s2)pts.push(v.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld).clone())});
 const bb=new THREE.Box3().setFromPoints(pts),sz=bb.getSize(new THREE.Vector3()),ax=sz.x>=sz.z?'x':'z',oth=ax==='x'?'z':'x',L=sz[ax],lo=bb.min[ax],hi=bb.max[ax],mid=(bb.min[oth]+bb.max[oth])/2,midY=(bb.min.y+bb.max.y)/2;
 const end=f=>{const sel=pts.filter(p=>f(p[ax]));return sel.reduce((s,p)=>s+Math.hypot(p[oth]-mid,p.y-midY),0)/Math.max(1,sel.length)};const tipHi=end(c=>c>hi-L*.08)<end(c=>c<lo+L*.08);
 const tip=new THREE.Vector3(),tail=new THREE.Vector3();tip[ax]=tipHi?hi:lo;tail[ax]=tipHi?lo:hi;tip[oth]=tail[oth]=mid;tip.y=tail.y=midY;const q=new THREE.Quaternion().setFromUnitVectors(tail.clone().sub(tip).normalize(),w.clone().normalize());
 const off=tip.clone().applyQuaternion(q).negate();obj.position.copy(p0);obj.quaternion.copy(q0);obj.updateMatrixWorld(true);return {Q:q,OFF:off}};
const PIPU=tipInfo(PIP,new THREE.Vector3(.15,1,.1)),SYRU=tipInfo(SYR,new THREE.Vector3(.1,1,.1));
const upright=(o,U)=>{const q=o.quaternion.clone();return tween(220,t=>o.quaternion.slerpQuaternions(q,U.Q,ease(t)))};
const tipAt=(p,U)=>p.clone().add(U.OFF);
const waitCard=async(txt,ms)=>{$('wait').firstElementChild.textContent=txt;$('wait').hidden=false;await tween(ms,()=>{});$('wait').hidden=true};
const tubesHome=()=>{TS.position.copy(SHOME);TA.position.copy(AHOME);TS.rotation.set(0,0,0);TA.rotation.set(0,0,0);TS.userData.liq.scale.y=.045;TA.userData.liq.scale.y=.02;TS.userData.liq.material.color.set(0xf5f5f4)};
const rinseTile=()=>WELLS.forEach((_,i)=>setWell(i,'empty'));
const toBath=async f=>{await carry(TS,BIN(0),f?350:700,.12);await carry(TA,BIN(1),f?350:700,.12);await handHome()};
const addIodine=async f=>{const top=box(IOD).max.y;const p0=IOD.position.clone();if(!f)leanTo(tileG.position,.45,500);for(let i=0;i<12;i++){const w=wellW(i);if(!f||i%4===0)await tween(f?40:110,t=>handTo(w.clone().add(new THREE.Vector3(0,.05,0))));setWell(i,'iod')}await handHome();if(!f)await leanTo(tileG.position,0,400)};
const mix=async f=>{const over=TS.position.clone().add(new THREE.Vector3(.012,.12,0));await carry(TA,over,f?350:700,.03);await tween(f?300:700,t=>{TA.rotation.z=1.9*ease(t);handTo(TA.position)});
 await tween(f?300:800,t=>{TA.userData.liq.scale.y=.02*(1-t)+.001;TS.userData.liq.scale.y=.045+.02*t;TS.userData.liq.material.color.lerpColors(new THREE.Color(0xf5f5f4),new THREE.Color(0xf3ead2),t)});
 await tween(f?200:400,t=>{TA.rotation.z=1.9*(1-ease(t))});await carry(TA,AHOME,f?300:600,.05);await handHome();setSW(0)};
const sample=async(T,f)=>{const E=TIME[T],n=E?E/30:12;if(!f){leanTo(tileG.position.clone().add(new THREE.Vector3(-.12,0,-.1)),.3,500);await upright(PIP,PIPU)}else PIP.quaternion.copy(PIPU.Q);
 for(let k=1;k<=n;k++){setSW(k*30);const src=TS.position.clone().add(new THREE.Vector3(0,.13,0)),dst=wellW(k-1).add(new THREE.Vector3(0,.02,0));
  if(!f||k===1||k===n){await carry(PIP,tipAt(src,PIPU),f?200:450,.03);await tween(f?80:220,t=>{PIP.position.y=tipAt(src,PIPU).y-.05*Math.sin(Math.PI*t);handTo(PIP.position)});await carry(PIP,tipAt(dst,PIPU),f?200:500,.05)}
  else await tween(60,()=>{});
  setWell(k-1,E&&k===n?'iod':E&&k===n-1?'mid':'blue');if(!f)await tween(250,()=>{})}
 await carry(PIP,PIPHOME,f?250:500,.04);PIP.quaternion.copy(PIPQ0);await handHome();if(!f){await leanTo(tileG.position,0,400);goHome()}st.res[T]=E;
 toast(E?`${T} °C: end point at ${E} s (${E/60>=1?Math.floor(E/60)+' min '+(E%60?E%60+' s':''):E+' s'})`:`${T} °C: still blue-black after 6 minutes. The enzyme is denatured.`)};
const act=async(id)=>{if(st.busy)return;st.busy=1;keepWhy='';try{
 if(id==='coat'){if(!st.coat){await moveTo(coatG,C.position.clone().add(new THREE.Vector3(0,-.6,0)),800,.05);coatG.visible=false;coatTag.visible=false;st.coat=1;toast('Lab coat on and buttoned up')}}
 else if(id==='gloves'){if(!st.coat){toast('Lab coat first!')}else if(!st.glo){st.glo=1;[RH,LH].forEach(h=>{h.visible=true;const to=h.position.clone();h.position.y-=.3;moveTo(h,to,700,0)});toast('Gloves on')}}
 else if(id==='goggles'){if(!st.glo){toast('Gloves before goggles!')}else if(!st.gog){await moveTo(gogG,C.position.clone().add(new THREE.Vector3(0,-.05,-.1)),700,.05);gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on');st.gog=1;toast('Goggles on. Let’s test some amylase!');goHome()}}
 else if(!st.gog&&!['exam','results','calc'].includes(id)){toast('Finish the safety steps first')}
 else if(id==='calc'){window.labCalc&&window.labCalc()}
 else if(id==='rv'){openRV(!RV)}
 else if(st.phase==='A'&&st.a===0&&id==='rack'){arrow.visible=false;setBath(20);await toBath(false);await waitCard('⏱ 5 minutes at 20 °C…',1600);done('equil');st.a=1}
 else if(st.phase==='A'&&st.a===1&&(id==='iodine'||id==='tile')){arrow.visible=false;await addIodine(false);done('iodine');st.a=2}
 else if(st.phase==='A'&&st.a===2&&(id==='rack'||id==='stopwatch')){arrow.visible=false;await mix(false);done('mix');st.a=3}
 else if(st.phase==='A'&&st.a===3&&(id==='pipette'||id==='tile')){arrow.visible=false;await sample(20,false);done('sample');st.a=4;st.run=1;openRV(true)}
 else if(st.phase==='A'&&st.a===4&&id==='repeat'){const T=TEMPS[st.run];setBath(T);tubesHome();rinseTile();setSW(0);await toBath(true);await waitCard(`⏱ 5 minutes at ${T} °C…`,900);await addIodine(true);await mix(true);await sample(T,true);tubesHome();st.run++;drawRV();
  if(st.run>=TEMPS.length){done('temps');st.phase='B';st.b=0;openRV(true)}}
 else if(id==='rates'){const v=TEMPS.map(t=>parseFloat($('in-r'+t).value));const bad=TEMPS.findIndex((t,i)=>isNaN(v[i])||Math.abs(v[i]-RATE(t))>Math.max(.2,RATE(t)*.05));
  if(v.some(isNaN))toast('Fill in a rate for every temperature');else if(bad>=0){const t=TEMPS[bad];toast(TIME[t]?`Check ${t} °C: 1000 ÷ ${TIME[t]} = ?`:`At ${t} °C there was no end point, so the rate is 0`)}else{st.rates=v.map(x=>Math.round(x*10)/10);done('rate');st.b=1;openRV(true)}}
 else if(id==='opt'){const o=+$('in-opt').value;if(!o)toast('Choose a temperature');else if(o!==40)toast('Look for the temperature with the highest rate on your graph');else{done('opt');st.phase='C';st.b=0}}
 else if(st.phase==='C'&&id==='col'){arrow.visible=false;const p=box(COL).getCenter(new THREE.Vector3());await tween(400,t=>handTo(p.clone().add(new THREE.Vector3(0,.05,.05))));await handHome();await waitCard('⏱ Taking a reading every minute…',1500);st.b=3;openRV(true)}
 else if(id==='cq'){const t=CQ[+event.target.closest('button').dataset.i];const ok=CQ0.find(x=>x[0]===t)[1];if(ok){done('col');st.phase='D'}else toast('Not quite. What is the colorimeter actually measuring?')}
 else if(st.phase==='D'&&id==='syringe'){arrow.visible=false;leanTo(CAP,.45,600);await upright(SYR,SYRU);await carry(SYR,tipAt(CAP.clone().add(new THREE.Vector3(0,.07,0)),SYRU),700,.04);
  const bm=new THREE.MeshStandardMaterial({color:0xd6a756,roughness:.25,transparent:true,opacity:.9});const tipP=CAP.clone().add(new THREE.Vector3(0,.07,0));
  for(let i=0;i<14;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.0028,12,8),bm);S.add(d);BEADS.push(d);const tx=CAP.x+(Math.random()-.5)*.045,tz=CAP.z+(Math.random()-.5)*.045,ty=TOP+.006+Math.random()*.004;
   await tween(260,t=>{d.position.set(tipP.x+(tx-tipP.x)*t,tipP.y-(tipP.y-ty)*t*t,tipP.z+(tz-tipP.z)*t);SYR.position.y=tipAt(tipP,SYRU).y-.002*Math.sin(t*Math.PI)})}
  await carry(SYR,SYRHOME,600,.04);SYR.quaternion.copy(SYRQ0);await handHome();await leanTo(CAP,0,500);goHome();done('beads');st.phase='done'}
 else if(['rack','iodine','pipette','tile','stopwatch','col','syringe','bath','oven'].includes(id)){toast('Not yet: follow the method card')}
 else if(id==='exam'){openRV(false);drawExam();$('ov-id').hidden=false}
 else if(id==='results'){openRV(false);drawRes();$('ov-res').hidden=false}
 }finally{st.busy=0;const k=keepWhy;ui();if(k&&!$('why').textContent)$('why').textContent=k}};
$('acts').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||st.busy)return;window.event=e;act(b.dataset.a)});
$('acts').addEventListener('keydown',e=>{if(e.key==='Enter'&&/^in-r/.test(e.target.id))act('rates')});
// raycast taps
const ray=new THREE.Raycaster(),mv=new THREE.Vector2();
let down=null;R.domElement.addEventListener('pointerdown',e=>{down={x:e.clientX,y:e.clientY,yaw,pitch,drag:false};R.domElement.setPointerCapture?.(e.pointerId)});
R.domElement.addEventListener('pointermove',e=>{if(!down||WALKP)return;const dx=e.clientX-down.x,dy=e.clientY-down.y;if(Math.hypot(dx,dy)>8)down.drag=true;if(down.drag){yaw=down.yaw+dx/innerWidth*2.2;pitch=down.pitch-dy/innerHeight*1.6;frame()}});
R.domElement.addEventListener('pointerup',e=>{const d=down;down=null;if(!d||d.drag)return;mv.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight)*2+1);ray.setFromCamera(mv,C);const hit=ray.intersectObjects(clickable.filter(o=>o.visible),true)[0];if(!hit)return;let o=hit.object;while(o&&!o.userData.id)o=o.parent;if(!o)return;act(o.userData.id)});

// results + exam
const drawRes=()=>{$('rt').innerHTML=(st.rates?`<p style="margin:0 0 10px"><b>Your rates:</b> ${TEMPS.map((t,i)=>t+' °C = '+st.rates[i]).join(' · ')} · optimum ≈ 40 °C</p>`:'')+'<div class="scroll"><table><tr><th></th><th>Step</th><th>Why it matters</th></tr>'+STEPS.map(r=>{const f=st.done[r[0]];return `<tr><td>${f?'✅':'⬜'}</td><td>${r[1]}</td><td>${f?r[2]:'<span style="color:#64748b">Not done yet</span>'}</td></tr>`}).join('')+'</table></div>'};
const drawExam=()=>{$('exam').innerHTML=QS.map(([q,o],i)=>`<div class="q" data-q="${i}"><p>${i+1}. ${q}</p>${o.map((x,j)=>`<button data-j="${j}">${x}</button>`).join('')}</div>`).join('')};
$('b-res').onclick=()=>{openRV(false);drawRes();$('ov-res').hidden=false};$('b-id').onclick=()=>{openRV(false);drawExam();$('ov-id').hidden=false};
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{b.closest('.ov').hidden=true;ui()});
$('exam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const q=b.closest('.q');const i=+q.dataset.q;q.querySelectorAll('button').forEach((x,j)=>{x.disabled=true;if(j===QS[i][2])x.classList.add('right')});if(+b.dataset.j!==QS[i][2])b.classList.add('wrong')});
$('b-view').onclick=goHome;$('b-cam').textContent='View: '+view;$('b-cam').onclick=()=>{const ks=Object.keys(VIEWS);view=ks[(ks.indexOf(view)+1)%ks.length];$('b-cam').textContent='View: '+view;frame();goHome()};

const setVis=()=>{tubesHome();rinseTile();setSW(0);setBath(20);BEADS.splice(0).forEach(b=>S.remove(b));PIP.position.copy(PIPHOME);PIP.quaternion.copy(PIPQ0);SYR.position.copy(SYRHOME);SYR.quaternion.copy(SYRQ0);OVD.forEach(d=>d.pv.rotation.y=d.shut);BASE.set(0,0,0);BYAW=0;WALKP=null;LEANK=0;yaw=0;frame()};
const resetAll=()=>{openRV(false);st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,run:0,res:{},rates:null,done:{},busy:0};gogG.visible=true;gogTag.visible=true;coatG.visible=true;coatTag.visible=true;place(coatG,2.099,TOP-.34,-.55,0);place(gogG,.3,TOP,.25,-.4);$('vig').classList.remove('on');RH.visible=LH.visible=false;setVis();goHome();ui()};
$('b-reset').onclick=resetAll;
if(st.coat){coatG.visible=false;coatTag.visible=false}if(st.gog){gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on')}if(st.glo){RH.visible=LH.visible=true}
if(st.phase!=='safety'){st.phase='A';st.a=0;st.b=0;st.run=0;st.res={};st.rates=null;st.done={}}setVis();
ui();$('load').hidden=true;window.READY=1;setTimeout(()=>toast(TOUCH?'Drag to look around the lab':'Click and drag to look around the lab'),700);
"""
tail=seg('// ---------- loop','</script>')
tail=tail.replace("R.render(S,C)})();","R.clear();C.layers.set(0);R.render(S,C);if(!EYE){R.clearDepth();const bg=S.background;S.background=null;C.layers.set(1);R.render(S,C);S.background=bg;C.layers.set(0)}})();")
assert 'clearDepth' in tail
tail=re.sub(r"window\.LAB=\{.*?\};","window.LAB={look:(y,p)=>{yaw=y;pitch=p;frame()},act,st:()=>st,ui,openRV,setWell,walkState:()=>({BASE,BYAW,P0,WALKP})};",tail,flags=re.S)
assert 'openRV' in tail
rest='\n'.join(L[next(k for k,l in enumerate(L) if l.startswith('</script>')):])
out='\n'.join([head,data,render,bench,safety,camera,tweens,ui,tail,rest])
import os
out=out.replace('EDGE0',os.environ.get('EDGE','Math.PI/2'))
open(S+'/lab-enz/index.html','w').write(out)
print(len(out))
