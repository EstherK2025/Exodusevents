R='/home/user/exodusevents/public/assets/logos'; S='/tmp/claude-0/car3/shots/'
I={ # lucide-style icon paths (24x24, stroke)
'calendar':'<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
'ticket':'<path d="M3 9a3 3 0 0 0 0 6v3a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-3a3 3 0 0 0 0-6V6a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2Z"/><path d="M13 5v2M13 17v2M13 11v2"/>',
'qr':'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v.01M14 21h3M21 18v3"/>',
'mail':'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
'party':'<path d="M5.8 11.3 2 22l10.7-3.8"/><path d="M4 3h.01M22 8h.01M15 2h.01M22 20h.01M22 2l-2.2.7a2 2 0 0 0-1.3 2.4v0a2 2 0 0 1-1.3 2.4L15 8"/><path d="M9.8 9.2 14.8 14.2"/>',
'clock':'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
'cart':'<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2 2h3l2.7 12.4a2 2 0 0 0 2 1.6h9.7a2 2 0 0 0 2-1.6L23 6H6"/>',
'book':'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5v15Z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
'pen':'<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
'globe':'<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
'cake':'<path d="M20 21v-8a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8M4 16s.5-1 2-1 2.5 2 4 2 2.5-2 4-2 2.5 2 4 2 2-1 2-1M2 21h20M7 8v3M12 8v3M17 8v3M7 4h.01M12 4h.01M17 4h.01"/>',
'heart':'<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/>',
'check':'<path d="M20 6 9 17l-5-5"/>',
'gift':'<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
'lock':'<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
'video':'<path d="m22 8-6 4 6 4V8Z"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
'target':'<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
'trend':'<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
'cap':'<path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
'headphones':'<path d="M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"/>',
'chart':'<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
'zap':'<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8Z"/>',
'game':'<path d="M6 12h4M8 10v4M15 13h.01M18 11h.01"/><rect x="2" y="6" width="20" height="12" rx="2"/>',
'brain':'<path d="M12 5a3 3 0 1 0-6 0 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 1 0 6 0Z"/><path d="M12 5a3 3 0 1 1 6 0 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 1 1-6 0Z"/>',
'scissors':'<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
'phone':'<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>',
'shield':'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/>',
'sparkle':'<path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2Z"/><path d="M19 3v4M17 5h4"/>',
'code':'<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>',
'arrow':'<path d="M5 12h14M13 5l7 7-7 7"/>',
}
def ic(n,sz=40,sw=2.2): return f'<svg viewBox="0 0 24 24" width="{sz}" height="{sz}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'

# bg, ink, accent, accent2
slides=[
 dict(kind='proj',t="Donc je vous <em>montre.</em>",s="Tu organises un événement ? Voilà ton site.",p="Site d'événement",img="oly.png",word="EVENT",bg="#2f5bff",ink="#fff",a="#ffd23f",b="#ff4fb3",icons=[('calendar','Programme'),('ticket','Billets'),('globe','FR / EN')]),
 dict(kind='proj',t="Tes billets, <em>en ligne.</em>",s="Un QR code unique, envoyé par courriel.",p="Billetterie",img="oly-billets.png",word="TICKETS",bg="#ffd23f",ink="#111",a="#2f5bff",b="#ff4fb3",icons=[('qr','QR code'),('mail','Courriel'),('ticket','Adulte · Enfant')]),
 dict(kind='proj',t="Une soirée <em>à annoncer&nbsp;?</em>",s="Compte à rebours, inscriptions, boutique.",p="Page de soirée",img="oly-celeb.png",word="PARTY",bg="#ff3d6e",ink="#fff",a="#ffd23f",b="#2f5bff",icons=[('clock','Compte à rebours'),('party','Inscriptions'),('cart','Boutique')]),
 dict(kind='proj',t="Vous vous <em>mariez&nbsp;?</em>",s="Save the date, programme, réponses et souvenirs.",p="Site de mariage",img="wed.png",word="MARIAGE",bg="#7a1730",ink="#fff",a="#ffd23f",b="#ff4fb3",icons=[('heart','RSVP'),('calendar','Programme'),('video','Souvenirs')]),
 dict(kind='proj',t="Tu publies <em>un livre&nbsp;?</em>",s="Présentation, commande en ligne, dédicace.",p="Site de livre",img="livre.png",word="LIVRE",bg="#ff8a3d",ink="#1d0f06",a="#fff4d6",b="#2f5bff",icons=[('book','Le livre'),('pen','Dédicace'),('cart','Commande')]),
 dict(kind='proj',t="Tu fêtes <em>tes 25 ans&nbsp;?</em>",s="Une invitation qui te ressemble, avec réponse en ligne.",p="Site d'anniversaire",img="eb.png",word="25 ANS",bg="#00c2c7",ink="#04262a",a="#ff4fb3",b="#ffd23f",icons=[('cake','Le thème'),('heart','Réponse'),('calendar','La soirée')]),
 dict(kind='proj',t="Une surprise <em>d'anniversaire&nbsp;?</em>",s="Une enveloppe secrète, avec mot de passe.",p="Anniversaire surprise",img="junior.png",word="SURPRISE",bg="#7b2cff",ink="#fff",a="#ffd23f",b="#3ddc84",icons=[('gift','Surprise'),('lock','Mot de passe'),('video','Vidéo')]),
 dict(kind='proj',t="Tu vends <em>de la mode&nbsp;?</em>",s="Une boutique en ligne élégante, avec paiement sécurisé.",p="Boutique en ligne",img="mode.png",word="MODE",bg="#e9e1d3",ink="#1d2a20",a="#2f4a3a",b="#b8924a",icons=[('cart','Panier'),('shield','Paiement'),('sparkle','Collection')]),
 dict(kind='proj',t="Un défi <em>personnel&nbsp;?</em>",s="Une application de développement personnel, jour après jour.",p="Application web",img="ladyk.png",word="GLOW UP",bg="#ff4fb3",ink="#2a0619",a="#fff",b="#7b2cff",icons=[('target','Objectifs'),('trend','Progrès'),('sun','Chaque jour')]),
 dict(kind='proj',t="Tu formes <em>des élèves&nbsp;?</em>",s="Cours audio, quiz, notes et présences.",p="Plateforme éducative",img="acad.png",word="ACADÉMIE",bg="#3ddc84",ink="#05200f",a="#111",b="#2f5bff",icons=[('cap','Cours'),('headphones','Audio'),('chart','Notes')]),
 dict(kind='proj',t="Apprendre <em>en jouant&nbsp;?</em>",s="Tu choisis un sujet, le jeu crée les questions.",p="Jeu éducatif",img="hello.png",word="QUIZ",bg="#c6ff3d",ink="#141a00",a="#7b2cff",b="#ff3d6e",icons=[('zap','Rapide'),('game','Jeu'),('brain','Mémoire')]),
 dict(kind='soon',t="Et en ce <em>moment…</em>",s="Le site d'une boutique de coiffure. Rendez-vous, services, galerie.",p="En cours",word="COIFFURE",bg="#141414",ink="#fff",a="#ffcf4a",b="#ff4fb3",icons=[('scissors','Coiffure'),('calendar','Rendez-vous'),('sparkle','Galerie')]),
]
import sys
THEME=sys.argv[1] if len(sys.argv)>1 else 'punch'
if THEME=='pro':
    for i,d in enumerate(slides):
        if i%2==0: d.update(bg='#f4f2ec',ink='#141414',a='#3ddc84',b='#141414')
        else: d.update(bg='#141414',ink='#ffffff',a='#3ddc84',b='#ffffff')
N=len(slides)+2
CSS=open('style.css').read()
def brand(white): 
    f='' if white else 'filter:invert(1)'
    return f'<div class="brand" style="{f}"><img class="m" src="file://{R}/monogramme-blanc.png"><img class="w" src="file://{R}/wordmark-e-header.png"></div>'
def deco(d):
    return f'''<div class="blob b1" style="background:{d['a']}"></div><div class="blob b2" style="background:{d['b']}"></div>
<div class="dots" style="color:{d['ink']}"></div>
<svg class="squig" viewBox="0 0 300 60" style="color:{d['a']}"><path d="M5 30 Q 30 0 55 30 T 105 30 T 155 30 T 205 30 T 255 30 T 295 30" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round"/></svg>
<svg class="star" viewBox="0 0 100 100" style="color:{d['b']}"><path d="M50 0 C55 35 65 45 100 50 C65 55 55 65 50 100 C45 65 35 55 0 50 C35 45 45 35 50 0Z" fill="currentColor"/></svg>'''
from PIL import Image as _I
def phone_screen(img):
    im=_I.open(S+img).convert('RGB'); px=im.getpixel((im.width//2,4)); c='#%02x%02x%02x'%px
    lum=0.299*px[0]+0.587*px[1]+0.114*px[2]; tc='#111' if lum>150 else '#fff'
    bat=f'<svg width="54" height="22" viewBox="0 0 27 11"><rect x=".5" y=".5" width="23" height="10" rx="3" fill="none" stroke="{tc}" opacity=".5"/><rect x="2" y="2" width="18" height="7" rx="1.5" fill="{tc}"/><rect x="24.5" y="3.5" width="1.5" height="4" rx=".75" fill="{tc}" opacity=".5"/></svg>'
    sig=f'<svg width="34" height="22" viewBox="0 0 17 11" fill="{tc}"><rect x="0" y="7" width="3" height="4" rx="1"/><rect x="4.5" y="5" width="3" height="6" rx="1"/><rect x="9" y="2.5" width="3" height="8.5" rx="1"/><rect x="13.5" y="0" width="3" height="11" rx="1"/></svg>'
    return f'<div class="stb" style="background:{c};color:{tc}"><span>9:41</span><span class="sti">{sig}{bat}</span></div><img src="file://{S}{img}"><div class="hb" style="background:{c}"><i style="background:{tc}"></i></div>'
def fg(h):
    h=h.lstrip('#'); h=''.join(c*2 for c in h) if len(h)==3 else h
    r,gg,b=(int(h[i:i+2],16) for i in (0,2,4)); return '#111' if (0.299*r+0.587*gg+0.114*b)>150 else '#fff'
def badges(d):
    pos=['bd1','bd2','bd3']
    return ''.join(f'<div class="badge {pos[i]}"><span class="bi" style="background:{(d["a"] if i!=1 else d["b"])};color:{fg(d["a"] if i!=1 else d["b"])}">{ic(n,38)}</span><b>{l}</b></div>' for i,(n,l) in enumerate(d['icons']))
html=['<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,500;0,700;0,800;0,900;1,800&family=Instrument+Serif:ital@1&family=JetBrains+Mono:wght@600&family=Anton&display=swap" rel="stylesheet"><style>'+CSS+'</style></head><body>']
HB='<div class="blob b1" style="background:#3ddc84"></div><div class="blob b2" style="background:#3ddc84"></div>' if THEME=='pro' else '<div class="blob b1" style="background:#2f5bff"></div><div class="blob b2" style="background:#ff4fb3"></div><div class="blob b3" style="background:#c6ff3d"></div>'
FB='<div class="blob b1" style="background:#f4f2ec;opacity:.35"></div><div class="blob b2" style="background:#141414;opacity:.9"></div>' if THEME=='pro' else '<div class="blob b1" style="background:#c6ff3d"></div><div class="blob b2" style="background:#2f5bff"></div>'
# hook
html.append(f'''<section class="s hook {"pro-hook" if THEME=="pro" else ""}" id="s1" style="--bg:#0e0e10;--ink:#fff;--a:#c6ff3d;--b:#ff4fb3">
{HB}
<div class="dots" style="color:#fff"></div>{brand(True)}
<div class="hk"><span class="pov">POV</span>
<h1>je crée des <span class="hl">sites web</span> sur mesure à Moncton<span class="dotdot">…</span></h1>
<p class="kick">et personne ne le sait encore.</p>
<div class="chips {THEME}"><span style="background:#ffd23f">{ic('calendar',30)} Événements</span><span style="background:#ff4fb3;color:#fff">{ic('cake',30)} Anniversaires</span><span style="background:#3ddc84">{ic('cap',30)} Éducation</span><span style="background:#2f5bff;color:#fff">{ic('code',30)} Applications</span></div></div>
<div class="swipe"><span>Glisse</span>{ic('arrow',44,2.6)}</div></section>''')
for i,d in enumerate(slides):
    n=i+2; white=d['ink'].lower() in ('#fff','#ffffff')
    if d['kind']=='proj': screen=phone_screen(d["img"])
    else: screen=f'<div class="sk"><span class="skic" style="color:{d["a"]}">{ic("scissors",130,1.6)}</span><span class="skt">Boutique de coiffure</span><i></i><i></i><i class="sh"></i><em>bientôt en ligne</em></div>'
    html.append(f'''<section class="s {"pro-slide" if THEME=="pro" else ""}" id="s{n}" style="--bg:{d['bg']};--ink:{d['ink']};--a:{d['a']};--b:{d['b']}">
{deco(d)}<div class="word">{d['word']}</div>{brand(white)}<span class="num">{n:02d}<i>/{N:02d}</i></span>
<div class="txt"><h1>{d['t']}</h1><p class="sub">{d['s']}</p><span class="pill" style="color:{fg(d['a'])}">{d['p']}</span></div>
<div class="stage"><div class="phone"><div class="sc">{screen}</div></div>{badges(d)}</div></section>''')
html.append(f'''<section class="s fin {"pro-fin" if THEME=="pro" else ""}" id="s{N}" style="--bg:#3ddc84;--ink:#06140b;--a:#111;--b:#ff4fb3">
{FB}<div class="dots" style="color:#06140b"></div>
{brand(False)}<span class="num">{N:02d}<i>/{N:02d}</i></span>
<div class="fn"><h1>Ton site,<br><em>sur mesure.</em></h1>
<ul><li><span>{ic('check',30,3)}</span>Consultation gratuite</li><li><span>{ic('globe',30)}</span>Français et anglais</li><li><span>{ic('phone',30)}</span>Pensé pour le téléphone</li><li><span>{ic('shield',30)}</span>Sécurisé dès le départ</li></ul>
<div class="url">exoduseagency.ca</div><div class="mail">contact@exoduseagency.ca</div>
<span class="cta">Lien en bio {ic('arrow',32,2.6)}</span></div></section>''')
html.append('</body></html>')
open('c.html','w').write('\n'.join(html))
print(N)
