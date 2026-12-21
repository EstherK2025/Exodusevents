const {chromium}=require('playwright');
const O='/tmp/claude-0/s/703979194542/scratchpad/promo/img/';
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true,locale:'fr-FR'});
await p.goto('http://localhost:4323/',{waitUntil:'networkidle'});await p.waitForTimeout(3000);
await p.evaluate(()=>{const t=document.getElementById('teaser');if(t)t.remove();});
await p.addStyleTag({content:'#teaser,.teaser{display:none!important}'});
await p.screenshot({path:O+'n-hero.png'});
// distributeur
await p.evaluate(()=>document.querySelector('.machine').scrollIntoView({block:'start'}));await p.waitForTimeout(1500);
await p.evaluate(()=>scrollBy(0,-70));await p.waitForTimeout(800);
await p.screenshot({path:O+'n-machine.png'});
// choisir A2
const c=await p.$('[data-code="A2"]'); if(c){await c.click();await p.waitForTimeout(2500);}
await p.screenshot({path:O+'n-machine2.png'});
await p.evaluate(()=>document.getElementById('fauteuil').scrollIntoView({block:'center'}));await p.waitForTimeout(1200);
await p.screenshot({path:O+'n-fauteuil.png'});
await p.click('#fauteuil');await p.waitForTimeout(1500);
await p.fill('#nom','Awa');await p.evaluate(()=>{for(const [i,v] of [['date','27/12/2026'],['heure','14 h 30']]){const e=document.getElementById(i);e.type='text';e.value=v;}});await p.fill('#message','Longues, couleur naturelle');
await p.waitForTimeout(500);
await p.screenshot({path:O+'n-tiroir.png'});
await b.close();})();
