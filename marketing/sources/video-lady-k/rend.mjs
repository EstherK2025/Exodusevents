import { chromium } from '/tmp/claude-0/pw/node_modules/playwright-core/index.mjs';
const b = await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const p = await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///tmp/claude-0/vid3/promo.html',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(800);
const FPS=30;const DUR=await p.evaluate(()=>window.DUR);
const only=process.argv[2]&&process.argv[2]!=='all'?process.argv[2].split(',').map(Number):null;
const out=process.argv[3]||'/tmp/claude-0/vid3/f/';
if(only){for(const t of only){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:out+'t'+t+'.png'});}}
else for(let i=0;i<FPS*DUR;i++){await p.evaluate(t=>window.render(t),i/FPS);await p.screenshot({path:out+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}
await b.close();
