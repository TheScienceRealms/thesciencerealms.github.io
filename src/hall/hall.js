
/* ================= HALL: exam-answer collection with plan, true/false, drag the key words, mark it =================
   Needs HALL_CFG and HALL_ITEMS, plus the realm's frame() and $ helpers. */
const Hall=(()=>{
const C=HALL_CFG,K=C.key,IT={};HALL_ITEMS.forEach(e=>IT[e.id]=e);
const E=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const LS={get(k){try{return +localStorage.getItem(k)||0}catch(e){return 0}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const url=(id,m)=>`#${K}${id?"/"+id:""}${m?"/"+m:""}`;
const MODES=e=>[["","📋 Plan"],["tf","✔✘ True or false"],["drag","🧩 Drag the key words"],["mark","🖊 Mark it"]];
const bk=(id,m)=>`hl-${K}-${id}-${m}`;
const stars=p=>p?`<span class="hl-st">${p>=100?"★★★":p>=67?"★★☆":p>=34?"★☆☆":"☆☆☆"}</span>`:"";
const pts=e=>e.parts.flatMap(p=>p.p);
const total=e=>e.parts.reduce((a,p)=>a+p.m,0);
const markFor=(part,n)=>{if(part.t){const r=part.t.find(([min])=>n>=min);return r?r[1]:0}const b=part.b.find(([min])=>n>=min);return b?Math.min(b[2],b[1]+(n-b[0])):0};
const bandTxt=part=>part.t?`Estimated from the number of creditworthy points (${part.t[0][0]}+ points = ${part.t[0][1]} marks).`:`Band A [${part.b[0][1]}–${part.b[0][2]}] needs ${part.b[0][0]}+ points · Band B [${part.b[1][1]}–${part.b[1][2]}] needs ${part.b[1][0]}+ · Band C [${part.b[2][1]}–${part.b[2][2]}] needs ${part.b[2][0]}+.`;
const qHTML=e=>e.q?`<p class="hl-q">${E(e.q)} <span class="hl-m">[${total(e)}]</span></p>`:e.parts.map(x=>`<p class="hl-q">${x.lab?`<b>${E(x.lab)}</b> `:""}${E(x.ask)} <span class="hl-m">[${x.m}]</span></p>`).join("");
const btns=e=>`<div class="hl-btns">${MODES(e).map(([m,l])=>`<a class="hl-b ${m?"":"p"}" href="${url(e.id,m)}">${l}${m?stars(LS.get(bk(e.id,m))):""}</a>`).join("")}</div>`;
const card=e=>`<article class="hl-card"><div class="hl-top"><span class="hl-tag">${E(e.kind==="pp"?`${e.unit} · ${e.ser}`:e.tag||"Practice")}</span><span class="hl-mk">${total(e)} marks</span></div>${qHTML(e)}<p class="hl-sm">${E(e.topic||"")}</p>${btns(e)}</article>`;
function hall(){
 const pp=HALL_ITEMS.filter(e=>e.kind==="pp"),pl=HALL_ITEMS.filter(e=>e.kind!=="pp");
 const units=[...new Set(pp.map(e=>e.unit))];
 frame(C.kicker,C.name,C.back,C.backLabel,`<section class="panel hl-intro"><p>${C.lead}</p><p>Every question has four ways to learn it: read the <b>plan</b>, play <b>true or false</b>, <b>drag the key words</b> into the points, and <b>Mark it</b>: build an answer and see the mark an examiner would give.</p></section>
 ${C.groups?C.groups():`<section class="panel"><h3 class="hl-h">${E(C.ppTitle)}</h3><p class="hl-note">${E(C.ppNote)}</p>${units.map(u=>`<h4 class="hl-u">${E(C.units&&C.units[u]||u)}</h4><div class="hl-grid">${pp.filter(e=>e.unit===u).map(card).join("")}</div>`).join("")}</section>
 <section class="panel"><h3 class="hl-h">${E(C.planTitle)}</h3><div class="hl-grid">${pl.map(card).join("")}</div></section>`}`)}
let G=null;
function page(id,m){const e=IT[id];
 frame(e.kind==="pp"?`${C.kick2||""}${e.unit} · ${e.ser}`:`${C.name} · ${e.tag||"practice"}`,e.topic||C.name,K,C.name,`<section class="panel hl-qbox">${qHTML(e)}${e.links?`<div class="row">${e.links.map(([h,l])=>`<a class="mbtn" href="${h}">${E(l)}</a>`).join("")}</div>`:""}</section>
 <nav class="hl-tabs" aria-label="Modes">${MODES(e).map(([k,l])=>`<a class="hl-tab ${k===m?"on":""}" href="${url(id,k)}" ${k===m?'aria-current="page"':""}>${l}</a>`).join("")}</nav><section class="panel" id="hl-body"></section>`);
 G={e,m};({"":plan,tf:tfStart,drag:dgStart,mark:mkStart})[m]()}
const body=()=>document.getElementById("hl-body");
function plan(){const {e}=G;
 body().innerHTML=e.parts.map(x=>`<h3 class="hl-ph">${e.parts.length>1?`${E(x.lab)} · ${E(x.ask)} · ${x.m} marks`:e.kind==="pp"?"Mark scheme points (reworded)":"Points to include"}</h3><p class="hl-sm">${bandTxt(x)}</p><ol class="hl-pts">${x.p.map(p=>`<li>${E(p)}</li>`).join("")}</ol>`).join("")+
 (e.f.length?`<h3 class="hl-ph">The examiner says no to…</h3><ul class="hl-no">${e.f.map(([a,b])=>`<li><s>${E(a)}</s><span>${E(b)}</span></li>`).join("")}</ul>`:"")+
 `<div class="row hl-go">${MODES(e).slice(1).map(([k,l])=>`<a class="primary" href="${url(e.id,k)}">${l} →</a>`).join("")}</div>`}
function tfStart(){const {e}=G;G.tf={deck:shuf([...shuf(pts(e)).slice(0,6).map(s=>({s,ok:true})),...shuf(e.f).slice(0,4).map(([s,fix])=>({s,ok:false,fix}))]),i:0,got:0,ans:null};tfDraw()}
function tfDraw(){const S=G.tf,n=S.deck.length;if(S.i>=n)return done("tf",S.got,n);const c=S.deck[S.i],a=S.ans;
 body().innerHTML=`<div class="hl-hud"><span>Statement ${S.i+1}/${n}</span><span>Score ${S.got}</span></div><div class="hl-prog"><i style="width:${S.i/n*100}%"></i></div>
 <p class="hl-stmt">${E(c.s)}</p><p class="hl-sm" style="text-align:center">Would this statement get credit in the mark scheme?</p>
 <div class="row hl-tfb"><button class="hl-tf ${a!==null?(c.ok?"right":a===true?"wrong":""):""}" data-hl="tf" data-k="1" ${a!==null?"disabled":""}>✔ True</button><button class="hl-tf ${a!==null?(!c.ok?"right":a===false?"wrong":""):""}" data-hl="tf" data-k="0" ${a!==null?"disabled":""}>✘ False</button></div>
 ${a!==null?`<div class="explain ${a===c.ok?"ok":"bad"}"><span><b>${a===c.ok?"Correct!":"Not quite."}</b> ${c.ok?"This is a creditworthy point.":`<b>Examiner’s fix:</b> ${E(c.fix)}`}</span></div><div class="row"><button class="primary" id="nx" data-hl="tfn">${S.i+1<n?"Next →":"See results"}</button></div>`:""}`;const nx=document.getElementById("nx");if(nx)nx.focus()}
function dgStart(){const {e}=G,used=new Set(),items=[];
 for(const p of shuf(pts(e))){if(items.length>=6)break;for(const k of e.k){const kl=k.toLowerCase();if(used.has(kl))continue;const i=p.toLowerCase().indexOf(kl);if(i>=0){used.add(kl);items.push({pre:p.slice(0,i),w:p.slice(i,i+k.length),post:p.slice(i+k.length),put:null});break}}}
 G.dg={items,bank:shuf(items.map((x,i)=>i)),sel:null,checked:false};dgDraw()}
function dgDraw(){const S=G.dg,placed=new Set(S.items.map(x=>x.put).filter(x=>x!==null));
 body().innerHTML=`<p class="hl-sm">Drag each key word into its gap. You can also tap a word, then tap a gap.</p>
 <div class="hl-bank">${S.bank.map(i=>placed.has(i)?"":`<button class="hl-chip ${S.sel===i?"sel":""}" data-hl="chip" data-k="${i}" aria-pressed="${S.sel===i}">${E(S.items[i].w)}</button>`).join("")||`<span class="hl-sm">All words placed.</span>`}</div>
 <ol class="hl-gaps">${S.items.map((x,g)=>{const st=S.checked?(x.put!==null&&S.items[x.put].w.toLowerCase()===x.w.toLowerCase()?"ok":"bad"):"";return `<li>${E(x.pre)}<button class="hl-gap ${x.put!==null?"full":""} ${st}" data-hl="gap" data-k="${g}" aria-label="Gap ${g+1}">${x.put!==null?E(S.items[x.put].w):"&nbsp;"}</button>${E(x.post)}${S.checked&&st==="bad"?` <em class="hl-fix">→ ${E(x.w)}</em>`:""}</li>`}).join("")}</ol>
 <div class="row">${S.checked?`<button class="primary" data-hl="dgdone">See results</button>`:`<button class="primary" data-hl="dgcheck" ${placed.size<S.items.length?"disabled":""}>Check my answers</button><button class="mbtn" data-hl="dgclear">Clear</button>`}</div>`;wire()}
function put(c,g){const S=G.dg;if(S.checked)return;S.items.forEach(x=>{if(x.put===c)x.put=null});S.items[g].put=c;S.sel=null;dgDraw()}
function wire(){const B=body();B.querySelectorAll(".hl-chip,.hl-gap.full").forEach(el=>el.addEventListener("pointerdown",ev=>{if(G.dg.checked)return;const chip=el.classList.contains("hl-chip")?+el.dataset.k:G.dg.items[+el.dataset.k].put;let gh=null,sx=ev.clientX,sy=ev.clientY;
 const mv=v=>{if(!gh&&Math.hypot(v.clientX-sx,v.clientY-sy)<6)return;if(!gh){gh=document.createElement("div");gh.className="hl-ghost";gh.textContent=G.dg.items[chip].w;document.body.appendChild(gh)}v.preventDefault();gh.style.left=v.clientX+"px";gh.style.top=v.clientY+"px";B.querySelectorAll(".hl-gap").forEach(x=>x.classList.remove("over"));const t=document.elementFromPoint(v.clientX,v.clientY),g=t&&t.closest&&t.closest(".hl-gap");if(g)g.classList.add("over")};
 const up=v=>{document.removeEventListener("pointermove",mv);document.removeEventListener("pointerup",up);if(gh){gh.remove();const t=document.elementFromPoint(v.clientX,v.clientY),g=t&&t.closest&&t.closest(".hl-gap");G.dg.jd=true;setTimeout(()=>{if(G&&G.dg)G.dg.jd=false},0);if(g)put(chip,+g.dataset.k);else if(el.classList.contains("hl-gap")){G.dg.items[+el.dataset.k].put=null;dgDraw()}}};
 document.addEventListener("pointermove",mv,{passive:false});document.addEventListener("pointerup",up)}))}
function mkStart(){const {e}=G,F=shuf(e.f);G.mk={parts:e.parts.map((x,pi)=>({rows:shuf([...shuf(x.p).slice(0,x.t?Math.min(x.p.length,12):x.p.length).map(s=>({s,ok:true})),...F.filter((_,i)=>i%e.parts.length===pi).map(([s,fix])=>({s,ok:false,fix}))]),pick:new Set()})),done:false};mkDraw()}
function mkDraw(){const {e}=G,S=G.mk,T=total(e);
 const res=S.done?S.parts.map((P,pi)=>{const g=[...P.pick].filter(i=>P.rows[i].ok).length,b=[...P.pick].filter(i=>!P.rows[i].ok).length,n=Math.max(0,g-b);return {g,b,n,mark:markFor(e.parts[pi],n),of:e.parts[pi].m}}):null;
 const tot=res?res.reduce((a,r)=>a+r.mark,0):0;
 body().innerHTML=`<p class="hl-sm"><b>How to play:</b> you are writing this answer. Tick every statement you would put in it. Leave out anything wrong or too vague, then hand it to the examiner. <i>${E(C.markRule)}</i></p>
 ${res?`<div class="hl-score"><div><span class="big">${tot}/${T}</span><span class="hl-sm">estimated mark</span></div><p>${tot>=T*.8?"Top band! Brilliant answer.":tot>=T*.5?"Good, but add more specific points for the top band.":"Read the plan, then try again."}</p></div>`:""}
 ${e.parts.map((x,pi)=>{const P=S.parts[pi],r=res&&res[pi];return `${e.parts.length>1?`<h3 class="hl-ph">${E(x.lab)} · ${E(x.ask)} · ${x.m} marks</h3>`:""}
  ${r?`<p class="hl-sm"><b>${r.g}</b> correct${r.b?`, <b>${r.b}</b> wrong or vague (cancelled)`:""} → <b>${r.n}</b> creditworthy → <b>${r.mark}/${r.of}</b>. ${bandTxt(x)}</p>`:""}
  <div class="hl-list">${P.rows.map((w,i)=>{const on=P.pick.has(i),cl=S.done?(w.ok&&on?"ok":!w.ok&&on?"bad":w.ok?"miss":"skip"):"";return `<button class="hl-row ${on?"on":""} ${cl}" data-hl="pick" data-p="${pi}" data-k="${i}" aria-pressed="${on}" ${S.done?"disabled":""}><span class="hl-cb">${on?"✓":""}</span><span>${E(w.s)}${S.done?`<small>${w.ok?(on?"✓ Credited":"Missed: this point scores"):(on?"✘ "+E(w.fix):"✓ Good call leaving this out")}</small>`:""}</span></button>`}).join("")}</div>`}).join("")}
 <div class="row">${S.done?`<button class="primary" data-hl="mkagain">Try again</button><a class="mbtn" href="${url(e.id,"")}">Read the plan</a>`:`<button class="primary" data-hl="mksub">Hand it to the examiner →</button>`}</div>`;
 if(S.done){const p=Math.round(tot/T*100),k=bk(e.id,"mark");if(p>LS.get(k))LS.set(k,p)}}
function done(m,got,max){const {e}=G,p=max?Math.round(got/max*100):0,k=bk(e.id,m),prev=LS.get(k);if(p>prev)LS.set(k,p);
 body().innerHTML=`<div class="hl-score"><div><span class="big">${got}/${max}</span><span class="hl-sm">${p}%${p>prev&&prev?" · new best!":""}</span></div><p>${p>=90?"Brilliant: you know this answer.":p>=60?"Good. Play again for new statements.":"Read the plan, then try again."}</p></div>
 <div class="row"><button class="primary" data-hl="again">Play again</button>${MODES(e).filter(([x])=>x!==m).map(([x,l])=>`<a class="mbtn" href="${url(e.id,x)}">${l}</a>`).join("")}</div>`}
document.addEventListener("click",ev=>{const b=ev.target.closest("[data-hl]");if(!b||!G)return;const a=b.dataset.hl,k=+b.dataset.k;
 if(a==="tf"){const S=G.tf;if(S.ans!==null)return;S.ans=k===1;if(S.ans===S.deck[S.i].ok)S.got++;tfDraw()}
 if(a==="tfn"){G.tf.i++;G.tf.ans=null;tfDraw()}
 if(a==="again")({tf:tfStart,drag:dgStart})[G.m]();
 if(a==="chip"){if(G.dg.jd)return;G.dg.sel=G.dg.sel===k?null:k;dgDraw()}
 if(a==="gap"){if(G.dg.jd)return;const S=G.dg;if(S.checked)return;if(S.sel!==null)put(S.sel,k);else if(S.items[k].put!==null){S.items[k].put=null;dgDraw()}}
 if(a==="dgclear"){G.dg.items.forEach(x=>x.put=null);G.dg.sel=null;dgDraw()}
 if(a==="dgcheck"){G.dg.checked=true;dgDraw()}
 if(a==="dgdone"){const S=G.dg;done("drag",S.items.filter(x=>x.put!==null&&S.items[x.put].w.toLowerCase()===x.w.toLowerCase()).length,S.items.length)}
 if(a==="pick"){const P=G.mk.parts[+b.dataset.p];P.pick.has(k)?P.pick.delete(k):P.pick.add(k);mkDraw()}
 if(a==="mksub"){G.mk.done=true;mkDraw();window.scrollTo({top:0,behavior:"smooth"})}
 if(a==="mkagain")mkStart()});
const RX=new RegExp("^"+K+"(?:/([\\w-]+)(?:/(tf|drag|mark))?)?$");
function ok(h){const m=h.match(RX);return !!m&&(!m[1]||!!IT[m[1]])}
function route(h){G=null;const m=h.match(RX);if(!m[1])return hall();page(m[1],m[2]||"")}
return {ok,route,card,url,items:HALL_ITEMS,_markFor:markFor};
})();
