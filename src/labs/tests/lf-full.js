const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8833','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/lab-food'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const D='/tmp/claude-0/s/271588687082/scratchpad/lab-food-shots/';
for(const [vw,vh,tag] of [[1280,760,'d'],[390,844,'m']]){const p=await b.newPage({viewport:{width:vw,height:vh}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.goto('http://127.0.0.1:8833/');await p.waitForFunction(()=>window.READY,null,{timeout:180000});
const r=await p.evaluate(async()=>{const W=()=>new Promise(r=>{const i=setInterval(()=>{if(!LAB.st().busy){clearInterval(i);r()}},50)});const L=LAB;
 await L.act('coat');await W();await L.act('goggles');await W();await L.act('gloves');await W();
 const T={ben:["benedict","bath"],non:["hcl","bath","bicarb","benedict","bath"],iod:["iodine"],biu:["biuret"],emu:["ethanol","work","water"]};
 for(const t of (innerWidth<700?['ben']:Object.keys(T))){for(const s of (innerWidth<700?'A':'ABCDEF')){const st=L.st();st.test=t;st.sample=null;await L.act('s'+s);await W();for(const a of T[t]){await L.act(a);await W()}
   document.querySelector('[data-a=next]')?.click();await new Promise(r=>setTimeout(r,60));await W()}}
 return Object.keys(L.st().res).length});
await p.waitForTimeout(800);await p.screenshot({path:D+tag+'-bench.png',timeout:120000});
await p.click('#b-res');await p.waitForTimeout(300);await p.screenshot({path:D+tag+'-table.png',timeout:120000});await p.click('#ov-res [data-close]');
await p.click('#b-id');for(const [s,v] of Object.entries({A:'glucose',B:'sucrose',C:'starch',D:'protein',E:'lipid',F:'water'}))await p.selectOption('#id-'+s,v);await p.click('#b-check');await p.click('.q[data-q="0"] button[data-j="0"]');await p.waitForTimeout(300);await p.screenshot({path:D+tag+'-id.png',timeout:120000});
console.log(tag,'results',r,'errors',JSON.stringify(errs));await p.close()}
await b.close();srv.kill()})();
