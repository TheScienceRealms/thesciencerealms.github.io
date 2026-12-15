const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8862','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-heart'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lab-food-shots/';
const p=await b.newPage({viewport:{width:1280,height:760}});const errs=[];p.on('pageerror',x=>errs.push(x.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,150))});
await p.goto('http://127.0.0.1:8862/');await p.waitForFunction(()=>window.READY,null,{timeout:240000});
const W=async()=>{await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:60000});await p.waitForTimeout(400)};
for(const a of ['coat','gloves','goggles']){await p.click(`[data-a=${a}]`);await W()}await p.waitForTimeout(900);
await p.click('[data-a=show]');await p.waitForTimeout(900);await p.screenshot({path:D+'h1.png',timeout:120000});
for(const id of ['aorta','ra','pa0','la0','coronary','lv','rv0','apex']){await p.evaluate(id=>LAB.act('heart',LAB.spot('ext',id)),id);await W()}
await p.click('[data-q=left]');await W();await p.click('[data-a=scalpel]');await W();await p.click('[data-a=heart]');await W();await p.waitForTimeout(800);await p.screenshot({path:D+'h2.png',timeout:120000});
await p.click('[data-a=show]');await p.waitForTimeout(900);await p.screenshot({path:D+'h3.png',timeout:120000});
for(const id of ['atr','valve','chordae','wall','pap']){await p.evaluate(id=>LAB.act('cow',LAB.spot('real',id)),id);await W()}
await p.click('[data-a=show]');await p.waitForTimeout(900);await p.screenshot({path:D+'h4.png',timeout:120000});
for(const id of ['rv','lv2','septum','aorta2','pa','vc','la']){await p.evaluate(id=>LAB.act('cut',LAB.spot('int',id)),id);await W()}
console.log('found',await p.evaluate(()=>Object.keys(LAB.st().found).join(',')),'phase',await p.evaluate(()=>LAB.st().phase),'errs',JSON.stringify(errs));await b.close();srv.kill()})();
