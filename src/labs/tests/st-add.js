const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8885','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/studio'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1280,height:760}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.goto('http://127.0.0.1:8885/');await p.waitForFunction(()=>window.READY,null,{timeout:240000});
const vals=await p.evaluate(()=>[...document.querySelectorAll('#lib option')].map(o=>o.value));
for(const v of ['x:s-scalpel-blue','x:s-mounted-needle','x:s-amber-dropper','x:m-medical-tweezers','bottle']){await p.selectOption('#lib',v);await p.click('#b-lib');await p.waitForFunction(()=>!document.getElementById('b-lib').disabled,null,{timeout:120000});
 console.log(v,JSON.stringify(await p.evaluate(()=>{const g=STUDIO.items[STUDIO.items.length-1];return [g.userData.name,g.position.toArray().map(x=>+x.toFixed(3)),g.visible]})))}
const bad=[];for(const v of vals.filter(v=>v.startsWith('x:'))){} console.log('options',vals.length,'errs',errs);await b.close();srv.kill()})();
