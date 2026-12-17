// ---------- eyepiece: real photos ----------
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
const setVis=()=>{const A=st.phase==='A'?st.a:st.phase==='safety'?0:7;tip.visible=A>=1&&A<4;tipM.color.set(A>=3?0x1e3a8a:0xe6c393);if(A>=1&&A<4){tip.rotation.set(0,.3,Math.PI/2);tip.position.copy(A===1?new THREE.Vector3(TX,TOP+.0085,TZ):slideTop())}
 smear.visible=A>=4;if(A>=5){if(cover.parent!==slideG){cover.position.copy(slideTop().add(new THREE.Vector3(0,.001,0)));slideG.attach(cover)}coverTag.visible=false}else{if(cover.parent!==S)S.attach(cover);cover.position.copy(CVP);coverTag.visible=true}
 if(A>=7){slideG.position.copy(STAGE);slideG.rotation.y=-.35;slideTag.visible=false}else{slideG.position.set(SLX,TOP,SLZ);slideG.rotation.y=0;slideTag.visible=true}fpaper.position.copy(FPP);paperTag.visible=A<6};
const resetAll=()=>{openEye(false);ES.marks=[];ES.found={};ES.mode='i';st={coat:0,gog:0,glo:0,phase:'safety',a:0,b:0,s:0,done:{},busy:0};gogG.visible=true;gogTag.visible=true;coatG.visible=true;coatTag.visible=true;place(coatG,2.099,TOP-.34,-.55,0);place(gogG,.271,TOP,.262,-.4);$('vig').classList.remove('on');RH.visible=LH.visible=false;ROOTPICK.scale.y=1;ROOTPICK.position.y=0;setVis();ui()};
$('b-reset').onclick=resetAll;
// restore saved progress
if(st.coat){coatG.visible=false;coatTag.visible=false}if(st.gog){gogG.visible=false;gogTag.visible=false;$('vig').classList.add('on')}if(st.glo){RH.visible=LH.visible=true}
if(st.phase==='B'){st.b=0;st.s=0;['count','mi','pro','meta','ana','telo'].forEach(k=>delete st.done[k])}setVis();
ui();$('load').hidden=true;window.READY=1;setTimeout(()=>toast(TOUCH?'Drag to look around the lab':'Click and drag to look around the lab'),700);
