const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8874','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-micro'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lm-shots/';
const p=await b.newPage({viewport:{width:1280,height:760}});const errs=[];p.on('pageerror',x=>errs.push(x.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,150))});
await p.goto('http://127.0.0.1:8874/');await p.waitForFunction(()=>window.READY,null,{timeout:240000});
const W=async()=>{await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:90000});await p.waitForTimeout(400)};
for(const a of ['coat','gloves','goggles']){await p.click(`[data-a=${a}]`);await W()}await p.waitForTimeout(900);await p.screenshot({path:D+'dr0.png',timeout:120000});
// slow time so we can catch frames

await p.click('[data-a=iodine]');await W();await p.click('[data-a=onion]');await W();await p.screenshot({path:D+'cv0.png'});await p.evaluate(()=>{const n=performance.now.bind(performance);const t0=n();performance.now=()=>t0+(n()-t0)/8});p.click('[data-cv=angle]');
for(let i=1;i<=10;i++){await p.waitForTimeout(i<3?2500:1500);await p.screenshot({path:D+'cv'+i+'.png',timeout:120000})}
await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:300000});
console.log(JSON.stringify(await p.evaluate(()=>[LAB.st().p,Object.keys(LAB.st().done)])),'errs',errs);await b.close();srv.kill()})();
