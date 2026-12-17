let EYE=false;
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
