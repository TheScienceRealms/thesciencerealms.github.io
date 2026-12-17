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
