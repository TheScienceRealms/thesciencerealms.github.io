// ---------- bench objects ----------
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
const tipM=new THREE.MeshStandardMaterial({color:0xe6c393,roughness:.5});const tip=new THREE.Mesh(new THREE.CylinderGeometry(.0022,.0028,.01,10),tipM);tip.rotation.z=Math.PI/2;tip.visible=false;tip.castShadow=true;S.add(tip);
const tshC=document.createElement('canvas');tshC.width=tshC.height=64;{const c=tshC.getContext('2d');const g=c.createRadialGradient(32,32,2,32,32,31);g.addColorStop(0,'rgba(40,25,10,.55)');g.addColorStop(1,'rgba(40,25,10,0)');c.fillStyle=g;c.fillRect(0,0,64,64)}
const tsh=new THREE.Mesh(new THREE.PlaneGeometry(.016,.008),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(tshC),transparent:true,depthWrite:false}));tsh.rotation.x=-Math.PI/2;tsh.renderOrder=1;S.add(tsh);
(function tshLoop(){const on=tip.visible&&tip.parent===S&&tip.position.y<TOP+.012;tsh.visible=on;if(on){tsh.position.set(tip.position.x+.0008,tip.position.y-.0024,tip.position.z+.0008);tsh.rotation.z=tip.rotation.y}requestAnimationFrame(tshLoop)})();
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
const fpaper=new THREE.Mesh(new THREE.BoxGeometry(.05,.001,.05),M(0xfdfdf8,{roughness:1}));const FPP=new THREE.Vector3(.121,TOP+.0006,.117);fpaper.position.copy(FPP);fpaper.rotation.y=.2;fpaper.receiveShadow=true;S.add(reg(fpaper,'paper'));const paperTag=tag('Filter paper',.121,TOP+.03,.117,'#f1f5f9',.75);
const NDL=layFlat(mneedle,.11,-.233,.305,0);NDL.position.y+=trayTop-TOP;reg(NDL,'needle');const NDLH=NDL.position.clone();tag('Mounted needle',-.233,trayTop+.03,.325,'#e0f2fe',.75);
// microscope
const microG=G(micro,.3,.209,-.041,-.35);reg(microG,'micro');tag('Microscope',.209,TOP+.34,-.041,'#e0f2fe',.85);const mb=box(microG);const STAGE=new THREE.Vector3((mb.min.x+mb.max.x)/2,TOP+.135,(mb.min.z+mb.max.z)/2+.015);
