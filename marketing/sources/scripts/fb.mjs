import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
const p = await b.newPage({ viewport:{width:840,height:700}, deviceScaleFactor:2 });
await p.goto('file:///tmp/claude-0/fb/c.html',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(400);
for (const id of ['c1','c2','c3']) await p.locator('#'+id).screenshot({path:'/tmp/claude-0/fb/'+id+'.png'});
await b.close();
