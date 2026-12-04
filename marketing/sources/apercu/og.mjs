import { chromium } from '/tmp/claude-0/pw/node_modules/playwright-core/index.mjs';
const b = await chromium.launch({executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args:['--allow-file-access-from-files']});
const p = await b.newPage({viewport:{width:1200,height:630}});
await p.goto('file:///tmp/claude-0/og/og.html'); await p.waitForTimeout(2500);
await p.screenshot({path:'/home/user/exodusevents/public/assets/og-meit.jpg', type:'jpeg', quality:90});
await b.close();
