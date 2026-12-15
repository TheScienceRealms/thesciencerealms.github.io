const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8865','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-heart'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lab-food-shots/';
const p=await b.newPage({viewport:{width:1280,height:760}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.goto('http://127.0.0.1:8865/');await p.waitForFunction(()=>window.READY,null,{timeout:240000});
const W=async()=>{await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:60000});await p.waitForTimeout(400)};
for(const a of ['coat','gloves','goggles']){await p.click(`[data-a=${a}]`);await W()}await p.waitForTimeout(900);
for(const id of ['aorta','ra','pa0','la0','coronary','lv','rv0','apex']){await p.evaluate(id=>LAB.act('heart',LAB.spot('ext',id)),id);await W()}
await p.click('[data-q=left]');await W();await p.click('[data-a=scalpel]');await W();await p.waitForTimeout(600);
await p.waitForTimeout(800);const [x1,y1]=await p.evaluate(()=>LAB.scr(1));const [x2,y2]=await p.evaluate(()=>LAB.scr(0));
await p.mouse.move(x1,y1);await p.mouse.down();const n=14;for(let i=1;i<=n;i++){await p.mouse.move(x1+(x2-x1)*i/n,y1+(y2-y1)*i/n);if(i===7){await p.waitForTimeout(300);await p.screenshot({path:D+'c1.png',timeout:120000})}}
await p.mouse.up();await W();await p.waitForTimeout(1200);await p.screenshot({path:D+'c2.png',timeout:120000});
console.log('errs',JSON.stringify(errs),'phase',await p.evaluate(()=>LAB.st().phase),[x1,y1,x2,y2].map(Math.round));await b.close();srv.kill()})();
