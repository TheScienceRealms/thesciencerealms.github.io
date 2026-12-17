import re
S='/tmp/claude-0/s/271588687082/scratchpad'
src=open(S+'/lab-food/index.html').read()
L=src.split('\n')
def seg(a,b):
    i=next(k for k,l in enumerate(L) if l.startswith(a)); j=next(k for k,l in enumerate(L) if k>i and l.startswith(b)); return '\n'.join(L[i:j])
head='\n'.join(L[:next(k for k,l in enumerate(L) if l.startswith('// ---------- data'))])
head=head.replace('<title>Food Tests Lab</title>','<title>Mitosis Lab</title>')
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="A playable 3D school lab for AS Biology mitosis. Cut an onion root tip, warm it in hydrochloric acid, stain it with toluidine blue, squash it and look through a microscope at real photos to count dividing cells, work out the mitotic index and find prophase, metaphase, anaphase and telophase. A first-person root tip squash simulator with exam questions.">',head)
head=head.replace('QUIZTOPLASM · 3D PRACTICAL 1 · CCEA 1.1.8</small><h1>Biochemical tests</h1>','QUIZTOPLASM · 3D PRACTICAL 7 · CCEA 1.6.8</small><h1>Mitosis: root tip squash</h1>')
head=head.replace('<span class="chip" id="c-res">0 / 30 results</span>','<span class="chip" id="c-res">0 / 13 steps</span>')
head=head.replace('<button id="b-res">Results table</button><button id="b-id">Identify samples</button>','<button id="b-res">My results</button><button id="b-id">Exam questions</button>')
head=re.sub(r'<div class="ov" id="ov-res".*?</div></div>\n','<div class="ov" id="ov-res" hidden><div class="card"><h2>My results</h2><div id="rt"></div><p style="margin-top:12px"><button class="go" data-close>Back to the bench</button></p></div></div>\n<div class="ov" id="ov-g" hidden><div class="card"><h2>Plot your results</h2><p id="gtxt" style="margin:0 0 8px"></p><canvas id="gcv" width="680" height="430" style="width:100%;max-width:680px;touch-action:none;cursor:crosshair;background:#fff;border-radius:10px;display:block"></canvas><div id="gacts" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px"></div><div id="gtab"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p></div></div>\n',head,flags=re.S)
head=re.sub(r'<div class="ov" id="ov-id".*?</div></div>\n','<div class="ov" id="ov-id" hidden><div class="card"><h2>Exam questions</h2><p style="color:var(--muted);margin:0 0 6px">AS-style questions on mitosis. Choose an answer to see if you are right.</p><div id="exam"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p>\n<p class="credit">3D models: microscope, lab bench, fume hood, fridge, eye wash, skeleton, anatomical heart, DNA and glucose by vinish.dev (CC BY 4.0); onion by ScanWOW.com, beaker by itschemistry2, metal tray by silvershieldassets, amber dropper bottle by 1catalogue, scalpel by Judith Solomon, mounted needle recoloured from an awl by mnardia1996mor (all Sketchfab, CC BY 4.0); onion roots from Open 3D Models (CC BY 4.0); gloves, goggles, water bath, lab coat and salt lattice from mint.gg (CC0). Photos: root tip squash taken by Adrianna Kelly at school; prepared slide “Onion root mitosis” by staticd (Wikimedia Commons, CC BY-SA 3.0). Tile, slide, coverslip, filter paper and water drawn in code.</p></div></div>\n',head,flags=re.S)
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
const STEPS=[['cut','5 mm root tip cut off','Only the tip is used because the meristem, where cells are dividing, is in the last few millimetres of the root.'],
 ['hcl','Warmed in 1 M HCl at 60 °C','The hot acid hydrolyses the middle lamella that holds the cells together, so they separate when squashed. It also lets the stain get in.'],
 ['stain','Stained with toluidine blue','Toluidine blue stains DNA dark blue, so the chromosomes stand out against the pale cytoplasm.'],
 ['tease','Broken up with a mounted needle','Teasing the tip apart helps the cells spread out into a thin layer.'],
 ['cover','Coverslip lowered','The coverslip keeps the tissue flat and stops it drying out.'],
 ['squash','Squashed straight down through filter paper','Pressing straight down without twisting spreads the cells into a single layer, without smearing the chromosomes. The filter paper soaks up extra stain.'],
 ['stage','Slide on the microscope stage','Find the cells at low power first, then move up to high power to see the chromosomes.'],
 ['count','Cells counted','Count at least 20 cells, sorting each into interphase (smooth round nucleus) or dividing (chromosomes visible).'],
 ['mi','Mitotic index worked out','Mitotic index = number of cells in mitosis ÷ total number of cells counted. It shows what fraction of cells are dividing.'],
 ['pro','Prophase found','Prophase: chromosomes condense and become visible as long threads. The nuclear envelope breaks down.'],
 ['meta','Metaphase found','Metaphase: chromosomes line up on the equator of the spindle.'],
 ['ana','Anaphase found','Anaphase: sister chromatids are pulled apart to opposite poles. They look like V shapes, centromere first.'],
 ['telo','Telophase found','Telophase: two groups of chromosomes reach the poles and new nuclear envelopes form. A cell plate starts to divide the cell.']];
// stage cells in the reference photo (1000 px image of 1122 px original, 0.891 scale)
const SC=1000/1122,STG={pro:[276,443,95],meta:[616,270,58],ana:[489,949,95],telo:[293,877,100],inter:[932,172,70]};
const STAGE_ORDER=['pro','meta','ana','telo'],STAGE_NAME={pro:'prophase',meta:'metaphase',ana:'anaphase',telo:'telophase',inter:'interphase'};
const QS=[["Why is the root tip put in warm hydrochloric acid?",["To hydrolyse the middle lamella so the cells separate, and to let the stain in","To kill bacteria on the root","To make the chromosomes divide faster"],0],
 ["Why is only the last 5 mm of the root used?",["The meristem, where cells divide by mitosis, is at the root tip","It is the easiest part to cut","The stain only works on the tip"],0],
 ["Why should you press straight down on the coverslip and not twist it?",["To spread the cells into a single layer without breaking or smearing them","To stop the coverslip sticking","To push the stain out of the cells"],0],
 ["In a field of view, 4 cells are in mitosis out of 80 cells counted. What is the mitotic index?",["0.05","0.20","20"],0],
 ["In which stage are the chromosomes lined up on the equator of the spindle?",["Metaphase","Anaphase","Prophase"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,s:0,done:{},busy:0};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,a:st.a,b:st.b,s:st.s,done:st.done}));
"""
render=seg('// ---------- renderer','// ---------- bench objects')
render=re.sub(r"let bench,glove,.*?;\ntry\{\[bench.*?\]=await Promise\.all\(\[.*?\]\.map\(load\)\)\}",
 "let bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,onion,bscal,mneedle,drop,bathM,beakerM,mtray;\ntry{[bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,micro,onion,bscal,mneedle,drop,bathM,beakerM,mtray]=await Promise.all(['v-lab-bench','m-disposable-nitrile-glove','m-lab-safety-goggles','v-fume-hood','v-lab-fridge','v-eyewash-station','m-white-lab-coat','anatomical-human-heart','salt-crystal-lattice-model','dna-double-helix-model','glucose-molecule-model','hanging-classroom-skeleton','v-microscope','s-onion-roots','s-scalpel-blue','s-mounted-needle','s-amber-dropper','m-laboratory-water-bath','s-beaker','s-metal-tray'].map(load))}",render,flags=re.S)
assert 's-beaker' in render
# spec-gloss models (the potato): use their first texture
a="const g=await new Promise((ok,no)=>L.parse(toGLB(j),'',ok,no));"
assert a in render
render=render.replace(a,"const sg=(j.extensionsUsed||[]).includes('KHR_materials_pbrSpecularGlossiness');"+a+"if(sg){try{const t=await g.parser.getDependency('texture',0);t.colorSpace=THREE.SRGBColorSpace;t.flipY=false;g.scene.traverse(o=>{if(o.isMesh)o.material=new THREE.MeshStandardMaterial({map:t,roughness:.8})})}catch(e){}}")
render=render.replace("['Benedict’s: blue → green → yellow →','              orange → brick red','Biuret: blue → lilac','Iodine: yellow-brown → blue-black','Emulsion: clear → milky'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Always include a water control!',40,500)",
 "['Interphase → Prophase → Metaphase','→ Anaphase → Telophase','Mitotic index =','   cells in mitosis ÷ total cells'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Hot HCl: wear goggles!',40,470)")
render=render.replace("g.fillText('Food tests',40,80)","g.fillText('Mitosis',40,80)")
assert 'Mitosis' in render
render=render.replace('const NMOD=16;','const NMOD=19;')
render=render.replace("R.setPixelRatio(Math.min(devicePixelRatio,2));","R.autoClear=false;R.setPixelRatio(Math.min(devicePixelRatio,2));",1)

bench=r"""// ---------- bench objects ----------
const clickable=[];const reg=(o,id)=>{o.userData.id=id;clickable.push(o);return o};
const layFlat=(o,len,x,z,ry)=>{let s=size(o);if(s.x<=s.y&&s.x<=s.z)o.rotation.z=Math.PI/2;else if(s.z<=s.y&&s.z<=s.x)o.rotation.x=Math.PI/2;o.updateMatrixWorld(true);s=size(o);o.scale.multiplyScalar(len/Math.max(s.x,s.z));o.traverse(m=>{if(m.isMesh)m.castShadow=true});const g=new THREE.Group();g.add(o);return place(g,x,TOP,z,ry)};
const G=(m,len,x,z,ry=0,y=TOP)=>{fitMax(m,len);const g=new THREE.Group();g.add(m);return place(g,x,y,z,ry)};
// germinating onion on a beaker of water, roots hanging down
const BKX=-.288,BKZ=.022;const bkG=G(beakerM,.11,BKX,BKZ);const bkB=box(bkG);
const onionG=new THREE.Group();onion.scale.multiplyScalar(.11/.22);onion.traverse(o=>{if(o.isMesh)o.castShadow=true});onionG.add(onion);onionG.position.set(BKX,bkB.max.y,BKZ);onionG.rotation.y=2.1;S.add(onionG);onionG.updateMatrixWorld(true);reg(onionG,'onion');tag('Germinating onion',BKX,bkB.max.y+.1,BKZ,'#fef3c7',.8);
let ROOTPICK=null;{let best=1e9;onionG.traverse(o=>{if(o.isMesh&&/^Root/.test(o.name)){const b=box(o);const c=b.getCenter(new THREE.Vector3());if(c.z>BKZ&&b.min.y<best){best=b.min.y;ROOTPICK=o}}})}
const water=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,.08,24),new THREE.MeshStandardMaterial({color:0xcfe8ff,transparent:true,opacity:.35,roughness:.05}));water.position.set(BKX,TOP+.044,BKZ);S.add(water);
// white tile, scalpel, root tip
const TX=-.036,TZ=.239;const tile=new THREE.Mesh(new THREE.BoxGeometry(.11,.006,.11),M(0xf8fafc,{roughness:.3}));tile.position.set(TX,TOP+.003,TZ);tile.receiveShadow=true;tile.castShadow=true;S.add(tile);tag('White tile',TX,TOP+.03,TZ+.04,'#f1f5f9',.7);
const trayG=G(mtray,.36*.568,-.234,.255,0);const trayTop=box(trayG).max.y;
const scalG=layFlat(bscal,.14*.91,-.235,.23,.15);scalG.position.y+=trayTop-TOP;reg(scalG,'scalpel');tag('Scalpel',-.235,trayTop+.03,.2,'#e0f2fe',.75);
const tipM=new THREE.MeshStandardMaterial({color:0xf8f4e6,roughness:.5});const tip=new THREE.Mesh(new THREE.CylinderGeometry(.0022,.0028,.01,10),tipM);tip.rotation.z=Math.PI/2;tip.visible=false;tip.castShadow=true;S.add(tip);
// water bath with a test tube of 1 M HCl
const bathG=G(bathM,.19,-.04,-.1);reg(bathG,'bath');const bathB=box(bathG);tag('Water bath 60 °C',-.04,bathB.max.y+.05,-.1,'#fde68a',.8);
const glassM=new THREE.MeshStandardMaterial({color:0xeaf6ff,roughness:.05,transparent:true,opacity:.3,side:THREE.DoubleSide,depthWrite:false});
const hclT=new THREE.Group();{const t=new THREE.Mesh(new THREE.CylinderGeometry(.008,.008,.1,18,1,true),glassM);t.position.y=.05;hclT.add(t);const l=new THREE.Mesh(new THREE.CylinderGeometry(.0074,.0074,.04,18),new THREE.MeshStandardMaterial({color:0xe0f2fe,transparent:true,opacity:.5}));l.position.y=.02;hclT.add(l)}
const HCLP=new THREE.Vector3((bathB.min.x+bathB.max.x)/2+.03,bathB.max.y-.06,(bathB.min.z+bathB.max.z)/2);hclT.position.copy(HCLP);S.add(hclT);tag('1 M HCl',HCLP.x+.03,bathB.max.y+.02,HCLP.z,'#fee2e2',.7);
// stain: amber dropper with pull-out pipette
const dropG=new THREE.Group();let pipG,bulb,tubeIn;{const d=drop;fitMax(d,.085);dropG.add(d);place(dropG,.07,TOP,.06,0);reg(dropG,'stain');dropG.updateMatrixWorld(true);
 const parts={};d.traverse(o=>{if(o.isMesh){o.material=o.material.clone();parts[o.name]=o}});const P2=k=>Object.values(parts).find(o=>o.name.startsWith(k));
 const bot=P2('Bottle'),liq=P2('liquid'),glass=P2('sucker-glass');bulb=P2('sucker');const cap=P2('rubber');
 Object.assign(bot.material,{metalness:.1,roughness:.12,opacity:.88});bot.material.color.set(0x5a2a06);Object.assign(glass.material,{metalness:0,roughness:.05,opacity:.28,transparent:true});liq.material.color.set(0x1d3fbf);
 pipG=new THREE.Group();S.add(pipG);reg(pipG,'stain');[bulb,cap,glass].forEach(o=>pipG.attach(o));
 const gb=box(glass),gs=gb.getSize(new THREE.Vector3()),gc=gb.getCenter(new THREE.Vector3());const h=gs.y*.55;tubeIn=new THREE.Mesh(new THREE.CylinderGeometry(Math.min(gs.x,gs.z)*.28,Math.min(gs.x,gs.z)*.2,h,12),new THREE.MeshStandardMaterial({color:0x1d3fbf,roughness:.2,transparent:true,opacity:.9}));
 tubeIn.geometry.translate(0,h/2,0);tubeIn.position.set(gc.x,gb.min.y+.0015,gc.z);pipG.add(tubeIn);pipG.userData.tip=new THREE.Vector3(gc.x,gb.min.y,gc.z);
 const bb=box(bot);const rad=(bb.max.x-bb.min.x)/2*1.04;const st2=tex(512,96,(cx,w,h)=>{cx.fillStyle='#1d4ed8';cx.fillRect(0,0,w,h);cx.fillStyle='#fff';cx.font='800 34px Inter,sans-serif';cx.textAlign='center';cx.textBaseline='middle';[128,384].forEach(x=>cx.fillText('TOLUIDINE',x,50))});st2.wrapS=THREE.ClampToEdgeWrapping;
 const band=new THREE.Mesh(new THREE.CylinderGeometry(rad,rad,.016,32,1,true),new THREE.MeshStandardMaterial({map:st2,roughness:.45}));band.position.set((bb.min.x+bb.max.x)/2,bb.min.y+(bb.max.y-bb.min.y)*.45,(bb.min.z+bb.max.z)/2);band.rotation.y=Math.PI;S.add(band);dropG.attach(band)}
tag('Toluidine blue',.07,TOP+.115,.06,'#dbeafe',.8);
// slide, coverslip, filter paper, mounted needle
const glassS=new THREE.MeshStandardMaterial({color:0xe6f4fb,roughness:.05,transparent:true,opacity:.55});
const SLX=.089,SLZ=.204;const slideG=new THREE.Group();{const sl=new THREE.Mesh(new THREE.BoxGeometry(.075,.0015,.025),glassS);sl.position.y=.00075;slideG.add(sl);const fr=new THREE.Mesh(new THREE.BoxGeometry(.02,.0017,.025),M(0xfafafa,{roughness:.8}));fr.position.set(-.0275,.0009,0);slideG.add(fr)}slideG.position.set(SLX,TOP,SLZ);S.add(reg(slideG,'slide'));const slideTag=tag('Slide',SLX,TOP+.035,SLZ,'#e0f2fe',.8);
const smear=new THREE.Mesh(new THREE.CylinderGeometry(.006,.006,.0006,20),new THREE.MeshStandardMaterial({color:0x1e3a8a,transparent:true,opacity:.85,roughness:.3}));smear.position.set(.008,.0018,0);smear.visible=false;slideG.add(smear);
const cover=new THREE.Mesh(new THREE.BoxGeometry(.022,.0005,.022),new THREE.MeshStandardMaterial({color:0xcfeaff,roughness:.02,metalness:.2,transparent:true,opacity:.6}));const CVP=new THREE.Vector3(.162,TOP+.0003,.208);cover.position.copy(CVP);S.add(reg(cover,'cover'));const coverTag=tag('Coverslip',.162,TOP+.03,.208,'#e0f2fe',.75);
const fpaper=new THREE.Mesh(new THREE.BoxGeometry(.05,.001,.05),M(0xfdfdf8,{roughness:1}));const FPP=new THREE.Vector3(.121,TOP+.0006,.117);fpaper.position.copy(FPP);fpaper.rotation.y=.2;S.add(reg(fpaper,'paper'));const paperTag=tag('Filter paper',.121,TOP+.03,.117,'#f1f5f9',.75);
const NDL=layFlat(mneedle,.11,-.233,.305,0);NDL.position.y+=trayTop-TOP;reg(NDL,'needle');const NDLH=NDL.position.clone();tag('Mounted needle',-.233,trayTop+.03,.325,'#e0f2fe',.75);
// microscope
const microG=G(micro,.3,.209,-.041,-.35);reg(microG,'micro');tag('Microscope',.209,TOP+.34,-.041,'#e0f2fe',.85);const mb=box(microG);const STAGE=new THREE.Vector3((mb.min.x+mb.max.x)/2,TOP+.135,(mb.min.z+mb.max.z)/2+.015);
"""
safety=seg('// safety kit: goggles','// ---------- camera framing')
safety=safety.replace("place(gogG,-.184,TOP,.252,.25)","place(gogG,.271,TOP,.262,-.4)").replace("tag('Goggles',-.184,TOP+.07,.252,'#fde68a')","tag('Goggles',.271,TOP+.07,.262,'#fde68a')")
assert '.271,TOP,.262' in safety
safety=safety.replace("const RH=hand(1),LH=hand(-1);","const RH=hand(1),LH=hand(-1);const L1=o=>o.traverse(m=>m.layers.set(1));L1(RH);L1(LH);S.traverse(o=>{if(o.isLight)o.layers.enableAll()});")
camera=seg('// ---------- camera framing','// ---------- tweens')
camera=camera.replace("let view='Standing';","let view='Close';")
tweens=seg('// ---------- tweens','// ---------- UI')
tweens=re.sub(r"const OFFR=.*?(?=const reach=)","",tweens,flags=re.S)
tweens=re.sub(r"const reach=async obj=>\{.*?HOME_R,ease\(t\)\)\)\};","",tweens)

ui=r"""// ---------- eyepiece: real photos ----------
const EV=$('ev-s'),ev=EV.getContext('2d');let EYE=false;const ES={slide:'squash',marks:[],mode:'i',found:{}};
const IMGS={squash:new Image(),stages:new Image()};IMGS.squash.src='img/squash.jpg';IMGS.stages.src='img/stages.jpg';Object.values(IMGS).forEach(im=>im.onload=()=>{if(EYE)drawEye()});
const drawEye=()=>{ev.setTransform(1,0,0,1,0,0);ev.fillStyle='#000';ev.fillRect(0,0,600,600);const im=IMGS[ES.slide];if(im.complete&&im.naturalWidth)ev.drawImage(im,0,0,600,600);
 if(ES.slide==='squash')ES.marks.forEach(([x,y,t])=>{ev.lineWidth=3;if(t==='i'){ev.strokeStyle='#22d3ee';ev.beginPath();ev.arc(x,y,9,0,7);ev.stroke()}else{ev.fillStyle='#facc15';ev.strokeStyle='#111';ev.beginPath();for(let k=0;k<10;k++){const a=k/10*Math.PI*2-Math.PI/2,r=k%2?5:12;ev.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r)}ev.closePath();ev.fill();ev.lineWidth=1.5;ev.stroke()}});
 if(ES.slide==='stages')Object.keys(ES.found).forEach(k=>{const [x,y,r]=STG[k];const s=600/1000*SC;ev.strokeStyle='#facc15';ev.lineWidth=3;ev.beginPath();ev.arc(x*s,y*s,r*s,0,7);ev.stroke();ev.font='bold 15px Inter,sans-serif';const t=STAGE_NAME[k];const w=ev.measureText(t).width;ev.fillStyle='rgba(11,22,34,.85)';ev.fillRect(x*s-w/2-5,y*s-r*s-22,w+10,19);ev.fillStyle='#facc15';ev.textAlign='center';ev.fillText(t,x*s,y*s-r*s-8);ev.textAlign='left'});
 const gr=ev.createRadialGradient(300,300,240,300,300,300);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.65)');ev.fillStyle=gr;ev.fillRect(0,0,600,600);
 const ni=ES.marks.filter(m=>m[2]==='i').length,nd=ES.marks.filter(m=>m[2]==='d').length;
 $('eyecap').textContent=ES.slide==='squash'?`Your root tip squash · toluidine blue · ×400 · ${ni} interphase, ${nd} dividing`:'Prepared root tip slide · high power'};
const openEye=v=>{EYE=v;document.body.classList.toggle('eyeon',v);$('eye').hidden=!v;$('eyecap').hidden=!v;if(v)drawEye();ui()};
$('eye').addEventListener('click',e=>{const r=$('eye').getBoundingClientRect(),sc=600/r.width,x=(e.clientX-r.left)*sc,y=(e.clientY-r.top)*sc;if(Math.hypot(x-300,y-300)>290)return;
 if(ES.slide==='squash'){if(st.phase!=='B'||st.b!==0)return;const j=ES.marks.findIndex(([a,b])=>Math.hypot(a-x,b-y)<14);j>=0?ES.marks.splice(j,1):ES.marks.push([x,y,ES.mode]);drawEye();ui();return}
 if(st.phase!=='B'||st.b!==2)return;const s=600/1000*SC;let best=null,bd=1e9;Object.entries(STG).forEach(([k,[cx,cy,cr]])=>{const d=Math.hypot(cx*s-x,cy*s-y);if(d<cr*s*1.1&&d<bd){bd=d;best=k}});
 const want=STAGE_ORDER[st.s];if(best===want){ES.found[want]=1;done(want);const k=keepWhy;st.s++;if(st.s>=4){st.phase='done';setTimeout(()=>openEye(false),900)}drawEye();ui();$('why').textContent=k}
 else if(best==='inter')toast('That cell is in interphase: a round nucleus with no separate chromosomes.');else if(best)toast(`That one is in ${STAGE_NAME[best]}. Look for ${STAGE_NAME[want]}.`);else toast(`Not that one. Look for a cell in ${STAGE_NAME[want]}.`)});
// ---------- UI ----------
const toast=t=>{const e=$('toast');e.textContent=word(t);e.classList.add('on');clearTimeout(toast.h);toast.h=setTimeout(()=>e.classList.remove('on'),3200)};
const nres=()=>Object.keys(st.done).length;let keepWhy='';
const aim=(p,label)=>{setArrow(label);arrow.position.copy(p).add(new THREE.Vector3(0,.035,0));arrow.userData.y=arrow.position.y;arrow.visible=true;
 C.updateMatrixWorld();const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(C.projectionMatrix,C.matrixWorldInverse));if(!fr.containsPoint(arrow.position)){const fy=yaw,fp=pitch,dx=p.x-P0.x,dz=p.z-P0.z,dy=p.y-.05-P0.y;const ty=Math.atan2(-dx,-dz),tp=Math.atan2(-dy,Math.hypot(dx,dz));tween(700,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})}};
const NAMES={coat:'▼ Lab coat',gloves:'▼ Gloves',goggles:'▼ Goggles',onion:'▼ Onion roots',scalpel:'▼ Scalpel',bath:'▼ HCl in water bath',stain:'▼ Toluidine blue',needle:'▼ Mounted needle',cover:'▼ Coverslip',paper:'▼ Filter paper',slide:'▼ Slide',micro:'▼ Microscope'};
const pointAt=id=>{const o=clickable.find(c=>c.userData.id===id);if(!o){arrow.visible=false;return}const b=box(o);aim(new THREE.Vector3((b.min.x+b.max.x)/2,b.max.y,(b.min.z+b.max.z)/2),NAMES[id]||'▼ here')};
const done=id=>{if(st.done[id])return;st.done[id]=1;const s=STEPS.find(x=>x[0]===id);toast('✓ '+s[1]);keepWhy=s[2]};
const ASTEP=[['onion','Tap the <b>onion roots</b>. Cut the last <b>5 mm</b> off one root tip with the scalpel, on the white tile.','Cut a root tip'],
 ['bath','Put the root tip in <b>1 M hydrochloric acid</b> in the water bath at <b>60 °C</b> for 5 minutes. Tap the water bath.','Warm in acid'],
 ['stain','Rinse the tip, put it on the slide, then add a few drops of <b>toluidine blue</b> stain. Tap the stain bottle.','Add the stain'],
 ['needle','Break the tip up with the <b>mounted needle</b> so the cells spread out. Tap the needle.','Tease it apart'],
 ['cover','Lower the <b>coverslip</b> onto the tissue. Tap the coverslip.','Add coverslip'],
 ['paper','Put <b>filter paper</b> on top and press <b>straight down</b> firmly with your thumb. Don’t twist! Tap the filter paper.','Squash'],
 ['slide','Put the slide on the <b>microscope stage</b>. Tap the slide.','Slide on stage']];
const ui=()=>{['coat','gog','glo'].forEach(k=>$('c-'+k).classList.toggle('ok',!!st[k]));$('c-res').textContent=nres()+' / 13 steps';$('c-res').classList.toggle('ok',nres()>=13);
 const acts=$('acts');let html='';$('why').textContent='';arrow.visible=false;const S1=$('step');
 if(!st.coat){S1.innerHTML='Safety first. Tap the <b>lab coat</b> hanging on the wall to put it on.';html=`<button class="go" data-a="coat">Put on lab coat</button>`;pointAt('coat')}
 else if(!st.glo){S1.innerHTML='Tap the <b>glove box</b> to put on gloves. Toluidine blue stains skin.';html=`<button class="go" data-a="gloves">Put on gloves</button>`;pointAt('gloves')}
 else if(!st.gog){S1.innerHTML='Tap the <b>safety goggles</b>. You will be using hot hydrochloric acid, which is an irritant.';html=`<button class="go" data-a="goggles">Put on goggles</button>`;pointAt('goggles')}
 else if(st.phase==='safety'){st.phase='A';st.a=0;return ui()}
 else if(st.phase==='A'){const P=ASTEP[st.a];S1.innerHTML=`Step ${st.a+1} of 7 · `+P[1];html=`<button class="go" data-a="${P[0]}">${P[2]}</button>`;pointAt(P[0])}
 else if(st.phase==='B'){if(!EYE){S1.innerHTML='Tap the <b>microscope</b> to look at your squash.';html=`<button class="go" data-a="micro">Look down the microscope</button>`;pointAt('micro')}
  else if(st.b===0){const ni=ES.marks.filter(m=>m[2]==='i').length,nd=ES.marks.filter(m=>m[2]==='d').length;S1.innerHTML=`Count at least <b>20 cells</b>. Choose a type, then tap each nucleus. <b>Interphase</b>: smooth, round nucleus. <b>Dividing</b>: separate chromosomes visible. <br>Counted: ${ni} interphase + ${nd} dividing = <b>${ni+nd}</b>`;
   html=`<div class="mrow"><b>Tap marks</b><button data-mode="i" class="${ES.mode==='i'?'on':''}">○ Interphase</button><button data-mode="d" class="${ES.mode==='d'?'on':''}">✱ Dividing</button></div><div class="mrow"><button class="go" data-a="counted">Done counting</button><button data-a="clear">Clear</button><button data-a="lookup">Look up</button></div>`}
  else if(st.b===1){const ni=ES.marks.filter(m=>m[2]==='i').length,nd=ES.marks.filter(m=>m[2]==='d').length;S1.innerHTML=`You counted <b>${nd}</b> dividing cells out of <b>${ni+nd}</b>. Work out the <b>mitotic index</b> (cells in mitosis ÷ total cells), as a decimal.`;
   html=`<div class="mrow"><input id="in-mi" type="number" step="0.01" inputmode="decimal" placeholder="e.g. 0.05" aria-label="Mitotic index"><button class="go" data-a="mi">Check</button></div>`}
  else if(st.b===2){const k=STAGE_ORDER[st.s];S1.innerHTML=`This is a <b>prepared slide</b> at high power, where it is easier to see the stages. Tap a cell in <b>${STAGE_NAME[k]}</b>. (${st.s+1} of 4)`;html=`<button data-a="lookup">Look up</button>`}}
 else if(st.phase==='done'){S1.innerHTML='Practical complete! Dispose of the acid safely, and wash your hands. Then try the exam questions.';html=`<button class="go" data-a="exam">Exam questions</button><button data-a="results">My results</button><button data-a="micro">Look again</button>`}
 acts.innerHTML=html;S1.innerHTML=word(S1.innerHTML)};
// ---------- actions ----------
const RHOFF=new THREE.Vector3(.035,-.015,.1);const handTo=(p,o=RHOFF)=>{if(RH.visible)RH.position.copy(C.worldToLocal(p.clone()).add(o))};
const LHOFF=new THREE.Vector3(-.05,.004,.1);const lhTo=p=>{if(LH.visible)LH.position.copy(C.worldToLocal(p.clone()).add(LHOFF))};
const handHome=()=>{const f=RH.position.clone(),g=LH.position.clone();tween(350,t=>LH.position.lerpVectors(g,HOME_L,ease(t)));return tween(350,t=>RH.position.lerpVectors(f,HOME_R,ease(t)))};
const reach=async obj=>{if(!RH.visible)return;const p=box(obj).getCenter(new THREE.Vector3());const tgt=C.worldToLocal(p.clone()).add(new THREE.Vector3(.02,-.04,.12));const from=RH.position.clone();await tween(350,t=>RH.position.lerpVectors(from,tgt,ease(t)));tween(400,t=>RH.position.lerpVectors(tgt,HOME_R,ease(t)))};
const carry=async(o,to,ms=600,lift=.05,H='R')=>{const ht=H==='R'?handTo:lhTo,HH=H==='R'?RH:LH,OFF=H==='R'?RHOFF:LHOFF;if(HH.visible){const h0=HH.position.clone(),h1=C.worldToLocal(o.position.clone()).add(OFF);if(h0.distanceTo(h1)>.01)await tween(Math.min(420,200+h0.distanceTo(h1)*900),t=>HH.position.lerpVectors(h0,h1,ease(t)))}const from=o.position.clone();return tween(ms,t=>{const e=ease(t);o.position.lerpVectors(from,to,e);o.position.y+=Math.sin(Math.PI*e)*lift;ht(o.position)})};
const leanTo=(tg,k,ms)=>{const fy=yaw,fp=pitch,k0=LEANK;LEANT.copy(tg).add(new THREE.Vector3(.03,.13,.15));return tween(ms,t=>{const e=ease(t);LEANK=k0+(k-k0)*e;frame();if(k>0){const d2=tg.clone().sub(P0);yaw=fy+(Math.atan2(-d2.x,-d2.z)-fy)*e;pitch=fp+(Math.atan2(-d2.y,Math.hypot(d2.x,d2.z))-fp)*e;frame()}})};
const slideTop=()=>slideG.position.clone().add(new THREE.Vector3(.008,.0035,0));
const act=async(id)=>{if(st.busy)return;st.busy=1;keepWhy='';try{
 if(id==='coat'){if(!st.coat){await moveTo(coatG,C.position.clone().add(new THREE.Vector3(0,-.6,0)),800,.05);coatG.visible=false;coatTag.visible=false;st.coat=1;toast('Lab coat on and buttoned up')}}
 else if(id==='gloves'){if(!st.coat){toast('Lab coat first!')}else if(!st.glo){st.glo=1;[RH,LH].forEach(h=>{h.visible=true;const to=h.position.clone();h.position.y-=.3;moveTo(h,to,700,0)});toast('Gloves on')}}
 else if(id==='goggles'){if(!st.glo){toast('Gloves before goggles!')}else if(!st.gog){await moveTo(gogG,C.position.clone().add(new THREE.Vector3(0,-.05,-.1)),700,.05);gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on');st.gog=1;toast('Goggles on. Let’s find some dividing cells!');goHome()}}
 else if(!st.gog&&!['exam','results'].includes(id)){toast('Finish the safety steps first')}
 else if(st.phase==='A'&&st.a===0&&(id==='onion'||id==='scalpel')){arrow.visible=false;const rt=ROOTPICK;const rb=box(rt);const end=new THREE.Vector3((rb.min.x+rb.max.x)/2,rb.min.y+.004,(rb.min.z+rb.max.z)/2);
  tip.position.copy(end);tip.rotation.set(0,0,0);tip.visible=true;rt.scale.y=.85;rt.position.y+=.004;
  await carry(tip,new THREE.Vector3(TX,TOP+.0085,TZ),900,.05,'L');tip.rotation.set(0,.3,Math.PI/2);leanTo(new THREE.Vector3(TX,TOP,TZ),.55,600);
  const h0=scalG.position.clone();await carry(scalG,new THREE.Vector3(TX+.03,TOP+.03,TZ+.005),500,.03);const a=scalG.position.clone();for(let k=0;k<2;k++){await tween(220,t=>{scalG.position.y=a.y-.022*Math.sin(Math.PI*t);handTo(scalG.position)})}
  await carry(scalG,h0,450,.03);await handHome();await leanTo(new THREE.Vector3(TX,TOP,TZ),0,500);goHome();done('cut');st.a=1}
 else if(st.phase==='A'&&st.a===1&&id==='bath'){await carry(tip,HCLP.clone().add(new THREE.Vector3(0,.13,0)),700,.04);tip.rotation.set(0,0,0);await carry(tip,HCLP.clone().add(new THREE.Vector3(0,.02,0)),500,0);await handHome();
  $('wait').firstElementChild.textContent='⏱ 5 minutes at 60 °C…';$('wait').hidden=false;await tween(1300,()=>{});$('wait').hidden=true;
  await carry(tip,HCLP.clone().add(new THREE.Vector3(0,.13,0)),500,0);tip.rotation.set(0,.3,Math.PI/2);await carry(tip,slideTop(),800,.05);await handHome();done('hcl');st.a=2;keepWhy=STEPS[1][2]+' The tip was then rinsed in water.'}
 else if(st.phase==='A'&&st.a===2&&id==='stain'){await stainDrop();tipM.color.set(0x1e3a8a);done('stain');st.a=3}
 else if(st.phase==='A'&&st.a===3&&id==='needle'){leanTo(slideTop(),.55,600);const p0=NDL.position.clone();const over=slideTop().add(new THREE.Vector3(.02,.012,0));await carry(NDL,over,600,.04);
  for(let k=0;k<4;k++){const o=NDL.position.clone();await tween(200,t=>{NDL.position.y=o.y-.008*Math.sin(Math.PI*t);NDL.position.x=o.x+(k%2?.003:-.003)*t;handTo(NDL.position)});tip.scale.set(1+k*.2,1,1+k*.4)}
  tip.visible=false;smear.visible=true;await carry(NDL,p0,600,.04);await handHome();await leanTo(slideTop(),0,500);goHome();done('tease');st.a=4}
 else if(st.phase==='A'&&st.a===4&&id==='cover'){coverTag.visible=false;await carry(cover,slideTop().add(new THREE.Vector3(0,.001,0)),800,.03);slideG.attach(cover);await handHome();done('cover');st.a=5}
 else if(st.phase==='A'&&st.a===5&&id==='paper'){paperTag.visible=false;leanTo(slideTop(),.5,600);await carry(fpaper,slideTop().add(new THREE.Vector3(0,.0025,0)),700,.03);
  const p=fpaper.position.clone();const OFFP=new THREE.Vector3(.02,.02,.09);const h0=RH.position.clone();await tween(400,t=>RH.position.lerpVectors(h0,C.worldToLocal(p.clone().add(new THREE.Vector3(0,.03,0))).add(OFFP),ease(t)));
  await tween(450,t=>{RH.position.copy(C.worldToLocal(p.clone().add(new THREE.Vector3(0,.03-.022*Math.sin(Math.PI*t),0))).add(OFFP))});smear.scale.set(1.6,1,1.4);
  await carry(fpaper,FPP.clone().add(new THREE.Vector3(.03,0,.04)),600,.03);await handHome();await leanTo(slideTop(),0,500);goHome();done('squash');st.a=6}
 else if(st.phase==='A'&&st.a===6&&id==='slide'){slideTag.visible=false;await carry(slideG,STAGE,900,.08);slideG.rotation.y=-.35;await handHome();done('stage');st.phase='B';st.b=0}
 else if(st.phase==='B'&&id==='micro'||st.phase==='done'&&id==='micro'){await reach(microG);ES.slide=st.phase==='done'||st.b===2?'stages':'squash';openEye(true);if(st.b===0)toast('Tap each nucleus to count it')}
 else if(id==='lookup'){openEye(false)}
 else if(id==='clear'){ES.marks=[];drawEye()}
 else if(id==='counted'){const n=ES.marks.length,nd=ES.marks.filter(m=>m[2]==='d').length;if(n<20)toast(`Count at least 20 cells (you have ${n})`);else if(nd<1)toast('Look again: some cells have separate chromosomes. Mark those as dividing.');else if(nd>n/2)toast('That is a lot of dividing cells. Only mark cells where you can see separate chromosomes.');else{done('count');st.b=1}}
 else if(id==='mi'){let v=parseFloat($('in-mi').value);const n=ES.marks.length,nd=ES.marks.filter(m=>m[2]==='d').length,mi=nd/n;if(isNaN(v))toast('Type the mitotic index as a decimal');else{if(v>1)v/=100;if((Math.abs(v-mi)<=.02||Math.abs(v-mi)/mi<=.1)){done('mi');keepWhy=`Mitotic index = ${nd} ÷ ${n} = ${mi.toFixed(2)}. ${STEPS[8][2]}`;st.b=2;ES.slide='stages';drawEye();toast('Now look at a prepared slide to find each stage')}else toast(`Not quite: ${nd} ÷ ${n} = ?`)}}
 else if(['onion','scalpel','bath','stain','needle','cover','paper','slide','micro'].includes(id)){toast('Not yet: follow the method card')}
 else if(id==='exam'){drawExam();$('ov-id').hidden=false}
 else if(id==='results'){drawRes();$('ov-res').hidden=false}
 }finally{st.busy=0;const k=keepWhy;ui();if(k&&!$('why').textContent)$('why').textContent=k}};
// stain: pull the pipette out, drip onto the root tip, put it back
const bulbW=()=>box(bulb).getCenter(new THREE.Vector3());
const stainDrop=async()=>{arrow.visible=false;const home=pipG.position.clone(),tip0=pipG.userData.tip.clone();const OFF=new THREE.Vector3(.045,.01,.1);const ht=p=>{if(RH.visible)RH.position.copy(C.worldToLocal(p.clone()).add(OFF))};
 {const f=RH.position.clone(),t0=C.worldToLocal(bulbW()).add(OFF);await tween(400,t=>RH.position.lerpVectors(f,t0,ease(t)))}
 const up=home.clone().add(new THREE.Vector3(0,box(dropG).max.y-tip0.y+.015,0));await tween(600,t=>{pipG.position.lerpVectors(home,up,ease(t));ht(bulbW())});
 const target=slideTop();leanTo(target,.55,900);const over=target.clone().sub(tip0).add(new THREE.Vector3(0,.03,0)).add(home);const p1=pipG.position.clone();
 await tween(900,t=>{const e=ease(t);pipG.position.lerpVectors(p1,over,e);pipG.position.y+=Math.sin(Math.PI*e)*.02;ht(bulbW())});
 const tipW=()=>pipG.userData.tip.clone().add(pipG.position).sub(home);const dm=new THREE.MeshStandardMaterial({color:0x1d3fbf,roughness:.05,transparent:true,opacity:.85});const bs=bulb.scale.clone();
 for(let n=0;n<2;n++){const dl=new THREE.Mesh(new THREE.SphereGeometry(.0026,14,10),dm);S.add(dl);await tween(420,t=>{const q=Math.sin(Math.PI*Math.min(1,t*1.4));bulb.scale.set(bs.x*(1-.22*q),bs.y,bs.z*(1-.22*q));const p=tipW();dl.position.set(p.x,p.y-.0024*t,p.z);dl.scale.setScalar(Math.max(.05,t));tubeIn.scale.y=1-.08*(n+t)});
  const y0=dl.position.y,yb=target.y;await tween(300,t=>{dl.position.y=y0-(y0-yb)*t*t});S.remove(dl);tipM.color.lerp(new THREE.Color(0x1e3a8a),.6)}
 await tween(300,()=>{});const p2=pipG.position.clone();leanTo(target,0,900);await tween(900,t=>{pipG.position.lerpVectors(p2,up,ease(t));ht(bulbW())});
 await tween(500,t=>{pipG.position.lerpVectors(up,home,ease(t));ht(bulbW())});tubeIn.scale.y=1;await handHome();goHome()};
$('acts').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||st.busy)return;const d=b.dataset;
 if(d.mode){ES.mode=d.mode;ui();return}
 act(d.a)});
$('acts').addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.id==='in-mi')act('mi')});
// raycast taps
const ray=new THREE.Raycaster(),mv=new THREE.Vector2();
let down=null;R.domElement.addEventListener('pointerdown',e=>{down={x:e.clientX,y:e.clientY,yaw,pitch,drag:false};R.domElement.setPointerCapture?.(e.pointerId)});
R.domElement.addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-down.x,dy=e.clientY-down.y;if(Math.hypot(dx,dy)>8)down.drag=true;if(down.drag){yaw=down.yaw+dx/innerWidth*2.2;pitch=down.pitch-dy/innerHeight*1.6;frame()}});
R.domElement.addEventListener('pointerup',e=>{const d=down;down=null;if(!d||d.drag)return;mv.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight)*2+1);ray.setFromCamera(mv,C);const hit=ray.intersectObjects(clickable.filter(o=>o.visible),true)[0];if(!hit)return;let o=hit.object;while(o&&!o.userData.id)o=o.parent;if(!o)return;act(o.userData.id)});
// results + exam
const drawRes=()=>{const n=ES.marks.length,nd=ES.marks.filter(m=>m[2]==='d').length;$('rt').innerHTML=(st.done.count?`<p style="margin:0 0 10px"><b>Your count:</b> ${nd} dividing out of ${n} cells · mitotic index = ${(nd/n).toFixed(2)}</p>`:'')+'<div class="scroll"><table><tr><th></th><th>Step</th><th>Why it matters</th></tr>'+STEPS.map(r=>{const f=st.done[r[0]];return `<tr><td>${f?'✅':'⬜'}</td><td>${r[1]}</td><td>${f?r[2]:'<span style="color:#64748b">Not done yet</span>'}</td></tr>`}).join('')+'</table></div>'};
const drawExam=()=>{$('exam').innerHTML=QS.map(([q,o],i)=>`<div class="q" data-q="${i}"><p>${i+1}. ${q}</p>${o.map((x,j)=>`<button data-j="${j}">${x}</button>`).join('')}</div>`).join('')};
$('b-res').onclick=()=>{drawRes();$('ov-res').hidden=false};$('b-id').onclick=()=>{drawExam();$('ov-id').hidden=false};
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>{b.closest('.ov').hidden=true;ui()});
$('exam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const q=b.closest('.q');const i=+q.dataset.q;q.querySelectorAll('button').forEach((x,j)=>{x.disabled=true;if(j===QS[i][2])x.classList.add('right')});if(+b.dataset.j!==QS[i][2])b.classList.add('wrong')});
const goHome=()=>{const fy=yaw,fp=pitch;const ty=0,tp=Math.atan2(P0.y-TOP,P0.z+.02);return tween(600,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})};$('b-view').onclick=goHome;$('b-cam').textContent='View: '+view;$('b-cam').onclick=()=>{const ks=Object.keys(VIEWS);view=ks[(ks.indexOf(view)+1)%ks.length];$('b-cam').textContent='View: '+view;frame();goHome()};
const setVis=()=>{const A=st.phase==='A'?st.a:st.phase==='safety'?0:7;tip.visible=A>=1&&A<4;tipM.color.set(A>=3?0x1e3a8a:0xf8f4e6);if(A>=1&&A<4){tip.rotation.set(0,.3,Math.PI/2);tip.position.copy(A===1?new THREE.Vector3(TX,TOP+.0085,TZ):slideTop())}
 smear.visible=A>=4;if(A>=5){if(cover.parent!==slideG){cover.position.copy(slideTop().add(new THREE.Vector3(0,.001,0)));slideG.attach(cover)}coverTag.visible=false}else{if(cover.parent!==S)S.attach(cover);cover.position.copy(CVP);coverTag.visible=true}
 if(A>=7){slideG.position.copy(STAGE);slideG.rotation.y=-.35;slideTag.visible=false}else{slideG.position.set(SLX,TOP,SLZ);slideG.rotation.y=0;slideTag.visible=true}fpaper.position.copy(FPP);paperTag.visible=A<6};
const resetAll=()=>{openEye(false);ES.marks=[];ES.found={};ES.mode='i';st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,s:0,done:{},busy:0};gogG.visible=true;gogTag.visible=true;coatG.visible=true;coatTag.visible=true;place(coatG,2.099,TOP-.34,-.55,0);place(gogG,.271,TOP,.262,-.4);$('vig').classList.remove('on');RH.visible=LH.visible=false;ROOTPICK.scale.y=1;ROOTPICK.position.y=0;setVis();ui()};
$('b-reset').onclick=resetAll;
// restore saved progress
if(st.coat){coatG.visible=false;coatTag.visible=false}if(st.gog){gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on')}if(st.glo){RH.visible=LH.visible=true}
if(st.phase==='B'){st.b=0;st.s=0;['count','mi','pro','meta','ana','telo'].forEach(k=>delete st.done[k])}setVis();
ui();$('load').hidden=true;window.READY=1;setTimeout(()=>toast(TOUCH?'Drag to look around the lab':'Click and drag to look around the lab'),700);
"""
tail=seg('// ---------- loop','</script>')
tail=tail.replace("R.render(S,C)})();","R.clear();C.layers.set(0);R.render(S,C);if(!EYE){R.clearDepth();const bg=S.background;S.background=null;C.layers.set(1);R.render(S,C);S.background=bg;C.layers.set(0)}})();")
assert 'clearDepth' in tail
tail=re.sub(r"window\.LAB=\{.*?\};","window.LAB={look:(y,p)=>{yaw=y;pitch=p;frame()},act,st:()=>st,ui,ES,drawEye,openEye,stg:k=>{const s=600/1000*SC;return [STG[k][0]*s,STG[k][1]*s]}};",tail,flags=re.S)
assert 'stg:' in tail
rest='\n'.join(L[next(k for k,l in enumerate(L) if l.startswith('</script>')):])
out='\n'.join([head,data,render,bench,safety,camera,tweens,ui,tail,rest])
import os
out=out.replace('EDGE0',os.environ.get('EDGE','Math.PI/2'))
open(S+'/lab-mito/index.html','w').write(out)
print(len(out))
