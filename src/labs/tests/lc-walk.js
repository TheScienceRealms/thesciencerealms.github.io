const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8918','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-chrom'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lc-walk/';require('fs').mkdirSync(D,{recursive:true});
const p=await b.newPage({viewport:{width:960,height:600}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.goto('http://127.0.0.1:8918/');await p.waitForFunction(()=>window.READY&&window.LAB,null,{timeout:300000});
const W=async()=>{await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:300000});await p.waitForTimeout(200)};
for(const a of ['coat','gloves','goggles','pencil','cap','tank','tank','pencil']){await p.evaluate(a=>LAB.act(a),a);await W()}
let n=0;const film=async(a,ms)=>{p.evaluate(a=>{LAB.act(a)},a);const t0=Date.now();while(Date.now()-t0<ms){await p.waitForTimeout(1100);const s=await p.evaluate(()=>{const w=LAB.walkState();return w.WALKP?[w.P0.x.toFixed(2),w.P0.z.toFixed(2)]:null});await p.screenshot({path:D+String(n).padStart(2,'0')+'.png'});console.log(n++,a,s)}await W()};
await film('spray',16000);await film('oven',30000);
console.log(errs);await b.close();srv.kill()})().catch(x=>{console.log('ERR',x.message);process.exit(1)});
