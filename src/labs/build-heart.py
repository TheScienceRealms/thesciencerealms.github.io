import re
S='/tmp/claude-0/s/271588687082/scratchpad'
src=open(S+'/lab-food/index.html').read()
L=src.split('\n')
def seg(a,b):
    """lines from the one starting with marker a up to (not incl) the one starting with marker b"""
    i=next(k for k,l in enumerate(L) if l.startswith(a)); j=next(k for k,l in enumerate(L) if k>i and l.startswith(b)); return '\n'.join(L[i:j])
head='\n'.join(L[:next(k for k,l in enumerate(L) if l.startswith('// ---------- data'))])
# --- head tweaks
head=head.replace('<title>Food Tests Lab</title>','<title>Heart Dissection Lab</title>')
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="A playable 3D school lab where you stand at a bench in gloves and dissect a heart for AS Biology. Find the outside features of a real sheep heart, squeeze the ventricles, cut it open with a scalpel, find the chambers, valves and blood vessels inside, compare with a real dissected cow heart and answer exam questions. A first-person dissection simulator.">',head)
head=head.replace('QUIZTOPLASM · 3D PRACTICAL 1 · CCEA 1.1.8</small><h1>Biochemical tests</h1>','QUIZTOPLASM · 3D PRACTICAL 10 · CCEA 2.1.19</small><h1>Heart dissection</h1>')
head=head.replace('<span class="chip" id="c-res">0 / 30 results</span>','<span class="chip" id="c-res">0 / 21 parts found</span>')
head=head.replace('<button id="b-res">Results table</button><button id="b-id">Identify samples</button>','<button id="b-res">Checklist</button><button id="b-id">Exam questions</button>')
head=re.sub(r'<div class="ov" id="ov-res".*?</div></div>\n','<div class="ov" id="ov-res" hidden><div class="card"><h2>Dissection checklist</h2><p style="color:var(--muted);margin:0 0 10px">Every part you find is ticked off here, with what it does.</p><div id="rt"></div><p style="margin-top:12px"><button class="go" data-close>Back to the bench</button></p></div></div>\n',head,flags=re.S)
head=re.sub(r'<div class="ov" id="ov-id".*?</div></div>\n','<div class="ov" id="ov-id" hidden><div class="card"><h2>Exam questions</h2><p style="color:var(--muted);margin:0 0 6px">AS-style questions on the heart. Choose an answer to see if you are right.</p><div id="exam"></div><p style="margin-top:12px"><button data-close>Back to the bench</button></p>\n<p class="credit">3D models: real sheep heart by mtaesiri and the real opened heart by robstoll (Sketchfab, CC BY 4.0); metal tray by silvershieldassets (Sketchfab, CC BY 4.0); lab bench, fume hood, fridge, eye wash, skeleton, DNA and glucose by vinish.dev (CC BY 4.0); scalpel by Judith Solomon (Sketchfab, CC BY 4.0); heart section, forceps, scissors, hand lens, gloves, goggles, lab coat and salt lattice from mint.gg (CC0).</p></div></div>\n',head,flags=re.S)

data=r"""// ---------- data ----------
const EXT=[['aorta','Aorta',.40,.93,'The aorta is the widest, thickest-walled artery. It carries oxygenated blood from the left ventricle to the body at high pressure.'],
 ['ra','Right atrium',.20,.68,'The right atrium receives deoxygenated blood from the body through the vena cava. Its wall is thin.'],
 ['pa0','Pulmonary artery',.28,.64,'The pulmonary artery carries deoxygenated blood from the right ventricle to the lungs.'],
 ['la0','Left atrium',.87,.61,'The left atrium receives oxygenated blood from the lungs through the pulmonary veins.'],
 ['coronary','Coronary artery',.26,.38,'Coronary arteries supply the heart muscle itself with oxygen and glucose. A blockage causes a heart attack.'],
 ['lv','Left ventricle',.77,.29,'The left ventricle has the thickest wall because it pumps blood all round the body.'],
 ['rv0','Right ventricle',.24,.17,'The right ventricle pumps deoxygenated blood to the lungs, so its wall is thinner than the left.'],
 ['apex','Apex',.54,.04,'The apex is the pointed bottom of the heart, made mostly of the left ventricle.']];
const REAL=[['atr','Atrium',.14,.80,'The atria sit at the top. Their walls are thin because they only push blood down into the ventricles.'],
 ['valve','Atrioventricular valve',.32,.40,'AV valves shut when the ventricles contract, so blood cannot flow back into the atria.'],
 ['chordae','Chordae tendineae',.43,.44,'These tough white strings hold the AV valve flaps so they cannot turn inside out when the ventricles contract.'],
 ['wall','Ventricle wall (cardiac muscle)',.58,.79,'The ventricle walls are thick cardiac muscle that contracts to pump blood out of the heart.'],
 ['pap','Papillary muscle',.77,.36,'Papillary muscles contract to pull on the chordae tendineae and keep the valves shut.']];
const INT=[['rv','Right ventricle',.28,.25,'Pumps deoxygenated blood to the lungs. The lungs are close and delicate, so the wall is thinner.'],
 ['lv2','Left ventricle',.7,.25,'Pumps oxygenated blood all round the body at high pressure, so it has the thickest muscular wall.'],
 ['septum','Septum',.47,.22,'The septum keeps oxygenated and deoxygenated blood apart so they never mix.'],
 ['aorta2','Aorta',.47,.85,'Leaves the left ventricle. A semilunar valve at its base stops blood flowing back.'],
 ['pa','Pulmonary artery',.72,.7,'Carries deoxygenated blood from the right ventricle to the lungs.'],
 ['vc','Vena cava',.27,.9,'Brings deoxygenated blood from the body into the right atrium.'],
 ['la','Left atrium',.74,.55,'Receives oxygenated blood from the lungs through the pulmonary veins.'],
];
const QS=[["Why is the wall of the left ventricle thicker than the right?",["It pumps blood all round the body, so it must contract more strongly and produce a higher pressure","It holds a larger volume of blood","It pumps blood to the lungs, which are further away"],0],
 ["What is the function of the chordae tendineae?",["To stop the atrioventricular valves turning inside out when the ventricles contract","To carry blood to the heart muscle","To make the heart beat"],0],
 ["What do the semilunar valves do?",["Stop blood flowing back from the arteries into the ventricles","Stop blood flowing from the ventricles into the atria","Let blood flow from the atria to the ventricles"],0],
 ["Which vessel carries oxygenated blood from the lungs to the heart?",["Pulmonary vein","Pulmonary artery","Vena cava"],0],
 ["Give one safety or hygiene step for a heart dissection.",["Cut away from yourself on a board, and wash your hands after handling the heart","Use a blunt scalpel so it cannot slip","Rinse the heart in the sink with your bare hands"],0]];
QS.forEach(q=>{const right=q[1][q[2]],o=[...q[1]];for(let i=o.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}q[1]=o;q[2]=o.indexOf(right)});// shuffle answer order each visit
// ---------- state ----------
let st={coat:0,gog:0,glo:0,phase:'safety',i:0,found:{},busy:0};
const saved=window.claude?.hot?.data;if(saved&&saved.phase)Object.assign(st,saved,{busy:0});
window.claude?.hot?.snapshot?.(()=>({coat:st.coat,gog:st.gog,glo:st.glo,phase:st.phase,i:st.i,found:st.found}));
"""
render=seg('// ---------- renderer','// ---------- bench objects')
render=render.replace("const NMOD=16;","const NMOD=20;")
render=re.sub(r"let bench,glove,.*?;\ntry\{\[bench.*?\]=await Promise\.all\(\[.*?\]\.map\(load\)\)\}",
 "let bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,sheep,cutH,cow,mtray,scal,twz,sci,mag;\ntry{[bench,glove,gogM,hood,fridge,eyeW,coatM,dHeart,dSalt,dDna,dGlu,dSkel,sheep,cutH,cow,mtray,scal,twz,sci,mag]=await Promise.all(['v-lab-bench','m-disposable-nitrile-glove','m-lab-safety-goggles','v-fume-hood','v-lab-fridge','v-eyewash-station','m-white-lab-coat','anatomical-human-heart','salt-crystal-lattice-model','dna-double-helix-model','glucose-molecule-model','hanging-classroom-skeleton','s-sheep-heart','m-human-left-ventricle-heart','s-cow-heart','s-metal-tray','s-scalpel-blue','m-medical-tweezers','m-surgical-scissors','m-magnifying-glass'].map(load))}",render,flags=re.S)
render=render.replace("['Benedict’s: blue → green → yellow →','              orange → brick red','Biuret: blue → lilac','Iodine: yellow-brown → blue-black','Emulsion: clear → milky'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Always include a water control!',40,500)",
 "['Right side → lungs (deoxygenated)','Left side → body (oxygenated)','Left ventricle wall is thickest','AV valves + chordae tendineae','Semilunar valves in aorta + pulm. artery'].forEach((t,i)=>g.fillText(t,40,160+i*62));g.fillStyle='#dc2626';g.fillText('Wash hands after the dissection!',40,500)")
render=render.replace("g.fillText('Food tests',40,80)","g.fillText('The heart',40,80)")
bench=r"""// ---------- bench objects ----------
const clickable=[];const reg=(o,id)=>{o.userData.id=id;clickable.push(o);return o};
const layFlat=(o,len,x,z,ry)=>{let s=size(o);if(s.x<=s.y&&s.x<=s.z)o.rotation.z=Math.PI/2;else if(s.z<=s.y&&s.z<=s.x)o.rotation.x=Math.PI/2;o.updateMatrixWorld(true);s=size(o);o.scale.multiplyScalar(len/Math.max(s.x,s.z));o.traverse(m=>{if(m.isMesh)m.castShadow=true});const g=new THREE.Group();g.add(o);return place(g,x,TOP,z,ry)};
// metal dissection tray + white board
const TX=0,TZ=.1;{const t=new THREE.Group();fitMax(mtray,.42);t.add(mtray);place(t,TX,TOP,TZ,0)}
const board=new THREE.Mesh(new THREE.BoxGeometry(.3,.012,.2),M(0xf4f6f8,{roughness:.7}));board.position.set(TX,TOP+.012,TZ);board.receiveShadow=true;board.castShadow=true;S.add(board);const BT=TOP+.018;
// hearts with hotspots computed by casting rays at their front faces
const spotsOf=(model,list)=>{const g=new THREE.Group();g.add(model);g.updateMatrixWorld(true);const b=box(g),s=b.getSize(new THREE.Vector3());const out={};
 list.forEach(([id,,u,v])=>{const o=new THREE.Vector3(b.min.x+u*s.x,b.min.y+v*s.y,b.max.z+1);const h=new THREE.Raycaster(o,new THREE.Vector3(0,0,-1)).intersectObject(model,true)[0];const p=h?h.point:new THREE.Vector3(o.x,o.y,(b.min.z+b.max.z)/2);const m=new THREE.Object3D();m.position.copy(p);g.add(m);out[id]=m});return [g,out]};
sheep.rotation.y=Math.PI;fitMax(sheep,.173);const [sheepG,EXS]=spotsOf(sheep,EXT);sheepG.rotation.x=-.55;place(sheepG,TX,BT,TZ+.01,.524);reg(sheepG,'heart');
fitMax(cutH,.21);cutH.traverse(o=>{if(o.isMesh){o.material=o.material.clone();o.material.roughness=.35}});const [cutG,INS]=spotsOf(cutH,INT);cutG.rotation.x=-.25;place(cutG,-.36,TOP,-.12,.4);cutG.visible=false;reg(cutG,'cut');const modelTag=tag('Heart model',-.36,TOP+.25,-.12,'#e0f2fe');modelTag.visible=false;
fitMax(cow,.2);const REALS={};const cowG=new THREE.Group(),cowR=new THREE.Group();cowR.add(cow);cowR.updateMatrixWorld(true);{const b=box(cowR),z=b.getSize(new THREE.Vector3());REAL.forEach(([id,,u,v])=>{const o=new THREE.Vector3(b.min.x+u*z.x,b.max.y+1,b.max.z-v*z.z);const h=new THREE.Raycaster(o,new THREE.Vector3(0,-1,0)).intersectObject(cow,true)[0];const m=new THREE.Object3D();m.position.copy(h?h.point:new THREE.Vector3(o.x,b.max.y,o.z));cowR.add(m);REALS[id]=m})}
cowR.rotation.set(-.55,-Math.PI/2,-Math.PI/2);cowG.add(cowR);
place(cowG,TX,BT,TZ,Math.PI/2);cowG.visible=false;reg(cowG,'cow');
// tools on the right of the tray
const scalG=layFlat(scal,.14,.27,.02,1.75);reg(scalG,'scalpel');layFlat(twz,.12,.29,.1,1.6);layFlat(sci,.13,.27,.2,1.4);const magG=layFlat(mag,.14,-.28,.18,.5);
tag('Scalpel',.27,TOP+.04,.02,'#e0f2fe',.8);
"""
safety=seg('// safety kit: goggles','// ---------- camera framing')
safety=safety.replace("place(gogG,-.184,TOP,.252,.25)","place(gogG,-.257,TOP,.015,.25)").replace("fitMax(gogM,.13)","fitMax(gogM,.143)").replace("tag('Goggles',-.184,TOP+.07,.252,'#fde68a')","tag('Goggles',-.257,TOP+.07,.015,'#fde68a')")
# drop food-only decor (anatomical heart model would confuse) and keep the rest
safety=safety.replace("{const e=eyeW.clone(true);","{const e=eyeW.clone(true);")
camera=seg('// ---------- camera framing','// ---------- tweens')
camera=camera.replace("let view='Standing';","let view='Close';").replace("Close:[.42,.5,55]","Close:[.36,.42,55]")
ui=r"""// ---------- UI ----------
const toast=t=>{const e=$('toast');e.textContent=word(t);e.classList.add('on');clearTimeout(toast.h);toast.h=setTimeout(()=>e.classList.remove('on'),2600)};
const nres=()=>Object.keys(st.found).length;
const aim=(p,label)=>{setArrow(label);arrow.position.copy(p).add(new THREE.Vector3(0,.035,0));arrow.userData.y=arrow.position.y;arrow.visible=true;
 C.updateMatrixWorld();const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(C.projectionMatrix,C.matrixWorldInverse));if(!fr.containsPoint(arrow.position)){const fy=yaw,fp=pitch,dx=p.x-P0.x,dz=p.z-P0.z,dy=p.y-.05-P0.y;const ty=Math.atan2(-dx,-dz),tp=Math.atan2(-dy,Math.hypot(dx,dz));tween(700,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})}};
const pointAt=id=>{const o=clickable.find(c=>c.userData.id===id);if(!o){arrow.visible=false;return}const b=box(o);aim(new THREE.Vector3((b.min.x+b.max.x)/2,b.max.y,(b.min.z+b.max.z)/2),{coat:'▼ Lab coat',gloves:'▼ Gloves',goggles:'▼ Goggles',scalpel:'▼ Scalpel',heart:'▼ Heart'}[id]||'▼ here')};
const LIST=()=>st.phase==='ext'?EXT:st.phase==='real'?REAL:INT, SPOTS=()=>st.phase==='ext'?EXS:st.phase==='real'?REALS:INS;
const wp=m=>m.getWorldPosition(new THREE.Vector3());
const ui=()=>{['coat','gog','glo'].forEach(k=>$('c-'+k).classList.toggle('ok',!!st[k]));$('c-res').textContent=nres()+' / 21 parts found';$('c-res').classList.toggle('ok',nres()>=21);
 const acts=$('acts');let html='';$('why').textContent='';arrow.visible=false;
 if(!st.coat){$('step').innerHTML='Safety first. Tap the <b>lab coat</b> hanging on the wall to put it on.';html=`<button class="go" data-a="coat">Put on lab coat</button>`;pointAt('coat')}
 else if(!st.glo){$('step').innerHTML='Tap the <b>glove box</b> to put on nitrile gloves.';html=`<button class="go" data-a="gloves">Put on gloves</button>`;pointAt('gloves')}
 else if(!st.gog){$('step').innerHTML='Tap the <b>safety goggles</b> to put them on.';html=`<button class="go" data-a="goggles">Put on goggles</button>`;pointAt('goggles')}
 else if(st.phase==='safety'){st.phase='ext';st.i=0;return ui()}
 else if(st.phase==='ext'||st.phase==='real'||st.phase==='int'){const it=LIST()[st.i];if(!it){st.phase=st.phase==='ext'?'squeeze':st.phase==='real'?'int':'done';st.i=0;if(st.phase==='int'){cutG.visible=true;modelTag.visible=true;const p=box(cutG).getCenter(new THREE.Vector3()),fy=yaw,fp=pitch,dx=p.x-P0.x,dz=p.z-P0.z,dy=p.y-P0.y;const ty=Math.atan2(-dx,-dz)*.7,tp=Math.atan2(-dy,Math.hypot(dx,dz));tween(800,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})}return ui()}
  $('step').innerHTML=`${st.phase==='ext'?'Outside of the heart':st.phase==='real'?'Inside the real heart':'Labelled heart model'} · ${st.i+1} of ${LIST().length}. Tap the <b>${it[1]}</b> on the ${st.phase==='int'?'heart model':'heart'}.`;html=`<button data-a="show">Show me</button><button data-a="skip">Skip</button>`}
 else if(st.phase==='squeeze'){$('step').innerHTML='Squeeze the heart gently on both sides. <b>Which ventricle feels firmer?</b>';html=`<button data-q="left">Left ventricle</button><button data-q="right">Right ventricle</button>`}
 else if(st.phase==='cut1'){$('step').innerHTML='Now open the heart. Tap the <b>scalpel</b> to pick it up.';html=`<button class="go" data-a="scalpel">Pick up scalpel</button>`;pointAt('scalpel')}
 else if(st.phase==='cut2'){$('step').innerHTML='Cut <b>down the middle of the heart</b> from the top to the apex, away from your body. Tap the heart to cut.';html=`<button class="go" data-a="heart">Cut the heart</button>`;pointAt('heart')}
 else if(st.phase==='done'){$('step').innerHTML='Dissection complete. <b>Wash your hands</b>, then try the exam questions.';html=`<button class="go" data-a="exam">Exam questions</button><button data-a="checklist">Checklist</button>`}
 acts.innerHTML=html;$('step').innerHTML=word($('step').innerHTML)};
const found=(id,name,why)=>{st.found[id]=[name,why];$('why').textContent=why;toast('✓ '+name)};
// ---------- actions ----------
let showAfter=null;const act=async(id,hitP)=>{if(st.busy)return;st.busy=1;let keepWhy='';try{
 if(id==='coat'){if(!st.coat){await moveTo(coatG,C.position.clone().add(new THREE.Vector3(0,-.6,0)),800,.05);coatG.visible=false;coatTag.visible=false;st.coat=1;toast('Lab coat on and buttoned up')}}
 else if(id==='gloves'){if(!st.coat){toast('Lab coat first!')}else if(!st.glo){st.glo=1;[RH,LH].forEach(h=>{h.visible=true;const to=h.position.clone();h.position.y-=.3;moveTo(h,to,700,0)});toast('Gloves on')}}
 else if(id==='goggles'){if(!st.glo){toast('Gloves before goggles!')}else if(!st.gog){await moveTo(gogG,C.position.clone().add(new THREE.Vector3(0,-.05,-.1)),700,.05);gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on');st.gog=1;toast('Goggles on. Ready to dissect!');goHome()}}
 else if((id==='heart'&&st.phase==='ext'||id==='cow'&&st.phase==='real'||id==='cut'&&st.phase==='int')&&hitP){const L2=LIST(),SP=SPOTS(),it=L2[st.i];await reach(id==='heart'?sheepG:id==='cow'?cowG:cutG);
  let best=null,bd=1e9;L2.forEach(x=>{const d=wp(SP[x[0]]).distanceTo(hitP);if(d<bd){bd=d;best=x}});
  if(best&&best[0]===it[0]&&bd<.03){found(it[0],it[1],it[4]);keepWhy=it[4];st.i++}else if(best&&bd<.03){toast(`That’s the ${best[1]}. Keep looking for the ${it[1]}.`)}else toast(`Not quite. Look for the ${it[1]}.`)}
 else if(id==='show'){showAfter=LIST()[st.i]}
 else if(id==='skip'){st.i++}
 else if(id==='scalpel'&&st.phase==='cut1'){await reach(scalG);await moveTo(scalG,new THREE.Vector3(TX+.06,BT+.12,TZ+.03),600,.06);st.phase='cut2'}
 else if(id==='heart'&&st.phase==='cut2'){const a=new THREE.Vector3(TX+.01,BT+.16,TZ-.03),b2=new THREE.Vector3(TX+.01,BT+.04,TZ+.07);await moveTo(scalG,a,400,0);await moveTo(scalG,b2,1200,0);
  await tween(500,t=>{sheepG.scale.setScalar(1-t*.9)});sheepG.visible=false;cowG.visible=true;cowG.scale.setScalar(.1);await tween(700,t=>cowG.scale.setScalar(.1+.9*ease(t)));
  place(scalG,.27,TOP,.02,1.75);st.phase='real';st.i=0;toast('The heart is open! Look how real the inside is.')}
 else if(id==='__unused'){cowG.visible=true;await tween(500,t=>{cowG.position.x=TX-.5+.0*t});view='Close';const fy=yaw,fp=pitch;const p=box(cowG).getCenter(new THREE.Vector3());const dx=p.x-P0.x,dz=p.z-P0.z,dy=p.y-P0.y;const ty=Math.atan2(-dx,-dz),tp=Math.atan2(-dy,Math.hypot(dx,dz));await tween(800,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()});
  keepWhy='This is a real cow heart that has been cut open. The left ventricle wall is the thick muscle on one side. Notice the fat on the outside and the stringy chordae tendineae inside.';st.phase='done'}
 else if(id==='exam'){drawExam();$('ov-id').hidden=false}
 else if(id==='checklist'){drawRes();$('ov-res').hidden=false}
 }finally{st.busy=0;ui();if(keepWhy)$('why').textContent=keepWhy;if(showAfter){const it=showAfter;showAfter=null;aim(wp(SPOTS()[it[0]]),'▼ '+it[1])}}};
const reach=async obj=>{if(!RH.visible)return;const p=box(obj).getCenter(new THREE.Vector3());const local=C.worldToLocal(p.clone());const tgt=local.add(new THREE.Vector3(.02,-.04,.12));const from=RH.position.clone();await tween(350,t=>RH.position.lerpVectors(from,tgt,ease(t)));tween(400,t=>RH.position.lerpVectors(tgt,HOME_R,ease(t)))};
$('acts').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||st.busy)return;
 if(b.dataset.q){const ok=b.dataset.q==='left';if(ok){found('squeeze','Firmer left ventricle','The left ventricle feels firmer because its muscular wall is much thicker: it pumps blood round the whole body.');st.phase='cut1';ui();$('why').textContent=st.found.squeeze[1]}else toast('Try again: which side has the thicker muscle wall?');return}
 if(b.dataset.a==='heart'&&st.phase==='cut2'){act('heart');return}
 act(b.dataset.a)});
// raycast taps
const ray=new THREE.Raycaster(),mv=new THREE.Vector2();
let down=null;R.domElement.addEventListener('pointerdown',e=>{down={x:e.clientX,y:e.clientY,yaw,pitch,drag:false};R.domElement.setPointerCapture?.(e.pointerId)});
R.domElement.addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-down.x,dy=e.clientY-down.y;if(Math.hypot(dx,dy)>8)down.drag=true;if(down.drag){yaw=down.yaw+dx/innerWidth*2.2;pitch=down.pitch-dy/innerHeight*1.6;frame()}});
R.domElement.addEventListener('pointerup',e=>{const d=down;down=null;if(!d||d.drag)return;mv.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight)*2+1);ray.setFromCamera(mv,C);const hit=ray.intersectObjects(clickable.filter(o=>o.visible),true)[0];if(!hit)return;let o=hit.object;while(o&&!o.userData.id)o=o.parent;if(!o)return;act(o.userData.id,hit.point)});
// checklist + exam
const drawRes=()=>{const rows=[...EXT,['squeeze','Firmer left ventricle'],...REAL,...INT];$('rt').innerHTML='<div class="scroll"><table><tr><th></th><th>Part</th><th>What it does</th></tr>'+rows.map(r=>{const f=st.found[r[0]];return `<tr><td>${f?'✅':'⬜'}</td><td>${r[1]}</td><td>${f?f[1]:'<span style="color:#64748b">Not found yet</span>'}</td></tr>`}).join('')+'</table></div>'};
const drawExam=()=>{$('exam').innerHTML=QS.map(([q,o],i)=>`<div class="q" data-q="${i}"><p>${i+1}. ${q}</p>${o.map((x,j)=>`<button data-j="${j}">${x}</button>`).join('')}</div>`).join('')};
$('b-res').onclick=()=>{drawRes();$('ov-res').hidden=false};$('b-id').onclick=()=>{drawExam();$('ov-id').hidden=false};
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>b.closest('.ov').hidden=true);
$('exam').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const q=b.closest('.q');const i=+q.dataset.q;q.querySelectorAll('button').forEach((x,j)=>{x.disabled=true;if(j===QS[i][2])x.classList.add('right')});if(+b.dataset.j!==QS[i][2])b.classList.add('wrong')});
const goHome=()=>{const fy=yaw,fp=pitch;const ty=0,tp=Math.atan2(P0.y-TOP,P0.z+.02);tween(600,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})};$('b-view').onclick=goHome;$('b-cam').textContent='View: '+view;$('b-cam').onclick=()=>{const ks=Object.keys(VIEWS);view=ks[(ks.indexOf(view)+1)%ks.length];$('b-cam').textContent='View: '+view;frame();goHome()};
const resetAll=()=>{st={coat:0,gog:0,glo:0,phase:'safety',i:0,found:{},busy:0};gogG.visible=true;gogTag.visible=true;coatG.visible=true;coatTag.visible=true;place(coatG,2.099,TOP-.34,-.55,0);place(gogG,-.257,TOP,.015,.25);$('vig').classList.remove('on');RH.visible=LH.visible=false;sheepG.visible=true;sheepG.scale.setScalar(1);cutG.visible=false;modelTag.visible=false;cowG.visible=false;cowG.scale.setScalar(1);place(scalG,.27,TOP,.02,1.75);ui()};
$('b-reset').onclick=resetAll;
// restore saved progress
if(st.coat){coatG.visible=false;coatTag.visible=false}if(st.gog){gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on')}if(st.glo){RH.visible=LH.visible=true}
if(['real','int','done'].includes(st.phase)){sheepG.visible=false;cowG.visible=true}if(['int','done'].includes(st.phase)){cutG.visible=true;modelTag.visible=true}if(st.phase==='cut2')st.phase='cut1';
ui();$('load').hidden=true;window.READY=1;setTimeout(()=>toast(TOUCH?'Drag to look around the lab':'Click and drag to look around the lab'),700);
"""
tail=seg('// ---------- loop','</script>')
tail=re.sub(r"window\.LAB=\{.*?\};","window.LAB={look:(y,p)=>{yaw=y;pitch=p;frame()},act,st:()=>st,ui,spot:(ph,id)=>{const m=(ph==='ext'?EXS:ph==='real'?REALS:INS)[id];return wp(m)}};",tail,flags=re.S)
tweens=seg('// ---------- tweens','// ---------- UI')
tweens=re.sub(r"const OFFR=.*?(?=const reach=)","",tweens,flags=re.S)
tweens=re.sub(r"const reach=async obj=>\{.*?HOME_R,ease\(t\)\)\)\};","",tweens)
rest='\n'.join(L[next(k for k,l in enumerate(L) if l.startswith('</script>')):])
head=head.replace('#tools{display:flex;gap:6px;','#tools{display:flex;flex-wrap:wrap;gap:6px;')
out='\n'.join([head,data,render,bench,safety,camera,tweens,ui,tail,rest])
open(S+'/lab-heart/index.html','w').write(out)
print(len(out))

# ===== patch: hands on top, scalpel in hand, hand lens, pick up heart =====
out=open(S+'/lab-heart/index.html').read()
def P(a,b):
    global out
    assert a in out,'PATCH MISSING: '+a[:80]; out=out.replace(a,b,1)
P("R.setPixelRatio(Math.min(devicePixelRatio,2));","R.autoClear=false;R.setPixelRatio(Math.min(devicePixelRatio,2));")
P("const RH=hand(1),LH=hand(-1);","const RH=hand(1),LH=hand(-1);const L1=o=>o.traverse(m=>m.layers.set(1));const L0=o=>o.traverse(m=>m.layers.set(0));L1(RH);L1(LH);S.traverse(o=>{if(o.isLight)o.layers.enableAll()});")
P("R.render(S,C)})();","R.clear();C.layers.set(0);R.render(S,C);if(!window.LENS){R.clearDepth();const bg=S.background;S.background=null;C.layers.set(1);R.render(S,C);S.background=bg;C.layers.set(0)}})();")
# scalpel goes into the right hand, the hand does the cut
P("else if(id==='scalpel'&&st.phase==='cut1'){await reach(scalG);await moveTo(scalG,new THREE.Vector3(TX+.06,BT+.12,TZ+.03),600,.06);st.phase='cut2'}",
  "else if(id==='scalpel'&&st.phase==='cut1'){await reach(scalG);RH.attach(scalG);L1(scalG);const fp=scalG.position.clone(),fq=scalG.quaternion.clone(),tq=gripQ();await tween(500,t=>{scalG.position.lerpVectors(fp,new THREE.Vector3(.0,-.035,-.03),ease(t));scalG.quaternion.slerpQuaternions(fq,tq,ease(t))});st.phase='cut2'}")
P("const a=new THREE.Vector3(TX+.01,BT+.16,TZ-.03),b2=new THREE.Vector3(TX+.01,BT+.04,TZ+.07);await moveTo(scalG,a,400,0);await moveTo(scalG,b2,1200,0);",
  "const hb=box(sheepG),hc=hb.getCenter(new THREE.Vector3());const a=C.worldToLocal(new THREE.Vector3(hc.x,hb.max.y+.02,hc.z-.02)).add(new THREE.Vector3(.0,.03,.06)),b2=C.worldToLocal(new THREE.Vector3(hc.x,hb.min.y+.03,hc.z+.06)).add(new THREE.Vector3(.0,.03,.06));const f0=RH.position.clone();await tween(450,t=>RH.position.lerpVectors(f0,a,ease(t)));await tween(1300,t=>RH.position.lerpVectors(a,b2,t));tween(500,t=>RH.position.lerpVectors(b2,HOME_R,ease(t)));")
P("place(scalG,.27,TOP,.02,1.75);st.phase='real'","S.attach(scalG);L0(scalG);scalG.rotation.set(0,0,0);place(scalG,.27,TOP,.02,1.75);st.phase='real'")
P("place(scalG,.27,TOP,.02,1.75);ui()};","if(scalG.parent!==S){S.attach(scalG);L0(scalG)}scalG.rotation.set(0,0,0);place(scalG,.27,TOP,.02,1.75);if(INSP)putBack(true);if(window.LENS)toggleLens();ui()};")
# hand lens
P("const magG=layFlat(mag,.14,-.28,.18,.5);","const magG=layFlat(mag,.14,-.28,.18,.5);reg(magG,'lens');tag('Hand lens',-.28,TOP+.05,.18,'#e0f2fe',.8);")
P('<div id="vig"></div>','<div id="vig"></div><div id="lens" hidden style="position:fixed;inset:0;pointer-events:none;background:radial-gradient(circle at 50% 50%,transparent 0 min(38vw,38vh),#2b2b2b min(38vw,38vh),#111 calc(min(38vw,38vh) + 14px),rgba(5,12,20,.9) calc(min(38vw,38vh) + 15px))"></div>')
P("C.updateProjectionMatrix();R.setSize(innerWidth,innerHeight)};","if(window.LENS)C.fov/=3.2;C.updateProjectionMatrix();R.setSize(innerWidth,innerHeight)};")
P('<button id="b-view">Recentre view</button>','<button id="b-lens">🔍 Hand lens</button><button id="b-insp">✋ Pick up heart</button><button id="b-view">Recentre view</button>')
# helpers: current heart, lens toggle, inspect (pick up / put back)
P("const LIST=()=>","const gripQ=()=>{scalG.updateMatrixWorld(true);let bl,hd;scalG.traverse(o=>{if(o.isMesh){if(/blade/i.test(o.name))bl=o;else hd=o}});const inv=scalG.matrixWorld.clone().invert();const bc=box(bl).getCenter(new THREE.Vector3()).applyMatrix4(inv),hc=box(hd).getCenter(new THREE.Vector3()).applyMatrix4(inv);const d=bc.sub(hc).normalize();const want=new THREE.Vector3(-.15,-.62,-.77).normalize().applyQuaternion(RH.quaternion.clone().invert());return new THREE.Quaternion().setFromUnitVectors(d,want)};\nconst curHeart=()=>cutG.visible&&['int','done'].includes(st.phase)?cutG:cowG.visible?cowG:sheepG;\nconst lookAtObj=(o,ms=600)=>{const p=box(o).getCenter(new THREE.Vector3()),fy=yaw,fp=pitch,dx=p.x-P0.x,dz=p.z-P0.z,dy=p.y-P0.y;const ty=Math.atan2(-dx,-dz),tp=Math.atan2(-dy,Math.hypot(dx,dz));return tween(ms,t=>{yaw=fy+(ty-fy)*ease(t);pitch=fp+(tp-fp)*ease(t);frame()})};\nconst toggleLens=()=>{window.LENS=!window.LENS;$('lens').hidden=!window.LENS;magG.visible=!window.LENS;$('b-lens').textContent=window.LENS?'Put down hand lens':'🔍 Hand lens';frame();if(window.LENS){lookAtObj(INSP?INSP.pivot:curHeart(),400);toast('Looking through the hand lens. Drag to look around.')}};\nlet INSP=null;const pickUp=async()=>{if(INSP)return putBack();const o=curHeart();const c=box(o).getCenter(new THREE.Vector3());const pivot=new THREE.Group();pivot.position.copy(c);S.add(pivot);INSP={obj:o,pivot,pos:o.position.clone(),quat:o.quaternion.clone()};pivot.attach(o);RH.visible=LH.visible=false;$('b-insp').textContent='✋ Put heart down';await goHome();const to=C.localToWorld(new THREE.Vector3(0,.0,-.32));await tween(600,t=>pivot.position.lerpVectors(c,to,ease(t)));toast('Drag to turn the heart all the way round')};\nconst putBack=(now)=>{if(!INSP)return;const {obj,pivot,pos,quat}=INSP;S.attach(obj);obj.position.copy(pos);obj.quaternion.copy(quat);S.remove(pivot);INSP=null;RH.visible=LH.visible=!!st.glo;$('b-insp').textContent='✋ Pick up heart'};\nconst LIST=()=>")
P("$('b-res').onclick=","$('b-lens').onclick=toggleLens;$('b-insp').onclick=()=>{if(st.phase==='safety'||!st.gog){toast('Finish the safety steps first');return}pickUp()};\n$('b-res').onclick=")
P("else if(id==='show'){","else if(id==='lens'){toggleLens()}\n else if(id==='show'){")
# dragging turns the held heart instead of the camera
P("if(down.drag){yaw=down.yaw+dx/innerWidth*2.2;pitch=down.pitch-dy/innerHeight*1.6;frame()}",
  "if(down.drag){if(INSP){const ddx=e.clientX-(down.lx??down.x),ddy=e.clientY-(down.ly??down.y);down.lx=e.clientX;down.ly=e.clientY;INSP.pivot.rotateOnWorldAxis(new THREE.Vector3(0,1,0),ddx*.012);INSP.pivot.rotateOnWorldAxis(new THREE.Vector3(1,0,0).applyQuaternion(C.quaternion),ddy*.012)}else{yaw=down.yaw+dx/innerWidth*2.2;pitch=down.pitch-dy/innerHeight*1.6;frame()}}")
# put the heart down before the cut / phase changes
P("else if(id==='heart'&&st.phase==='cut2'){","else if(id==='heart'&&st.phase==='cut2'){if(INSP)putBack();if(window.LENS)toggleLens();")
P("else if(id==='scalpel'&&st.phase==='cut1'){","else if(id==='scalpel'&&st.phase==='cut1'){if(INSP)putBack();if(window.LENS)toggleLens();")
# test/label-check helper
P("window.LAB={","window.LAB={scalG:()=>scalG,E:THREE.Euler,scr:k=>{const b=box(sheepG),c=b.getCenter(new THREE.Vector3());const v=new THREE.Vector3(c.x,k?b.max.y-.02:b.min.y+.03,k?c.z-.01:c.z+.03).project(C);return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]},showAll:ph=>{const L2=ph==='ext'?EXT:ph==='real'?REAL:INT,SP=ph==='ext'?EXS:ph==='real'?REALS:INS;L2.forEach(x=>{const p=wp(SP[x[0]]);const d=new THREE.Mesh(new THREE.SphereGeometry(.004,12,8),new THREE.MeshBasicMaterial({color:0xffd60a,depthTest:false}));d.renderOrder=10;d.position.copy(p);S.add(d);tag(x[1],p.x,p.y+.018,p.z,'#fde68a',.75)})},pick:()=>pickUp(),lens:()=>toggleLens(),")

P("const goHome=()=>{const fy=yaw,fp=pitch;const ty=0,tp=Math.atan2(P0.y-TOP,P0.z+.02);tween(","const goHome=()=>{const fy=yaw,fp=pitch;const ty=0,tp=Math.atan2(P0.y-TOP,P0.z+.02);return tween(")
P("place(cowG,TX,BT,TZ,Math.PI/2)","place(cowG,TX,BT,TZ,.524)")
P("else if(st.phase==='cut2'){$('step').innerHTML='Cut <b>down the middle of the heart</b> from the top to the apex, away from your body. Tap the heart to cut.';html=`<button class=\"go\" data-a=\"heart\">Cut the heart</button>`;pointAt('heart')}",
  "else if(st.phase==='cut2'){$('step').innerHTML='Make your incision: <b>drag the scalpel down the heart</b> from the top to the apex, cutting away from your body.';html=`<button data-a=\"heart\">Cut it for me</button>`;pointAt('heart')}")
P("const hb=box(sheepG),hc=","if(!window.CUTDRAWN){const hb=box(sheepG),hc=")
P("tween(500,t=>RH.position.lerpVectors(b2,HOME_R,ease(t)));","tween(500,t=>RH.position.lerpVectors(b2,HOME_R,ease(t)))}else{const f1=RH.position.clone();tween(400,t=>RH.position.lerpVectors(f1,HOME_R,ease(t)))}")
P("sheepG.visible=false;cowG.visible=true;cowG.scale.setScalar(.1);","sheepG.visible=false;if(CUT&&CUT.mesh)S.remove(CUT.mesh);CUT=null;window.CUTDRAWN=false;cowG.visible=true;cowG.scale.setScalar(.1);")
P("if(INSP)putBack(true);if(window.LENS)toggleLens();ui()};","if(INSP)putBack(true);if(window.LENS)toggleLens();if(CUT&&CUT.mesh)S.remove(CUT.mesh);CUT=null;window.CUTDRAWN=false;ui()};")
P("const LIST=()=>","""let CUT=null;window.CUTDRAWN=false;const cutMat=new THREE.MeshStandardMaterial({color:0x4a0b0b,roughness:.4});
const hitHeart=e=>{mv.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight)*2+1);ray.setFromCamera(mv,C);return ray.intersectObject(sheepG,true)[0]};
const onSurf=h=>h.point.clone().add(h.face.normal.clone().transformDirection(h.object.matrixWorld).multiplyScalar(.0015));
const cutStart=e=>{const h=hitHeart(e);CUT={pts:h?[onSurf(h)]:[],mesh:null};return true};
const cutMove=e=>{const h=hitHeart(e);if(!h||!CUT)return;const p=onSurf(h);if(CUT.pts.length&&p.distanceTo(CUT.pts[CUT.pts.length-1])<.003)return;CUT.pts.push(p);if(CUT.pts.length<2)return;if(CUT.mesh){S.remove(CUT.mesh);CUT.mesh.geometry.dispose()}
 CUT.mesh=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(CUT.pts),Math.max(8,CUT.pts.length*3),.0016,6),cutMat);S.add(CUT.mesh);
 RH.position.lerp(C.worldToLocal(p.clone()).add(new THREE.Vector3(.025,.085,.07)),.5);
 const ax=new THREE.Vector3(0,1,0).applyQuaternion(sheep.getWorldQuaternion(new THREE.Quaternion())),d=CUT.pts.map(q=>q.dot(ax));if((Math.max(...d)-Math.min(...d))/size(sheepG).y>.5){window.CUTDRAWN=true;down=null;act('heart')}};
const cutEnd=()=>{if(!window.CUTDRAWN){toast('Keep going: drag from the top of the heart right down to the apex');const f1=RH.position.clone();tween(300,t=>RH.position.lerpVectors(f1,HOME_R,t))}};
const LIST=()=>""")
P("R.domElement.addEventListener('pointerdown',e=>{down={x:e.clientX,y:e.clientY,yaw,pitch,drag:false};","R.domElement.addEventListener('pointerdown',e=>{down={x:e.clientX,y:e.clientY,yaw,pitch,drag:false,cut:st.phase==='cut2'&&!st.busy&&!INSP&&cutStart(e)};")
P("R.domElement.addEventListener('pointermove',e=>{if(!down)return;","R.domElement.addEventListener('pointermove',e=>{if(!down)return;if(down.cut){cutMove(e);return}")
P("R.domElement.addEventListener('pointerup',e=>{const d=down;down=null;if(!d||d.drag)return;","R.domElement.addEventListener('pointerup',e=>{const d=down;down=null;if(d&&d.cut){cutEnd();return}if(!d||d.drag)return;")

open(S+'/lab-heart/index.html','w').write(out)
print('patched',len(out))

# ===== user layout code (heart, Studio) =====
out=open(S+'/lab-heart/index.html').read()
for a,b in [("fitMax(sheep,.173)","fitMax(sheep,.1575)"),("fitMax(cow,.2)","fitMax(cow,.137)"),
 ("layFlat(scal,.14,.27,.02,1.75)","layFlat(scal,.14,.246,.033,.703)"),("place(scalG,.27,TOP,.02,1.75)","place(scalG,.246,TOP,.033,.703)"),("tag('Scalpel',.27,TOP+.04,.02,","tag('Scalpel',.246,TOP+.04,.033,"),
 ("layFlat(twz,.12,.29,.1,1.6)","layFlat(twz,.12,.312,.091,1.076)"),("layFlat(sci,.13,.27,.2,1.4)","layFlat(sci,.13,.27,.196,1.138)"),
 ("layFlat(mag,.14,-.28,.18,.5)","layFlat(mag,.14,-.28,.18,-3.689)"),
 ("place(gogG,-.257,TOP,.015,.25)","place(gogG,-.285,TOP,-.064,.25)"),("tag('Goggles',-.257,TOP+.07,.015,","tag('Goggles',-.285,TOP+.07,-.064,"),
 ("2.099,TOP-.34,-.55","1.854,TOP-.34,-.313"),("tag('Lab coat',2.099,TOP+.78,-.5,","tag('Lab coat',1.854,TOP+.78,-.263,")]:
    assert a in out,'LAYOUT MISSING '+a
    out=out.replace(a,b)
open(S+'/lab-heart/index.html','w').write(out);print('layout applied')
