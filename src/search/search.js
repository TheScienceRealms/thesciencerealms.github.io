
/* ================= SITE SEARCH (index built by src/search/build-index.js) ================= */
(function(){
const C=window.SX_CFG,IDX=C.idx;if(!IDX)return;
const SUB={"₀":"0","₁":"1","₂":"2","₃":"3","₄":"4","₅":"5","₆":"6","₇":"7","₈":"8","₉":"9","⁰":"0","¹":"1","²":"2","³":"3","⁴":"4","⁵":"5","⁶":"6","⁷":"7","⁸":"8","⁹":"9","⁺":"+","⁻":"-","–":"-","—":"-","’":"'"};
const norm=s=>String(s).replace(/[₀-₉⁰¹²³⁴-⁹⁺⁻–—’]/g,c=>SUB[c]||c).normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase();
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const ALIAS={pp:"past paper",pastpaper:"past paper","15marker":"15 marker",sd:"standard deviation",cbt:"cognitive behavioural therapy",ewt:"eye-witness testimony",ions:"ion",shapes:"shape",notes:"notes"};
IDX.forEach(e=>{e._t=norm(e.t);e._k=norm(e.k);e._s=norm(e.s);e._w=norm(e.w)});
function find(q){let qs=norm(q).replace(/\s+/g," ").trim();if(!qs)return [];
 Object.entries(ALIAS).forEach(([a,b])=>{qs=qs.replace(new RegExp("\\b"+a+"\\b","g"),b)});
 const toks=qs.split(" ").filter(Boolean).map(t=>t.length>3?t.replace(/(es|s)$/,""):t);
 const out=[];for(const e of IDX){let sc=0,okAll=true;
  for(const t of toks){const inT=e._t.includes(t),inK=e._k.includes(t),inS=e._s.includes(t),inW=e._w.includes(t);
   if(!(inT||inK||inS||inW)){okAll=false;break}
   sc+=(inT?6:0)+(inK?4:0)+(inS?2:0)+(inW?1:0)+(new RegExp("(^|[^a-z0-9])"+t.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")).test(e._t)?3:0)}
  if(okAll)out.push([sc+(e.k==="World"?-2:0),e])}
 return out.sort((a,b)=>b[0]-a[0]||a[1].t.length-b[1].t.length).slice(0,8).map(x=>x[1])}
function hi(text,q){let h=esc(text);const toks=norm(q).split(/\s+/).filter(t=>t.length>1);
 const n=norm(text);const marks=[];toks.forEach(t=>{let u=t,i=n.indexOf(u);if(i<0&&t.length>3){u=t.replace(/(es|s)$/,"");i=n.indexOf(u)}if(i>=0){let e=i+u.length;while(e<n.length&&/[a-z0-9]/.test(n[e])&&e-i<u.length+3)e++;marks.push([i,e])}});
 if(!marks.length||n.length!==text.length)return h;marks.sort((a,b)=>b[0]-a[0]);let s=text;
 for(const [a,b] of marks)s=s.slice(0,a)+"\u0001"+s.slice(a,b)+"\u0002"+s.slice(b);return esc(s).replace(/\u0001/g,"<mark>").replace(/\u0002/g,"</mark>")}
const wrap=document.createElement("section");wrap.className="sx-wrap";wrap.id="search";wrap.setAttribute("aria-label","Search");
wrap.innerHTML=`<label class="sx-box"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><span class="sx-vh">Search ${esc(C.name)}</span>
 <input id="sx-in" type="search" autocomplete="off" spellcheck="false" placeholder="${esc(C.ph)}" role="combobox" aria-expanded="false" aria-controls="sx-list" aria-autocomplete="list"><kbd aria-hidden="true">/</kbd></label>
 <div class="sx-res" id="sx-res" hidden><ul id="sx-list" role="listbox"></ul><div class="sx-foot" id="sx-foot"></div></div>`;
const target=document.querySelector(C.after);if(!target)return;target.insertAdjacentElement("afterend",wrap);
const inp=wrap.querySelector("#sx-in"),res=wrap.querySelector("#sx-res"),list=wrap.querySelector("#sx-list"),foot=wrap.querySelector("#sx-foot");let cur=[],sel=0;
function draw(){const q=inp.value;cur=find(q);sel=0;
 if(!q.trim()){res.hidden=true;inp.setAttribute("aria-expanded","false");return}
 res.hidden=false;inp.setAttribute("aria-expanded","true");
 list.innerHTML=cur.length?cur.map((e,i)=>`<li role="option" id="sx-o${i}" aria-selected="${i===sel}" class="sx-row ${i===sel?"on":""}" data-h="${esc(e.h)}"><span class="sx-t"><b>${hi(e.t,q)}</b><small>${esc(e.s)}</small></span><span class="sx-k">${esc(e.k)}</span></li>`).join(""):`<li class="sx-none">No matches for “${esc(q)}”. Try a topic, like ${esc(C.eg)}.</li>`;
 foot.textContent=cur.length?`${cur.length} result${cur.length>1?"s":""} · ↑↓ to move · Enter to open`:"";
 if(cur.length)inp.setAttribute("aria-activedescendant","sx-o0");else inp.removeAttribute("aria-activedescendant")}
function mark(){list.querySelectorAll(".sx-row").forEach((r,i)=>{r.classList.toggle("on",i===sel);r.setAttribute("aria-selected",i===sel)});inp.setAttribute("aria-activedescendant","sx-o"+sel);const r=list.children[sel];if(r&&r.scrollIntoView)r.scrollIntoView({block:"nearest"})}
function go(h){inp.value="";draw();if(h.indexOf("/")>=0)location.href=h;else location.hash=h}
inp.addEventListener("input",draw);
inp.addEventListener("keydown",e=>{if(e.key==="ArrowDown"&&cur.length){e.preventDefault();sel=(sel+1)%cur.length;mark()}
 else if(e.key==="ArrowUp"&&cur.length){e.preventDefault();sel=(sel-1+cur.length)%cur.length;mark()}
 else if(e.key==="Enter"&&cur[sel]){e.preventDefault();go(cur[sel].h)}
 else if(e.key==="Escape"){inp.value="";draw()}});
list.addEventListener("click",e=>{const r=e.target.closest(".sx-row");if(r)go(r.dataset.h)});
document.addEventListener("keydown",e=>{if(e.key==="/"&&!/^(input|textarea|select)$/i.test((e.target.tagName||""))&&!e.target.isContentEditable){const hub=document.getElementById(C.hub);if(hub&&!hub.hidden){e.preventDefault();inp.focus();wrap.scrollIntoView({block:"center",behavior:"smooth"})}}});
/* floating magnifying glass: jumps down to the search bar */
const fab=document.createElement("button");fab.className="sx-fab";fab.type="button";fab.setAttribute("aria-label","Search "+C.name);
fab.innerHTML=`<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>`;
document.body.appendChild(fab);
fab.addEventListener("click",()=>{wrap.scrollIntoView({block:"center",behavior:"smooth"});setTimeout(()=>inp.focus({preventScroll:true}),350)});
let vis=false;const upd=()=>{const hub=document.getElementById(C.hub);const r=wrap.getBoundingClientRect();fab.classList.toggle("show",!!hub&&!hub.hidden&&!vis&&r.top>innerHeight)};
if("IntersectionObserver" in window)new IntersectionObserver(es=>{vis=es[0].isIntersecting;upd()}).observe(wrap);
addEventListener("scroll",upd,{passive:true});addEventListener("hashchange",()=>setTimeout(upd,50));setTimeout(upd,300);
window.SX={find};
})();
