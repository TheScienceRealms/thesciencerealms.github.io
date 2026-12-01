
/* Debate Chamber items, built from DEBATES + PLANS + DCH */
const DCH_TAB=[[8,10],[7,9],[6,8],[5,7],[4,5],[3,4],[2,3],[1,1]];
const HALL_ITEMS=[];
DEBATES.forEach(d=>{const P=PLANS[d.id],X=DCH[d.id];if(!P||!X)return;
 const a1=[...P.intro.filter(x=>x.length>14),...P.args.flatMap(a=>a.points),...X.x1],a3=[...P.args.flatMap(a=>a.eval),...P.killer,...X.x3];
 const parts=[{lab:"AO1",m:10,ask:"Knowledge: research, theories and evidence",p:a1,t:DCH_TAB},{lab:"AO3",m:10,ask:"Evaluation: both sides, implications and a conclusion",p:a3,t:DCH_TAB}];
 const all=[...a1,...a3].join(" ").toLowerCase(),k=X.k.filter(w=>all.includes(w.toLowerCase()));
 const links=[[`#sort-deb-${d.id}`,"Debate Arena: sort the arguments"],[`#essay-${d.id}`,"Model essay + 20/20 plan"]];
 HALL_ITEMS.push({id:d.id,kind:"plan",tag:"20/20 plan",topic:d.title,q:"Debate: "+d.title,parts,f:X.f,k,links,deb:d.id});
 DCH_PP.filter(q=>q.deb===d.id).forEach(q=>HALL_ITEMS.push({id:"pp-"+q.id,kind:q.id.startsWith("practice")?"practice":"pp",tag:q.ser,unit:"WJEC Unit 2",ser:q.ser,topic:d.title,q:q.q,parts,f:X.f,k,links,deb:d.id}))});
const HALL_CFG={key:"chamber",name:"The Debate Chamber",kicker:"WJEC AS Psychology · Unit 2 Section A",back:"",backLabel:"The Psycheverse",kick2:"",
 lead:"Section A of Unit 2 is one <b>20-mark contemporary debate</b>: <b>10 marks AO1</b> for accurate research and theories with range and depth, and <b>10 marks AO3</b> for a balanced discussion of both sides, implications (ethical, social, economic, cultural) and a reasoned conclusion.",
 markRule:"Game rule: each wrong statement you tick cancels one correct point. AO1 and AO3 marks are estimated from how many creditworthy points you include.",
 groups:()=>DEBATES.map(d=>{const L=HALL_ITEMS.filter(e=>e.deb===d.id);if(!L.length)return "";return `<section class="panel"><div class="hl-dh"><h3 class="hl-h">${esc(d.title)}</h3><div class="row"><a class="mbtn" href="#sort-deb-${d.id}">Debate Arena</a><a class="mbtn" href="#essay-${d.id}">Model essay</a></div></div>
  <p class="hl-note">${L.filter(e=>e.kind==="pp").length?`WJEC has set this debate in ${L.filter(e=>e.kind==="pp").map(e=>e.ser.replace("Summer ","")).join(", ")}. Questions reworded in our own words.`:"Not yet set by WJEC: practise it anyway, it could come up."}</p>
  <div class="hl-grid">${L.map(Hall.card).join("")}</div></section>`}).join("")};
