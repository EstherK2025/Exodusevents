import sys, random
src=open('/tmp/claude-0/car5/gen2.py').read()
exec(src.split("\nH=[")[0])
STK={}
I['pen']=I.get('pen','<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>')
I['msg']='<path d="M21 12a8 8 0 0 1-11.5 7.2L4 20l1-4.5A8 8 0 1 1 21 12z"/>'
I['doc']='<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h6"/>'
I['rocket']='<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2"/><path d="M9 15l-3-3 6-8c3-3 7-3 9-3 0 2 0 6-3 9l-8 6z"/><circle cx="15" cy="9" r="2"/>'
I['alert']='<path d="M12 3l9.5 17h-19z"/><path d="M12 10v4M12 17v.5"/>'
I['hand']='<path d="M7 11V6a2 2 0 1 1 4 0v5M11 10V4a2 2 0 1 1 4 0v6M15 10V6a2 2 0 1 1 4 0v7a8 8 0 0 1-8 8h-1a7 7 0 0 1-6-3l-2-4a2 2 0 0 1 3-2l2 2"/>'

def jit(seed):
    r=random.Random(seed); return lambda a=2.5: r.uniform(-a,a)
def sk_rect(j,x,y,w,h,fill='none',sw=3):
    p=[(x+j(),y+j()),(x+w+j(),y+j()),(x+w+j(),y+h+j()),(x+j(),y+h+j())]
    d='M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in p)+' Z'
    return f'<path d="{d}" fill="{fill}" stroke="#3a3a3a" stroke-width="{sw}" stroke-linejoin="round"/>'
def sk_line(j,x1,y1,x2,y2,sw=3): return f'<path d="M{x1+j():.1f} {y1+j():.1f} Q{(x1+x2)/2+j(4):.1f} {(y1+y2)/2+j(4):.1f} {x2+j():.1f} {y2+j():.1f}" stroke="#3a3a3a" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
def sk_x(j,x,y,w,h): return sk_rect(j,x,y,w,h)+sk_line(j,x,y,x+w,y+h,2)+sk_line(j,x+w,y,x,y+h,2)
def lab(x,y,t,sz=26,c='#1fa760',rot=-3): return f'<text x="{x}" y="{y}" font-family="Caveat" font-weight="700" font-size="{sz}" fill="{c}" transform="rotate({rot} {x} {y})">{t}</text>'
def sketch(kind):
    j=jit(kind); o=''
    o+=sk_rect(j,14,14,362,672,sw=4)
    if kind=='mode':
        o+=sk_line(j,40,60,80,60)+sk_line(j,40,72,80,72)+lab(150,72,'ÉLYANE',30,'#3a3a3a',0)+sk_rect(j,320,48,24,28)
        o+=lab(40,150,'gros titre élégant',30)+sk_line(j,40,175,320,175,5)+sk_line(j,40,205,250,205,5)
        for k in range(4): o+=sk_line(j,40,250+k*22,340,250+k*22,2)
        o+=sk_rect(j,40,360,310,52,'#e9e4d6')+lab(120,394,'voir la collection',26,'#3a3a3a',0)+sk_rect(j,40,428,310,52)
        o+=sk_x(j,40,510,310,150)+lab(110,600,'photo collection',28)
    elif kind=='wed':
        o+=lab(110,110,'vous êtes invités',26,'#3a3a3a',0)+lab(110,170,'S & D',54,'#3a3a3a',0)
        o+=sk_rect(j,80,260,230,150)+sk_line(j,80,260,195,340)+sk_line(j,310,260,195,340)
        o+=f'<circle cx="195" cy="340" r="22" fill="none" stroke="#c0392b" stroke-width="3"/>'+lab(240,450,'enveloppe à ouvrir !',28)
        o+=sk_line(j,90,520,300,520,2)+lab(70,600,'touchez pour ouvrir',30,'#3a3a3a',0)
    elif kind=='oly':
        o+=sk_rect(j,14,14,362,90,'#e9e4d6')+lab(40,70,'logo',28,'#3a3a3a',0)+lab(250,70,'FR / EN',24,'#3a3a3a',0)
        o+=sk_rect(j,40,130,310,180)+lab(70,190,'Grand titre',34,'#3a3a3a',0)+sk_line(j,70,220,320,220,2)+sk_rect(j,90,245,210,44,'#f3e7a0')+lab(130,276,'billet',26,'#3a3a3a',0)
        for k in range(3): o+=sk_rect(j,40,340+k*90,310,70)+sk_rect(j,56,356+k*90,36,36)+sk_line(j,110,375+k*90,320,375+k*90,2)
        o+=lab(60,640,'les jeux du jour',30)
    return f'<svg viewBox="0 0 390 700" style="display:block;width:100%;background:#fbfaf6;border-radius:4px">{o}</svg>'
def skprint(kind,x,y,w,rot,cap='',z=3):
    return f'<div class="print" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}"><div class="tape"></div><div class="wrap">{sketch(kind)}</div><div class="cap">{cap}</div></div>'
def lbl(t,x,y,rot,bg): return f'<div class="stk" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);background:{bg};font-size:34px;font-weight:900;letter-spacing:.06em">{t}</div>'

def build(name,slides,N_):
    global N; N=N_
    H=['<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Inter+Tight:wght@500;700;900&family=Instrument+Serif:ital@1&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet"><style>'+open('/tmp/claude-0/car5/p2.css').read()+'</style></head><body>']
    for i,s in enumerate(slides): H.append(s(i+1))
    H.append('</body></html>'); open(f'/tmp/claude-0/car5/{name}.html','w').write('\n'.join(H))

def S_(n,k,t,zone,ch):
    return f'<section class="s" id="s{n}">{top(n)}<div class="ttl"><span class="k">{k}</span><h1>{t}</h1></div><div class="zone">{zone}</div>{chips(ch)}</section>'
def HOOK(n,k,h1,p,zone): return f'<section class="s hook" id="s{n}">{top(n)}<div class="big"><span class="k">{k}</span><h1>{h1}</h1><p>{p}</p></div><div class="zone hz">{zone}</div></section>'
def CTA(n,k,h1,p):
    return f'''<section class="s hook fin" id="s{n}">{top(n)}<div class="big"><span class="k">{k}</span><h1>{h1}</h1><p>{p}</p></div>
<div class="zone hz">{stamp(90,40,-12,'SUR MESURE','EXODUS DIGITAL','sparkle',300)}
<div class="card"><div class="row">{ic('globe',40)}<span>exoduseagency.ca</span></div><div class="row">{ic('mail',40)}<span>contact@exoduseagency.ca</span></div><div class="row">{ic('insta',40)}<span>@ExodusEA__</span></div></div>
<div class="sig2" style="left:120px;top:470px;font-size:76px">Lien en bio {ic('arrow',60,3)}</div><div class="signa" style="left:590px;top:430px"><span>Exodus Events Agency</span><b>by Lady K</b></div></div></section>'''

# ---------- Carrousel 1 : de l'idée au site
def pair(kind,img,k,t,cap2,ch,note_):
    return lambda n: S_(n,k,t, skprint(kind,60,90,430,-5,"l'idée")+pr(S+img,580,60,430,4,cap2,4)
        +lbl('AVANT',70,40,-8,'#fff')+lbl('APRÈS',820,10,6,'#d4ff3d')+arrow(440,430,-10,False,150)+note(note_,600,880,-3,46), ch)
A=[
 lambda n: HOOK(n,"Les coulisses…","De l'idée <em>au site.</em>","Tout commence par un croquis.<br>Voici ce qu'il devient.",
    skprint('mode',90,120,330,-8,"l'idée",1)+pr(S+'mode.png',560,60,360,5,"le site",2)+arrow(400,300,-5,False,150).replace('#1fa760','#3ddc84')),
 pair('mode','mode.png',"Pour une boutique :","Un croquis… <em>une vitrine chic.</em>","la boutique en ligne",[('cart','Boutique'),('sparkle','Collections'),('phone','100 % mobile')],"Chaque détail<br>a sa place."),
 pair('wed','wed.png',"Pour un mariage :","Une idée… <em>une enveloppe à ouvrir.</em>","le site de mariage",[('heart','RSVP'),('calendar','Programme'),('gift','Surprise')],"On touche l'écran,<br>l'enveloppe s'ouvre."),
 pair('oly','oly.png',"Pour un grand événement :","Un plan… <em>un site complet.</em>","le site + la billetterie",[('ticket','Billets QR'),('globe','FR / EN'),('calendar','Programme')],"Tout sur<br>une seule page."),
 lambda n: S_(n,"Entre les deux :","Ce qui se passe <em>en coulisses.</em>",
    postit(f'<b>Les étapes :</b>{checks(["Le design","Le code","Les tests","La mise en ligne"])}',70,60,-4,'#ffe27a',420)
    +f'<div class="print" style="left:560px;top:120px;width:440px;transform:rotate(4deg);z-index:3"><div class="tape"></div><div style="background:#161616;border-radius:4px;padding:26px 24px;font-family:JetBrains Mono;font-size:24px;line-height:1.6;color:#cfe9d8"><span style="color:#3ddc84">&lt;section</span> class="vitrine"<span style="color:#3ddc84">&gt;</span><br>&nbsp;&nbsp;<span style="color:#3ddc84">&lt;h1&gt;</span>L\'élégance<span style="color:#3ddc84">&lt;/h1&gt;</span><br>&nbsp;&nbsp;<span style="color:#3ddc84">&lt;a</span> class="btn"<span style="color:#3ddc84">&gt;</span><br>&nbsp;&nbsp;&nbsp;&nbsp;Voir la collection<br>&nbsp;&nbsp;<span style="color:#3ddc84">&lt;/a&gt;</span><br><span style="color:#3ddc84">&lt;/section&gt;</span></div><div class="cap">codé à la main</div></div>'
    +note("Pas de modèle tout fait :<br>chaque site est unique.",120,760,-3,50)+stamp(800,760,12,'SUR MESURE','FAIT MAIN · MONCTON','code',200),
    [('pen','Design'),('code','Code'),('phone','Tests mobile')]),
 lambda n: CTA(n,"Et votre idée ?","Envoyez-nous <em>votre croquis.</em>","Même dessiné sur une serviette !<br>On en fait un vrai site."),
]

DEV=lambda n: S_(n,"Avant la livraison :","On teste <em>sur tous les écrans.</em>",
    f'<div class="lap" style="left:30px;top:40px;width:720px"><div class="lsc"><img src="file://{S}mode-desk.png"></div><div class="lbs"></div><span class="okb" style="right:-14px;top:-14px">{ic("check",34,3.5)}</span></div>'
    +f'<div class="tab" style="left:590px;top:330px;width:300px"><div class="tsc"><img src="file://{S}mode-tab.png"></div><span class="okb" style="right:-14px;top:-14px">{ic("check",34,3.5)}</span></div>'
    +f'<div class="phn" style="left:850px;top:470px;width:190px"><div class="psc"><img src="file://{S}mode.png"></div><span class="okb" style="right:-14px;top:-14px">{ic("check",34,3.5)}</span></div>'
    +note("Ordinateur, tablette,<br>iPhone, Android…",60,560,-4,56)+note("et tous les navigateurs.",60,700,-2,48),
    [('code','Ordinateur'),('phone','Tablette & mobile'),('globe','Chrome · Safari · Firefox · Edge')])
SEC=lambda n: S_(n,"Avant la livraison :","Des tests <em>de sécurité.</em>",
    '<div class="print" style="left:60px;top:40px;width:640px;transform:rotate(-2deg);z-index:3"><div class="tape"></div><div class="rep"><div class="rh">'+ic('shield',40,2.4)+' Rapport de sécurité</div>'
    +''.join(f'<div class="rl"><span>{a}</span><b>{ic("check",28,3.2)} OK</b></div>' for a in ["Connexion chiffrée (HTTPS)","Formulaires protégés (spam, attaques)","Accès administrateur protégé","Mots de passe chiffrés","Outils et extensions à jour","Sauvegarde complète"])
    +'</div><div class="cap">vérifié avant chaque mise en ligne</div></div>'
    +stamp(760,120,12,'SÉCURISÉ','TESTÉ AVANT LIVRAISON','shield',260)
    +note("Vos données et celles<br>de vos clients<br>sont protégées.",720,620,-4,50),
    [('shield','HTTPS'),('lock','Accès protégés'),('check','Sauvegarde')])
QA=lambda n: S_(n,"Et ce n'est pas tout :","On vérifie <em>tout le reste.</em>",
    postit(f'<b>La liste de contrôle :</b>{checks(["Vitesse de chargement","Chaque lien et bouton","Formulaires et paiements","Lisibilité (contraste, taille)","Orthographe relue","Visible sur Google"])}',50,40,-3,'#ffe27a',500)
    +'<div class="print" style="left:620px;top:90px;width:400px;transform:rotate(4deg);z-index:3"><div class="tape"></div><div class="score">'
    +f'<div class="sc"><b>1,8 s</b><span>{ic("zap",26)} chargement</span></div><div class="sc"><b>100 %</b><span>{ic("check",26,3)} liens testés</span></div><div class="sc"><b>0</b><span>{ic("alert",26)} erreur</span></div>'
    +'</div><div class="cap">le bilan avant livraison</div></div>'
    +note("Vous recevez un site<br>prêt, testé, rassurant.",600,760,-4,50),
    [('zap','Rapide'),('check','Zéro erreur'),('chart','Google')])
A[5:5]=[DEV,SEC,QA]
# ---------- Carrousel 2 : les étapes
def step(num,k,t,zone,ch): return lambda n: S_(n,k,t,f'<div class="bignum">{num}</div>'+zone,ch)
B=[
 lambda n: HOOK(n,"Les coulisses…","Comment se passe <em>un projet ?</em>","5 étapes, zéro surprise.<br>Pour une entreprise, une école ou un particulier.",
    ''.join(f'<div class="stepdot" style="left:{60+k*200}px;top:{180+(k%2)*80}px"><b>0{k+1}</b><span>{lab_}</span></div>' for k,lab_ in enumerate(['échange','proposition','réalisation','livraison','suivi']))),
 step('01',"Étape 1","Un échange <em>gratuit.</em>",
    f'<div class="bubb" style="left:400px;top:70px;width:600px;transform:rotate(3deg)">Bonjour ! J\'ai une idée pour mon restaurant…</div><div class="bubb me" style="left:90px;top:330px;width:640px;transform:rotate(-3deg)">Super ! Parlons de vos besoins, de vos délais et de votre budget.</div><div class="bubb" style="left:460px;top:590px;width:420px;transform:rotate(2deg)">Parfait, merci !</div>'
    +note("On s'écoute d'abord.<br>Sans engagement.",520,760,-4,52),[('msg','Discussion'),('clock','30 min'),('heart','Gratuit')]),
 step('02',"Étape 2","Une proposition <em>claire.</em>",
    f'<div class="print" style="left:360px;top:40px;width:640px;transform:rotate(-3deg);z-index:3"><div class="tape"></div><div style="padding:30px 34px;background:#fff"><div style="font-weight:900;font-size:40px">Proposition</div><div style="color:#888;font-size:24px;margin:6px 0 20px">Site vitrine · Restaurant</div>{"".join(f"<div style=&quot;display:flex;justify-content:space-between;border-bottom:2px dashed #e2ddd0;padding:14px 0;font-size:26px;font-weight:700&quot;><span>{a}</span><span style=&quot;color:#1fa760&quot;>{ic("check",30,3)}</span></div>" for a in ["Ce qui est inclus","Le prix","Les délais","Ce qu\'on attend de vous"])}</div></div>'.replace('&quot;','"')
    +note("Pas de mauvaise<br>surprise.",60,700,-5,56),[('doc','Devis simple'),('calendar','Délais'),('check','Inclus')]),
 step('03',"Étape 3","La <em>réalisation.</em>",
    skprint('mode',380,80,330,-6,"le croquis",2)+pr(S+'mode.png',680,140,330,5,"le site",3)+arrow(600,520,-10,False,120)
    +note("Vous voyez<br>l'avancement.",80,760,-4,54),[('pen','Design'),('code','Code'),('phone','Tests')]),
 step('04',"Étape 4","Une livraison <em>expliquée.</em>",
    pr(S+'oly.png',420,60,400,-3,"en ligne !",3)+lbl('EN LIGNE',720,40,8,'#d4ff3d')
    +postit(f'<b>Je vous montre :</b>{checks(["Modifier un texte","Voir les réponses","Ajouter des photos"])}',40,560,-5,'#c6f0d6',380),[('rocket','Mise en ligne'),('globe','Domaine'),('cap','Formation')]),
 step('05',"Étape 5","Un <em>accompagnement.</em>",
    postit('<b>On reste en contact :</b>mises à jour, questions, nouvelles idées.',440,40,4,'#ffe27a',520)+'<div class="bubb" style="left:90px;top:360px;width:600px;transform:rotate(-2deg)">Petite question : comment j\'ajoute une photo ?</div><div class="bubb me" style="left:330px;top:560px;width:460px;transform:rotate(2deg)">Je vous montre !</div>'+stamp(820,640,-10,'TOUJOURS LÀ','ACCOMPAGNEMENT','hand',210)
    +note("Après la mise en ligne,<br>je ne disparais pas.",60,760,-3,52),[('shield','Sécurité'),('zap','Mises à jour'),('msg','Support')]),
 lambda n: CTA(n,"Prêt·e ?","On commence par <em>l'étape 1 ?</em>","Un échange gratuit, sans engagement.<br>Parlons de votre projet."),
]
EXTRA_CSS='''
.bignum{position:absolute;left:60px;top:20px;font-family:'Instrument Serif';font-style:italic;font-size:300px;line-height:.8;color:#1fa760;opacity:.9;z-index:1}
.bubb{position:absolute;width:520px;background:#fff;border:3px solid #161616;border-radius:30px;padding:28px 32px;font-size:34px;font-weight:700;line-height:1.2;box-shadow:6px 7px 0 #161616;z-index:4}
.bubb.me{background:#d4ff3d}
.stepdot{position:absolute;width:180px;height:180px;border-radius:50%;border:3px solid #3ddc84;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}
.stepdot b{font-family:'Instrument Serif';font-style:italic;font-weight:400;font-size:70px;line-height:.9;color:#3ddc84}.stepdot span{font-family:'Caveat';font-size:34px;font-weight:700}
'''
import re
css_path='/tmp/claude-0/car5/p2.css'
c=open(css_path).read()
if '.bignum' not in c: open(css_path,'w').write(c+EXTRA_CSS)
c2=open(css_path).read()
if '.lap{' not in c2: open(css_path,'w').write(c2+'''
.lap{position:absolute;z-index:3}.lsc{background:#111;border-radius:18px 18px 0 0;padding:14px;box-shadow:0 30px 60px rgba(0,0,0,.22)}.lsc img{display:block;width:100%;border-radius:4px}
.lbs{height:22px;background:#cfcac0;border-radius:0 0 16px 16px;margin:0 -30px}
.tab{position:absolute;z-index:4;background:#111;border-radius:28px;padding:14px;box-shadow:0 30px 60px rgba(0,0,0,.25)}.tsc img{display:block;width:100%;border-radius:12px}
.phn{position:absolute;z-index:5;background:#111;border-radius:30px;padding:9px;box-shadow:0 30px 60px rgba(0,0,0,.3)}.psc{aspect-ratio:390/760;overflow:hidden;border-radius:22px}.psc img{width:100%;display:block}
.okb{position:absolute;width:58px;height:58px;border-radius:50%;background:#1fa760;color:#fff;display:grid;place-items:center;border:4px solid #f3f0e8;z-index:6}
.rep{background:#161616;color:#e8f5ec;border-radius:4px;padding:30px 30px 20px}.rh{display:flex;gap:14px;align-items:center;font-weight:900;font-size:34px;color:#3ddc84;margin-bottom:14px}
.rl{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:15px 0;border-bottom:1.5px dashed rgba(255,255,255,.18);font-size:25px;font-weight:600}.rl b{display:flex;gap:6px;align-items:center;color:#3ddc84;font-family:'JetBrains Mono';font-size:22px;white-space:nowrap}
.score{background:#fff;padding:22px 26px}.sc{padding:16px 0;border-bottom:2px dashed #e2ddd0}.sc:last-child{border:0}.sc b{display:block;font-family:'Instrument Serif';font-style:italic;font-weight:400;font-size:84px;line-height:.9;color:#1fa760}.sc span{display:flex;gap:8px;align-items:center;font-weight:700;font-size:24px;color:#444}
''')
build('c_idee',A,len(A)); build('c_etapes',B,len(B))
