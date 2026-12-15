const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8872','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-micro'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lm-shots/';
const vp=process.argv[2]==='phone'?{width:390,height:844}:{width:1280,height:760};const pre=process.argv[2]==='phone'?'ph':'d';
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',x=>errs.push(x.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,150))});
await p.goto('http://127.0.0.1:8872/');await p.waitForFunction(()=>window.READY,null,{timeout:240000});
const W=async()=>{await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:60000});await p.waitForTimeout(400)};
const shot=async n=>p.screenshot({path:D+pre+n+'.png',timeout:120000});
for(const a of ['coat','gloves','goggles']){await p.click(`[data-a=${a}]`);await W()}await p.waitForTimeout(900);await shot('1');
await p.click('[data-a=iodine]');await W();await p.click('[data-a=onion]');await W();
await p.click('[data-cv=flat]');await W();await p.click('[data-cv=angle]');await W();await shot('2');
await p.click('[data-a=slide]');await W();await shot('3');
await p.click('[data-a=micro]');await W();await shot('4');
for(let i=0;i<4;i++){await p.click('[data-c="-10"]');await p.waitForTimeout(100)}
console.log('after coarse',JSON.stringify(await p.evaluate(()=>[LAB.st().phase,LAB.st().m,LAB.MS.f,LAB.MS.obj])));
await p.click('[data-o="100"]');await p.waitForTimeout(200);for(let i=0;i<3;i++)await p.click('[data-fi="-1"]');
await p.click('[data-o="400"]');await p.waitForTimeout(200);await p.click('[data-c="10"]');await p.waitForTimeout(200);await shot('5');
for(let i=0;i<2;i++)await p.click('[data-fi="1"]');
console.log('after focus',JSON.stringify(await p.evaluate(()=>[LAB.st().phase,LAB.MS.f,LAB.MS.obj,Object.keys(LAB.st().done)])));await shot('6');
await p.click('[data-a=swapM]');await W();await shot('7');
// drag micrometer: m0 210 -> GX0 133.3 ; screen scale = eye width/600
const eb=await p.locator('#eye').boundingBox();const s=eb.width/600;const cx=eb.x+eb.width/2,cy=eb.y+eb.height/2;
await p.mouse.move(cx,cy);await p.mouse.down();await p.mouse.move(cx-(210-133.33)*s,cy,{steps:8});await p.mouse.up();await p.waitForTimeout(300);
console.log('m0',await p.evaluate(()=>LAB.MS.m0));await shot('8');
await p.click('[data-k="0.4 µm"]');await p.click('[data-k="2.5 µm"]');await W();
await p.click('[data-a=swapO]');await W();
// align cell X left (-40) to GX0: sx = -40 + (300-GX0)/k ; k=600/450
const k=600/450;const want=-40+(300-133.333)/k;const sx=await p.evaluate(()=>LAB.MS.sx);const sy=await p.evaluate(()=>LAB.MS.sy);
await p.mouse.move(cx,cy);await p.mouse.down();await p.mouse.move(cx-(want-sx)*k*s,cy-(27-sy)*k*s,{steps:8});await p.mouse.up();await p.waitForTimeout(300);await shot('9');
await p.fill('#in-epu','64');await p.fill('#in-um','150');await p.click('[data-a=check]');await W();await p.fill('#in-um','160');await p.click('[data-a=check]');await W();await shot('10');
console.log('end',JSON.stringify(await p.evaluate(()=>[LAB.st().phase,Object.keys(LAB.st().done)])));
await p.click('[data-a=exam]');await p.waitForTimeout(300);await shot('11');
console.log('errs',errs);await b.close();srv.kill()})();
