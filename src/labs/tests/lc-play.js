const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8918','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-chrom'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lc-shots/';require('fs').mkdirSync(D,{recursive:true});
const p=await b.newPage({viewport:{width:1280,height:760}});const errs=[];p.on('pageerror',x=>errs.push(x.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,160))});
await p.goto('http://127.0.0.1:8918/');try{await p.waitForFunction(()=>window.READY,null,{timeout:300000});await p.waitForTimeout(1500);if(!(await p.evaluate(()=>!!window.LAB))){console.log('NO LAB',errs);process.exit(1)}}catch(e){console.log('NOT READY',errs);await p.screenshot({path:D+'fail.png'});process.exit(1)}
const W=async()=>{await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:300000});await p.waitForTimeout(300)};const shot=n=>p.screenshot({path:D+n+'.png',timeout:120000});
await shot('00');for(const a of ['coat','gloves','goggles']){await p.click(`[data-a=${a}]`);await W()}await shot('01');
let k=2;for(const a of ['pencil','cap','tank','tank','pencil','spray','oven','pencil']){await p.click(`[data-a=${a}]`);await W();await shot(String(k++).padStart(2,'0'));console.log(a,await p.evaluate(()=>[LAB.st().phase,LAB.st().a,Object.keys(LAB.st().done).length]))}
await p.fill('#in-f','8.0');await p.fill('#in-u1','2.1');await p.fill('#in-u2','5.8');await p.click('[data-a=measure]');await W();await shot('10');
await p.fill('#in-r1','0.26');await p.fill('#in-r2','0.73');await p.click('[data-a=rf]');await W();
await p.selectOption('#in-i1','glycine');await p.selectOption('#in-i2','leucine');await p.click('[data-a=ident]');await W();await shot('11');
console.log('end',await p.evaluate(()=>[LAB.st().phase,Object.keys(LAB.st().done).length]));console.log('errs',errs);await b.close();srv.kill()})().catch(x=>{console.log('ERR',x.message);process.exit(1)});
