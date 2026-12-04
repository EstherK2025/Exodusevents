import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
const p = await b.newPage({ viewport:{width:560,height:700}, deviceScaleFactor:2 });
await p.goto('file:///tmp/claude-0/posts2/p.html',{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
for (let i=0;i<=18;i++){ const id='p'+String(i).padStart(2,'0'); await p.locator('#'+id).screenshot({path:'/tmp/claude-0/posts2/'+id+'.png'}); }
await b.close();
