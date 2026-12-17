import re
S='/tmp/claude-0/s/271588687082/scratchpad'
src=open(S+'/lab-food/index.html').read()
L=src.split('\n')
def seg(a,b):
    i=next(k for k,l in enumerate(L) if l.startswith(a)); j=next(k for k,l in enumerate(L) if k>i and l.startswith(b)); return '\n'.join(L[i:j])
head='\n'.join(L[:next(k for k,l in enumerate(L) if l.startswith('// ---------- data'))])
head=head.replace('<title>Food Tests Lab</title>','<title>Microscopy Lab</title>')
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="A playable 3D school lab for AS Biology microscopy. Make a slide of onion epidermis stained with iodine, lower the coverslip, focus a light microscope at x40, x100 and x400 with the coarse and fine focus, calibrate the eyepiece graticule against a stage micrometer and measure a cell in micrometres. A first-person microscope simulator with exam questions.">',head)
head=head.replace('QUIZTOPLASM · 3D PRACTICAL 1 · CCEA 1.1.8</small><h1>Biochemical tests</h1>','QUIZTOPLASM · 3D PRACTICAL 5 · CCEA 1.4.7</small><h1>Microscopy and calibration</h1>')
head=head.replace('<span class="chip" id="c-res">0 / 30 results</span>','<span class="chip" id="c-res">0 / 10 steps</span>')
head=head.replace('<button id="b-res">Results table</button><button id="b-id">Identify samples</button>','<button id="b-res">My results</button><button id="b-id">Exam questions</button>')
head=re.sub(r'<div class="ov" id="ov-res".*?</div></div>\n','<div class="ov" id="ov-res" hidden><div class="card"><h2>My results</h2><p style="color:var(--muted);margin:0 0 10px">Each step you finish is ticked off here, with the reason it matters.</p><div id="rt"></div><p style="margin-top:12px"><button class="go" data-close>Back to the bench</button></p></div></div>\n',head,flags=re.S)
head=re.sub(r'<div class="ov" id="ov-id".*?</div></div>\n','<div class="ov" id="ov-id" hidden><div class="card"><h2>Exam questions</h2><p style="color:var(--muted);margin:0 0 6px">AS-style questions on microscopy. Choose an answer to see if you are right.</p><div id="exam"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p>\n<p class="credit">3D models: microscope, lab bench, fume hood, fridge, eye wash, skeleton, anatomical heart, DNA and glucose by vinish.dev (CC BY 4.0); purple onion by mjkzz, amber dropper bottle by 1catalogue, mounted needle recoloured from an awl by mnardia1996mor (all Sketchfab, CC BY 4.0); gloves, goggles, forceps, lab coat and salt lattice from mint.gg (CC0). Onion cells photo (iodine-stained epidermis) by Мария1304 (Wikimedia Commons, CC BY 4.0). Slides, coverslip, graticule and stage micrometer drawn in code.</p></div></div>\n',head,flags=re.S)
head=head.replace('#tools{display:flex;gap:6px;','#tools{display:flex;flex-wrap:wrap;gap:6px;')
# eyepiece overlay
css=r"""#hud,#panel{z-index:5}#toast{z-index:6}.ov{z-index:8}
#eye{position:fixed;z-index:3;left:calc((100vw - 470px)/2);top:50%;width:min(70vh,calc(100vw - 520px),560px);aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;overflow:hidden;background:#000;box-shadow:0 0 0 10px #10202f,0 0 0 13px #3b4b5b,0 0 0 100vmax rgba(5,12,20,.86);touch-action:none;cursor:grab}
#eye canvas{position:absolute;inset:0;width:100%;height:100%}
#eyecap{position:fixed;z-index:4;left:calc((100vw - 470px)/2);transform:translateX(-50%);top:calc(50% + min(35vh,calc(50vw - 260px),280px) + 18px);background:#0b1622;border:1px solid var(--acc);color:#fff;border-radius:999px;padding:5px 14px;font-weight:800;font-size:13px;white-space:nowrap}
.mrow{display:flex;flex-wrap:wrap;gap:6px;align-items:center;width:100%}.mrow b{font-size:12px;color:var(--muted);min-width:62px}
.mrow button.on{background:var(--acc);color:#0b1622}
#acts input{width:84px;font:700 14px Inter,sans-serif;border-radius:10px;border:1px solid #3b5670;background:#0b1622;color:#fff;padding:7px 8px}
#panel,#eye{user-select:none;-webkit-user-select:none}
@media(max-width:700px){#eye{left:50%;top:calc(14px + env(safe-area-inset-top,0px));transform:translateX(-50%);width:min(84vw,42vh)}#eyecap{left:50%;top:calc(14px + env(safe-area-inset-top,0px) + min(84vw,42vh) + 12px)}body.eyeon #hud,body.eyeon #tools{display:none}body.eyeon #panel{max-height:calc(100vh - min(84vw,42vh) - 80px);overflow:auto}body.eyeon .mrow b{min-width:0}body.eyeon #toast{top:auto;bottom:calc(100vh - min(84vw,42vh) - 70px)}}
"""
head=head.replace('.credit{',css+'.credit{',1)
head=head.replace('<div id="vig"></div>','<div id="vig"></div><div id="eye" hidden><canvas id="ev-s" width="600" height="600"></canvas><canvas id="ev-g" width="600" height="600"></canvas></div><div id="eyecap" hidden></div>')

data=r"""// ---------- data ----------
const STEPS=[['drop','Drop of iodine on the slide','A drop of iodine solution holds the tissue flat and stains it. Iodine makes the nuclei and cell walls show up yellow-brown.'],
 ['peel','Thin onion epidermis','The epidermis is one cell thick, so light can pass through it and you see single cells, not layers on top of each other.'],
 ['cover','Coverslip lowered at an angle','Lowering it at an angle with a mounted needle pushes the air out, so no air bubbles are trapped. It also keeps the tissue flat and stops it drying out.'],
 ['stage','Slide clipped on the stage','The slide is held by the stage clips with the specimen over the hole in the stage, so light passes up through it.'],
 ['f40','Focused at ×40','Start with the lowest-power objective. The field of view is biggest, so it is easiest to find the specimen and bring it into focus.'],
 ['f100','Focused at ×100','Moving up one objective, only a small turn of the focus is needed because the lenses are almost in focus already.'],
 ['f400','Focused at ×400 with fine focus','At high power the objective is very close to the slide. Only the fine focus is used, so the lens cannot crash into the slide.'],
 ['cal','Graticule calibrated','At ×400, 40 eyepiece units = 100 µm, so 1 eyepiece unit = 2.5 µm. The graticule has no units of its own, so it must be calibrated for every objective.'],
 ['epu','Cell X measured in eyepiece units','Line up one end of the cell with 0 on the graticule, then read off the other end. Cell X is about 80 eyepiece units long.'],
 ['len','Actual length worked out','Actual length = eyepiece units × value of 1 unit = 80 × 2.5 µm = 200 µm.']];
const OBJ={40:{fov:4500,tol:5,blur:.3},100:{fov:1800,tol:2,blur:.8},400:{fov:450,tol:1,blur:2}};
const QS=[["Why is iodine solution added to the onion epidermis?",["To stain the cells so the nuclei and cell walls can be seen","To kill any bacteria on the slide","To make the cells swell so they are easier to see"],0],
 ["Why is the coverslip lowered at an angle using a mounted needle?",["To avoid trapping air bubbles","To stop the iodine changing colour","So the slide warms up evenly"],0],
 ["Why must the eyepiece graticule be calibrated again for each objective lens?",["The graticule stays the same size, but each objective magnifies the specimen by a different amount, so 1 eyepiece unit is worth a different length","The graticule moves when you change lens","The stage micrometer only works at one magnification"],0],
 ["A drawing of a cell is 40 mm long. The real cell is 160 µm long. What is the magnification of the drawing?",["×250","×4","×2500"],0],
 ["Why should you start with the lowest-power objective?",["It has the largest field of view, so the specimen is easiest to find and focus, and it is far from the slide","It gives the highest resolution","It uses less light"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',p:0,m:0,done:{},busy:0};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,p:st.p,m:st.m,done:st.done}));
"""
render=seg('// ---------- renderer','// ---------- bench objects')
render=re.sub(r"let bench,glove,.*?;\ntry\{\[bench.*?\]=await Promise\.all\(\[.*?\]\.map\(load\)\)\}",
 "let bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,onion,drop,twz,mneedle,cboard,bscal;\ntry{[bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,onion,drop,twz,mneedle,cboard,bscal]=await Promise.all(['v-lab-bench','m-disposable-nitrile-glove','m-lab-safety-goggles','v-fume-hood','v-lab-fridge','v-eyewash-station','m-white-lab-coat','anatomical-human-heart','salt-crystal-lattice-model','dna-double-helix-model','glucose-molecule-model','hanging-classroom-skeleton','v-microscope','s-onion','s-amber-dropper','m-medical-tweezers','s-mounted-needle','s-board','s-scalpel-blue'].map(load))}",render,flags=re.S)
assert 'v-microscope' in render
render=render.replace("['Benedict’s: blue → green → yellow →','              orange → brick red','Biuret: blue → lilac','Iodine: yellow-brown → blue-black','Emulsion: clear → milky'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Always include a water control!',40,500)",
 "['Magnification = image ÷ actual','1 mm = 1000 µm','Calibrate at EVERY objective','Lower the coverslip at an angle'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('No coarse focus at ×400!',40,470)")
render=render.replace("g.fillText('Food tests',40,80)","g.fillText('Microscopy',40,80)")
assert 'Microscopy' in render and 'No coarse' in render
render=render.replace('const NMOD=16;','const NMOD=19;')
render=render.replace("R.setPixelRatio(Math.min(devicePixelRatio,2));","R.autoClear=false;R.setPixelRatio(Math.min(devicePixelRatio,2));",1)

bench=r"""// ---------- bench objects ----------
const clickable=[];const reg=(o,id)=>{o.userData.id=id;clickable.push(o);return o};
const layFlat=(o,len,x,z,ry)=>{let s=size(o);if(s.x<=s.y&&s.x<=s.z)o.rotation.z=Math.PI/2;else if(s.z<=s.y&&s.z<=s.x)o.rotation.x=Math.PI/2;o.updateMatrixWorld(true);s=size(o);o.scale.multiplyScalar(len/Math.max(s.x,s.z));o.traverse(m=>{if(m.isMesh)m.castShadow=true});const g=new THREE.Group();g.add(o);return place(g,x,TOP,z,ry)};
// microscope
const MX=.02,MZ=-.11,MRY=MRY0;const microG=new THREE.Group();fitMax(micro,.34);microG.add(micro);place(microG,MX,TOP,MZ,MRY);reg(microG,'micro');const microTag=tag('Microscope',MX,TOP+.39,MZ,'#e0f2fe',.9);
const STAGE=STAGE0;
// glass slides + coverslip
const glassS=new THREE.MeshStandardMaterial({color:0xe6f4fb,roughness:.05,transparent:true,opacity:.55});
const mkSlide=()=>{const g=new THREE.Group();const sl=new THREE.Mesh(new THREE.BoxGeometry(.075,.0015,.025),glassS);sl.position.y=.00075;g.add(sl);const fr=new THREE.Mesh(new THREE.BoxGeometry(.02,.0017,.025),M(0xfafafa,{roughness:.8}));fr.position.set(-.0275,.0009,0);g.add(fr);g.traverse(o=>{if(o.isMesh)o.castShadow=true});return g};
const SLX=-.03,SLZ=.19;const slideG=mkSlide();slideG.position.set(SLX,TOP,SLZ);S.add(reg(slideG,'slide'));const slideTag=tag('Slide',SLX,TOP+.035,SLZ,'#e0f2fe',.8);
const dropM=new THREE.Mesh(new THREE.CylinderGeometry(.0075,.0075,.0012,24),new THREE.MeshStandardMaterial({color:0xb7791f,roughness:.1,transparent:true,opacity:.8}));dropM.position.set(.008,.0021,0);dropM.visible=false;slideG.add(dropM);
const peelM=new THREE.Mesh(new THREE.BoxGeometry(.013,.0004,.011),new THREE.MeshStandardMaterial({color:0xe9c46a,roughness:.4,transparent:true,opacity:.75}));peelM.position.set(.008,.0029,0);peelM.rotation.y=.3;peelM.visible=false;slideG.add(peelM);
const coverG=new THREE.Group();{const c=new THREE.Mesh(new THREE.BoxGeometry(.022,.0005,.022),new THREE.MeshStandardMaterial({color:0xcfeaff,roughness:.02,metalness:.2,transparent:true,opacity:.6}));c.position.x=.011;coverG.add(c)}const CVX=.06,CVZ=.2;coverG.position.set(CVX-.011,TOP+.0003,CVZ);S.add(reg(coverG,'cover'));const coverTag=tag('Coverslip',CVX,TOP+.03,CVZ+.01,'#e0f2fe',.8);
// stage micrometer (drawn scale)
const smT=tex(512,160,(g,w,h)=>{g.fillStyle='#f8fafc';g.fillRect(0,0,w,h);g.fillStyle='#111';g.font='bold 30px sans-serif';g.fillText('STAGE MICROMETER  1 mm/100',16,52);for(let i=0;i<=50;i++)g.fillRect(130+i*5,86,1.5,i%10?20:40)});
const smG=new THREE.Group();{const sl=new THREE.Mesh(new THREE.BoxGeometry(.075,.0015,.025),[glassS,glassS,new THREE.MeshStandardMaterial({map:smT,roughness:.3}),glassS,glassS,glassS]);sl.position.y=.00075;sl.castShadow=true;smG.add(sl)}
const SMX=.33,SMZ=.22;smG.position.set(SMX,TOP,SMZ);smG.rotation.y=-.15;S.add(reg(smG,'micrometer'));const smTag=tag('Stage micrometer',SMX,TOP+.035,SMZ,'#e0f2fe',.8);
// iodine dropper with sticker
const dropG=new THREE.Group();let pipG,bulb,tubeIn,tipY0;{const d=drop;fitMax(d,.0907);dropG.add(d);place(dropG,-.126,TOP,.012,0);reg(dropG,'iodine');dropG.updateMatrixWorld(true);
 const parts={};d.traverse(o=>{if(o.isMesh){o.material=o.material.clone();parts[o.name]=o}});
 const P2=k=>Object.values(parts).find(o=>o.name.startsWith(k));
 const bot=P2('Bottle'),liq=P2('liquid'),glass=P2('sucker-glass');bulb=P2('sucker');const cap=P2('rubber');
 Object.assign(bot.material,{metalness:.1,roughness:.12,opacity:.88});bot.material.color.set(0x5a2a06);Object.assign(glass.material,{metalness:0,roughness:.05,opacity:.28,transparent:true});
 liq.material.color.set(0x7a3a05);
 pipG=new THREE.Group();S.add(pipG);reg(pipG,'iodine');[bulb,cap,glass].forEach(o=>pipG.attach(o));
 const gb=box(glass),gs=gb.getSize(new THREE.Vector3()),gc=gb.getCenter(new THREE.Vector3());tipY0=gb.min.y;
 const h=gs.y*.55;tubeIn=new THREE.Mesh(new THREE.CylinderGeometry(Math.min(gs.x,gs.z)*.28,Math.min(gs.x,gs.z)*.2,h,12),new THREE.MeshStandardMaterial({color:0x8a4a08,roughness:.2,transparent:true,opacity:.9}));
 tubeIn.geometry.translate(0,h/2,0);tubeIn.position.set(gc.x,gb.min.y+.0015,gc.z);pipG.add(tubeIn);pipG.userData.tip=new THREE.Vector3(gc.x,gb.min.y,gc.z);
 const bb=box(bot);const rad=(bb.max.x-bb.min.x)/2*1.04;const st2=tex(512,96,(cx,w,h)=>{cx.fillStyle='#1e293b';cx.fillRect(0,0,w,h);cx.fillStyle='#fff';cx.font='800 46px Inter,sans-serif';cx.textAlign='center';cx.textBaseline='middle';[128,384].forEach(x=>cx.fillText('IODINE',x,50))});st2.wrapS=THREE.ClampToEdgeWrapping;
 const band=new THREE.Mesh(new THREE.CylinderGeometry(rad,rad,.016,32,1,true),new THREE.MeshStandardMaterial({map:st2,roughness:.45}));band.position.set((bb.min.x+bb.max.x)/2,bb.min.y+(bb.max.y-bb.min.y)*.45,(bb.min.z+bb.max.z)/2);band.rotation.y=Math.PI;S.add(band);dropG.attach(band)}
const dropletM=new THREE.MeshStandardMaterial({color:0x9a5208,roughness:.05,transparent:true,opacity:.85});
const dropHome=dropG.position.clone();tag('Iodine solution',-.126,TOP+.115,.012,'#fef3c7',.8);
// onion on a white tile
{const g=new THREE.Group();fitMax(cboard,.226);g.add(cboard);place(g,-.293,TOP,.141,0)}
const bscalG=layFlat(bscal,.14,-.241,.145,3.927);
const onionG=new THREE.Group();fitMax(onion,.0825);onionG.add(onion);place(onionG,-.301,TOP-.01,.136,2.185);reg(onionG,'onion');tag('Onion',-.301,TOP+.11,.136,'#fef3c7',.8);
// mounted needle: tip at the group origin, handle along +x
const NDL=new THREE.Group();{mneedle.scale.multiplyScalar(.1133/size(mneedle).x);NDL.add(mneedle)}const NRY=.523,NDLH=new THREE.Vector3(.222-.0567*Math.cos(NRY),TOP+.0006,.209+.0567*Math.sin(NRY));NDL.position.copy(NDLH);NDL.rotation.set(0,NRY,.12);S.add(reg(NDL,'needle'));const ndlTag=tag('Mounted needle',.222,TOP+.035,.209,'#e0f2fe',.75);
// forceps + lens tissue
const twzG=layFlat(twz,.11,.188,.095,1.138);const twzHome=twzG.position.clone();tag('Forceps',.188,TOP+.03,.095,'#e0f2fe',.75);
const tissue=new THREE.Mesh(new THREE.BoxGeometry(.1,.002,.08),M(0xffffff,{roughness:1}));tissue.position.set(.41,TOP+.001,.07);tissue.rotation.y=.2;S.add(tissue);tag('Lens tissue',.41,TOP+.03,.07,'#f1f5f9',.75);
"""
safety=seg('// safety kit: goggles','// ---------- camera framing')
safety=safety.replace("place(gogG,-.184,TOP,.252,.25)","place(gogG,.254,TOP,-.052,-.535)").replace("tag('Goggles',-.184,TOP+.07,.252,'#fde68a')","tag('Goggles',.254,TOP+.07,-.052,'#fde68a')")
assert '.254,TOP,-.052' in safety
safety=safety.replace("const RH=hand(1),LH=hand(-1);","const RH=hand(1),LH=hand(-1);const L1=o=>o.traverse(m=>m.layers.set(1));L1(RH);L1(LH);S.traverse(o=>{if(o.isLight)o.layers.enableAll()});")
camera=seg('// ---------- camera framing','// ---------- tweens')
camera=camera.replace("let LEANK=0;const LEANT=new THREE.Vector3();","").replace("if(LEANK>0)P0.lerp(LEANT,LEANK);","")
camera=camera.replace("let view='Standing';","let view='Close';let ZOOM=1;const LEANT=new THREE.Vector3();").replace("C.position.copy(P0);","if(ZOOM>1)P0.lerp(LEANT,(ZOOM-1)/2.6*.62);C.position.copy(P0);")
assert 'ZOOM' in camera
tweens=seg('// ---------- tweens','// ---------- UI')
tweens=re.sub(r"const OFFR=.*?(?=const reach=)","",tweens,flags=re.S)

ui=r"""// ---------- eyepiece view ----------
const MS={obj:40,f:40,light:.7,sx:100,sy:0,slide:'onion',m0:200};
const ONI=new Image();ONI.src='img/onion-iodine.jpg';ONI.onload=()=>{if(typeof EYE!=='undefined'&&EYE)drawEye()};const OSC=.893,OX0=-554*.893,OY0=-473.2*.893;
const EV=$('ev-s'),EG=$('ev-g'),ev=EV.getContext('2d'),eg=EG.getContext('2d');
const CELLS=[];{let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 const row=(y,h,X)=>{const W=()=>170+r()*130;if(X){let x=-40;while(x>-3200){const w=W();CELLS.push([x-w,y,w,h,r(),r()]);x-=w}CELLS.push([-40,y,160,h,.45,.5,1]);x=120;while(x<3200){const w=W();CELLS.push([x,y,w,h,r(),r()]);x+=w}}else{let x=-3200-r()*200;while(x<3200){const w=W();CELLS.push([x,y,w,h,r(),r()]);x+=w}}};
 row(0,55,1);let y=55;while(y<1800){const h=44+r()*22;row(y,h);y+=h}y=0;while(y>-1800){const h=44+r()*22;y-=h;row(y,h)}}
const GX0=300-50*10/3,EPU=10/3; // graticule: 100 units across 333px, centred
const drawEye=()=>{const o=OBJ[MS.obj],k=600/o.fov;ev.setTransform(1,0,0,1,0,0);
 if(MS.slide==='micro'){ev.fillStyle='#eef3f6';ev.fillRect(0,0,600,600);ev.fillStyle='#1b1b1b';const y0=314;
  for(let i=0;i<=100;i++){const x=MS.m0+i*10*k;if(x<-20||x>620)continue;const L=i%10?14:i%5?20:30;ev.fillRect(x-1,y0,i%10?2:3,L)}
  ev.fillRect(MS.m0,y0-1,100*10*k,2);ev.font='bold 15px sans-serif';for(let i=0;i<=10;i++){const x=MS.m0+i*100*k;if(x>-20&&x<620)ev.fillText((i/10).toFixed(1),x-10,y0+50)}
  if(MS.obj!==400){ev.font='bold 16px sans-serif';ev.fillText('Scale is tiny here: switch to ×400',150,420)}}
 else{ev.fillStyle='#e9d27a';ev.fillRect(0,0,600,600);ev.translate(300,300);ev.scale(k,k);ev.translate(-MS.sx,-MS.sy);
  if(ONI.complete&&ONI.naturalWidth){const W=1100*OSC;for(let j=-3;j<=3;j++)for(let i=-3;i<=3;i++){const x0=OX0+i*W,y0=OY0+j*W;if(x0>MS.sx+300/k||x0+W<MS.sx-300/k||y0>MS.sy+300/k||y0+W<MS.sy-300/k)continue;
   ev.save();ev.translate(x0+(i&1?W:0),y0+(j&1?W:0));ev.scale(i&1?-1:1,j&1?-1:1);ev.drawImage(ONI,0,0,W,W);ev.restore()}}
  if(MS.obj>=100){ev.font=`bold ${Math.max(14,26/k)}px sans-serif`;ev.textAlign='center';ev.lineWidth=Math.max(2,4/k);ev.strokeStyle='#fff';ev.strokeText('X',140,6);ev.fillStyle='#111';ev.fillText('X',140,6);ev.textAlign='left'}
  ev.setTransform(1,0,0,1,0,0)}
 const blur=Math.min(14,Math.abs(MS.f)*o.blur);EV.style.filter=`blur(${blur.toFixed(1)}px) brightness(${MS.light})`;
 eg.clearRect(0,0,600,600);eg.fillStyle='#111';eg.fillRect(GX0,299,333.4,2.5);for(let i=0;i<=100;i++){const x=GX0+i*EPU;const h=i%10?9:(i%50?18:24);eg.fillRect(x-.7,300-h,i%10?1.4:2.6,h)}
 eg.font='bold 19px sans-serif';eg.textAlign='center';for(let i=0;i<=10;i++)eg.fillText(i*10,GX0+i*100/3,272);
 const gr=eg.createRadialGradient(300,300,240,300,300,300);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.65)');eg.fillStyle=gr;eg.fillRect(0,0,600,600);
 $('eyecap').textContent=(MS.slide==='micro'?'Stage micrometer':'Onion epidermis · iodine')+' · ×'+MS.obj+(Math.abs(MS.f)<=OBJ[MS.obj].tol?' · in focus':' · blurry')};
let EYE=false;const openEye=v=>{EYE=v;document.body.classList.toggle('eyeon',v);$('eye').hidden=!v;$('eyecap').hidden=!v;if(v)drawEye()};
let ed=null;$('eye').addEventListener('pointerdown',e=>{ed={x:e.clientX,y:e.clientY,sx:MS.sx,sy:MS.sy,m0:MS.m0};$('eye').setPointerCapture?.(e.pointerId)});
$('eye').addEventListener('pointermove',e=>{if(!ed)return;const s=600/$('eye').clientWidth,k=600/OBJ[MS.obj].fov;const dx=(e.clientX-ed.x)*s,dy=(e.clientY-ed.y)*s;
 if(MS.slide==='micro'){MS.m0=ed.m0+dx;if(Math.abs(MS.m0-GX0)<4&&MS.obj===400)MS.m0=GX0}else{MS.sx=Math.max(-2800,Math.min(2800,ed.sx-dx/k));MS.sy=Math.max(-1500,Math.min(1500,ed.sy-dy/k))}drawEye()});
$('eye').addEventListener('pointerup',()=>{ed=null;if(st.phase==='cal'&&MS.slide==='micro'&&MS.m0===GX0&&!st.calQ){st.calQ=1;toast('Lined up! Both 0 lines match.');ui()}});
// ---------- UI ----------
const toast=t=>{const e=$('toast');e.textContent=word(t);e.classList.add('on');clearTimeout(toast.h);toast.h=setTimeout(()=>e.classList.remove('on'),3200)};
const nres=()=>Object.keys(st.done).length;
const aim=(p,label)=>{setArrow(label);arrow.position.copy(p).add(new THREE.Vector3(0,.035,0));arrow.userData.y=arrow.position.y;arrow.visible=true;
 C.updateMatrixWorld();const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(C.projectionMatrix,C.matrixWorldInverse));if(!fr.containsPoint(arrow.position)){const fy=yaw,fp=pitch,dx=p.x-P0.x,dz=p.z-P0.z,dy=p.y-.05-P0.y;const ty=Math.atan2(-dx,-dz),tp=Math.atan2(-dy,Math.hypot(dx,dz));tween(700,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})}};
const NAMES={coat:'▼ Lab coat',gloves:'▼ Gloves',goggles:'▼ Goggles',iodine:'▼ Iodine',onion:'▼ Onion',cover:'▼ Coverslip',slide:'▼ Slide',micro:'▼ Microscope',micrometer:'▼ Stage micrometer'};
const pointAt=id=>{const o=clickable.find(c=>c.userData.id===id);if(!o){arrow.visible=false;return}const b=box(o);aim(new THREE.Vector3((b.min.x+b.max.x)/2,b.max.y,(b.min.z+b.max.z)/2),NAMES[id]||'▼ here')};
const done=(id)=>{if(st.done[id])return;st.done[id]=1;const s=STEPS.find(x=>x[0]===id);toast('✓ '+s[1]);keepWhy=s[2]};let keepWhy='';
const ctl=()=>`<div class="mrow"><b>Objective</b>${[40,100,400].map(m=>`<button data-o="${m}" class="${MS.obj===m?'on':''}">×${m/10} → ×${m}</button>`).join('')}</div>
<div class="mrow"><b>Coarse</b><button data-c="-10">▲ up</button><button data-c="10">▼ down</button><b style="min-width:0;margin-left:8px">Fine</b><button data-fi="-1">▲</button><button data-fi="1">▼</button></div>
<div class="mrow"><b>Light</b><button data-l="-.15">−</button><button data-l=".15">+</button><button data-a="lookup">Look up from microscope</button></div>`;
const ui=()=>{['coat','gog','glo'].forEach(k=>$('c-'+k).classList.toggle('ok',!!st[k]));$('c-res').textContent=nres()+' / 10 steps';$('c-res').classList.toggle('ok',nres()>=10);
 const acts=$('acts');let html='';$('why').textContent='';arrow.visible=false;const S1=$('step');
 if(!st.coat){S1.innerHTML='Safety first. Tap the <b>lab coat</b> hanging on the wall to put it on.';html=`<button class="go" data-a="coat">Put on lab coat</button>`;pointAt('coat')}
 else if(!st.glo){S1.innerHTML='Tap the <b>glove box</b> to put on nitrile gloves. Iodine stains skin.';html=`<button class="go" data-a="gloves">Put on gloves</button>`;pointAt('gloves')}
 else if(!st.gog){S1.innerHTML='Tap the <b>safety goggles</b> to put them on. Iodine is an irritant to eyes.';html=`<button class="go" data-a="goggles">Put on goggles</button>`;pointAt('goggles')}
 else if(st.phase==='safety'){st.phase='prep';st.p=0;return ui()}
 else if(st.phase==='prep'){const P=[['iodine','Make a slide. Tap the <b>iodine</b> bottle to put one drop of iodine solution in the middle of the clean slide.','Add a drop of iodine'],
   ['onion','Tap the <b>onion</b>. Use the forceps to peel off the thin, see-through <b>epidermis</b> from the inside of one layer, and lay it flat in the drop.','Peel the epidermis'],
   ['cover','Now the <b>coverslip</b>. How should you put it over the tissue?',''],
   ['slide','Tap the <b>slide</b> to clip it onto the microscope stage, with the onion over the hole.','Put slide on stage']][st.p];
  S1.innerHTML='Make the slide · '+(st.p+1)+' of 4. '+P[1];pointAt(P[0]);
  html=st.p===2?`<button data-cv="angle">Lower it at an angle with a mounted needle</button><button data-cv="flat">Drop it flat onto the slide</button>`:`<button class="go" data-a="${P[0]}">${P[2]}</button>`}
 else if(st.phase==='focus'){if(!EYE){S1.innerHTML='Slide ready. Tap the <b>microscope</b> to look down the eyepiece.';html=`<button class="go" data-a="micro">Look down the microscope</button>`;pointAt('micro')}
  else{S1.innerHTML=['Start on the <b>×4 objective (×40 total)</b>. Turn the <b>coarse focus</b> until the cells are sharp.','Now click the <b>×10 objective (×100)</b> into place and refocus. You will only need a small turn.','Switch to the <b>×40 objective (×400)</b>. Use only the <b>fine focus</b> to make the cells sharp.'][st.m];html=ctl()}}
 else if(st.phase==='cal'){if(!EYE){S1.innerHTML='Tap the <b>microscope</b> to look down it again.';html=`<button class="go" data-a="micro">Look down the microscope</button>`;pointAt('micro')}
  else if(MS.slide!=='micro'){S1.innerHTML='Now <b>calibrate</b> the eyepiece graticule (the 0–100 scale you can see). Swap the onion slide for the <b>stage micrometer</b>, which has lines exactly <b>10 µm</b> apart.';html=`<button class="go" data-a="swapM">Put the stage micrometer on the stage</button>`+ctl()}
  else if(!st.calQ){S1.innerHTML='Drag the view to slide the stage micrometer until its <b>0 line</b> sits exactly under <b>0</b> on the graticule. Stay on ×400.';html=ctl()}
  else{S1.innerHTML='Look along the two scales. <b>40 eyepiece units</b> line up exactly with <b>10 micrometer divisions</b> (0.1 mm = 100 µm). What is <b>1 eyepiece unit</b> worth at ×400?';html=['2.5 µm','0.4 µm','25 µm','4 µm'].map(x=>`<button data-k="${x}">${x}</button>`).join('')}}
 else if(st.phase==='meas'){if(!EYE){S1.innerHTML='Tap the <b>microscope</b> to look down it again.';html=`<button class="go" data-a="micro">Look down the microscope</button>`;pointAt('micro')}
  else if(MS.slide!=='onion'){S1.innerHTML='Calibrated. Put the <b>onion slide</b> back on the stage.';html=`<button class="go" data-a="swapO">Put the onion slide back</button>`}
  else{S1.innerHTML='Find <b>cell X</b>. Drag the view so its left end sits on <b>0</b> of the graticule, then read where its right end is. 1 eyepiece unit = <b>2.5 µm</b>.';html=`<div class="mrow"><input id="in-epu" type="number" inputmode="decimal" placeholder="units" aria-label="Length in eyepiece units"> eyepiece units → <input id="in-um" type="number" inputmode="decimal" placeholder="µm" aria-label="Length in micrometres"> µm <button class="go" data-a="check">Check</button></div>`+ctl()}}
 else if(st.phase==='done'){S1.innerHTML='Practical complete! Clean the lenses with <b>lens tissue</b> only, lower the stage and put the microscope away on ×4. Then try the exam questions.';html=`<button class="go" data-a="exam">Exam questions</button><button data-a="results">My results</button>`}
 acts.innerHTML=html;S1.innerHTML=word(S1.innerHTML)};
// ---------- actions ----------
const reach=async obj=>{if(!RH.visible)return;const p=box(obj).getCenter(new THREE.Vector3());const local=C.worldToLocal(p.clone());const tgt=local.add(new THREE.Vector3(.02,-.04,.12));const from=RH.position.clone();await tween(350,t=>RH.position.lerpVectors(from,tgt,ease(t)));tween(400,t=>RH.position.lerpVectors(tgt,HOME_R,ease(t)))};
const handTo=(p,off=new THREE.Vector3(-.06,.003,.1),H=LH)=>{if(H.visible)H.position.copy(C.worldToLocal(p.clone()).add(off))};
const RHOFF=new THREE.Vector3(.035,-.015,.1),ndlHandle=()=>NDL.localToWorld(new THREE.Vector3(.085,0,0));
const leanTo=(target,on,ms)=>{const fy=yaw,fp=pitch,z0=ZOOM;LEANT.copy(target).add(new THREE.Vector3(0,.07,.02));return tween(ms,t=>{const e=ease(t);ZOOM=z0+((on?3.6:1)-z0)*e;frame();if(on){const d2=target.clone().sub(P0);yaw=fy+(Math.atan2(-d2.x,-d2.z)-fy)*e;pitch=fp+(Math.atan2(-d2.y,Math.hypot(d2.x,d2.z))-fp)*e;frame()}})};
const lowerCover=async()=>{coverTag.visible=false;slideTag.visible=false;ndlTag.visible=false;const to=slideG.position.clone().add(new THREE.Vector3(-.003,.0032,0));const W=.022,E=a=>to.clone().add(new THREE.Vector3(W*Math.cos(a),W*Math.sin(a)-.0009,0));
 // lean in while the coverslip is put down on one edge
 arrow.visible=false;const look=to.clone().add(new THREE.Vector3(.03,0,0));const c0=coverG.position.clone();leanTo(look,true,900);await tween(900,t=>{const e=ease(t);coverG.position.lerpVectors(c0,to,e);coverG.position.y+=Math.sin(Math.PI*e)*.02;coverG.rotation.z=.6*e});
 // pick up the mounted needle and support the raised edge
 const n0=NDL.position.clone(),r0=NDL.rotation.z;const h0=RH.position.clone();await tween(400,t=>RH.position.lerpVectors(h0,C.worldToLocal(ndlHandle()).add(RHOFF),ease(t)));
 await tween(800,t=>{const e=ease(t);NDL.position.lerpVectors(n0,E(.6),e);NDL.position.y+=Math.sin(Math.PI*e)*.03;NDL.rotation.z=r0+(.55-r0)*e;NDL.rotation.y=NRY*(1-e);handTo(ndlHandle(),RHOFF,RH)});
 // lower it slowly so the air is pushed out
 await tween(1700,t=>{const a=.6*(1-t);coverG.rotation.z=a;NDL.position.copy(E(a));NDL.rotation.z=.55-.25*t;handTo(ndlHandle(),RHOFF,RH)});
 const p1=NDL.position.clone();await tween(400,t=>{NDL.position.copy(p1).add(new THREE.Vector3(.03*t,.006*t,0));handTo(ndlHandle(),RHOFF,RH)});
 // put the needle back and stand up
 const p2=NDL.position.clone(),r2=NDL.rotation.z;leanTo(look,false,900);await tween(900,t=>{const e=ease(t);NDL.position.lerpVectors(p2,NDLH,e);NDL.position.y+=Math.sin(Math.PI*e)*.03;NDL.rotation.z=r2+(.12-r2)*e;NDL.rotation.y=NRY*e;handTo(ndlHandle(),RHOFF,RH)});
 ndlTag.visible=true;slideTag.visible=true;const f1=RH.position.clone();tween(400,t=>RH.position.lerpVectors(f1,HOME_R,ease(t)));ZOOM=1;await goHome()};
const bulbW=()=>box(bulb).getCenter(new THREE.Vector3());
const iodineDrop=async()=>{arrow.visible=false;slideTag.visible=false;coverTag.visible=false;{const f0=LH.position.clone();const t0=C.worldToLocal(bulbW()).add(new THREE.Vector3(-.06,.003,.1));await tween(450,t=>LH.position.lerpVectors(f0,t0,ease(t)))}const home=pipG.position.clone();const tip0=pipG.userData.tip.clone();
 // pull the pipette straight up out of the bottle
 const up=home.clone().add(new THREE.Vector3(0,box(dropG).max.y-tip0.y+.015,0));await tween(700,t=>{pipG.position.lerpVectors(home,up,ease(t));handTo(bulbW())});
 // look at the slide and zoom in
 const target=slideG.position.clone().add(new THREE.Vector3(.008,.002,0));LEANT.copy(target).add(new THREE.Vector3(0,.07,.02));const fy=yaw,fp=pitch,dx=target.x-P0.x,dz=target.z-P0.z,dy=target.y-P0.y;const ty=Math.atan2(-dx,-dz),tp=Math.atan2(-dy,Math.hypot(dx,dz));
 const over=target.clone().sub(tip0).add(new THREE.Vector3(0,.03,0)).add(home);const p1=pipG.position.clone();
 await tween(1000,t=>{const e=ease(t);pipG.position.lerpVectors(p1,over,e);pipG.position.y+=Math.sin(Math.PI*e)*.02;ZOOM=1+2.6*e;frame();const d2=target.clone().sub(P0);yaw=fy+(Math.atan2(-d2.x,-d2.z)-fy)*e;pitch=fp+(Math.atan2(-d2.y,Math.hypot(d2.x,d2.z))-fp)*e;frame();handTo(bulbW())});
 // squeeze the bulb: a drop swells at the tip, falls and spreads
 const tipW=()=>pipG.userData.tip.clone().add(pipG.position).sub(home);
 const dl=new THREE.Mesh(new THREE.SphereGeometry(.003,16,12),dropletM);dl.scale.setScalar(.01);S.add(dl);const bs=bulb.scale.clone();
 await tween(500,t=>{const q=Math.sin(Math.PI*Math.min(1,t*1.4));bulb.scale.set(bs.x*(1-.22*q),bs.y,bs.z*(1-.22*q));const p=tipW();dl.position.set(p.x,p.y-.0024*t,p.z);dl.scale.set(t,t*(1+.25*t),t);tubeIn.scale.y=1-.15*t});
 await tween(250,()=>{});const y0=dl.position.y,yb=slideG.position.y+.0021;
 await tween(320,t=>{dl.position.y=y0-(y0-yb)*t*t;dl.scale.set(.9,1.25,.9)});
 S.remove(dl);dropM.visible=true;dropM.scale.set(.25,1,.25);await tween(450,t=>{const e=ease(t);dropM.scale.set(.25+.75*e,1,.25+.75*e)});
 await tween(500,()=>{});
 // put the pipette back
 const p2=pipG.position.clone();const fy2=yaw,fp2=pitch;
 await tween(900,t=>{const e=ease(t);pipG.position.lerpVectors(p2,up,e);ZOOM=3.6-2.6*e;frame();handTo(bulbW())});
 await tween(600,t=>{pipG.position.lerpVectors(up,home,ease(t));handTo(bulbW())});tubeIn.scale.y=1;
 const f1=LH.position.clone();tween(400,t=>LH.position.lerpVectors(f1,HOME_L,ease(t)));ZOOM=1;slideTag.visible=st.p<3;coverTag.visible=true;await goHome()};
const onStage=g=>{g.rotation.y=MRY;g.position.copy(STAGE)};
const act=async(id)=>{if(st.busy)return;st.busy=1;keepWhy='';try{
 if(id==='coat'){if(!st.coat){await moveTo(coatG,C.position.clone().add(new THREE.Vector3(0,-.6,0)),800,.05);coatG.visible=false;coatTag.visible=false;st.coat=1;toast('Lab coat on and buttoned up')}}
 else if(id==='gloves'){if(!st.coat){toast('Lab coat first!')}else if(!st.glo){st.glo=1;[RH,LH].forEach(h=>{h.visible=true;const to=h.position.clone();h.position.y-=.3;moveTo(h,to,700,0)});toast('Gloves on')}}
 else if(id==='goggles'){if(!st.glo){toast('Gloves before goggles!')}else if(!st.gog){await moveTo(gogG,C.position.clone().add(new THREE.Vector3(0,-.05,-.1)),700,.05);gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on');st.gog=1;toast('Goggles on. Time to make a slide!');goHome()}}
 else if(st.phase!=='prep'&&['iodine','onion','cover','slide'].includes(id)&&!st.gog){toast('Finish the safety steps first')}
 else if(st.phase==='prep'&&id==='iodine'&&st.p===0){await iodineDrop();done('drop');st.p=1}
 else if(st.phase==='prep'&&id==='onion'&&st.p===1){await reach(onionG);await moveTo(twzG,onionG.position.clone().add(new THREE.Vector3(.02,.07,0)),600,.04);await tween(350,()=>{});await moveTo(twzG,slideG.position.clone().add(new THREE.Vector3(.0,.02,0)),800,.06);peelM.visible=true;await moveTo(twzG,twzHome,600,.05);done('peel');st.p=2}
 else if(st.phase==='prep'&&(id==='cover'||id==='slide')&&st.p===2&&id==='cover'){toast('Choose how to lower the coverslip')}
 else if(id==='cvAngle'&&st.p===2){await lowerCover();done('cover');st.p=3;slideG.attach(coverG)}
 else if(st.phase==='prep'&&id==='slide'&&st.p===3){await reach(slideG);slideTag.visible=false;const from=slideG.position.clone();await tween(900,t=>{const e=ease(t);slideG.position.lerpVectors(from,STAGE,e);slideG.position.y+=Math.sin(Math.PI*e)*.08;slideG.rotation.y=MRY*e});done('stage');st.phase='focus';st.m=0}
 else if(id==='micro'&&['focus','cal','meas'].includes(st.phase)){await reach(microG);openEye(true);if(st.phase==='focus'&&!st.toldDrag){st.toldDrag=1;toast('Drag the round view to move the slide around')}}
 else if(id==='micro'&&!st.gog){toast('Finish the safety steps first')}
 else if(id==='micro'&&st.phase==='prep'){toast('Make the slide first')}
 else if(id==='lookup'){openEye(false)}
 else if(id==='swapM'){slideG.visible=false;smG.visible=true;smTag.visible=false;onStage(smG);MS.slide='micro';MS.m0=210;drawEye();toast('Stage micrometer on. It is in focus at the same height.')}
 else if(id==='swapO'){smG.visible=true;place(smG,SMX,TOP,SMZ,-.15);smTag.visible=true;slideG.visible=true;onStage(slideG);MS.slide='onion';MS.sx=160;MS.sy=40;if(MS.obj!==400){MS.obj=400}drawEye()}
 else if(id==='check'){const a=+$('in-epu').value,b=+$('in-um').value;
  if(!$('in-epu').value){toast('Type how many eyepiece units long cell X is')}
  else if(Math.abs(a-80)>6){toast(a>86?'Too long. Is the left end exactly on 0? Read where the right end is.':'Too short. Line the left end up with 0 and read the right end.')}
  else{done('epu');if(!$('in-um').value){toast('Now times your units by 2.5 µm');st.busy=0;keepWhy=STEPS[8][2];return finish()}else if(Math.abs(b-a*2.5)>Math.max(3,a*2.5*.03)){toast(`Not quite: ${a} units × 2.5 µm = ?`);st.busy=0;keepWhy=STEPS[8][2];return finish()}else{done('len');keepWhy=`Cell X is about ${Math.round(a*2.5)} µm long (${a} × 2.5 µm). Onion epidermis cells are long and narrow, like bricks in a wall, and the iodine has stained each nucleus brown.`;st.phase='done';openEye(false)}}}
 else if(id==='micrometer'&&st.phase==='cal'&&MS.slide!=='micro'){openEye(true);st.busy=0;return act('swapM')}
 else if(['iodine','onion','cover','slide','micrometer'].includes(id)&&st.gog){toast('Not yet: follow the method card')}
 else if(id==='exam'){drawExam();$('ov-id').hidden=false}
 else if(id==='results'){drawRes();$('ov-res').hidden=false}
 }finally{finish()}};
const finish=()=>{st.busy=0;const k=keepWhy;const ev1=$('in-epu')?.value,ev2=$('in-um')?.value;ui();if(k)$('why').textContent=k;if($('in-epu')){if(ev1)$('in-epu').value=ev1;if(ev2)$('in-um').value=ev2}};
// microscope controls
const focusCheck=()=>{const ok=Math.abs(MS.f)<=OBJ[MS.obj].tol;if(!ok)return;const want=[40,100,400][st.m];if(st.phase==='focus'&&MS.obj===want){done(['f40','f100','f400'][st.m]);const k=keepWhy;if(st.m<2)st.m++;else{st.phase='cal'}ui();$('why').textContent=k}};
$('acts').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||st.busy)return;const d=b.dataset;
 if(d.cv){if(d.cv==='angle')act('cvAngle');else{toast('Dropping it flat traps air bubbles. Under the microscope they look like black-ringed circles. Try again.')}return}
 if(d.o){const n=+d.o;if(n===MS.obj)return;const order=[40,100,400];if(st.phase==='focus'&&order.indexOf(n)>st.m){toast('Focus at the lower power first');return}
  if(n>MS.obj)MS.f+=n===100?3:-2;else MS.f+=n===40?-1:2;MS.obj=n;drawEye();ui();focusCheck();return}
 if(d.c){if(MS.obj===400){toast('Never use the coarse focus at ×400. The objective could crash into the slide and break it. Use the fine focus.');return}MS.f+=+d.c;drawEye();focusCheck();if(Math.abs(MS.f)>OBJ[MS.obj].tol&&Math.abs(MS.f)<10&&MS.obj===100)toast('Nearly. Try the fine focus.');return}
 if(d.fi){MS.f+=+d.fi;drawEye();focusCheck();return}
 if(d.l){MS.light=Math.max(.25,Math.min(1.4,MS.light+ +d.l));drawEye();if(MS.light<.4)toast('Too dim: turn the light up');return}
 if(d.k){if(d.k==='2.5 µm'){done('cal');const k=keepWhy;st.phase='meas';ui();$('why').textContent=k}else toast('Not quite. 100 µm ÷ 40 units = ?');return}
 act(d.a)});
$('acts').addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.tagName==='INPUT')act('check')});
// raycast taps
const ray=new THREE.Raycaster(),mv=new THREE.Vector2();
let down=null;R.domElement.addEventListener('pointerdown',e=>{down={x:e.clientX,y:e.clientY,yaw,pitch,drag:false};R.domElement.setPointerCapture?.(e.pointerId)});
R.domElement.addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-down.x,dy=e.clientY-down.y;if(Math.hypot(dx,dy)>8)down.drag=true;if(down.drag){yaw=down.yaw+dx/innerWidth*2.2;pitch=down.pitch-dy/innerHeight*1.6;frame()}});
R.domElement.addEventListener('pointerup',e=>{const d=down;down=null;if(!d||d.drag)return;mv.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight)*2+1);ray.setFromCamera(mv,C);const hit=ray.intersectObjects(clickable.filter(o=>o.visible),true)[0];if(!hit)return;let o=hit.object;while(o&&!o.userData.id)o=o.parent;if(!o)return;
 if(o.userData.id==='cover'&&st.phase==='prep'&&st.p===2){toast('Choose how to lower it: the buttons in the method card');return}if(o.userData.id==='slide'&&st.phase!=='prep'){act('micro');return}act(o.userData.id)});
// results + exam
const drawRes=()=>{$('rt').innerHTML='<div class="scroll"><table><tr><th></th><th>Step</th><th>Why it matters</th></tr>'+STEPS.map(r=>{const f=st.done[r[0]];return `<tr><td>${f?'✅':'⬜'}</td><td>${r[1]}</td><td>${f?r[2]:'<span style="color:#64748b">Not done yet</span>'}</td></tr>`}).join('')+'</table></div><p style="margin:12px 0 0"><b>Calibration:</b> at ×40, 1 unit = 25 µm · at ×100, 1 unit = 10 µm · at ×400, 1 unit = 2.5 µm</p>'};
const drawExam=()=>{$('exam').innerHTML=QS.map(([q,o],i)=>`<div class="q" data-q="${i}"><p>${i+1}. ${q}</p>${o.map((x,j)=>`<button data-j="${j}">${x}</button>`).join('')}</div>`).join('')};
$('b-res').onclick=()=>{drawRes();$('ov-res').hidden=false};$('b-id').onclick=()=>{drawExam();$('ov-id').hidden=false};
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>b.closest('.ov').hidden=true);
$('exam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const q=b.closest('.q');const i=+q.dataset.q;q.querySelectorAll('button').forEach((x,j)=>{x.disabled=true;if(j===QS[i][2])x.classList.add('right')});if(+b.dataset.j!==QS[i][2])b.classList.add('wrong')});
const goHome=()=>{const fy=yaw,fp=pitch;const ty=0,tp=Math.atan2(P0.y-TOP,P0.z+.02);return tween(600,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})};$('b-view').onclick=goHome;$('b-cam').textContent='View: '+view;$('b-cam').onclick=()=>{const ks=Object.keys(VIEWS);view=ks[(ks.indexOf(view)+1)%ks.length];$('b-cam').textContent='View: '+view;frame();goHome()};
const setVis=()=>{const p=st.phase,pi=['safety','prep'].includes(p)?(p==='prep'?st.p:0):4;dropM.visible=pi>=1;peelM.visible=pi>=2;
 if(pi>=3){if(coverG.parent!==slideG){coverG.rotation.z=0;coverG.position.copy(slideG.position).add(new THREE.Vector3(-.003,.0032,0));slideG.attach(coverG)}coverTag.visible=false}
 else{if(coverG.parent!==S)S.attach(coverG);coverG.rotation.set(0,0,0);coverG.position.set(CVX-.011,TOP+.0003,CVZ);coverTag.visible=true}
 if(pi>=4){onStage(slideG);slideTag.visible=false}else{slideG.rotation.y=0;slideG.position.set(SLX,TOP,SLZ);slideTag.visible=true}
 slideG.visible=true;smG.visible=true;place(smG,SMX,TOP,SMZ,-.15);smTag.visible=true;MS.slide='onion';MS.obj=p==='focus'?[40,100,400][st.m]:p==='safety'||p==='prep'?40:400;MS.f=p==='focus'&&st.m===0||p==='safety'||p==='prep'?40:p==='focus'?3:0;MS.sx=100;MS.sy=0;st.calQ=0};
const resetAll=()=>{openEye(false);st={coat:0,gog:0,glo:0,phase:'safety',p:0,m:0,done:{},busy:0};gogG.visible=true;gogTag.visible=true;coatG.visible=true;coatTag.visible=true;place(coatG,2.099,TOP-.34,-.55,0);place(gogG,.254,TOP,-.052,-.535);$('vig').classList.remove('on');RH.visible=LH.visible=false;setVis();ui()};
$('b-reset').onclick=resetAll;
// restore saved progress
if(st.coat){coatG.visible=false;coatTag.visible=false}if(st.gog){gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on')}if(st.glo){RH.visible=LH.visible=true}
if(['cal','meas'].includes(st.phase)){st.phase='cal'}setVis();if(st.phase==='cal'){delete st.done.cal;delete st.done.epu;delete st.done.len}
ui();$('load').hidden=true;window.READY=1;setTimeout(()=>toast(TOUCH?'Drag to look around the lab':'Click and drag to look around the lab'),700);
"""
tail=seg('// ---------- loop','</script>')
tail=tail.replace("R.render(S,C)})();","R.clear();C.layers.set(0);R.render(S,C);if(!EYE){R.clearDepth();const bg=S.background;S.background=null;C.layers.set(1);R.render(S,C);S.background=bg;C.layers.set(0)}})();")
assert 'clearDepth' in tail
tail=re.sub(r"window\.LAB=\{.*?\};","window.LAB={probe:()=>{const out=[];for(const h of [.10,.14,.18,.2])for(const z of [-.16,-.13,-.1,-.08,-.06]){const r=new THREE.Raycaster(new THREE.Vector3(MX,TOP+h,MZ+z+.11),new THREE.Vector3(0,-1,0));const x=r.intersectObject(microG,true)[0];out.push([h,z,x?+(x.point.y-TOP).toFixed(3):null])}return out},look:(y,p)=>{yaw=y;pitch=p;frame()},act,st:()=>st,ui,MS,drawEye,openEye,box:id=>{const o=clickable.find(c=>c.userData.id===id);const b=box(o);return [b.min.toArray(),b.max.toArray()]},click:id=>{const o=clickable.find(c=>c.userData.id===id);const c=box(o).getCenter(new THREE.Vector3()).project(C);return [(c.x+1)/2*innerWidth,(1-c.y)/2*innerHeight]}};",tail,flags=re.S)
assert 'drawEye,openEye' in tail
tweens=re.sub(r"const reach=async obj=>\{.*?HOME_R,ease\(t\)\)\)\};","",tweens)
rest='\n'.join(L[next(k for k,l in enumerate(L) if l.startswith('</script>')):])
import sys
MRY0=sys.argv[1] if len(sys.argv)>1 else '0'
STAGE0=sys.argv[2] if len(sys.argv)>2 else 'new THREE.Vector3(MX,TOP+.12,MZ+.03)'
bench=bench.replace('MRY0',MRY0).replace('STAGE0',STAGE0)
out='\n'.join([head,data,render,bench,safety,camera,tweens,ui,tail,rest])
open(S+'/lab-micro/index.html','w').write(out)
print(len(out))
