const {chromium}=require('playwright');const fs=require('fs');
const [,,mode,arg]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///tmp/claude-0/s/703979194542/scratchpad/promo/promo.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
if(mode==='test'){for(const t of arg.split(',').map(Number)){await p.evaluate(t=>render(t),t);await p.screenshot({path:`test-${t}.jpg`,quality:80});}}
else{fs.mkdirSync('fr',{recursive:true});const N=Math.round(29.2*30);for(let i=Number(arg||0);i<N;i++){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`fr/${String(i).padStart(4,'0')}.jpg`,quality:92});}}
await b.close();})();
