/* Turns raw-<realm>.json (from crawl-index.js) into compact search entries: {h,t,k,s,w} */
const fs=require('fs');const path=require('path');
const clean=s=>String(s||"").replace(/^[^\p{L}\p{N}(]+/u,"").replace(/\s*[→←]\s*$/,"").replace(/\s*\[\d+\]\s*$/,"").replace(/\s+/g," ").trim();
const GENERIC=/^(slide notes|mind notes|lab book|topic quiz|test all|random|plan|true or false|drag the key words|mark it|slide run quiz|play world quiz|debate arena|model essay \+ 20\/20 plan|practise:.*|test yourself.*|read|play|explore|enter .*|world \d|as\d|unit \d|essay hall.*|all essays.*)$/i;
const short=a=>a.find(x=>x&&x.length<70&&!/Practise this topic|Points to include|Mark scheme|Part \(|20\/20 plan$|Mixed practice/.test(x))||"";
const cut=(s,n)=>s.length>n?s.slice(0,n-1).replace(/\s\S*$/,"")+"…":s;
const EXTRA={ionforge:"molecular ions sulfate sulfite thiosulfate hydrogensulfate hydrogencarbonate carbonate nitrate nitrite phosphate chlorate hypochlorite hydroxide dichromate chromate permanganate ammonium so4 so3 s2o3 hso4 hco3 co3 no3 no2 po4 clo3 clo oh cr2o7 cro4 mno4 nh4 valency ionic charge formulae of ionic compounds",
 flame:"flame test colours lithium sodium potassium calcium barium copper",escape:"vsepr bond pairs lone pairs shapes",blitz:"bond angle 109.5 107 104.5 120 180",heist:"oxidation states half equations oil rig",
 "sim-prion":"prion bse mad cow disease cjd scrapie beta pleated sheet","game-osmosis":"water potential osmosis","sim-membrane":"diffusion osmosis active transport facilitated diffusion"};
const CH6=(()=>{try{return new Function(fs.readFileSync(path.join(__dirname,'../hall/chem-sixmark.js'),'utf8')+';return HALL_ITEMS')()}catch(e){return []}})();
const DPP=(()=>{try{return new Function(fs.readFileSync(path.join(__dirname,'../hall/psych-debates.js'),'utf8')+';return DCH_PP')()}catch(e){return []}})();
function build(realm,raw){const out=[];
 for(const r of raw){const h=r.h;const labs=r.labels.map(l=>{const [a,b]=l.split(" | ");return {a:clean(a),b:clean(b||"")}});
  const good=labs.find(l=>l.a&&!GENERIC.test(l.a))||labs[0]||{a:"",b:""};const topic=clean(short(r.ctx));const sub=(labs.find(l=>l.b)||{}).b||"";
  let t=good.a,k="Activity",s=topic,w=[...r.ctx,...r.sum,...labs.map(l=>l.a+" "+l.b)].join(" ");
  const pre=h.split(/[-\/]/)[0];
  if(realm==="quiztoplasm"){
   if(/\/(tf|drag|mark)$/.test(h))continue;
   if(h==="essays"){t="Essay Hall";k="Essays";s="All 15-mark essays and CCEA past papers";}
   else if(pre==="essay"){const pp=/^essay-as[12]-/.test(h);const q=clean(r.ctx[0]||"");t=pp?`CCEA ${h.slice(6,9).toUpperCase()} ${h.endsWith("spec")?"specimen":h.slice(-4)} Section B`:cut(q,90);k=pp?"Past paper":"Essay plan";s=pp?cut(q.replace(/\[\d+\]/g,""),90):"15 marks · plan, true or false, drag the key words";w+=" essay 15 marker section b"+(pp?" past paper exam question mark scheme":"")}
   else if(pre==="notes"){t="Slide Notes: "+topic;k="Notes";s="Key points and exam tips"}
   else if(pre==="run"){t=/w\d$/.test(h)?(h.endsWith("1")?"World 1 quiz (all AS1 topics)":"World 2 quiz (all AS2 topics)"):"Slide Run: "+topic;k="Quiz";s=sub||"Timed multiple choice"}
   else if(pre==="lab"){k="Diagram lab";s=topic||sub}
   else if(pre==="sim"){k="Lab";s=topic||sub}
   else if(pre==="game"){k="Game";s=topic||sub}
   else if(/frontier$/.test(h)){t=h.startsWith("cellular")?"World 1: The Cellular Frontier":"World 2: The Natural Frontier";k="World";s=h.startsWith("cellular")?"AS1 Molecules and Cells":"AS2 Organisms and Biodiversity"}
   else continue}
  if(/^(sixmark|chamber)/.test(h)){const pp=/\/(as[12]|pp)-/.test(h);if(/\/(tf|drag|mark)$/.test(h))continue;
   if(h==="sixmark"){t="Six-Mark Lab";k="6-markers";s="Every CCEA 6-mark (QWC) question plus practice 6-markers";w+=" six mark 6 marker qwc quality of written communication past paper"}
   else if(h==="chamber"){t="The Debate Chamber";k="Debates";s="All five debates and every WJEC debate question";w+=" debate 20 marker essay past paper section a"}
   else if(realm==="chemquest"){const it=CH6.find(x=>x.id===h.split("/")[1]);const q=it?it.parts[0].ask:clean(r.ctx[0]||"");if(it)w+=" "+it.topic+" "+it.parts[0].p.join(" ");t=pp?"6-marker: "+h.split("/")[1].toUpperCase().replace("-SPEC"," specimen").replace(/-(\d{4})/," $1")+(it?" · "+it.topic:""):cut(q,80);k=pp?"Past paper 6-marker":"Practice 6-marker";s=pp?cut(q,90):(it?it.topic:"");w+=" six mark 6 marker qwc"+(pp?" past paper":"")}
   else{const d=DPP.find(x=>"chamber/pp-"+x.id===h);const q=d?d.q:clean(r.ctx[0]||"");t=/\/pp-\d/.test(h)?"WJEC "+h.slice(-4)+" debate question":/practice/.test(h)?"Practice debate question: neuroscience":"Debate plan: "+cut(q,70);k=/\/pp-\d/.test(h)?"Past paper debate":"Debate";s=cut(q,90);w+=" debate 20 marker essay"+(pp?" past paper":"")}
   if(t){out.push({h,t,k,s:cut(s,90),w:cut((w+" "+k).toLowerCase(),900)})}continue}
  if(realm==="chemquest"){const code=(h.match(/-(\d)-(\d+)/)||[]).slice(1).join(".");
   if(pre==="dash"||pre==="fill"){const nm=pre==="dash"?"Definition Dash":"Definition Builder";const all=/-all$/.test(h);t=`${nm}: ${h.includes("as1")?"all AS1 terms":h.includes("as2")?"all AS2 terms":topic}${/-random$/.test(h)?" (random)":""}`;k="Definitions";s=code?code+" "+topic:"Mixed practice";w+=" definitions key terms"}
   else if(pre==="quiz"){t=code?"Topic quiz: "+topic:labs[0].a+(/as\d/.test(h)?": "+h.slice(-3).toUpperCase():"");k="Quiz";s=code?code+" · 6 CCEA-style questions":sub}
   else if(pre==="notes"){t="Lab Book: "+topic;k="Notes";s=(code||"")+" Key points and exam tips";w+=" notes revision"}
   else if(pre==="colour"){t=/as\d/.test(h)?"Colour Lab: "+h.slice(-3).toUpperCase()+" mixed":"Colour Lab: "+topic;k="Practical";s=sub||"Colours and observations";w+=" colour colours observations"}
   else if(pre==="prac"){k="Practical";s=topic+(sub?" · "+sub:"")}
   else if(pre==="mech"){k="Mechanism";s=topic+(sub?" · "+sub:"")}
   else if(/frontier|realm$/.test(h)){t=h.startsWith("elemental")?"AS1: The Elemental Frontier":"AS2: The Molecular Frontier";k="World";s="All AS"+(h.startsWith("elemental")?"1":"2")+" topics"}
   else if(h==="flame-test"){t="Flame Test Lab: test yourself";k="Practical";s="Qualitative tests"}
   else if(/Mark Scheme Mechanic/.test(sub)){k="Exam answer";s=topic+" · 6 marks"}
   else{k=/lab|test/i.test(t)?"Lab":"Game";s=topic&&topic!=="Practicals"?topic+(sub?" · "+sub:""):sub}}
  if(realm==="psycheverse"){
   if(pre==="notes"){t="Mind Notes: "+topic;k="Notes";s="Key points and exam tips"}
   else if(pre==="quiz"){t=/u\d$/.test(h)?`Unit ${h.slice(-1)} quiz (all topics)`:"Topic quiz: "+topic;k="Quiz";s=sub||"WJEC-style questions"}
   else if(h.startsWith("sort-deb")){t="Debate Arena: "+topic;k="Debate";s="Sort the arguments"}
   else if(pre==="essay"){t=h==="essay-condition"?"Model essay: Using conditioning techniques to control the behaviour of children":"Model essay: "+topic;k="Essay";s="20-mark debate essay and 20/20 plan";w+=" essay 20 marker debate"}
   else if(pre==="build"){const mk=(r.labels.join(" ").match(/\[(\d+)\]/)||[])[1];t=sub?cut(sub,80):good.a;k="Answer builder";s=topic+(mk?" · "+mk+" marks":"");w+=" answer builder exam question"}
   else if(pre==="facts"){k="Fact file";s=topic||"Exact details"}
   else if(h.startsWith("sort-case")){k="Case file";s=topic+(sub?" · "+sub:"")}
   else if(h.startsWith("sort-ther")){k="Therapy";s=topic+(sub?" · "+sub:"")}
   else if(pre==="sort"){k="Sort";s=topic&&topic!=="Mixed practice"?topic+(sub?" · "+sub:""):sub}
   else if(pre==="scen"){k="Scenario";s=topic||sub}
   else if(pre==="sd"){k="Maths";s="Levels of measurement, graphs and statistics";w+=" maths calculation"}
   else if(/frontier$/.test(h)){t=h.startsWith("theoretical")?"Unit 1: The Theoretical Frontier":"Unit 2: The Research Frontier";k="World";s=h.startsWith("theoretical")?"The five approaches":"Research methods"}
   else{k="Activity";s=topic||sub}}
  if(r.txt)w+=" "+r.txt;if(EXTRA[h])w+=" "+EXTRA[h];
  if(!t)continue;
  out.push({h,t,k,s:cut(s||"",90),w:cut((w+" "+k).replace(/\s+/g," ").toLowerCase(),r.txt?2600:700)})}
 const seen=new Set();return out.filter(e=>!seen.has(e.h)&&seen.add(e.h))}
for(const realm of ['quiztoplasm','chemquest','psycheverse']){const raw=JSON.parse(fs.readFileSync(path.join(__dirname,'raw-'+realm+'.json'),'utf8'));
 const idx=build(realm,raw);fs.writeFileSync(path.join(__dirname,'index-'+realm+'.json'),JSON.stringify(idx));console.log(realm,idx.length)}
