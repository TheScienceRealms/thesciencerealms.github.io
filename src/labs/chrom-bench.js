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
 m.updateMatrixWorld(true);fitMax(m,.32);const g=centre(m);g.position.set(3.029,TOP,2.64);g.rotation.y=-1.085;g.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});S.add(g);return g})();
reg(ovenG,'oven');ovenG.updateMatrixWorld(true);const ovB=box(ovenG);const OVENP=ovB.getCenter(new THREE.Vector3());const OVFRONT=new THREE.Vector3(Math.sin(-1.085),0,Math.cos(-1.085));tag('Drying oven',OVENP.x,ovB.max.y+.06,OVENP.z,'#fde68a',.8);
const ovenDoors=(open,ms=700)=>Promise.all(OVD.map(d=>{const a=d.pv.rotation.y,b=open?d.open:d.shut;return tween(ms,t=>{d.pv.rotation.y=a+(b-a)*ease(t)})}));
[[gcabM,1.9,-2.661,4.19,1.571,-.89],[cabM,.95,-2.994,2.595,1.571,-.89],[wcupM,.8,-2.991,2.602,1.571,.57],[wbWall,1.5,-3.148,1.147,1.309,.05],[stool,.72,2.364,3.797,-1.047,-.89],[stool,.72,2.319,2.287,-1.833,-.89],[bset,.18,-3.002,2.395,.785,-.16],[bun,.3,-2.966,2.718,1.571,-.16,1.21],
 [flam,1.1,-1.745,5.582,3.142,-.89,1.773],[wbMob,1.5,2.226,5.093,3.666,-.89,1.002],[bsc,1.6,-.166,5.546,3.142,-.89,1.1],[ext,.55,.72,5.741,3.142,-.89,1.21],[isl,1.8,.1,3,0,-.89],[micro,.32,.211,2.454,1.833,-.026,1.034],[bset,.18,-.113,2.706,3.142,-.026],[hps,.22,.04,3.049,4.713,-.026,1.21],[cent,.28,.206,3.396,1.833,-.026,1.001],[abal,.3,.094,3.707,4.713,-.026],
 [stool,.72,-.55,2.5,1.571,-.89],[stool,.72,-.55,3.35,1.709,-.89],[stool,.72,.732,2.457,-1.347,-.89],[stool,.72,.694,3.467,1.247,-.89]].forEach(([m,l,x,z,ry,lf,s])=>PXo(m,l,x,z,ry,lf,s||1));
[['pTable',3.396,3.002,-1.571,.66,1.949],['pRules',.97,5.883,3.142,.39,1.773],['pHazard',2.417,5.804,3.142,.425,1.611],['pMitosis',-3.168,4.154,1.571,1.125,1.101],['pAmino',-3.197,3.202,1.571,1.125,1.1],['pCell',-3.184,5.16,1.571,1.12,1.21]].forEach(([k,x,z,ry,lf,s])=>{const g=LIB[k]();g.position.set(x,TOP+lf,z);g.rotation.y=ry;g.scale.setScalar(s);S.add(g)});
// fume cupboard work surface height
const HOODY=(()=>{const h=new THREE.Raycaster(new THREE.Vector3(-2.35,TOP+.3,-.1),new THREE.Vector3(0,-1,0)).intersectObject(hood,true)[0];return h?h.point.y:TOP})();
const HOODP=new THREE.Vector3(-2.35,HOODY+.002,-.12);
// ---- bench 1: chromatography kit ----
const TKX=-.207,TKZ=-.063,TKS=1.21;const tankG=new THREE.Group();const LIDM=glassM();{const gm=glassM();const W=.13,H=.17,D=.07;[[W,H,.002,0,H/2,D/2],[W,H,.002,0,H/2,-D/2],[.002,H,D,W/2,H/2,0],[.002,H,D,-W/2,H/2,0],[W,.003,D,0,.0015,0]].forEach(([a,b,c,x,y,z])=>{const m=new THREE.Mesh(new THREE.BoxGeometry(a,b,c),gm);m.position.set(x,y,z);tankG.add(m)});const sv=new THREE.Mesh(new THREE.BoxGeometry(W-.004,.012,D-.004),new THREE.MeshStandardMaterial({color:0xfef9c3,transparent:true,opacity:.35}));sv.position.y=.009;tankG.add(sv)}
tankG.scale.setScalar(TKS);tankG.position.set(TKX,TOP,TKZ);S.add(reg(tankG,'tank'));
const lid=new THREE.Mesh(new THREE.BoxGeometry(.14,.004,.08),LIDM);lid.scale.setScalar(TKS);const LIDON=new THREE.Vector3(TKX,TOP+.172*TKS,TKZ),LIDOFF=new THREE.Vector3(TKX-.13,TOP+.003,TKZ+.06);lid.position.copy(LIDON);S.add(lid);
tag('Tank + solvent',TKX,TOP+.24,TKZ,'#fef9c3',.75);
// chromatography paper with a live chromatogram texture
const PC=document.createElement('canvas');PC.width=PW*PX;PC.height=Math.round(PH*PX);const pg=PC.getContext('2d');const ptex=new THREE.CanvasTexture(PC);ptex.colorSpace=THREE.SRGBColorSpace;ptex.anisotropy=8;
const PS={line:0,spots:0,wet:0,front:0,dev:0,circ:0,ninh:0};
const cy=d=>PC.height-(ORIG+d)*PX;// y on texture for a height above the origin line (cm)
const drawPaper=()=>{const W=PC.width,H=PC.height;pg.fillStyle='#fbfaf5';pg.fillRect(0,0,W,H);
 if(PS.wet>0){const top=H-(ORIG+PS.wet)*PX;pg.fillStyle='rgba(150,160,175,.22)';pg.fillRect(0,Math.max(0,top),W,H-top);pg.fillStyle='rgba(120,130,150,.25)';pg.fillRect(0,Math.max(0,top)-3,W,4)}
 if(PS.ninh){pg.fillStyle='rgba(250,240,200,.25)';pg.fillRect(0,0,W,H)}
 if(PS.line){pg.strokeStyle='#4b5563';pg.lineWidth=2;pg.beginPath();pg.moveTo(16,cy(0));pg.lineTo(W-16,cy(0));pg.stroke();pg.fillStyle='#4b5563';pg.font='600 22px Inter,Arial';pg.textAlign='center';LANES.forEach(([l,,x])=>pg.fillText(l,x*PX,cy(0)+34))}
 LANES.forEach(([l,,x,ds],i)=>{if(i<PS.spots&&!PS.wet){pg.fillStyle='rgba(120,110,90,.35)';pg.beginPath();pg.arc(x*PX,cy(0),7,0,7);pg.fill()}
  if(PS.dev)ds.forEach(d=>{const g=pg.createRadialGradient(x*PX,cy(d),2,x*PX,cy(d),16);g.addColorStop(0,'rgba(109,40,217,.95)');g.addColorStop(.7,'rgba(126,34,206,.6)');g.addColorStop(1,'rgba(126,34,206,0)');pg.fillStyle=g;pg.beginPath();pg.ellipse(x*PX,cy(d),17,14,0,0,7);pg.fill();
   if(PS.circ){pg.strokeStyle='#374151';pg.lineWidth=2;pg.beginPath();pg.ellipse(x*PX,cy(d),21,18,0,0,7);pg.stroke()}})});
 if(PS.front){pg.strokeStyle='#4b5563';pg.lineWidth=2;pg.setLineDash([10,6]);pg.beginPath();pg.moveTo(16,cy(FRONT));pg.lineTo(W-16,cy(FRONT));pg.stroke();pg.setLineDash([])}
 ptex.needsUpdate=true};
const paper=new THREE.Mesh(new THREE.PlaneGeometry(PW/100,PH/100),new THREE.MeshStandardMaterial({map:ptex,roughness:.95,side:THREE.DoubleSide}));paper.castShadow=true;paper.receiveShadow=true;
const PAPERHOME=new THREE.Vector3(-.019,TOP+.0008,.226);const flatPaper=p=>{paper.rotation.set(-Math.PI/2,0,0);paper.position.copy(p)};flatPaper(PAPERHOME);S.add(reg(paper,'paper'));drawPaper();
const paperTag=tag('Chromatography paper',-.019,TOP+.03,.31,'#f1f5f9',.7);
const pw=(px,py,base=PAPERHOME)=>new THREE.Vector3(base.x+(px/PC.width-.5)*PW/100,base.y+.002,base.z+(py/PC.height-.5)*PH/100);// texture px to world (paper lying flat)
// pencil, ruler, calculator
const PEN=layFlat(pencil,.09,.09,.253,-.485);reg(PEN,'pencil');const PENHOME=PEN.position.clone(),PENQ0=PEN.quaternion.clone();
// find the sharpened end (the narrower end) so the pencil can stand on its tip when writing
const {PENQUP,PENOFF}=(()=>{const pos0=PEN.position.clone(),q0=PEN.quaternion.clone();PEN.position.set(0,0,0);PEN.quaternion.identity();PEN.updateMatrixWorld(true);const pts=[],v=new THREE.Vector3();
 PEN.traverse(o=>{if(!o.isMesh)return;const p=o.geometry.attributes.position;const st=Math.max(1,Math.floor(p.count/4000));for(let i=0;i<p.count;i+=st)pts.push(v.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld).clone())});
 const bb=new THREE.Box3().setFromPoints(pts),sz=bb.getSize(new THREE.Vector3()),ax=sz.x>=sz.z?'x':'z',oth=ax==='x'?'z':'x',L=sz[ax],lo=bb.min[ax],hi=bb.max[ax],mid=(bb.min[oth]+bb.max[oth])/2,midY=(bb.min.y+bb.max.y)/2;
 const end=f=>{const sel=pts.filter(p=>f(p[ax]));const r=sel.reduce((s,p)=>s+Math.hypot(p[oth]-mid,p.y-midY),0)/Math.max(1,sel.length);return r};
 const rLo=end(c=>c<lo+L*.08),rHi=end(c=>c>hi-L*.08);const tipAtHi=rHi<rLo;
 const tip=new THREE.Vector3(),tail=new THREE.Vector3();tip[ax]=tipAtHi?hi:lo;tail[ax]=tipAtHi?lo:hi;tip[oth]=tail[oth]=mid;tip.y=tail.y=midY;
 const u=tail.clone().sub(tip).normalize(),w=new THREE.Vector3(.32,.92,.22).normalize();const q=new THREE.Quaternion().setFromUnitVectors(u,w);
 const off=tip.clone().applyQuaternion(q).negate();PEN.position.copy(pos0);PEN.quaternion.copy(q0);PEN.updateMatrixWorld(true);return {PENQUP:q,PENOFF:off}})();tag('Pencil',.1,TOP+.03,.3,'#e0f2fe',.7);
const rulerG=new THREE.Group();{const m=new THREE.Mesh(new THREE.BoxGeometry(.16,.002,.025),M(0xf8fafc,{roughness:.5}));rulerG.add(m);for(let i=0;i<=15;i++){const t=new THREE.Mesh(new THREE.BoxGeometry(.0008,.0005,i%5?.006:.011),M(0x111111));t.position.set(-.075+i*.01,.0012,-.0125+(i%5?.003:.0055));rulerG.add(t)}}rulerG.position.set(-.138,TOP+.001,.25);rulerG.rotation.y=-1.309;S.add(reg(rulerG,'ruler'));
const CALC=layFlat(calc,.165,-.33,.2,.25);reg(CALC,'calc');tag('Calculator',-.33,TOP+.03,.2,'#e0f2fe',.7);
// capillary tubes in a dish; one tube does the spotting
const capG=new THREE.Group();{const d=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.008,28,1,true),glassM());d.position.y=.004;capG.add(d);const b=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.001,28),glassM());capG.add(b);for(let i=0;i<4;i++){const t=new THREE.Mesh(new THREE.CylinderGeometry(.0009,.0009,.075,8),glassM());t.rotation.z=Math.PI/2;t.position.set(0,.002+i*.0005,-.012+i*.006);capG.add(t)}}
capG.position.set(.1,TOP,.106);S.add(reg(capG,'cap'));tag('Capillary tubes',.1,TOP+.03,.106,'#e0f2fe',.7);
const capT=new THREE.Mesh(new THREE.CylinderGeometry(.0011,.0011,.075,8),new THREE.MeshStandardMaterial({color:0xdbeafe,roughness:.05,transparent:true,opacity:.6}));capT.visible=false;S.add(capT);
// amino acid samples in the rack
const rackG=G(rackM,.21,.08,-.06);reg(rackG,'rack');const rkB=box(rackG);tag('Amino acids A B C U',.08,rkB.max.y+.04,-.06,'#ede9fe',.75);
const RACKT=LANES.map((l,i)=>new THREE.Vector3(rkB.min.x+(rkB.max.x-rkB.min.x)*(.2+i*.2),rkB.max.y-.01,(rkB.min.z+rkB.max.z)/2));
// solvent bottle, ninhydrin spray
const solv=drop.clone(true);fitMax(solv,.075);const solvG=new THREE.Group();solvG.add(solv);place(solvG,.197,TOP,.044,0);tag('Solvent',.197,TOP+.11,.044,'#fef9c3',.7);
const SPR=G(spray,.121,-.083,.014);reg(SPR,'spray');const SPRHOME=SPR.position.clone();const sprTag=tag('Ninhydrin spray',-.083,TOP+.15,.014,'#fecaca',.75);
