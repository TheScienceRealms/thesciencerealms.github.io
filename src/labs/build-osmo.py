import re
S='/tmp/claude-0/s/271588687082/scratchpad'
src=open(S+'/lab-food/index.html').read()
L=src.split('\n')
def seg(a,b):
    i=next(k for k,l in enumerate(L) if l.startswith(a)); j=next(k for k,l in enumerate(L) if k>i and l.startswith(b)); return '\n'.join(L[i:j])
head='\n'.join(L[:next(k for k,l in enumerate(L) if l.startswith('// ---------- data'))])
head=head.replace('<title>Food Tests Lab</title>','<title>Water Potential Lab</title>')
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="A playable 3D school lab for AS Biology water potential. Cut potato cylinders with a cork borer, weigh them, leave them in a sucrose series, reweigh and plot percentage change in mass to find the water potential of potato tissue. Then count plasmolysed red onion cells under a microscope to find incipient plasmolysis and the solute potential. A first-person osmosis simulator with exam questions.">',head)
head=head.replace('QUIZTOPLASM · 3D PRACTICAL 1 · CCEA 1.1.8</small><h1>Biochemical tests</h1>','QUIZTOPLASM · 3D PRACTICAL 6 · CCEA 1.5.4</small><h1>Water potential: potato and onion</h1>')
head=head.replace('<span class="chip" id="c-res">0 / 30 results</span>','<span class="chip" id="c-res">0 / 12 steps</span>')
head=head.replace('<button id="b-res">Results table</button><button id="b-id">Identify samples</button>','<button id="b-res">My results</button><button id="b-id">Exam questions</button>')
head=re.sub(r'<div class="ov" id="ov-res".*?</div></div>\n','<div class="ov" id="ov-res" hidden><div class="card"><h2>My results</h2><div id="rt"></div><p style="margin-top:12px"><button class="go" data-close>Back to the bench</button></p></div></div>\n<div class="ov" id="ov-g" hidden><div class="card"><h2>Plot your results</h2><p id="gtxt" style="margin:0 0 8px"></p><canvas id="gcv" width="680" height="430" style="width:100%;max-width:680px;touch-action:none;cursor:crosshair;background:#fff;border-radius:10px;display:block"></canvas><div id="gacts" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px"></div><div id="gtab"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p></div></div>\n',head,flags=re.S)
head=re.sub(r'<div class="ov" id="ov-id".*?</div></div>\n','<div class="ov" id="ov-id" hidden><div class="card"><h2>Exam questions</h2><p style="color:var(--muted);margin:0 0 6px">AS-style questions on water potential. Choose an answer to see if you are right.</p><div id="exam"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p>\n<p class="credit">3D models: microscope, lab bench, fume hood, fridge, eye wash, skeleton, anatomical heart, DNA, glucose and test tube rack by vinish.dev (CC BY 4.0); potato by Blender3D, purple onion by mjkzz, cutting board by marcosramone25, scalpel by Judith Solomon (all Sketchfab, CC BY 4.0); gloves, goggles, digital balance, stopwatch, lab coat and salt lattice from mint.gg (CC0). Red onion plasmolysis photos: time-lapse by Gabe Classon (Wikimedia Commons, CC0). Cork borer, ruler, boiling tubes and dishes drawn in code.</p></div></div>\n',head,flags=re.S)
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
head=head.replace('<div id="vig"></div>','<div id="vig"></div><div id="eye" hidden><canvas id="ev-s" width="600" height="600"></canvas></div><div id="eyecap" hidden></div><div id="wait" hidden><div>⏱ 24 hours later…</div></div>')

data=r"""// ---------- data ----------
const CONC=[0,.2,.4,.6,.8,1.0],M0=[.92,.88,.95,.90,.86,.93],PCT=[14.2,4.6,-3.8,-10.9,-15.8,-19.1];
const M1=M0.map((m,i)=>+(m*(1+PCT[i]/100)).toFixed(2));const PC=M1.map((m,i)=>+((m-M0[i])/M0[i]*100).toFixed(1));
const PSI=[[0.1,-260],[0.2,-540],[0.3,-860],[0.4,-1120],[0.5,-1450],[0.6,-1800],[0.8,-2580],[1.0,-3510]];
const STEPS=[['bore','Potato cylinders cut with a cork borer','Using one cork borer gives every cylinder the same diameter, so they all have the same surface area for osmosis.'],
 ['trim','Trimmed to 30 mm, skin removed','Same length means the same surface area and volume. The skin is removed because it is waterproof and would slow osmosis.'],
 ['weigh','Blotted and weighed','Blotting removes surface water, so only the mass of the tissue is recorded. Each starting mass goes in the table.'],
 ['tubes','One cylinder in each sucrose solution','The series runs from 0 (distilled water) to 1.0 mol dm⁻³. The tubes are covered so water cannot evaporate and change the concentrations.'],
 ['wait','Left for 24 hours','Long enough for the tissue to reach equilibrium with the solution, so its mass stops changing.'],
 ['reweigh','Blotted and reweighed','Percentage change in mass is used, not change in mass, because the cylinders started with different masses.'],
 ['graph','x-intercept found (≈ 0.31 mol dm⁻³)','Where the % change in mass is zero there is no net movement of water: the water potential of the tissue equals the water potential of the solution.'],
 ['psi','Water potential of potato ≈ −890 kPa','Read from the table: 0.31 mol dm⁻³ sucrose lies between 0.3 (−860 kPa) and 0.4 (−1120 kPa), so the potato tissue is about −890 kPa.'],
 ['peel','Red onion epidermis in each solution','Red onion is used because the coloured sap in the vacuole makes it easy to see the protoplast pulling away from the cell wall.'],
 ['count','Plasmolysed cells counted','A cell is plasmolysed when its protoplast has pulled away from the cell wall. Count at least 20 cells at each concentration.'],
 ['inc','Incipient plasmolysis at ≈ 0.46 mol dm⁻³','Incipient plasmolysis is when 50% of the cells are plasmolysed. The protoplast is only just pulling away from the wall, so the pressure potential is 0.'],
 ['psis','Solute potential of onion cells ≈ −1300 kPa','At incipient plasmolysis ψp = 0, so ψ = ψs. The solute potential of the cells equals the water potential of 0.46 mol dm⁻³ sucrose: about −1300 kPa.']];
const QS=[["Why is percentage change in mass used instead of change in mass?",["The cylinders had different starting masses, so % change lets them be compared fairly","It gives bigger numbers that are easier to plot","The balance can only measure percentages"],0],
 ["What does it mean when the potato shows 0% change in mass?",["The water potential of the tissue equals the water potential of the solution, so there is no net movement of water","The potato cells have died","Sucrose has moved into the cells"],0],
 ["Why are the cylinders blotted before weighing?",["To remove surface solution so only the mass of the tissue is measured","To stop osmosis happening","To make them lighter so the balance reads accurately"],0],
 ["Why is the pressure potential zero at incipient plasmolysis?",["The protoplast is just pulling away from the cell wall, so the wall exerts no pressure on it","The cell wall has broken","Water has stopped moving in and out of the cell"],0],
 ["A potato cylinder gains mass in distilled water. Why?",["Water moves by osmosis from the higher water potential of the water into the lower water potential of the cells","Sucrose moves into the cells by diffusion","The cells take water in by active transport"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,done:{},cnt:{},busy:0};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,a:st.a,b:st.b,done:st.done,cnt:st.cnt}));
"""
render=seg('// ---------- renderer','// ---------- bench objects')
render=re.sub(r"let bench,glove,.*?;\ntry\{\[bench.*?\]=await Promise\.all\(\[.*?\]\.map\(load\)\)\}",
 "let bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,onion,cboard,bscal,potato,scaleM,rackM,watchM,trayM,twz,mneedle;\ntry{[bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,onion,cboard,bscal,potato,scaleM,rackM,watchM,trayM,twz,mneedle]=await Promise.all(['v-lab-bench','m-disposable-nitrile-glove','m-lab-safety-goggles','v-fume-hood','v-lab-fridge','v-eyewash-station','m-white-lab-coat','anatomical-human-heart','salt-crystal-lattice-model','dna-double-helix-model','glucose-molecule-model','hanging-classroom-skeleton','v-microscope','s-onion','s-board','s-scalpel-blue','s-potato','m-digital-lab-scale','v-test-tube-rack','m-stopwatch','s-plastic-tray','m-medical-tweezers','s-mounted-needle'].map(load))}",render,flags=re.S)
assert 's-potato' in render
# spec-gloss models (the potato): use their first texture
a="const g=await new Promise((ok,no)=>L.parse(toGLB(j),'',ok,no));"
assert a in render
render=render.replace(a,"const sg=(j.extensionsUsed||[]).includes('KHR_materials_pbrSpecularGlossiness');"+a+"if(sg){try{const t=await g.parser.getDependency('texture',0);t.colorSpace=THREE.SRGBColorSpace;t.flipY=false;g.scene.traverse(o=>{if(o.isMesh)o.material=new THREE.MeshStandardMaterial({map:t,roughness:.8})})}catch(e){}}")
render=render.replace("['Benedict’s: blue → green → yellow →','              orange → brick red','Biuret: blue → lilac','Iodine: yellow-brown → blue-black','Emulsion: clear → milky'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Always include a water control!',40,500)",
 "['ψ = ψs + ψp','Water moves from higher ψ to lower ψ','% change = (final − initial) ÷ initial × 100','Incipient plasmolysis: ψp = 0, so ψ = ψs'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Blot every cylinder before weighing!',40,470)")
render=render.replace("g.fillText('Food tests',40,80)","g.fillText('Water potential',40,80)")
assert 'Water potential' in render
render=render.replace('const NMOD=16;','const NMOD=23;')
render=render.replace("R.setPixelRatio(Math.min(devicePixelRatio,2));","R.autoClear=false;R.setPixelRatio(Math.min(devicePixelRatio,2));",1)

bench=r"""// ---------- bench objects ----------
const clickable=[];const reg=(o,id)=>{o.userData.id=id;clickable.push(o);return o};
const layFlat=(o,len,x,z,ry)=>{let s=size(o);if(s.x<=s.y&&s.x<=s.z)o.rotation.z=Math.PI/2;else if(s.z<=s.y&&s.z<=s.x)o.rotation.x=Math.PI/2;o.updateMatrixWorld(true);s=size(o);o.scale.multiplyScalar(len/Math.max(s.x,s.z));o.traverse(m=>{if(m.isMesh)m.castShadow=true});const g=new THREE.Group();g.add(o);return place(g,x,TOP,z,ry)};
const G=(m,len,x,z,ry=0,y=TOP)=>{fitMax(m,len);const g=new THREE.Group();g.add(m);return place(g,x,y,z,ry)};
// cutting board, potato, scalpel, cork borer, ruler
const BX=-.268,BZ=.18;G(cboard,.24,BX,BZ);const BT=TOP+.012;
const potG=G(potato,.1,-.325,.142,.662,TOP+.002);reg(potG,'potato');tag('Potato',-.325,TOP+.09,.142,'#fef3c7',.8);
const scalG=layFlat(bscal,.14,-.213,.135,.15);reg(scalG,'scalpel');tag('Scalpel',-.213,TOP+.03,.135,'#e0f2fe',.75);
const brass=M(0xb8892f,{metalness:.85,roughness:.3});const borer=new THREE.Group();{const t=new THREE.Mesh(new THREE.CylinderGeometry(.0048,.0048,.075,20,1,true),brass);borer.add(t);const r=new THREE.Mesh(new THREE.TorusGeometry(.011,.0028,10,24),brass);r.position.y=.044;r.rotation.x=Math.PI/2;borer.add(r);borer.traverse(o=>{if(o.isMesh){o.castShadow=true;o.material.side=THREE.DoubleSide}})}
const BORH=new THREE.Vector3(-.296,BT+.006,.236);borer.position.copy(BORH);borer.rotation.set(0,-.524,Math.PI/2);S.add(reg(borer,'borer'));tag('Cork borer',-.296,TOP+.04,.236,'#e0f2fe',.75);
{const rt=tex(512,64,(g,w,h)=>{g.fillStyle='#f8fafc';g.fillRect(0,0,w,h);g.fillStyle='#111';for(let i=0;i<=150;i++){const x=12+i*3.25;g.fillRect(x,0,1,i%10?10:i%5?15:22)}g.font='bold 14px sans-serif';for(let i=0;i<=15;i++)g.fillText(i,10+i*32.5,44)});const rm=new THREE.Mesh(new THREE.BoxGeometry(.16,.002,.025),[M(0xf8fafc),M(0xf8fafc),new THREE.MeshStandardMaterial({map:rt,roughness:.5}),M(0xf8fafc),M(0xf8fafc),M(0xf8fafc)]);rm.position.set(-.107,TOP+.001,.214);rm.rotation.y=Math.PI/2;S.add(rm)}
// potato cylinders (hidden until bored)
const cylM=M(0xf1dfae,{roughness:.55});const CYL=[];for(let i=0;i<6;i++){const c=new THREE.Mesh(new THREE.CylinderGeometry(.0055,.0055,.03,18),cylM.clone());c.rotation.x=Math.PI/2;c.castShadow=true;c.visible=false;S.add(c);CYL.push(c)}
const boardSpot=i=>new THREE.Vector3(-.25+i*.016,BT+.0055,.195);
// paper towel, balance, stopwatch
const towel=new THREE.Mesh(new THREE.BoxGeometry(.121,.0015,.099),M(0xffffff,{roughness:1}));towel.position.set(.007,TOP+.001,.219);S.add(towel);tag('Paper towel',.007,TOP+.03,.219,'#f1f5f9',.75);
const towelSpot=i=>new THREE.Vector3(-.033+i*.016,TOP+.007,.219);
const balG=G(scaleM,.15,.356,.185,-.774);reg(balG,'balance');const balB=box(balG);const PAN=new THREE.Vector3((balB.min.x+balB.max.x)/2,balB.max.y,(balB.min.z+balB.max.z)/2-.01);
let massTag=null;const showMass=t=>{if(massTag)S.remove(massTag);massTag=tag(t,PAN.x+.03,PAN.y+.05,PAN.z,'#dcfce7',.9)};showMass('0.00 g');
const watchG=G(watchM,.06,.147,-.03,-.3);reg(watchG,'watch');tag('Stopwatch',.147,TOP+.06,-.03,'#e0f2fe',.75);
// boiling tubes in the rack (the rack's own tubes are hidden)
fitMax(rackM,.21);const RGL=[];rackM.traverse(o=>{if(o.isMesh&&o.material&&/Glass|Liquid|Cork/.test(o.material.name)){o.visible=false;if(/Glass/.test(o.material.name))RGL.push(o)}});const rackG=new THREE.Group();rackG.add(rackM);place(rackG,-.011,TOP,-.094,0);reg(rackG,'rack');const rb=box(rackG);
const HOLES=(()=>{rackG.updateMatrixWorld(true);const pts=[];const v=new THREE.Vector3();RGL.forEach(m=>{const pa=m.geometry.attributes.position;for(let i=0;i<pa.count;i+=3){v.fromBufferAttribute(pa,i).applyMatrix4(m.matrixWorld);pts.push([v.x,v.y,v.z])}});
 const cl=[];pts.forEach(([x,y,z])=>{let c=cl.find(c=>Math.hypot(c.x-x,c.z-z)<.009);if(!c){c={x,z,n:0,sx:0,sz:0,miny:1e9,maxy:-1e9};cl.push(c)}c.n++;c.sx+=x;c.sz+=z;c.miny=Math.min(c.miny,y);c.maxy=Math.max(c.maxy,y)});
 return cl.filter(c=>c.n>20).map(c=>({x:c.sx/c.n,z:c.sz/c.n,y0:c.miny,y1:c.maxy}))})();window.HOLES=HOLES;
const glassM=new THREE.MeshStandardMaterial({color:0xeaf6ff,roughness:.05,transparent:true,opacity:.3,side:THREE.DoubleSide,depthWrite:false});
const TH=HOLES.filter(h=>h.y1-h.y0>.1),HX=[...new Set(TH.map(h=>+h.x.toFixed(3)))].sort((a,b)=>a-b),HZ=TH.length?Math.max(...TH.map(h=>h.z)):null,HY=TH.length?Math.min(...TH.map(h=>h.y0)):TOP+.008;
const TUBE=[];CONC.forEach((c,i)=>{const g=new THREE.Group();const t=new THREE.Mesh(new THREE.CylinderGeometry(.0085,.0085,.14,20,1,true),glassM);t.position.y=.07;g.add(t);const bt=new THREE.Mesh(new THREE.SphereGeometry(.0085,16,8,0,6.283,Math.PI/2,Math.PI/2),glassM);bt.position.y=.0085;g.add(bt);t.position.y=.0085+.07;
 const lq=new THREE.Mesh(new THREE.CylinderGeometry(.0079,.0079,.065,20),new THREE.MeshStandardMaterial({color:0xdbeafe,roughness:.1,transparent:true,opacity:.45,depthWrite:false}));lq.position.y=.041;g.add(lq);
 const x=HX.length===6?HX[i]:rb.min.x+(rb.max.x-rb.min.x)*(.115+i*.154);g.position.set(x,HY,HZ??(rb.min.z+rb.max.z)/2+.012);S.add(g);TUBE.push(g);tag(c.toFixed(1),x,TOP+.185,g.position.z,'#fef9c3',.6)});
tag('Sucrose (mol dm⁻³)',-.011,TOP+.19,-.094,'#e0f2fe',.8);
const inTube=i=>TUBE[i].position.clone().add(new THREE.Vector3(0,.026,0));
// red onion and six dishes for part B
{const tg=G(trayM,.241,-.258,-.14,-3.142);tg.traverse(o=>{if(o.isMesh){o.material=o.material.clone();o.material.color.set(0xe7e2cf)}})}
const twzG=layFlat(twz,.109,-.234,-.162,-.262);const twzHome=twzG.position.clone();layFlat(mneedle,.109,-.239,-.113,0);
const onionG=G(onion,.075,-.323,-.157,2.1,TOP-.005);reg(onionG,'onion');tag('Red onion',-.323,TOP+.1,-.157,'#fef3c7',.8);
const dishM=new THREE.MeshStandardMaterial({color:0xeaf6ff,roughness:.05,transparent:true,opacity:.45});const STRIP=[];const EDGE=EDGE0;
CONC.forEach((c,i)=>{const d=new THREE.Mesh(new THREE.CylinderGeometry(.019,.019,.008,24,1,true),dishM);const [x,z]=[[-.296,-.024],[-.204,-.025],[-.25,-.025],[-.25,.021],[-.295,.019],[-.204,.02]][i];d.position.set(x,TOP+.004,z);S.add(d);const base=new THREE.Mesh(new THREE.CylinderGeometry(.019,.019,.001,24),dishM);base.position.set(x,TOP+.0005,z);S.add(base);
 const sp=new THREE.Mesh(new THREE.BoxGeometry(.012,.0006,.009),M(0xa21caf,{roughness:.5}));sp.position.set(x,TOP+.0015,z);sp.visible=false;S.add(sp);STRIP.push(sp);tag(c.toFixed(1),x,TOP+.03,z,'#fce7f3',.55)});
tag('Onion dishes',-.25,TOP+.065,-.002,'#fce7f3',.75);
// microscope
const microG=G(micro,.3,.29,-.066,-.35);reg(microG,'micro');tag('Microscope',.29,TOP+.34,-.066,'#e0f2fe',.85);
"""
safety=seg('// safety kit: goggles','// ---------- camera framing')
safety=safety.replace("place(gogG,-.184,TOP,.252,.25)","place(gogG,.172,TOP,.127,-.4)").replace("tag('Goggles',-.184,TOP+.07,.252,'#fde68a')","tag('Goggles',.172,TOP+.07,.127,'#fde68a')")
assert '.172,TOP,.127' in safety
safety=safety.replace("const RH=hand(1),LH=hand(-1);","const RH=hand(1),LH=hand(-1);const L1=o=>o.traverse(m=>m.layers.set(1));L1(RH);L1(LH);S.traverse(o=>{if(o.isLight)o.layers.enableAll()});")
camera=seg('// ---------- camera framing','// ---------- tweens')
camera=camera.replace("let view='Standing';","let view='Close';")
tweens=seg('// ---------- tweens','// ---------- UI')
tweens=re.sub(r"const OFFR=.*?(?=const reach=)","",tweens,flags=re.S)
tweens=re.sub(r"const reach=async obj=>\{.*?HOME_R,ease\(t\)\)\)\};","",tweens)

ui=r"""// ---------- eyepiece: red onion cells ----------
const EV=$('ev-s'),ev=EV.getContext('2d');let EYE=false;const ES={slide:2,marks:{}};
// real photos: red onion epidermis plasmolysing (time-lapse frames by Gabe Classon, CC0)
const IMGS=CONC.map((_,i)=>{const im=new Image();im.onload=()=>{if(EYE)drawEye()};im.src='img/plas'+i+'.jpg';return im});
const CLASS=[0,0,35,85,100,100];const PLAS=CLASS;
const drawEye=()=>{const k=ES.slide,mk=ES.marks[k]||[];ev.setTransform(1,0,0,1,0,0);ev.fillStyle='#000';ev.fillRect(0,0,600,600);
 const im=IMGS[k];if(im.complete&&im.naturalWidth)ev.drawImage(im,0,0,600,600);
 mk.forEach(([x,y])=>{ev.fillStyle='#facc15';ev.beginPath();ev.arc(x,y,11,0,7);ev.fill();ev.strokeStyle='#111';ev.lineWidth=2;ev.stroke();ev.fillStyle='#111';ev.font='bold 14px sans-serif';ev.textAlign='center';ev.textBaseline='middle';ev.fillText('✓',x,y+1);ev.textAlign='left';ev.textBaseline='alphabetic'});
 const gr=ev.createRadialGradient(300,300,240,300,300,300);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.65)');ev.fillStyle=gr;ev.fillRect(0,0,600,600);
 $('eyecap').textContent=`Red onion · ${CONC[k].toFixed(1)} mol dm⁻³ · ×400 · ticked ${mk.length}`};
const openEye=v=>{EYE=v;document.body.classList.toggle('eyeon',v);$('eye').hidden=!v;$('eyecap').hidden=!v;if(v)drawEye();ui()};
$('eye').addEventListener('click',e=>{const r=$('eye').getBoundingClientRect(),sc=600/r.width,x=(e.clientX-r.left)*sc,y=(e.clientY-r.top)*sc;if(Math.hypot(x-300,y-300)>285)return;const k=ES.slide;const m=ES.marks[k]||(ES.marks[k]=[]);const j=m.findIndex(([a,b])=>Math.hypot(a-x,b-y)<16);j>=0?m.splice(j,1):m.push([x,y]);drawEye();ui()});
// ---------- graph ----------
const GC=$('gcv'),gx=GC.getContext('2d');let GX=null;
const gmap=(c,p)=>[70+c*580,215-p*7.5];
const drawGraph=()=>{gx.clearRect(0,0,680,430);gx.fillStyle='#fff';gx.fillRect(0,0,680,430);gx.strokeStyle='#e5e7eb';gx.lineWidth=1;for(let c=0;c<=1.001;c+=.1){const [x]=gmap(c,0);gx.beginPath();gx.moveTo(x,30);gx.lineTo(x,400);gx.stroke()}for(let p=-24;p<=24;p+=4){const [,y]=gmap(0,p);gx.beginPath();gx.moveTo(70,y);gx.lineTo(650,y);gx.stroke()}
 gx.strokeStyle='#111';gx.lineWidth=2;gx.beginPath();gx.moveTo(70,30);gx.lineTo(70,400);gx.stroke();const [,y0]=gmap(0,0);gx.beginPath();gx.moveTo(70,y0);gx.lineTo(650,y0);gx.stroke();
 gx.fillStyle='#111';gx.font='13px Inter,sans-serif';gx.textAlign='center';for(let c=0;c<=1.001;c+=.2){const [x]=gmap(c,0);gx.fillText(c.toFixed(1),x,y0+18)}gx.fillText('Sucrose concentration / mol dm⁻³',360,424);gx.textAlign='right';for(let p=-24;p<=24;p+=8){const [,y]=gmap(0,p);gx.fillText((p>0?'+':'')+p,62,y+4)}
 gx.save();gx.translate(16,215);gx.rotate(-Math.PI/2);gx.textAlign='center';gx.fillText('% change in mass',0,0);gx.restore();
 gx.strokeStyle='#2563eb';gx.lineWidth=2.5;gx.beginPath();CONC.forEach((c,i)=>{const [x,y]=gmap(c,PC[i]);i?gx.lineTo(x,y):gx.moveTo(x,y)});gx.stroke();
 CONC.forEach((c,i)=>{const [x,y]=gmap(c,PC[i]);gx.fillStyle='#1d4ed8';gx.beginPath();gx.arc(x,y,5,0,7);gx.fill()});
 if(GX!=null){const [x]=gmap(GX,0);gx.strokeStyle='#dc2626';gx.lineWidth=2;gx.setLineDash([6,5]);gx.beginPath();gx.moveTo(x,30);gx.lineTo(x,400);gx.stroke();gx.setLineDash([]);gx.fillStyle='#dc2626';gx.textAlign='center';gx.font='bold 14px Inter,sans-serif';gx.fillText(GX.toFixed(2)+' mol dm⁻³',x,46)}};
const psiTable=()=>'<table><tr><th>Sucrose / mol dm⁻³</th>'+PSI.map(p=>`<td>${p[0].toFixed(1)}</td>`).join('')+'</tr><tr><th>ψ / kPa</th>'+PSI.map(p=>`<td>${p[1]}</td>`).join('')+'</tr></table>';
const graphUI=()=>{drawGraph();const ga=$('gacts');ga.innerHTML='';$('gtab').innerHTML='';
 if(!st.done.graph){$('gtxt').innerHTML='Your points are plotted with a line through them. <b>Click on the x-axis where the line crosses 0% change in mass.</b>'}
 else if(!st.done.psi){$('gtxt').innerHTML=`The line crosses zero at about <b>${(GX??.31).toFixed(2)} mol dm⁻³</b>. Use the table to find the water potential of the potato tissue.`;$('gtab').innerHTML=psiTable();ga.innerHTML=['about −890 kPa','about +890 kPa','about −540 kPa','about −1450 kPa'].sort(()=>Math.random()-.5).map(x=>`<button data-psi="${x}">${x}</button>`).join('')}
 else{$('gtxt').innerHTML='<b>Water potential of the potato tissue ≈ −890 kPa.</b> Part A done.';$('gtab').innerHTML=psiTable()}};
GC.addEventListener('click',e=>{if(st.done.graph)return;const r=GC.getBoundingClientRect(),s=680/r.width,x=(e.clientX-r.left)*s,y=(e.clientY-r.top)*s;const [,y0]=gmap(0,0);if(Math.abs(y-y0)>70){toast('Click on the x-axis (the 0% line), where the blue line crosses it');return}
 GX=Math.max(0,Math.min(1,(x-70)/580));if(GX>=.24&&GX<=.38){done('graph');st.a=7;graphUI();ui();$('why').textContent=STEPS[6][2]}else{drawGraph();toast(GX<.24?'A bit further right: where does the blue line cross zero?':'A bit further left: where does the blue line cross zero?')}});
$('gacts').addEventListener('click',e=>{const b=e.target.closest('button[data-psi]');if(!b)return;if(b.dataset.psi==='about −890 kPa'){done('psi');st.phase='B';st.b=0;graphUI();ui();$('why').textContent=STEPS[7][2]}else toast('Not quite. Find 0.31 between 0.3 and 0.4 in the table. Water potentials are negative.')});
// ---------- UI ----------
const toast=t=>{const e=$('toast');e.textContent=word(t);e.classList.add('on');clearTimeout(toast.h);toast.h=setTimeout(()=>e.classList.remove('on'),3200)};
const nres=()=>Object.keys(st.done).length;let keepWhy='';
const aim=(p,label)=>{setArrow(label);arrow.position.copy(p).add(new THREE.Vector3(0,.035,0));arrow.userData.y=arrow.position.y;arrow.visible=true;
 C.updateMatrixWorld();const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(C.projectionMatrix,C.matrixWorldInverse));if(!fr.containsPoint(arrow.position)){const fy=yaw,fp=pitch,dx=p.x-P0.x,dz=p.z-P0.z,dy=p.y-.05-P0.y;const ty=Math.atan2(-dx,-dz),tp=Math.atan2(-dy,Math.hypot(dx,dz));tween(700,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})}};
const NAMES={coat:'▼ Lab coat',gloves:'▼ Gloves',goggles:'▼ Goggles',borer:'▼ Cork borer',potato:'▼ Potato',scalpel:'▼ Scalpel',balance:'▼ Balance',rack:'▼ Sucrose tubes',watch:'▼ Stopwatch',onion:'▼ Red onion',micro:'▼ Microscope'};
const pointAt=id=>{const o=clickable.find(c=>c.userData.id===id);if(!o){arrow.visible=false;return}const b=box(o);aim(new THREE.Vector3((b.min.x+b.max.x)/2,b.max.y,(b.min.z+b.max.z)/2),NAMES[id]||'▼ here')};
const done=id=>{if(st.done[id])return;st.done[id]=1;const s=STEPS.find(x=>x[0]===id);toast('✓ '+s[1]);keepWhy=s[2]};
const ASTEP=[['borer','Part A · potato. Tap the <b>cork borer</b> to cut six cylinders from the potato.','Cut cylinders'],
 ['scalpel','Tap the <b>scalpel</b> to trim every cylinder to <b>30 mm</b> against the ruler and cut off the skin.','Trim to 30 mm'],
 ['balance','<b>Blot</b> each cylinder on the paper towel, then weigh it on the <b>balance</b>. Tap the balance.','Blot and weigh'],
 ['rack','Put one cylinder into each <b>sucrose solution</b>, from 0 to 1.0 mol dm⁻³. Tap the tubes.','Into the tubes'],
 ['watch','Cover the tubes and leave them. Tap the <b>stopwatch</b> to skip ahead 24 hours.','Leave for 24 hours'],
 ['balance','Take each cylinder out, <b>blot</b> it and <b>reweigh</b> it. Tap the balance.','Blot and reweigh'],
 [null,'Your results table is filled in. Now <b>plot the graph</b> to find where there is no change in mass.','Plot the graph'],
 [null,'Use the graph and table to find the <b>water potential</b> of the potato.','Open the graph']];
const ui=()=>{['coat','gog','glo'].forEach(k=>$('c-'+k).classList.toggle('ok',!!st[k]));$('c-res').textContent=nres()+' / 12 steps';$('c-res').classList.toggle('ok',nres()>=12);
 const acts=$('acts');let html='';$('why').textContent='';arrow.visible=false;const S1=$('step');
 if(!st.coat){S1.innerHTML='Safety first. Tap the <b>lab coat</b> hanging on the wall to put it on.';html=`<button class="go" data-a="coat">Put on lab coat</button>`;pointAt('coat')}
 else if(!st.glo){S1.innerHTML='Tap the <b>glove box</b> to put on nitrile gloves.';html=`<button class="go" data-a="gloves">Put on gloves</button>`;pointAt('gloves')}
 else if(!st.gog){S1.innerHTML='Tap the <b>safety goggles</b> to put them on. You will be using a sharp scalpel and cork borer.';html=`<button class="go" data-a="goggles">Put on goggles</button>`;pointAt('goggles')}
 else if(st.phase==='safety'){st.phase='A';st.a=0;return ui()}
 else if(st.phase==='A'){const P=ASTEP[st.a];S1.innerHTML=`Step ${st.a+1} of 8 · `+P[1];html=`<button class="go" data-a="${P[0]?P[0]:'graph'}">${P[2]}</button>`;if(P[0])pointAt(P[0])}
 else if(st.phase==='B'){if(st.b===0){S1.innerHTML='Part B · red onion. Tap the <b>red onion</b> to peel a strip of epidermis into each dish of sucrose solution, and leave them for 20 minutes.';html=`<button class="go" data-a="onion">Peel the onion</button>`;pointAt('onion')}
  else if(st.b===1){if(!EYE){S1.innerHTML='Tap the <b>microscope</b> to look at the onion strips.';html=`<button class="go" data-a="micro">Look down the microscope</button>`;pointAt('micro')}
   else{const k=ES.slide,need=[2,3].filter(i=>st.cnt[i]==null);S1.innerHTML=(need.length?`Look at <b>20 cells</b> in the <b>${need.map(i=>CONC[i].toFixed(1)).join(' and ')} mol dm⁻³</b> slides. Tap each cell that is <b>plasmolysed</b>: the purple protoplast has shrunk away from the cell wall, leaving a clear gap.`:'Counting done. Look up from the microscope.')+(k===2||k===3?(st.cnt[k]!=null?` ✓ You counted ${st.cnt[k]} of 20.`:''):' Compare this slide with the others.');
    html=`<div class="mrow"><b>Slide</b>${CONC.map((c,i)=>`<button data-sl="${i}" class="${i===k?'on':''}">${c.toFixed(1)}</button>`).join('')}</div><div class="mrow">${(k===2||k===3)&&st.cnt[k]==null?`<button class="go" data-a="count">Done counting (${(ES.marks[k]||[]).length} of 20)</button><button data-a="clear">Clear marks</button>`:''}<button data-a="lookup">Look up from microscope</button></div>`}}
  else if(st.b===2){S1.innerHTML='Your table shows the <b>% of cells plasmolysed</b>. At what concentration are <b>50%</b> plasmolysed (incipient plasmolysis)?';html=['0.31','0.46','0.60','0.80'].map(x=>`<button data-inc="${x}">${x} mol dm⁻³</button>`).join('');$('why').innerHTML=plasTable()}
  else{S1.innerHTML='At incipient plasmolysis ψp = 0, so ψs of the cells = ψ of the solution. Use the table: what is the <b>solute potential</b> of the onion cells?';html=['about −1300 kPa','about −890 kPa','0 kPa','about +1300 kPa'].map(x=>`<button data-psis="${x}">${x}</button>`).join('');$('why').innerHTML=psiTable()}}
 else if(st.phase==='done'){S1.innerHTML='Practical complete! Wash the scalpel and cork borer, and wipe down the bench. Then try the exam questions.';html=`<button class="go" data-a="exam">Exam questions</button><button data-a="results">My results</button><button data-a="graph">Graph</button>`}
 acts.innerHTML=html;S1.innerHTML=word(S1.innerHTML)};
const plasTable=()=>'<table style="width:100%;font-size:12px;border-collapse:collapse"><tr><th style="text-align:left">Sucrose / mol dm⁻³</th>'+CONC.map(c=>`<td>${c.toFixed(1)}</td>`).join('')+'</tr><tr><th style="text-align:left">Class: % plasmolysed</th>'+CLASS.map(v=>`<td>${v}</td>`).join('')+'</tr>'+(st.cnt[2]!=null?'<tr><th style="text-align:left">Your count</th>'+CONC.map((c,i)=>`<td>${st.cnt[i]!=null?st.cnt[i]*5:'–'}</td>`).join('')+'</tr>':'')+'</table>';
// ---------- actions ----------
const RHOFF=new THREE.Vector3(.035,-.015,.1),TROFF=new THREE.Vector3(.03,-.004,.105);const handTo=(p,o=RHOFF)=>{if(RH.visible)RH.position.copy(C.worldToLocal(p.clone()).add(o))};
const reach=async obj=>{if(!RH.visible)return;const p=box(obj).getCenter(new THREE.Vector3());const local=C.worldToLocal(p.clone());const tgt=local.add(new THREE.Vector3(.02,-.04,.12));const from=RH.position.clone();await tween(350,t=>RH.position.lerpVectors(from,tgt,ease(t)));tween(400,t=>RH.position.lerpVectors(tgt,HOME_R,ease(t)))};
const carry=async(o,to,ms=600,lift=.05)=>{if(RH.visible){const h0=RH.position.clone(),h1=C.worldToLocal(o.position.clone()).add(RHOFF);if(h0.distanceTo(h1)>.01)await tween(Math.min(420,200+h0.distanceTo(h1)*900),t=>RH.position.lerpVectors(h0,h1,ease(t)))}const from=o.position.clone();return tween(ms,t=>{const e=ease(t);o.position.lerpVectors(from,to,e);o.position.y+=Math.sin(Math.PI*e)*lift;handTo(o.position)})};
const LHOFF=new THREE.Vector3(-.05,.004,.1);const lhTo=p=>{if(LH.visible)LH.position.copy(C.worldToLocal(p.clone()).add(LHOFF))};const lhHome=()=>{const f=LH.position.clone();return tween(350,t=>LH.position.lerpVectors(f,HOME_L,ease(t)))};
const BOARDC=()=>new THREE.Vector3(BX,BT,BZ+.02);
const leanTo=(tg,k,ms)=>{const fy=yaw,fp=pitch,k0=LEANK;LEANT.copy(tg).add(new THREE.Vector3(.03,.13,.15));return tween(ms,t=>{const e=ease(t);LEANK=k0+(k-k0)*e;frame();if(k>0){const d2=tg.clone().sub(P0);yaw=fy+(Math.atan2(-d2.x,-d2.z)-fy)*e;pitch=fp+(Math.atan2(-d2.y,Math.hypot(d2.x,d2.z))-fp)*e;frame()}})};
const handHome=()=>{const f=RH.position.clone();return tween(350,t=>RH.position.lerpVectors(f,HOME_R,ease(t)))};
const upright=(c,v)=>{c.rotation.set(v?0:Math.PI/2,0,0)};
const blot=async c=>{const p=c.position.clone();await tween(420,t=>{const q=Math.sin(Math.PI*t);c.position.y=p.y-.002*q;c.position.x=p.x+Math.sin(t*Math.PI*2)*.003;handTo(c.position)});c.position.copy(p)};
const weighAll=async(fromTubes)=>{for(let i=0;i<6;i++){const c=CYL[i];if(fromTubes){await carry(c,inTube(i).add(new THREE.Vector3(0,.15,0)),650,.0);upright(c,false)}
  await carry(c,towelSpot(i),fromTubes?650:600,.02);await blot(c);await tween(150,()=>{});await carry(c,PAN.clone().add(new THREE.Vector3(0,.0055,0)),700,.03);showMass('…');await tween(350,()=>{});showMass((fromTubes?M1:M0)[i].toFixed(2)+' g');await tween(650,()=>{});
  await carry(c,fromTubes?towelSpot(i):new THREE.Vector3(TUBE[i].position.x,TOP+.0055,TUBE[i].position.z+.07),600,.025)}await handHome();showMass('0.00 g')};
const act=async(id)=>{if(st.busy)return;st.busy=1;keepWhy='';try{
 if(id==='coat'){if(!st.coat){await moveTo(coatG,C.position.clone().add(new THREE.Vector3(0,-.6,0)),800,.05);coatG.visible=false;coatTag.visible=false;st.coat=1;toast('Lab coat on and buttoned up')}}
 else if(id==='gloves'){if(!st.coat){toast('Lab coat first!')}else if(!st.glo){st.glo=1;[RH,LH].forEach(h=>{h.visible=true;const to=h.position.clone();h.position.y-=.3;moveTo(h,to,700,0)});toast('Gloves on')}}
 else if(id==='goggles'){if(!st.glo){toast('Gloves before goggles!')}else if(!st.gog){await moveTo(gogG,C.position.clone().add(new THREE.Vector3(0,-.05,-.1)),700,.05);gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on');st.gog=1;toast('Goggles on. Let’s cut some potato!');goHome()}}
 else if(!st.gog&&id!=='exam'&&id!=='results'){toast('Finish the safety steps first')}
 else if(st.phase==='A'&&st.a===0&&(id==='borer'||id==='potato')){arrow.visible=false;leanTo(BOARDC(),.55,700);{const f=LH.position.clone(),t0=C.worldToLocal(borer.position.clone()).add(LHOFF);await tween(500,t=>LH.position.lerpVectors(f,t0,ease(t)))}const pc=box(potG).getCenter(new THREE.Vector3());const h0=borer.position.clone(),r0=borer.rotation.z;
  for(let i=0;i<6;i++){const top=pc.clone().add(new THREE.Vector3((i-2.5)*.01,.07,0));await tween(i?220:450,t=>{const e=ease(t);borer.position.lerpVectors(i?borer.position.clone():h0,top,e);borer.rotation.z=r0*(1-e);lhTo(borer.position)});
   const down=top.clone().add(new THREE.Vector3(0,-.04,0));await tween(260,t=>{borer.position.lerpVectors(top,down,ease(t));lhTo(borer.position)});await tween(200,t=>{borer.position.lerpVectors(down,top,ease(t));lhTo(borer.position)});
   const c=CYL[i];c.visible=true;c.scale.setScalar(.2);c.position.copy(top);await tween(260,t=>{c.position.lerpVectors(top,boardSpot(i),ease(t));c.scale.setScalar(.2+.8*t)})}
  const p1=borer.position.clone();await tween(450,t=>{const e=ease(t);borer.position.lerpVectors(p1,BORH,e);borer.rotation.z=r0*e;lhTo(borer.position)});await lhHome();await leanTo(BOARDC(),0,600);goHome();done('bore');st.a=1}
 else if(st.phase==='A'&&st.a===1&&id==='scalpel'){arrow.visible=false;let bl=null,hd=null;scalG.traverse(o=>{if(o.isMesh){if(/blade/i.test(o.name))bl=o;else hd=o}});const HP=()=>box(hd||scalG).getCenter(new THREE.Vector3());leanTo(BOARDC(),.55,700);{const f=RH.position.clone(),t0=C.worldToLocal(HP()).add(TROFF);await tween(500,t=>RH.position.lerpVectors(f,t0,ease(t)))}
  const h0=scalG.position.clone(),q0=scalG.quaternion.clone();
  scalG.quaternion.identity();scalG.updateMatrixWorld(true);const sz0=size(scalG);scalG.quaternion.copy(q0);const ax=sz0.x>=sz0.z?new THREE.Vector3(1,0,0):new THREE.Vector3(0,0,1);
  const qE=new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),.15).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,0,1),.35)).multiply(new THREE.Quaternion().setFromAxisAngle(ax,EDGE));
  const bladeAt=p=>{scalG.updateMatrixWorld(true);const b=box(bl||scalG);scalG.position.add(new THREE.Vector3(p.x-(b.min.x+b.max.x)/2,p.y-b.min.y,p.z-(b.min.z+b.max.z)/2))};
  const cutZ=boardSpot(0).z-.016,cutY=BT+.0008;
  {const f=scalG.position.clone();await tween(550,t=>{const e=ease(t);scalG.quaternion.slerpQuaternions(q0,qE,e);scalG.position.copy(f);scalG.position.y+=.04*e;handTo(HP(),TROFF)})}
  for(let i=0;i<6;i++){const x=boardSpot(i).x;const up=new THREE.Vector3(x,cutY+.02,cutZ),dn=new THREE.Vector3(x,cutY,cutZ);
   const f=scalG.position.clone();bladeAt(up);const tu=scalG.position.clone();scalG.position.copy(f);await tween(i?260:420,t=>{scalG.position.lerpVectors(f,tu,ease(t));handTo(HP(),TROFF)});
   bladeAt(dn);const td=scalG.position.clone();scalG.position.copy(tu);await tween(260,t=>{scalG.position.lerpVectors(tu,td,ease(t));handTo(HP(),TROFF)});await tween(120,()=>{});await tween(220,t=>{scalG.position.lerpVectors(td,tu,ease(t));handTo(HP(),TROFF)})}
  {const f=scalG.position.clone();await tween(600,t=>{const e=ease(t);scalG.quaternion.slerpQuaternions(qE,q0,e);scalG.position.lerpVectors(f,h0,e);scalG.position.y+=Math.sin(Math.PI*e)*.03;handTo(HP(),TROFF)})}scalG.quaternion.copy(q0);scalG.position.copy(h0);
  await handHome();await leanTo(BOARDC(),0,600);goHome();done('trim');st.a=2}
 else if(st.phase==='A'&&st.a===2&&id==='balance'){await weighAll(false);done('weigh');st.a=3}
 else if(st.phase==='A'&&st.a===3&&id==='rack'){for(let i=0;i<6;i++){const c=CYL[i];await carry(c,inTube(i).add(new THREE.Vector3(0,.15,0)),450,.03);upright(c,true);const a=c.position.clone();await tween(350,t=>{c.position.lerpVectors(a,inTube(i),ease(t));handTo(c.position)})}await handHome();done('tubes');st.a=4}
 else if(st.phase==='A'&&st.a===4&&id==='watch'){await reach(watchG);$('wait').hidden=false;await tween(1300,t=>{CYL.forEach((c,i)=>{const k=1+PCT[i]/100*.9*t;c.scale.set(Math.cbrt(k),k,Math.cbrt(k))})});$('wait').hidden=true;
  CYL.forEach((c,i)=>{c.material.color.set(PCT[i]>0?0xf6e7bb:0xe2cf98)});done('wait');st.a=5;keepWhy='The cylinders in water are firm and swollen. The ones in strong sucrose are soft and bendy: they have lost water by osmosis.'}
 else if(st.phase==='A'&&st.a===5&&id==='balance'){await weighAll(true);done('reweigh');st.a=6;drawRes();$('ov-res').hidden=false}
 else if(id==='graph'){graphUI();$('ov-g').hidden=false}
 else if(st.phase==='B'&&st.b===0&&id==='onion'){const op=onionG.position.clone().add(new THREE.Vector3(.02,.06,0));const ORD=[0,1,2,3,4,5].sort((a,b)=>(Math.round(STRIP[a].position.z*40)-Math.round(STRIP[b].position.z*40))||(STRIP[a].position.x-STRIP[b].position.x));for(const i of ORD){await carry(twzG,op,i?300:450,.02);const dp=STRIP[i].position.clone().add(new THREE.Vector3(0,.012,0));await carry(twzG,dp,380,.04);STRIP[i].visible=true;STRIP[i].scale.setScalar(.3);await tween(120,t=>STRIP[i].scale.setScalar(.3+.7*t))}await carry(twzG,twzHome,400,.03);await handHome();done('peel');st.b=1;keepWhy=STEPS[8][2]}
 else if(st.phase==='B'&&st.b===1&&id==='micro'){await reach(microG);ES.slide=2;openEye(true);toast('Tap a cell to mark it as plasmolysed')}
 else if(id==='lookup'){openEye(false)}
 else if(id==='clear'){ES.marks[ES.slide]=[];drawEye()}
 else if(id==='count'){const k=ES.slide,n=(ES.marks[k]||[]).length;
  if(n>20)toast('Only count 20 cells in total');else if(k===3&&st.cnt[2]!=null&&n<=st.cnt[2])toast('Look again: more cells are plasmolysed in 0.6 than in 0.4 mol dm⁻³');else if(k===3&&n<8)toast('Look again: most cells here have a clear gap between the purple protoplast and the wall');
  else{st.cnt[k]=n;toast(`✓ You counted ${n} of 20 plasmolysed (${n*5}%)`);if(st.cnt[2]!=null&&st.cnt[3]!=null){done('count');st.b=2;openEye(false);keepWhy=`Your counts: ${st.cnt[2]*5}% at 0.4 and ${st.cnt[3]*5}% at 0.6 mol dm⁻³. The class results (below) average everyone’s counts: 35% and 85%.`}else{ES.slide=k===2?3:2;drawEye()}}}
 else if(['borer','potato','scalpel','balance','rack','watch','onion','micro'].includes(id)){toast('Not yet: follow the method card')}
 else if(id==='exam'){drawExam();$('ov-id').hidden=false}
 else if(id==='results'){drawRes();$('ov-res').hidden=false}
 }finally{st.busy=0;const k=keepWhy;ui();if(k&&!$('why').innerHTML)$('why').textContent=k}};
$('acts').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||st.busy)return;const d=b.dataset;
 if(d.sl!=null){ES.slide=+d.sl;drawEye();ui();return}
 if(d.inc){if(d.inc==='0.46'){done('inc');st.b=3;const k=keepWhy;ui();$('why').innerHTML=k+psiTable()}else toast('Find 50% in the table: it lies between 0.4 (35%) and 0.6 (85%).');return}
 if(d.psis){if(d.psis==='about −1300 kPa'){done('psis');st.phase='done';const k=keepWhy;ui();$('why').textContent=k}else toast('0.46 mol dm⁻³ lies between 0.4 (−1120 kPa) and 0.5 (−1450 kPa).');return}
 act(d.a)});
// raycast taps
const ray=new THREE.Raycaster(),mv=new THREE.Vector2();
let down=null;R.domElement.addEventListener('pointerdown',e=>{down={x:e.clientX,y:e.clientY,yaw,pitch,drag:false};R.domElement.setPointerCapture?.(e.pointerId)});
R.domElement.addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-down.x,dy=e.clientY-down.y;if(Math.hypot(dx,dy)>8)down.drag=true;if(down.drag){yaw=down.yaw+dx/innerWidth*2.2;pitch=down.pitch-dy/innerHeight*1.6;frame()}});
R.domElement.addEventListener('pointerup',e=>{const d=down;down=null;if(!d||d.drag)return;mv.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight)*2+1);ray.setFromCamera(mv,C);const hit=ray.intersectObjects(clickable.filter(o=>o.visible),true)[0];if(!hit)return;let o=hit.object;while(o&&!o.userData.id)o=o.parent;if(!o)return;act(o.userData.id)});
// results + exam
const drawRes=()=>{const hasA=st.done.weigh,hasB=st.done.reweigh;$('rt').innerHTML='<p style="color:var(--muted);margin:0 0 8px">Part A · potato cylinders</p><div class="scroll"><table><tr><th>Sucrose / mol dm⁻³</th><th>Start mass / g</th><th>End mass / g</th><th>% change</th></tr>'+CONC.map((c,i)=>`<tr><td>${c.toFixed(1)}</td><td>${hasA?M0[i].toFixed(2):'–'}</td><td>${hasB?M1[i].toFixed(2):'–'}</td><td>${hasB?(PC[i]>0?'+':'')+PC[i].toFixed(1):'–'}</td></tr>`).join('')+'</table></div>'
 +(st.done.peel?'<p style="color:var(--muted);margin:14px 0 8px">Part B · red onion (20 cells looked at per slide)</p>'+plasTable():'')
 +'<p style="color:var(--muted);margin:14px 0 6px">Steps</p><div class="scroll"><table>'+STEPS.map(r=>`<tr><td>${st.done[r[0]]?'✅':'⬜'}</td><td>${r[1]}</td></tr>`).join('')+'</table></div>'+(st.a>=6&&st.phase==='A'?'<p style="margin-top:10px"><button class="go" id="b-plot">Plot the graph →</button></p>':'');
 const bp=$('b-plot');if(bp)bp.onclick=()=>{$('ov-res').hidden=true;graphUI();$('ov-g').hidden=false}};
const drawExam=()=>{$('exam').innerHTML=QS.map(([q,o],i)=>`<div class="q" data-q="${i}"><p>${i+1}. ${q}</p>${o.map((x,j)=>`<button data-j="${j}">${x}</button>`).join('')}</div>`).join('')};
$('b-res').onclick=()=>{drawRes();$('ov-res').hidden=false};$('b-id').onclick=()=>{drawExam();$('ov-id').hidden=false};
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{b.closest('.ov').hidden=true;ui()});
$('exam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const q=b.closest('.q');const i=+q.dataset.q;q.querySelectorAll('button').forEach((x,j)=>{x.disabled=true;if(j===QS[i][2])x.classList.add('right')});if(+b.dataset.j!==QS[i][2])b.classList.add('wrong')});
const goHome=()=>{const fy=yaw,fp=pitch;const ty=0,tp=Math.atan2(P0.y-TOP,P0.z+.02);return tween(600,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})};$('b-view').onclick=goHome;$('b-cam').textContent='View: '+view;$('b-cam').onclick=()=>{const ks=Object.keys(VIEWS);view=ks[(ks.indexOf(view)+1)%ks.length];$('b-cam').textContent='View: '+view;frame();goHome()};
const setVis=()=>{const A=st.phase==='A'?st.a:st.phase==='safety'?0:8;CYL.forEach((c,i)=>{c.visible=A>=1;c.scale.setScalar(1);c.material.color.set(0xf1dfae);upright(c,false);
  if(A>=4&&A<6){upright(c,true);c.position.copy(inTube(i))}else if(A>=6)c.position.copy(towelSpot(i));else if(A===3)c.position.set(TUBE[i].position.x,TOP+.0055,TUBE[i].position.z+.07);else c.position.copy(boardSpot(i));
  if(A>=5){const k=1+PCT[i]/100*.9;c.scale.set(Math.cbrt(k),k,Math.cbrt(k));c.material.color.set(PCT[i]>0?0xf6e7bb:0xe2cf98)}});
 STRIP.forEach(s=>{s.visible=st.phase==='done'||st.phase==='B'&&st.b>=1;s.scale.setScalar(1)});borer.position.copy(BORH);borer.rotation.set(0,-.524,Math.PI/2)};
const resetAll=()=>{openEye(false);$('ov-g').hidden=true;GX=null;ES.marks={};st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,done:{},cnt:{},busy:0};gogG.visible=true;gogTag.visible=true;coatG.visible=true;coatTag.visible=true;place(coatG,2.099,TOP-.34,-.55,0);place(gogG,.172,TOP,.127,-.4);$('vig').classList.remove('on');RH.visible=LH.visible=false;setVis();ui()};
$('b-reset').onclick=resetAll;
// restore saved progress
if(st.coat){coatG.visible=false;coatTag.visible=false}if(st.gog){gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on')}if(st.glo){RH.visible=LH.visible=true}
if(st.phase==='B'&&st.b===1)st.cnt={};setVis();
ui();$('load').hidden=true;window.READY=1;setTimeout(()=>toast(TOUCH?'Drag to look around the lab':'Click and drag to look around the lab'),700);
"""
tail=seg('// ---------- loop','</script>')
tail=tail.replace("R.render(S,C)})();","R.clear();C.layers.set(0);R.render(S,C);if(!EYE){R.clearDepth();const bg=S.background;S.background=null;C.layers.set(1);R.render(S,C);S.background=bg;C.layers.set(0)}})();")
assert 'clearDepth' in tail
tail=re.sub(r"window\.LAB=\{.*?\};","window.LAB={look:(y,p)=>{yaw=y;pitch=p;frame()},act,st:()=>st,ui,ES,drawEye,openEye,mark:(k,n)=>{ES.slide=k;ES.marks[k]=Array.from({length:n},(_,i)=>[180+(i%5)*55,200+Math.floor(i/5)*55]);drawEye();ui()},gclick:c=>{const r=GC.getBoundingClientRect();const [x,y]=gmap(c,0);GC.dispatchEvent(new MouseEvent('click',{clientX:r.left+x*r.width/680,clientY:r.top+y*r.width/680,bubbles:true}))},box:id=>{const o=clickable.find(c=>c.userData.id===id);const b=box(o);return [b.min.toArray(),b.max.toArray()]}};",tail,flags=re.S)
assert 'gclick' in tail
rest='\n'.join(L[next(k for k,l in enumerate(L) if l.startswith('</script>')):])
out='\n'.join([head,data,render,bench,safety,camera,tweens,ui,tail,rest])
import os
out=out.replace('EDGE0',os.environ.get('EDGE','Math.PI/2'))
open(S+'/lab-osmo/index.html','w').write(out)
print(len(out))
