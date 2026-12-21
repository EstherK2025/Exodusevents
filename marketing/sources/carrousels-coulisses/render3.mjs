import { chromium } from '/tmp/claude-0/pw/node_modules/playwright-core/index.mjs';
const b = await chromium.launch({executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--allow-file-access-from-files']});
const fmt=process.argv[2]; const H=fmt==='insta'?1350:1920;
const p = await b.newPage({viewport:{width:1080,height:H}});
await p.goto('file:///tmp/claude-0/car5/'+process.argv[3]+'.html'); await p.waitForTimeout(3000);
if(fmt==='insta') await p.evaluate(()=>document.body.classList.add('ig'));
const N=await p.evaluate(()=>document.querySelectorAll('section.s').length);
for(let i=1;i<=N;i++){ await p.evaluate(i=>{document.querySelectorAll('section.s').forEach(s=>s.classList.toggle('on',s.id==='s'+i))},i); await p.waitForTimeout(300);
 await p.screenshot({path:`/tmp/claude-0/car5/out-${process.argv[3]}-${fmt}/${String(i).padStart(2,'0')}.png`});}
await b.close(); console.log(fmt,N);
