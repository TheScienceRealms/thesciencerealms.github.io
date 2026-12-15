const {chromium}=require('playwright');const {spawn}=require('child_process');(async()=>{const srv=spawn('python3',['-m','http.server','8886','--bind','127.0.0.1'],{cwd:'/tmp/claude-0/s/271588687082/scratchpad/studio'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1280,height:760}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.goto('http://127.0.0.1:8886/');await p.waitForFunction(()=>window.READY,null,{timeout:240000});
await p.selectOption('#lib','x:s-mounted-needle');await p.click('#b-lib');await p.waitForFunction(()=>!document.getElementById('b-lib').disabled,null,{timeout:120000});
const vis=()=>p.evaluate(()=>STUDIO.items[STUDIO.items.length-1].visible);
await p.click('#b-hide');console.log('after delete',await vis(),await p.isVisible('#b-undo'));
await p.click('#b-undo');console.log('after undo',await vis());
await p.keyboard.press('Delete');console.log('after key',await vis());await p.keyboard.press('Control+z');console.log('after ctrl-z',await vis());
const pos=()=>p.evaluate(()=>{const g=STUDIO.sel();return g?[g.position.x,g.position.y,g.position.z,g.rotation.y].map(v=>+v.toFixed(3)):null});console.log('start',await pos());for(const k of ['ArrowUp','ArrowLeft','Shift+ArrowUp','q'])await p.keyboard.press(k);console.log('after keys',await pos());await p.screenshot({path:'/tmp/claude-0/s/271588687082/st-del.png'});console.log('errs',errs);await b.close();srv.kill()})();
