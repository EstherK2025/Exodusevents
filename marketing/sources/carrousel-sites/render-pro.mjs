import { chromium } from '/tmp/claude-0/pw/node_modules/playwright-core/index.mjs';
const b = await chromium.launch({executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const [fmt,H,top,pw,pb,sb]=process.argv.slice(2);
const p = await b.newPage({viewport:{width:1080,height:+H}});
await p.goto('file:///tmp/claude-0/car2/c.html'); await p.waitForTimeout(2500);
await p.evaluate(([H,top,pw,pb,sb])=>{const s=document.documentElement.style;s.setProperty('--h',H+'px');s.setProperty('--top',top+'px');s.setProperty('--pw',pw+'px');s.setProperty('--pb',pb+'px');s.setProperty('--sb',sb+'px'); if(+H<1500){s.setProperty('--h1','80px')}},[H,top,pw,pb,sb]);
const N=await p.evaluate(()=>document.querySelectorAll('section.s').length);
for(let i=1;i<=N;i++){ await p.evaluate(i=>{document.querySelectorAll('section.s').forEach(s=>s.classList.toggle('on',s.id==='s'+i))},i); await p.waitForTimeout(250);
 await p.screenshot({path:`/tmp/claude-0/car2/pro/out-${fmt}/${String(i).padStart(2,'0')}.png`});}
await b.close();
