exec(open('/tmp/claude-0/car2/gen.py').read().split("def ic(")[0])
I['insta']='<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>'
I['laptop']='<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>'
def ic(n,sz=22,sw=2.2,extra=''): return f'<svg {extra} viewBox="0 0 24 24" width="{sz}" height="{sz}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'
S='/tmp/claude-0/car3/shots/'; LG='/home/user/exodusevents/marketing/logos-exodus-events/'
html=open('/tmp/claude-0/vid3/tpl.html').read()
import re
html=re.sub(r'\{\{ic:(\w+):(\d+)\}\}',lambda m:ic(m.group(1),int(m.group(2))),html)
html=html.replace('{{S}}','file://'+S).replace('{{LG}}','file://'+LG)
html=html.replace('__SYNC__',open('/tmp/claude-0/vid3/sync.json').read())
open('/tmp/claude-0/vid3/promo.html','w').write(html)
