import sys, json, wave, subprocess, os, numpy as np
exec(open('/tmp/claude-0/car2/gen.py').read().split("def ic(")[0])
I['insta']='<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>'
I['alert']='<path d="M12 3l9.5 17h-19z"/><path d="M12 10v4M12 17v.5"/>'
I['x']='<path d="M6 6l12 12M18 6L6 18"/>'
I['img']='<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 17l-5-5-8 8"/>'
I['eye']='<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
I['pointer']='<path d="M9 11V5a2 2 0 1 1 4 0v6"/><path d="M13 10a2 2 0 1 1 4 0v2"/><path d="M17 11a2 2 0 1 1 4 0v4a6 6 0 0 1-6 6h-2a6 6 0 0 1-5-3l-3-5a2 2 0 0 1 3-2l2 2"/>'
I['map']='<path d="M9 4l-6 2v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>'
def ic(n,sz=22,sw=2.2): return f'<svg viewBox="0 0 24 24" width="{sz}" height="{sz}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'
S='/tmp/claude-0/car3/shots/'
TTS='/tmp/claude-0/tts'

def card(i,title,body): return f'<div class="card" id="c{i}"><div class="num">{i}</div><div class="ct">{title}</div>{body}</div>'

EPS={
1: dict(title="3 signes qu'un courriel est une <em>arnaque.</em>", lines=[
 dict(v="Coucou, c'est Léidi Ké ! Aujourd'hui : trois signes qu'un courriel est une arnaque.", fr="3 signes qu'un courriel est une <em>arnaque.</em>", en=["Hi, it's Lady K!","Today: 3 signs an email is a scam."], g='wave'),
 dict(v="Un : ça presse ! Votre compte sera bloqué dans une heure… Les escrocs veulent vous faire paniquer.", fr="1. Ça presse ! <em>Urgence = danger.</em>", en=["One: it's urgent!","“Your account will be locked in one hour…”","Scammers want you to panic."], g='point'),
 dict(v="Deux : l'adresse est bizarre. Regardez bien l'expéditeur : une seule lettre peut changer.", fr="2. L'adresse <em>est bizarre.</em>", en=["Two: the address looks odd.","Check the sender: one letter can change."], g='point'),
 dict(v="Trois : on vous demande un mot de passe ou une carte. Une vraie entreprise ne fait jamais ça par courriel.", fr="3. On vous demande <em>vos infos.</em>", en=["Three: they ask for a password or a card.","A real company never does that by email."], g='point'),
 dict(v="Un doute ? Ne cliquez pas ! Et pour former votre équipe, écrivez-nous.", fr="Un doute ? <em>Ne cliquez pas !</em>", en=["In doubt? Don't click!","Want to train your team? Write to us."], g='end')],
 cards=[
 card(1,"Ça presse !",f'<div class="box"><div class="row red" style="font-weight:900;font-size:15px">{ic("alert",20)} URGENT</div><div style="font-weight:700;font-size:17px;margin-top:6px">Votre compte sera bloqué dans <span class="red">1 h</span></div><div data-at="1.2" class="row red" style="margin-top:10px;font-family:JetBrains Mono;font-weight:700;font-size:26px">{ic("clock",26)} 00:59:59</div></div>'),
 card(2,"L'adresse est bizarre",f'<div class="box"><div style="font-size:13px;color:#777">De :</div><div style="font-family:JetBrains Mono;font-weight:700;font-size:15px;margin-top:4px">service@paypa<span data-at="1.0" style="display:inline-block;color:#fff;background:#e5484d;border-radius:6px;padding:0 4px">1</span>-securite.com</div><div data-at="1.8" class="row" style="margin-top:12px;font-size:14px;font-weight:700;color:#555">{ic("eye",18)} un « 1 » à la place du « l »</div></div>'),
 card(3,"On demande vos infos",f'<div class="box"><div style="font-weight:700;font-size:15px">Confirmez votre identité</div><div style="margin-top:8px;border:1.5px solid #ddd;border-radius:8px;padding:8px;font-size:13px;color:#999">Mot de passe</div><div style="margin-top:6px;border:1.5px solid #ddd;border-radius:8px;padding:8px;font-size:13px;color:#999">N° de carte</div><div class="stamp" data-at="1.4" data-rot="rotate(-12deg)" style="left:40px;top:40px">JAMAIS PAR COURRIEL</div></div>')]),
2: dict(title="Votre site passe-t-il <em>le test du téléphone ?</em>", lines=[
 dict(v="Coucou, c'est Léidi Ké ! Petit test : votre site est-il agréable sur téléphone ?", fr="Votre site passe-t-il <em>le test du téléphone ?</em>", en=["Hi, it's Lady K!","Quick test: does your website work well on a phone?"], g='wave'),
 dict(v="Un : le texte se lit sans zoomer.", fr="1. Ça se lit <em>sans zoomer.</em>", en=["One: you can read the text without zooming."], g='point'),
 dict(v="Deux : les boutons sont assez gros pour le pouce.", fr="2. Des boutons <em>pour le pouce.</em>", en=["Two: buttons are big enough for your thumb."], g='point'),
 dict(v="Trois : la page s'ouvre en moins de trois secondes.", fr="3. Ça s'ouvre <em>en moins de 3 s.</em>", en=["Three: the page loads in under three seconds."], g='point'),
 dict(v="Aujourd'hui, la plupart des visiteurs arrivent par téléphone. Un seul non ? On peut arranger ça !", fr="Un seul non ? <em>On arrange ça !</em>", en=["Today, most visitors come from a phone.","Just one no? We can fix that!"], g='end')],
 cards=[
 card(1,"Lisible sans zoomer",f'<div class="box"><div style="font-weight:900;font-size:24px;line-height:1.05">Bienvenue !</div><div style="font-size:16px;margin-top:6px;color:#444">Un texte clair, une bonne taille.</div><div data-at="1.0" class="row grn" style="margin-top:10px;font-weight:900">{ic("check",22,3)} Lisible</div></div>'),
 card(2,"Boutons pour le pouce",f'<div class="box" style="text-align:center"><div style="background:#1fa760;color:#fff;font-weight:900;font-size:20px;border-radius:99px;padding:16px">Réserver</div><div data-at="0.9" style="color:#1fa760;margin-top:10px;display:inline-block">{ic("pointer",46,2)}</div></div>'),
 card(3,"Moins de 3 secondes",f'<div class="box"><div class="row" style="font-family:JetBrains Mono;font-weight:700;font-size:30px">{ic("clock",30)} <span>1,8 s</span></div><div style="height:12px;border-radius:99px;background:#eee;margin-top:12px;overflow:hidden"><div data-at="0.3" style="height:100%;width:60%;background:#1fa760;transform-origin:left"></div></div><div data-at="1.2" class="row grn" style="margin-top:10px;font-weight:900">{ic("zap",20)} Rapide</div></div>')]),
3: dict(title="Vous vous mariez ? <em>Pourquoi un site.</em>", lines=[
 dict(v="Coucou, c'est Léidi Ké ! Vous vous mariez ? Voici pourquoi un site de mariage change tout.", fr="Vous vous mariez ? <em>Pourquoi un site ?</em>", en=["Hi, it's Lady K! Getting married?","Here's why a wedding website changes everything."], g='wave'),
 dict(v="Un : toutes les infos au même endroit. Programme, lieux, plan d'accès.", fr="1. Tout <em>au même endroit.</em>", en=["One: all the info in one place.","Schedule, venues, directions."], g='point'),
 dict(v="Deux : vos invités répondent en un clic, et vous suivez tout en direct.", fr="2. Les réponses <em>en un clic.</em>", en=["Two: guests RSVP in one click,","and you track everything live."], g='point'),
 dict(v="Trois : après le grand jour, la galerie photo reste en souvenir.", fr="3. Les souvenirs <em>restent.</em>", en=["Three: after the big day,","the photo gallery stays as a keepsake."], g='point'),
 dict(v="Vous voulez le vôtre ? Le lien est dans la bio !", fr="Vous voulez le vôtre ? <em>Lien en bio !</em>", en=["Want yours? The link is in the bio!"], g='end')],
 cards=[
 card(1,"Tout au même endroit",f'<div class="box" style="padding:10px"><div style="height:250px;overflow:hidden;border-radius:10px"><img src="file:///tmp/claude-0/car5/wed-2.png" style="width:100%"></div></div>'),
 card(2,"RSVP en un clic",f'<div class="box"><div style="font-weight:700;font-size:15px">Serez-vous des nôtres ?</div><div class="row" style="margin-top:10px;gap:8px"><div style="flex:1;text-align:center;background:#1fa760;color:#fff;font-weight:900;border-radius:10px;padding:10px">Avec joie</div><div style="flex:1;text-align:center;border:2px solid #ddd;font-weight:700;border-radius:10px;padding:8px;color:#777">Avec regret</div></div><div data-at="1.2" class="row grn" style="margin-top:12px;font-weight:900;font-size:20px">{ic("check",22,3)} 48 réponses</div></div>'),
 card(3,"Les souvenirs restent",f'<div class="box"><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px">'+''.join(f'<div data-at="{0.2+k*0.15:.2f}" style="aspect-ratio:1;border-radius:8px;background:{c};display:grid;place-items:center;color:#fff">{ic("img",22)}</div>' for k,c in enumerate(['#7a1f2b','#1fa760','#e2b13c','#2a2a2a','#a8384a','#3ddc84']))+'</div><div class="row" style="margin-top:10px;font-weight:700;font-size:15px;color:#555">' + ic("heart",18) + ' Galerie après le jour J</div></div>')]),
}

def tts(ep,redo=True):
    d=f'/tmp/claude-0/ep/e{ep}'; os.makedirs(d,exist_ok=True)
    for i,l in (enumerate(EPS[ep]["lines"]) if redo else []):
        open(f'{d}/{i}.txt','w').write(l['v'])
        subprocess.run([f'{TTS}/venv/bin/python','-m','piper','-m',f'{TTS}/fr_FR-siwis-medium.onnx','--length-scale','0.92','-i',f'{d}/{i}.txt','-f',f'{d}/{i}.wav'],check=True,capture_output=True)
    GAP=0.4;START=0.6;t=START;NB=[0.0,START];segs=[]
    for i in range(len(EPS[ep]['lines'])):
        w=wave.open(f'{d}/{i}.wav');sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
        nz=np.where(np.abs(a)>0.02)[0];a=a[max(0,nz[0]-int(.03*sr)):nz[-1]+int(.08*sr)]
        segs.append((t,a));t+=len(a)/sr+GAP;NB.append(t)
    NB[-1]+=2.4;total=NB[-1]
    out=np.zeros(int(total*sr)+sr)
    for s,a in segs:i=int(s*sr);out[i:i+len(a)]+=a
    out=out[:int(total*sr)]
    w=wave.open(f'{d}/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes());w.close()
    env=[];fps=30
    for k in range(int(total*fps)):
        seg=out[int(k/fps*sr):int((k+1)/fps*sr)];env.append(float(np.sqrt(np.mean(seg**2))) if len(seg) else 0)
    m=max(env);env=[round(min(1,e/(m*0.6)),3) for e in env]
    return dict(NB=[round(x,3) for x in NB],ENV=env,DUR=round(total,3))

def html(ep,sync):
    E=EPS[ep];h=open('/tmp/claude-0/ep/ep.html').read()
    h=h.replace('__EP__',str(ep)).replace('__TITLE__',E['title']).replace('__CARDS__','\n'.join(E['cards']))
    h=h.replace('__CHAR__',open('/tmp/claude-0/vid3/char.svg').read())
    for n in ['globe','mail','insta']: h=h.replace(f'__IC_{n}__',ic(n,20))
    h=h.replace('__SYNC__',json.dumps(sync)).replace('__DATA__',json.dumps(dict(lines=[dict(fr=l['fr'],en=l['en'],g=l['g']) for l in E['lines']]),ensure_ascii=False))
    open(f'/tmp/claude-0/ep/e{ep}/ep.html','w').write(h)

if __name__=='__main__':
    for ep in map(int,sys.argv[1:]):
        s=tts(ep); html(ep,s); print(ep,s['DUR'],s['NB'])
