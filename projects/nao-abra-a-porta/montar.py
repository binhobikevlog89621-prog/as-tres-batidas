"""Gera vozes (Kokoro) e monta film.ngi + request.json a partir de cenas.json."""
import json,math,sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from kokoro_onnx import Kokoro
aqui=Path(__file__).resolve().parent; raiz=aqui.parents[1]; out=aqui/'render'/'b14'
(out/'voice').mkdir(parents=True,exist_ok=True)
V={'alex':('pm_alex',.95),'radio':('pm_santa',.95),'porta':('pf_dora',.85),'fone':('pf_dora',1.0)}
k=Kokoro(str(raiz/'.voz/modelos/kokoro-v1.0.onnx'),str(raiz/'.voz/modelos/voices-v1.0.bin'))
banda=lambda a,sr,lo,hi:sosfilt(butter(3,[lo,hi],fs=sr,btype='band',output='sos'),a)
linhas=['@title Nao Abra a Porta','@language en','@scene place=market role=h weather=clear']
cenas=json.loads((aqui/'cenas.json').read_text()); tot=0; rng=np.random.default_rng(3)
for i,(op,tx,v,gap) in enumerate(cenas):
    voz,vel=V[v]; a,sr=k.create(tx,voice=voz,speed=vel,lang='pt-br')
    idx=np.where(abs(a)>.01)[0]; a=a[max(0,idx[0]-480):idx[-1]+1200]
    if v=='radio': a=np.tanh(banda(a,sr,450,2700)*5)*.5+banda(rng.standard_normal(len(a)),sr,800,3000)*.02
    if v=='fone': a=np.tanh(banda(a,sr,350,3300)*3)*.5
    if v=='porta':
        a=sosfilt(butter(2,1500,fs=sr,output='sos'),a); b=a.copy()
        for d,g in((.07,.3),(.13,.18)): n=int(d*sr); b[n:]+=a[:-n]*g
        a=b
    sf.write(out/'voice'/f'{i:02d}.wav',a*.8/max(abs(a)),sr)
    h=max(30,math.ceil((len(a)/sr+.06+gap)*30))
    if i==len(cenas)-1: h+=-(tot+h)%30
    tot+=h; linhas.append(f'{op} hold={h} :: {tx}')
(out/'film.ngi').write_text('\n'.join(linhas)+'\n',encoding='utf-8')
(out/'request.json').write_text(json.dumps(dict(style='B14',ratio='9:16',seconds=tot//30,story=' '.join(c[1] for c in cenas)),ensure_ascii=False,indent=1))
import textwrap
ini=0; cues=[]
for (op,tx,v,gap),l in zip(cenas,linhas[3:]):
    h=int(l.split('hold=')[1].split()[0]); ls=[tx]
    if len(tx)>24:
        w=tx.split(); n=min(range(1,len(w)),key=lambda j:abs(len(' '.join(w[:j]))-len(' '.join(w[j:])))-(14 if w[j-1][-1] in '.,?:' else 0))
        ls=[' '.join(w[:n]),' '.join(w[n:])]
    cues.append(dict(start=round(ini/30,3),end=round((ini+h)/30,3),text=tx,lines=ls)); ini+=h
(out/'cues.json').write_text(json.dumps(cues,ensure_ascii=False,indent=1))
print('segundos',tot/30)
