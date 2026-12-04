import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
const p = await b.newPage({ viewport:{width:540,height:960}, deviceScaleFactor:2 });
await p.goto('file:///tmp/claude-0/video/'+(process.argv[3]||'promo.html')+'',{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
const FPS=30, DUR=33, N=FPS*DUR;
const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
for (let i=0;i<N;i++){ const t=i/FPS; if(only && !only.includes(t)) continue;
  await p.evaluate(t=>window.render(t),t);
  await p.screenshot({path:''+(process.argv[4]||'/tmp/claude-0/video/f/')+''+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});
}
await b.close();
