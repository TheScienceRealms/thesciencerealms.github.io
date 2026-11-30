
/* ================= ION FORGE (1.1): molecular ions, charges from the Periodic Table, formulae of ionic compounds ================= */
RL_KINDS.push("ionf");
const SUPC=c=>{const d={1:"",2:"²",3:"³"}[Math.abs(c)];return d+(c>0?"⁺":"⁻")};
/* [name, formula, charge, family, tip] */
const IONS=[["sulfate","SO₄",-2,"s","The ‘-ate’ ion: 4 oxygens."],["sulfite","SO₃",-2,"s","‘-ite’ has one fewer oxygen than ‘-ate’ (sulfate SO₄²⁻)."],
 ["thiosulfate","S₂O₃",-2,"s","‘Thio’ means a sulfur replaces an oxygen: SO₃ + S → S₂O₃²⁻."],["hydrogensulfate","HSO₄",-1,"s","Adding H⁺ to sulfate (SO₄²⁻) cuts the charge by one: HSO₄⁻."],
 ["hydrogencarbonate","HCO₃",-1,"c","Adding H⁺ to carbonate (CO₃²⁻) cuts the charge by one: HCO₃⁻."],["carbonate","CO₃",-2,"c","Carbonate is CO₃²⁻, known from GCSE."],
 ["nitrate","NO₃",-1,"n","The ‘-ate’ ion: NO₃⁻."],["nitrite","NO₂",-1,"n","‘-ite’ has one fewer oxygen than nitrate: NO₂⁻."],
 ["phosphate","PO₄",-3,"p","Phosphate is the only 3− ion on the list: PO₄³⁻."],["chlorate","ClO₃",-1,"cl","Chlorate is ClO₃⁻ (like nitrate, 3 oxygens and 1−)."],
 ["hypochlorite","ClO",-1,"cl","‘Hypo’ = fewer still: hypochlorite has just one oxygen, ClO⁻ (bleach)."],["hydroxide","OH",-1,"o","Hydroxide is OH⁻ (CCEA writes HO⁻)."],
 ["dichromate","Cr₂O₇",-2,"cr","‘Di’ = two chromium atoms: Cr₂O₇²⁻ (orange)."],["chromate","CrO₄",-2,"cr","Chromate is CrO₄²⁻ (yellow), like sulfate."],
 ["permanganate","MnO₄",-1,"cr","Permanganate is MnO₄⁻ (purple). Charge is only 1−."],["ammonium","NH₄",1,"n","Ammonium is the only positive molecular ion: NH₄⁺."]];
const ionTxt=I=>I[1]+SUPC(I[2]);
const IONEL=[["Li","lithium",1,1,"Li⁺"],["Na","sodium",1,1,"Na⁺"],["K","potassium",1,1,"K⁺"],["Mg","magnesium",2,2,"Mg²⁺"],["Ca","calcium",2,2,"Ca²⁺"],["Ba","barium",2,2,"Ba²⁺"],
 ["Al","aluminium",3,3,"Al³⁺"],["N","nitrogen",5,-3,"N³⁻ (nitride)"],["P","phosphorus",5,-3,"P³⁻ (phosphide)"],["O","oxygen",6,-2,"O²⁻ (oxide)"],["S","sulfur",6,-2,"S²⁻ (sulfide)"],
 ["F","fluorine",7,-1,"F⁻ (fluoride)"],["Cl","chlorine",7,-1,"Cl⁻ (chloride)"],["Br","bromine",7,-1,"Br⁻ (bromide)"],["I","iodine",7,-1,"I⁻ (iodide)"]];
/* compounds: [name, cation [sym, charge, poly], anion name] */
const CATS={sodium:["Na",1],potassium:["K",1],lithium:["Li",1],magnesium:["Mg",2],calcium:["Ca",2],barium:["Ba",2],aluminium:["Al",3],"iron(III)":["Fe",3],"copper(II)":["Cu",2],ammonium:["NH₄",1,1]};
const COMPS=[["sodium","thiosulfate"],["potassium","dichromate"],["potassium","permanganate"],["calcium","hydroxide"],["ammonium","sulfate"],["aluminium","sulfate"],
 ["magnesium","nitrate"],["sodium","hydrogencarbonate"],["calcium","phosphate"],["ammonium","phosphate"],["sodium","hypochlorite"],["potassium","chlorate"],["barium","sulfite"],
 ["sodium","nitrite"],["potassium","chromate"],["iron(III)","hydroxide"],["copper(II)","nitrate"],["sodium","hydrogensulfate"],["lithium","carbonate"],["ammonium","carbonate"],
 ["calcium","hydrogencarbonate"],["aluminium","hydroxide"],["magnesium","phosphate"],["barium","hydroxide"]];
const gcd=(a,b)=>b?gcd(b,a%b):a;
const part=(f,n,poly)=>n===1?f:(poly?`(${f})`:f)+String(n).split("").map(d=>"₀₁₂₃₄₅₆₇₈₉"[d]).join("");
const ionByName=n=>IONS.find(I=>I[0]===n);
function compAns(C){const [cs,cq,cp]=CATS[C[0]],A=ionByName(C[1]),aq=-A[2],g=gcd(cq,aq),nc=aq/g,na=cq/g;
 return {nc,na,f:part(cs,nc,!!cp)+part(A[1],na,true),cat:cs+SUPC(cq),an:ionTxt(A)}}
function startIonF(){const ions=shuffle(IONS);
 G={kind:"ionf",key:"ionforge",backHash:"elemental-frontier",part:-1,i:0,got:0,max:0,fb:null,
  m:ions.slice(0,10).map((I,j)=>({I,rev:j%3===2})),el:shuffle(IONEL).slice(0,5),cp:shuffle(COMPS).slice(0,6),pc:null,pa:null,nc:1,na:1};
 frame("1.1 Formulae, equations and amounts of substance","Ion Forge","elemental-frontier","AS1",`<p class="lead" style="color:#d7ecf7">Learn the 16 molecular ions that are new at AS, predict ionic charges from the Periodic Table, then forge the formulae of ionic compounds.</p><section class="panel" id="g"></section>`);ionfRender()}
function ifOpts(Q){if(Q.o)return Q.o;const I=Q.I;
 if(Q.rev){const fam=shuffle(IONS.filter(x=>x!==I&&x[3]===I[3])),rest=shuffle(IONS.filter(x=>x!==I&&x[3]!==I[3]));Q.o=shuffle([I,...[...fam,...rest].slice(0,3)]).map(x=>x[0]);Q.a=I[0];return Q.o}
 const fam=shuffle(IONS.filter(x=>x!==I&&x[3]===I[3])).map(ionTxt),wrongQ=I[1]+SUPC(I[2]===-1?-2:I[2]===1?-1:I[2]===-3?-2:-1),rest=shuffle(IONS.filter(x=>x!==I&&x[3]!==I[3])).map(ionTxt);
 Q.o=shuffle([ionTxt(I),...[...new Set([wrongQ,...fam,...rest])].filter(x=>x!==ionTxt(I)).slice(0,3)]);Q.a=ionTxt(I);return Q.o}
function ionfRender(){const g=$("#g"),st=["Learn","1. Ion Match","2. Charge Check","3. Formula Forge"];
 let h=`<div class="stages">${st.map((s,i)=>`<span class="stg ${i-1===G.part?"on":i-1<G.part?"done":""}">${s}</span>`).join("")}</div>`;
 if(G.part===-1){const grp=[["1+",IONS.filter(I=>I[2]===1)],["1−",IONS.filter(I=>I[2]===-1)],["2−",IONS.filter(I=>I[2]===-2)],["3−",IONS.filter(I=>I[2]===-3)]];
  h+=`<p class="qtext">The 16 molecular ions on the CCEA AS spec</p><div class="if-tab">${grp.map(([c,L])=>`<div class="if-col"><div class="if-ch">${c}</div>${L.map(I=>`<div class="if-ion"><b>${ionTxt(I)}</b><span>${I[0]}</span></div>`).join("")}</div>`).join("")}</div>
  <div class="if-rules"><div><b>-ate → -ite</b> one fewer O: sulfate SO₄²⁻ → sulfite SO₃²⁻; nitrate NO₃⁻ → nitrite NO₂⁻</div><div><b>hydrogen-</b> adds H⁺, so the charge goes up by one: CO₃²⁻ → HCO₃⁻; SO₄²⁻ → HSO₄⁻</div>
  <div><b>thio-</b> an S replaces an O: SO₃²⁻ + S → S₂O₃²⁻</div><div><b>hypo-</b> even fewer O: chlorate ClO₃⁻ → hypochlorite ClO⁻</div><div><b>di-</b> two Cr: chromate CrO₄²⁻ → dichromate Cr₂O₇²⁻</div><div><b>Only positive one:</b> ammonium NH₄⁺ · <b>only 3−:</b> phosphate PO₄³⁻</div></div>
  <div class="row"><button class="primary" id="nx" data-act="ifgo">Start the game →</button></div>`}
 else{h+=`<div class="hud"><span>Marks <strong>${G.got}</strong>/${G.max}</span></div>`;
 if(G.part===0){const Q=G.m[G.i],o=ifOpts(Q);
  h+=`<p class="small muted">Ion ${G.i+1}/${G.m.length}</p><p class="qtext">${Q.rev?`Which ion is <b class="if-big">${ionTxt(Q.I)}</b>?`:`What is the formula of the <b>${Q.I[0]}</b> ion?`}</p>
  <div class="opts if-opts">${o.map((x,n)=>`<button class="opt ${G.p!=null?(x===Q.a?"right":n===G.p?"wrong":""):""}" data-act="ifm" data-k="${n}" ${G.p!=null?"disabled":""}><span><b>${x}</b></span></button>`).join("")}</div>
  ${G.p!=null?`<div class="explain ${o[G.p]===Q.a?"ok":"bad"}"><span><b>${Q.I[0]} = ${ionTxt(Q.I)}</b>. ${Q.I[4]}</span></div><div class="row"><button class="primary" id="nx" data-act="ifn">Next</button></div>`:""}`}
 else if(G.part===1){const E=G.el[G.i];if(!G.o){const q=E[3],sg=Math.sign(q);G.o=shuffle([...new Set([q,-q,q+sg,q-sg,3*sg,2*sg,sg,-2*sg].filter(x=>x&&Math.abs(x)<=3))].slice(0,4))}
  h+=`<p class="small muted">Element ${G.i+1}/${G.el.length}</p><p class="qtext">${E[1][0].toUpperCase()+E[1].slice(1)} is in <b>Group ${E[2]}</b>. What ion does it form?</p>
  <div class="if-pt">${[1,2,3,4,5,6,7,0].map(gr=>`<span class="${gr===E[2]?"on":""}">${gr===0?"0":gr}</span>`).join("")}</div>
  <div class="opts if-opts">${G.o.map((c,n)=>`<button class="opt ${G.p!=null?(c===E[3]?"right":n===G.p?"wrong":""):""}" data-act="ife" data-k="${n}" ${G.p!=null?"disabled":""}><span><b>${E[0]}${SUPC(c)}</b></span></button>`).join("")}</div>
  ${G.p!=null?`<div class="explain ${G.o[G.p]===E[3]?"ok":"bad"}"><span><b>${E[4]}</b>. ${E[2]<=3?`Group ${E[2]} metals lose ${E[2]} electron${E[2]>1?"s":""}, giving a ${E[2]}+ ion.`:`Group ${E[2]} non-metals gain ${8-E[2]} electron${8-E[2]>1?"s":""}, giving a ${8-E[2]}− ion.`}</span></div><div class="row"><button class="primary" id="nx" data-act="ifn">Next</button></div>`:""}`}
 else{const C=G.cp[G.i],A=compAns(C);
  if(!G.co){const ca=CATS[C[0]];const cOpts=[A.cat,ca[0]+SUPC(ca[1]===1?2:ca[1]===2?1:2),ca[0]+SUPC(ca[1]===3?2:3)];const I=ionByName(C[1]);
   const aOpts=[A.an,...shuffle(IONS.filter(x=>x!==I&&x[3]===I[3]&&x[2]<0)).map(ionTxt),I[1]+SUPC(I[2]===-1?-2:-1),...shuffle(IONS.filter(x=>x!==I&&x[2]<0)).map(ionTxt)];G.co=shuffle([...new Set(cOpts)]).slice(0,3);if(!G.co.includes(A.cat))G.co[0]=A.cat;G.ao=shuffle([...new Set(aOpts)].slice(0,3));if(!G.ao.includes(A.an))G.ao[0]=A.an}
  const cq=G.pc!=null?+(G.co[G.pc].match(/([²³]?)⁺/)[1]==="²"?2:G.co[G.pc].match(/([²³]?)⁺/)[1]==="³"?3:1):0;
  const aqm=G.pa!=null?G.ao[G.pa].match(/([²³]?)⁻/):null,aq=aqm?(aqm[1]==="²"?2:aqm[1]==="³"?3:1):0;
  const pos=cq*G.nc,neg=aq*G.na,both=G.pc!=null&&G.pa!=null;
  h+=`<p class="small muted">Compound ${G.i+1}/${G.cp.length}</p><p class="qtext">Forge <b>${C[0]} ${C[1]}</b></p>
  <div class="if-forge"><div><p class="if-lab">1. Pick the positive ion</p><div class="row">${G.co.map((x,n)=>`<button class="mbtn if-pick ${G.pc===n?"on":""}" data-act="ifpc" data-k="${n}" ${G.fb?"disabled":""}>${x}</button>`).join("")}</div></div>
  <div><p class="if-lab">2. Pick the negative ion</p><div class="row">${G.ao.map((x,n)=>`<button class="mbtn if-pick ${G.pa===n?"on":""}" data-act="ifpa" data-k="${n}" ${G.fb?"disabled":""}>${x}</button>`).join("")}</div></div>
  <div><p class="if-lab">3. How many of each, so the charges cancel?</p><div class="if-cnt"><span class="cstep"><button class="sbtn" data-act="ifc" data-k="c:-1" ${G.fb?"disabled":""}>−</button><b>${G.nc}</b><button class="sbtn" data-act="ifc" data-k="c:1" ${G.fb?"disabled":""}>+</button></span><span class="csp">${G.pc!=null?G.co[G.pc]:"?"}</span>
   <span class="cstep"><button class="sbtn" data-act="ifc" data-k="a:-1" ${G.fb?"disabled":""}>−</button><b>${G.na}</b><button class="sbtn" data-act="ifc" data-k="a:1" ${G.fb?"disabled":""}>+</button></span><span class="csp">${G.pa!=null?G.ao[G.pa]:"?"}</span></div>
   ${both?`<div class="if-bal ${pos===neg?"ok":""}"><div><b>+${pos}</b>${"<i class=\"p\">+</i>".repeat(pos)}</div><div><b>−${neg}</b>${"<i class=\"n\">−</i>".repeat(neg)}</div><em>${pos===neg?"Charges balance ✓ total charge = 0":pos>neg?"Too much positive charge":"Too much negative charge"}</em></div>`:""}</div></div>
  ${G.fb?`<div class="explain ${G.fb.ok?"ok":"bad"}"><span><b>${C[0]} ${C[1]} = ${A.f}</b>. ${A.nc} × ${A.cat} gives +${A.nc*CATS[C[0]][1]} and ${A.na} × ${A.an} gives −${A.na*-ionByName(C[1])[2]}, so the charges cancel. ${/\(/.test(A.f)?"Use brackets when there is more than one of a molecular ion.":""}</span></div><div class="row"><button class="primary" id="nx" data-act="ifn">${G.i<G.cp.length-1?"Next":"See results"}</button></div>`:`<div class="row"><button class="primary" data-act="iff" ${both?"":"disabled"}>Forge it</button></div>`}`}}
 g.innerHTML=h;const n=$("#nx");if(n)n.focus()}
function ionfAct(a,k){
 if(a==="ifgo"){G.part=0;G.i=0}
 if(a==="ifm"&&G.p==null){const Q=G.m[G.i];G.p=+k;G.max++;if(Q.o[G.p]===Q.a)G.got++}
 if(a==="ife"&&G.p==null){G.p=+k;G.max++;if(G.o[G.p]===G.el[G.i][3])G.got++}
 if(a==="ifpc"&&!G.fb)G.pc=+k;
 if(a==="ifpa"&&!G.fb)G.pa=+k;
 if(a==="ifc"&&!G.fb){const [w,d]=k.split(":");if(w==="c")G.nc=Math.max(1,Math.min(4,G.nc+ +d));else G.na=Math.max(1,Math.min(4,G.na+ +d))}
 if(a==="iff"&&!G.fb){const C=G.cp[G.i],A=compAns(C);G.max+=2;const ions=G.co[G.pc]===A.cat&&G.ao[G.pa]===A.an,cnt=G.nc===A.nc&&G.na===A.na;G.got+=(ions?1:0)+(ions&&cnt?1:0);G.fb={ok:ions&&cnt}}
 if(a==="ifn"){G.p=null;G.o=null;G.fb=null;G.i++;G.co=null;G.ao=null;G.pc=null;G.pa=null;G.nc=1;G.na=1;
  const len=[G.m,G.el,G.cp][G.part].length;if(G.i>=len){G.part++;G.i=0;if(G.part>2)return $("#g").innerHTML=results(G.key,G.got,G.max,`<p class="muted">Remember: -ite has one fewer oxygen than -ate, hydrogen- lowers the charge by one, and use brackets for more than one molecular ion.</p>`)}}
 ionfRender()}
const _ra3=realmActs;realmActs=function(code){let s=_ra3(code);if(code==="1.1")s+=`<a class="act" href="#ionforge"><span>Ion Forge<small>16 molecular ions · charges · build formulae</small></span><span class="sc">${bestTxt("ionforge")||"Play"}</span></a>`;return s};
const _rr3=realmRoute;realmRoute=function(h,show){if(_rr3(h,show))return true;if(h==="ionforge"){show(false);startIonF();return true}return false};
const _rac3=realmAct;realmAct=function(a,k,t){if(G.kind==="ionf")return ionfAct(a,k);return _rac3(a,k,t)};
