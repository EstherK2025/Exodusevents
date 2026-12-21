import { chromium } from 'playwright-core';
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'});
const M={"Madee":"Élyane","MADEE":"ÉLYANE","madee":"élyane"};
for (const [n,w,h,mob] of [['desk',1440,900,false],['tab',820,1180,true]]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2,isMobile:mob,hasTouch:mob});
 await p.goto('http://localhost:4108',{waitUntil:'load',timeout:90000}); await p.waitForTimeout(5000);
 await p.addStyleTag({content:'nextjs-portal{display:none!important}'});
 await p.evaluate(M=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);const ns=[];while(w.nextNode())ns.push(w.currentNode);for(const n of ns){let t=n.textContent;for(const k in M)t=t.split(k).join(M[k]);if(t!==n.textContent)n.textContent=t}document.querySelectorAll('img[alt]').forEach(i=>{for(const k in M) if(i.alt.includes(k)) i.alt=i.alt.split(k).join(M[k])})},M);
 await p.evaluate(()=>{document.querySelectorAll('img[src*="wordmark"]').forEach(im=>{const r=im.getBoundingClientRect();const sp=document.createElement('span');sp.textContent='ÉLYANE';const col=im.src.includes('green')?'#2f4a3a':'#efe8d8';sp.style.cssText=`display:inline-flex;align-items:center;justify-content:center;width:${r.width}px;height:${r.height}px;font-family:'Cormorant Garamond',Georgia,serif;font-size:${Math.max(16,r.height*0.62)}px;letter-spacing:.12em;color:${col};line-height:1;white-space:nowrap`;im.replaceWith(sp)})});
 await p.evaluate(()=>{let css='';let k=0;for(const e of document.querySelectorAll('*')){for(const ps of ['::before','::after']){const c=getComputedStyle(e,ps).content;if(c&&/madee/i.test(c)){k++;e.setAttribute('data-fx'+k,'');css+=`[data-fx${k}]${ps}{content:${c.replace(/madee/gi,'Élyane')} !important}`}}}const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);});
 await p.waitForTimeout(800); await p.screenshot({path:`/tmp/claude-0/car3/shots/mode-${n}.png`}); await p.close();}
await b.close();
