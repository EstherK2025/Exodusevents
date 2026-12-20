import sys
R='/home/user/exodusevents/public/assets/logos'; S='/tmp/claude-0/car3/shots/'; L='/tmp/claude-0/car5/'
exec(open('/tmp/claude-0/car2/gen.py').read().split("def ic(")[0])
I['insta']='<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>'
def ic(n,sz=28,sw=2.4): return f'<svg viewBox="0 0 24 24" width="{sz}" height="{sz}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'
N=14
def top(i,dark=False): return f'<div class="top"><div class="brand"><img class="m" src="file://{R}/monogramme-blanc.png"><img class="w" src="file://{R}/wordmark-e-header.png"></div><span class="idx">{i:02d} / {N:02d}</span></div>'
def pr(img,x,y,w,rot,cap='',z=3,crop=True):
    inner=f'<div class="wrap"><img src="file://{img}"></div>' if crop else f'<img src="file://{img}">'
    c=f'<div class="cap">{cap}</div>' if cap else ''
    return f'<div class="print" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}"><div class="tape"></div>{inner}{c}</div>'
def note(h,x,y,rot=-4,sz=50): return f'<div class="note" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);font-size:{sz}px">{h}</div>'
def arrow(x,y,rot=0,flip=False,w=150):
    f='scaleX(-1) ' if flip else ''
    return f'<svg class="arr" style="left:{x}px;top:{y}px;width:{w}px;transform:{f}rotate({rot}deg)" viewBox="0 0 170 120" fill="none" stroke="#1fa760" stroke-width="5" stroke-linecap="round"><path d="M10 15 C 70 0, 140 30, 150 100"/><path d="M128 84 L150 102 L162 76"/></svg>'
def postit(h,x,y,rot=3,col='#ffe27a',w=340): return f'<div class="postit" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);background:{col}">{h}</div>'
def stamp(x,y,rot=-12,t1='SUR MESURE',t2='FAIT MAIN · MONCTON',icn='sparkle',sz=210):
    return f'''<div class="stamp" style="left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;transform:rotate({rot}deg)"><svg viewBox="0 0 200 200"><defs><path id="c{x}{y}" d="M100,100 m-72,0 a72,72 0 1,1 144,0 a72,72 0 1,1 -144,0"/></defs><circle cx="100" cy="100" r="94" fill="none" stroke="currentColor" stroke-width="4"/><circle cx="100" cy="100" r="54" fill="none" stroke="currentColor" stroke-width="2" stroke-dasharray="4 6"/><text font-family="Inter Tight" font-weight="900" font-size="19" letter-spacing="4" fill="currentColor"><textPath href="#c{x}{y}">{t1} · {t2} ·</textPath></text></svg><span>{ic(icn,int(sz*.24),2)}</span></div>'''
STK={2:('zéro template',820,950,8,'#ff8ad8'),3:('FR / EN',820,10,-8,'#d4ff3d'),4:('scan & go',60,990,-6,'#d4ff3d'),5:('ça hype',760,980,7,'#ff8ad8'),6:('commande en ligne',40,10,-7,'#d4ff3d'),7:('100 % perso',780,980,6,'#ff8ad8'),8:('top secret',80,990,-5,'#d4ff3d'),9:('chic',840,10,10,'#ff8ad8'),10:('jour 1 → jour 30',600,450,-6,'#d4ff3d'),11:('apprendre +',820,40,8,'#ff8ad8'),12:('brain power',760,880,-6,'#d4ff3d'),13:('wip',820,420,10,'#ff8ad8')}
SPK=[(40,40,46),(1000,560,34),(520,1010,40)]
def sparkle(x,y,s,c='#161616'): return f'<svg class="spk" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;color:{c}" viewBox="0 0 24 24"><path fill="currentColor" d="M12 0c.6 6.6 5.4 11.4 12 12-6.6.6-11.4 5.4-12 12-.6-6.6-5.4-11.4-12-12 6.6-.6 11.4-5.4 12-12z"/></svg>'
def chips(L_): return '<div class="bottom">'+''.join(f'<span class="chip"><span>{ic(a)}</span>{b}</span>' for a,b in L_)+'</div>'
def checks(items): return ''.join(f'<div class="ck">{ic("check",34,3)}<span>{t}</span></div>' for t in items)

H=['<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Inter+Tight:wght@500;700;900&family=Instrument+Serif:ital@1&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet"><style>'+open(L+'p2.css').read()+'</style></head><body>']
def slide(n,k,t,zone,ch,small='',cls=''):
    H.append(f'<section class="s {cls}" id="s{n}">{top(n)}<div class="ttl"><span class="k">{k}</span><h1>{t}</h1></div><div class="zone">{zone}{(lambda s: f'<div class="stk" style="left:{s[1]}px;top:{s[2]}px;transform:rotate({s[3]}deg);background:{s[4]}">{s[0]}</div>' if s else '')(STK.get(n))}{''.join(sparkle(x+(n*37)%60,y+(n*53)%80,s,'#1fa760' if (n+i)%2 else '#161616') for i,(x,y,s) in enumerate(SPK))}</div>{chips(ch)}</section>')

# 1 hook
H.append(f'''<section class="s hook" id="s1">{top(1)}<div class="big"><span class="k">pov :</span><h1>tu veux un site qui te ressemble <em>vraiment.</em></h1><p>mariage, event, livre, boutique, école…<br>voici ce que j’ai créé.</p></div>
<div class="zone hz">{pr(S+'wed.png',60,140,330,-10,z=1)}{pr(S+'mode.png',375,40,330,2,z=2)}{pr(S+'livre.png',690,140,330,9,z=1)}{sparkle(980,-160,50,'#d4ff3d')}{sparkle(40,-60,34,'#ff8ad8')}<div class="sig2" style="left:800px;top:-70px">swipe {ic('arrow',54,3)}</div></div>
<div class="sig">swipe {ic('arrow',54,3)}</div></section>''')
# 2 mariage
slide(2,"projet perso (le plus important) :","Le site de <em>mon mariage.</em>",
  pr(S+'wed.png',70,110,470,-4,"l'enveloppe à ouvrir")+pr(L+'wed-2.png',610,20,390,5,"le programme",2)
  +note("on touche l'écran,<br>l'enveloppe s'ouvre.<br>oui oui.",590,800,-4)+arrow(470,840,200,False,140),
  [('heart','RSVP'),('calendar','Programme'),('video','Souvenirs')],"prénoms modifiés")
# 3 oly
slide(3,"une grosse journée en famille :","Un site <em>tout-en-un.</em>",
  pr(S+'oly.png',540,90,470,4,"l'accueil")+pr(L+'oly-2.png',60,20,400,-5,"les jeux du jour",2)
  +stamp(80,790,-14),
  [('calendar','Programme'),('globe','FR / EN'),('phone','100 % mobile')],"nom de l'événement modifié")
# 4 billets
slide(4,"dans les coulisses…","Billetterie <em>+ QR code.</em>",
  pr(S+'oly-billets.png',70,90,470,-3,"les billets")+pr(S+'oly-scan.png',600,330,380,6,"le scan à l'entrée",2)
  +postit(f'<b>le process :</b>{checks(["On réserve en ligne","On reçoit son billet","On le scanne à l’entrée"])}',600,10,4),
  [('ticket','Billets'),('qr','QR code'),('shield','Accès sécurisé')],"nom de l'événement modifié")
# 5 soirée
slide(5,"une soirée à hype ?","Une page <em>qui donne envie.</em>",
  pr(S+'oly-celeb.png',300,40,480,-2,"compte à rebours inclus")
  +note("le décompte<br>avant la fête",30,230,-6)+arrow(150,350,30,False,140)
  +note("boutique<br>intégrée aussi",800,640,5,46)+arrow(780,560,170,True,120),
  [('clock','Compte à rebours'),('party','Inscriptions'),('cart','Boutique')])
# 6 livre
slide(6,"pour un auteur :","Le site <em>d'un livre.</em>",
  pr(S+'livre.png',70,100,470,-4,"la couverture")+pr(S+'livre2.png',610,30,390,5,"le résumé",2)
  +postit(f'{checks(["Commande en ligne","Dédicace","Extraits"])}',620,790,-3,'#bfe9cf',330),
  [('book','Le livre'),('cart','Commande'),('pen','Dédicace')])
# 7 25 ans
slide(7,"25 ans, ça se fête :","Une invitation <em>pas comme les autres.</em>",
  pr(S+'eb.png',540,90,470,4,"l'invitation")+pr(S+'eb-rsvp.png',60,30,400,-6,"le dress code",2)
  +note("dress code en couleurs<br>+ réponse en un clic.",40,850,-3,46),
  [('cake','Anniversaire'),('heart','RSVP'),('sparkle','Dress code')],"prénom modifié")
# 8 surprise
slide(8,"chut… c'est une surprise :","Un espace <em>secret.</em>",
  pr(S+'junior2.png',80,90,470,-3,"l'accueil")+pr(S+'junior3.png',610,220,380,6,"le message",2)
  +postit(f'<b>Chut…</b>{checks(["Mot de passe","Vidéo surprise","Livre d’or"])}',600,-10,-4,'#ffc9de',330),
  [('gift','Surprise'),('lock','Mot de passe'),('video','Vidéo')],"prénom modifié")
# 9 mode
slide(9,"pour une boutique :","Un site <em>de mode chic.</em>",
  pr(S+'mode.png',550,90,470,4,"la vitrine")+pr(S+'mode-shop.png',60,20,400,-5,"la boutique",2)
  +stamp(90,800,-10,'ÉLÉGANCE','SUR MESURE','heart'),
  [('cart','Boutique'),('sparkle','Collections'),('phone','100 % mobile')],"nom de la boutique modifié")
# 10 lady k
slide(10,"glow up mode :","Une appli <em>pour avancer.</em>",
  pr(S+'ladyk.png',70,90,470,-4,"le défi")+pr('/home/user/ladyk/img/lady-1.png',600,60,180,-7,"avant",2,False)+pr('/home/user/ladyk/img/lady-3.png',800,110,210,6,"après",2,False)
  +note("jour après jour,<br>tu vois ton<br>évolution.",600,700,-4)+arrow(470,560,140,True,130),
  [('target','Objectifs'),('trend','Progrès'),('sun','Chaque jour')])
# 11 académie
slide(11,"pour une école :","Une plateforme <em>de formation.</em>",
  pr(S+'acad.png',380,40,480,3,"l'espace élève")
  +postit(f'<b>tout y est :</b>{checks(["Cours audio","Quiz","Notes","Présences"])}',40,180,-5,'#ffe27a',320)
  +stamp(820,780,12,'ÉDUCATION','SUR MESURE','cap',200),
  [('cap','Cours'),('headphones','Audio'),('chart','Notes')],"nom de l'école modifié")
# 12 quiz
slide(12,"apprendre sans s'ennuyer :","Un jeu <em>de quiz.</em>",
  pr(S+'hello.png',230,50,480,-3,"choisis ton sujet")
  +note("tu choisis<br>un sujet…",770,170,5)+arrow(690,300,120,True,120)
  +note("… le jeu crée<br>les questions.",760,640,-5)+postit(f'{ic("zap",54,2.4)}',60,760,-8,'#c6f0d6',150),
  [('zap','Rapide'),('game','Jeu'),('brain','Mémoire')])
# 13 coiffure
sk=f'<div class="sketch"><span class="ski">{ic("scissors",120,1.6)}</span><i style="width:70%"></i><i style="width:50%"></i><div class="skg"><b></b><b></b><b></b><b></b></div><i style="width:60%"></i><em>bientôt en ligne</em></div>'
slide(13,"en ce moment sur mon bureau…","Un salon <em>de coiffure.</em>",
  f'<div class="print" style="left:320px;top:40px;width:460px;transform:rotate(-2deg);z-index:2"><div class="tape"></div>{sk}<div class="cap">premier croquis</div></div>'
  +postit(f'<b>en cours :</b><br>rendez-vous, services, galerie. stay tuned.',40,640,-6,'#ffc9de',360)
  +stamp(830,120,14,'EN COURS','À SUIVRE','clock',190),
  [('scissors','Coiffure'),('calendar','Rendez-vous'),('sparkle','Galerie')])
# 14 final
H.append(f'''<section class="s hook fin" id="s14">{top(14)}<div class="big"><span class="k">et toi ?</span><h1>ton site, <em>sur mesure.</em></h1><p>mariage, event, boutique, école, projet perso…<br>on en parle ?</p></div>
<div class="zone hz">{stamp(90,40,-12,'SUR MESURE','EXODUS DIGITAL','sparkle',300)}
<div class="card"><div class="row">{ic('globe',40)}<span>exoduseagency.ca</span></div><div class="row">{ic('mail',40)}<span>contact@exoduseagency.ca</span></div><div class="row">{ic('insta',40)}<span>@ExodusEA__</span></div></div>
{pr(S+'oly.png',60,400,200,-8,z=1)}{pr(S+'eb.png',250,380,200,3,z=2)}{pr(S+'mode.png',440,410,200,9,z=1)}<div class="sig2" style="left:700px;top:430px;font-size:76px">lien en bio {ic('arrow',60,3)}</div><div class="signa" style="left:590px;top:560px"><span>Exodus Events Agency</span><b>by Lady K</b></div></div></section>''')
H.append('</body></html>')
open(L+'c2.html','w').write('\n'.join(H))
