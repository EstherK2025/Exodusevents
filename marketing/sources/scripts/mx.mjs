import { chromium } from 'playwright-core';
import { mkdirSync } from 'fs';
const [mode, rub, only] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
const p = await b.newPage({ viewport:{width:540,height:960}, deviceScaleFactor:2 });
await p.goto('file:///tmp/claude-0/minexo/m.html?mode='+mode+'&rub='+rub,{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(400);
const dir='/tmp/claude-0/minexo/'+mode+'-'+rub; mkdirSync(dir,{recursive:true});
if (mode==='cover') { await p.evaluate(()=>window.render(0)); await p.screenshot({path:dir+'.png'}); }
else { const DUR=await p.evaluate(()=>window.DUR); const N=Math.round(DUR*30); const o=only?only.split(',').map(Number):null;
  for (let i=0;i<N;i++){ const t=i/30; if(o&&!o.includes(t)) continue; await p.evaluate(t=>window.render(t),t); await p.screenshot({path:dir+'/'+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92}); } }
await b.close();
