/* Builds the search index for each realm by crawling every page and reading the link labels.
   Run: node src/search/crawl-index.js  (writes src/search/index-<realm>.json) */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const ROOT=path.resolve(__dirname,'../..');const skip=/^(teachers|students|teach-new|results|set=|top$|main$)/;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:900}});await p.route('https://gc.zgo.at/**',r=>r.abort());
for(const realm of ['quiztoplasm','chemquest','psycheverse']){const seen=new Set(),queue=[''],rec={};
 while(queue.length&&seen.size<1500){const h=queue.shift();if(seen.has(h))continue;seen.add(h);
  await p.goto('file://'+ROOT+'/'+realm+'/index.html#'+h);await p.waitForTimeout(60);
  if(/^(notes|facts)-/.test(h)){const txt=await p.evaluate(()=>{const w=[...document.querySelectorAll('#noteswrap,#notes,main,section')].find(x=>x.offsetParent&&x.innerText.length>200);return w?w.innerText.replace(/\s+/g,' ').slice(0,2500):""});(rec[h]=rec[h]||{h,labels:[],ctx:[],sum:[]}).txt=txt}
  const pageTitle=await p.evaluate(()=>{const g=document.querySelector('.gamebar h2, main h2, #game-title, #sim-title');return g&&g.offsetParent?g.textContent.trim():""});
  if(h&&pageTitle){(rec[h]=rec[h]||{h,labels:[],ctx:[],sum:[]}).pt=pageTitle}
  const links=await p.$$eval('a[href^="#"]',as=>as.map(a=>{const href=a.getAttribute('href').slice(1);const clone=a.cloneNode(true);const sm=clone.querySelector('small');const sub=sm?sm.textContent.trim():"";if(sm)sm.remove();clone.querySelectorAll('.sc,.eh-st').forEach(x=>x.remove());
   const label=clone.textContent.replace(/\s+/g,' ').trim();const card=a.closest('article,.tcard,.eh-card,details,.panel,section,.debrow,li');
   let ctx="",sum="";if(card){const hd=card.querySelector('h3,h2,summary,.eh-q,b');ctx=hd?hd.textContent.replace(/\s+/g,' ').trim():"";const s=card.querySelector('.tsum,p');sum=s?s.textContent.replace(/\s+/g,' ').trim():""}
   return {href,label,sub,ctx,sum}}));
  for(const l of links){if(!l.href||skip.test(l.href))continue;const r=rec[l.href]=rec[l.href]||{h:l.href,labels:[],ctx:[],sum:[]};
   if(l.label)r.labels.push(l.label+(l.sub?" | "+l.sub:""));if(l.ctx)r.ctx.push(l.ctx);if(l.sum)r.sum.push(l.sum.slice(0,220));
   if(!seen.has(l.href))queue.push(l.href)}}
 const out=Object.values(rec).map(r=>({h:r.h,pt:r.pt||"",labels:[...new Set(r.labels)].slice(0,6),ctx:[...new Set(r.ctx)].slice(0,4),sum:[...new Set(r.sum)].slice(0,2),txt:r.txt||""}));
 fs.writeFileSync(path.join(__dirname,'raw-'+realm+'.json'),JSON.stringify(out,null,1));console.log(realm,out.length)}
await b.close()})();
