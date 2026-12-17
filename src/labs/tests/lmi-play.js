const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8917','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-mito'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lmi-shots/';
const vp=process.argv[2]==='phone'?{width:390,height:844}:{width:1280,height:760};const pre=process.argv[2]==='phone'?'ph':'d';
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',x=>errs.push(x.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,150))});
await p.goto('http://127.0.0.1:8917/');await p.waitForFunction(()=>window.READY,null,{timeout:240000});
const W=async()=>{await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:200000});await p.waitForTimeout(300)};const shot=n=>p.screenshot({path:D+pre+n+'.png',timeout:120000});
for(const a of ['coat','gloves','goggles']){await p.click(`[data-a=${a}]`);await W()}await p.waitForTimeout(600);await shot('0');
let k=1;for(const a of ['onion','bath','stain','needle','cover','paper','slide']){await p.click(`[data-a=${a}]`);await W();await shot(String(k++))}
await p.click('[data-a=micro]');await W();
await p.evaluate(()=>{for(let i=0;i<22;i++)LAB.ES.marks.push([150+(i%6)*55,170+Math.floor(i/6)*60,i<2?'d':'i']);LAB.drawEye();LAB.ui()});await shot('8');
await p.click('[data-a=counted]');await W();await p.fill('#in-mi','0.5');await p.click('[data-a=mi]');await W();await p.fill('#in-mi','0.09');await p.click('[data-a=mi]');await W();await shot('9');
const eb=await p.locator('#eye').boundingBox();const s=eb.width/600;
const tapc=async(x,y)=>{await p.mouse.click(eb.x+x*s,eb.y+y*s);await p.waitForTimeout(250)};
let [x,y]=await p.evaluate(()=>LAB.stg('inter'));await tapc(x,y);
for(const st of ['pro','meta','ana','telo']){[x,y]=await p.evaluate(s=>LAB.stg(s),st);await tapc(x,y)}await p.waitForTimeout(300);await shot('10');await p.waitForTimeout(1200);
console.log('end',JSON.stringify(await p.evaluate(()=>[LAB.st().phase,Object.keys(LAB.st().done).length,Object.keys(LAB.st().done)])));
await p.click('[data-a=exam]');await p.waitForTimeout(300);await shot('11');
console.log('errs',errs);await b.close();srv.kill()})().catch(e=>{console.log('ERR',e.message);process.exit(1)});
