let EYE=false;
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
