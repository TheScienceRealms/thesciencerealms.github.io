const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8918','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-chrom'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lc-fix/';require('fs').mkdirSync(D,{recursive:true});
const p=await b.newPage({viewport:{width:960,height:600}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.goto('http://127.0.0.1:8918/');await p.waitForFunction(()=>window.READY&&window.LAB,null,{timeout:300000});
const W=async()=>{await p.waitForFunction(()=>!LAB.st().busy,null,{timeout:300000});await p.waitForTimeout(200)};
for(const a of ['coat','gloves','goggles']){await p.evaluate(a=>LAB.act(a),a);await W()}
p.evaluate(()=>{LAB.act('pencil')});for(let i=0;i<4;i++){await p.waitForTimeout(1500);await p.screenshot({path:D+'pen'+i+'.png'})}await W();
for(const a of ['cap','tank','tank','pencil','spray']){await p.evaluate(a=>LAB.act(a),a);await W()}
await p.screenshot({path:D+'oven-before.png'});
p.evaluate(()=>{LAB.act('oven')});let n=0;for(let i=0;i<40;i++){await p.waitForTimeout(1000);const s=await p.evaluate(()=>[!!LAB.walkState().WALKP,LAB.st().a,document.getElementById('wait').hidden]);if(!s[0]&&i>3&&n<8){await p.screenshot({path:D+'oven'+(n++)+'.png'})}if(n>=8)break}
await W();console.log(errs);await b.close();srv.kill()})().catch(x=>{console.log('ERR',x.message);process.exit(1)});
