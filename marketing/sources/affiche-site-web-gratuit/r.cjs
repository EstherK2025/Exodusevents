const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for(const [f,h] of [['ig',1350],['story',1920]]){const p=await b.newPage({viewport:{width:1080,height:h}});
await p.goto('file://'+__dirname+'/'+f+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.screenshot({path:__dirname+'/'+f+'.png'});}
await b.close();})();
