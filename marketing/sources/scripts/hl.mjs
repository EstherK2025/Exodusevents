import { chromium } from 'playwright-core';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
const p = await b.newPage({ viewport:{width:560,height:1000}, deviceScaleFactor:2 });
await p.goto('file:///tmp/claude-0/hl/h.html',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
for (let i=1;i<=6;i++) await p.locator('#h'+i).screenshot({path:'/tmp/claude-0/hl/h'+i+'.png'});
await b.close();
