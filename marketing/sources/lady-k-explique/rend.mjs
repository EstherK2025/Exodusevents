import { chromium } from '/tmp/claude-0/pw/node_modules/playwright-core/index.mjs';
const [ep,mode,out]=process.argv.slice(2);
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`file:///tmp/claude-0/ep/e${ep}/ep.html`,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
const DUR=await p.evaluate(()=>window.DUR);
if(mode!=='all'){for(const t of mode.split(',').map(Number)){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:`${out}t${t}.png`});}}
else for(let i=0;i<Math.floor(DUR*30);i++){await p.evaluate(t=>window.render(t),i/30);await p.screenshot({path:out+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}
await b.close();
