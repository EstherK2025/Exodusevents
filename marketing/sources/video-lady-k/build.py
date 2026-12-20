import wave,numpy as np,json,subprocess
GAP=0.35; START=0.9
segs=[];t=START;NB=[0.0,START]
for i in range(8):
    w=wave.open(f'lines/{i}.wav');sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
    # trim trailing/leading silence
    nz=np.where(np.abs(a)>0.02)[0]; a=a[max(0,nz[0]-int(.03*sr)):nz[-1]+int(.08*sr)]
    segs.append((t,a)); t+=len(a)/sr+GAP; NB.append(t)
NB[-1]=NB[-1]+2.0
total=NB[-1]; sr=22050
out=np.zeros(int(total*sr)+sr)
for s,a in segs: i=int(s*sr); out[i:i+len(a)]+=a
out=out[:int(total*sr)]

pcm=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(pcm.tobytes());w.close()
fps=30;n=int(total*fps);env=[]
for k in range(n):
    seg=out[int(k/fps*sr):int((k+1)/fps*sr)]
    env.append(float(np.sqrt(np.mean(seg**2))) if len(seg) else 0)
m=max(env); env=[round(min(1,e/(m*0.6)),3) for e in env]
json.dump({"NB":[round(x,3) for x in NB],"ENV":env,"DUR":round(total,3)},open('/tmp/claude-0/vid3/sync.json','w'))
print(NB,total)
