"""Trata as falas de render/vozes e monta film.ngi + request.json a partir de cenas.json."""
import json,math,sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
aqui=Path(__file__).resolve().parent; out=aqui/'render'/'b14'
(out/'voice').mkdir(parents=True,exist_ok=True)
banda=lambda a,sr,lo,hi:sosfilt(butter(3,[lo,hi],fs=sr,btype='band',output='sos'),a)
def encurta(a,sr,maximo=.3):
    """Pausas internas longas demais viram pausas de `maximo` segundos."""
    som=np.where(abs(a)>.01)[0]; fica=np.ones(len(a),bool)
    for p in np.where(np.diff(som)>maximo*sr)[0]:
        meio=int(maximo*sr/2); fica[som[p]+meio:som[p+1]-meio]=False
    return a[fica]
linhas=['@title He Kept The Light On For 40 Years','@language en','@scene place=harbor role=h weather=clear']
cenas=json.loads((aqui/'cenas.json').read_text()); tot=0; rng=np.random.default_rng(3)
for i,(op,tx,v,gap,_) in enumerate(cenas):
    a,sr=sf.read(aqui/'render'/'vozes'/f'{i:02d}.wav')
    idx=np.where(abs(a)>.01)[0]; segue=not gap   # a frase continua na cena seguinte: não mexer no corte
    a=a[max(0,idx[0]-int(.02*sr)) if not i or cenas[i-1][3] else 0:len(a) if segue else idx[-1]+int(.05*sr)]
    a=encurta(a,sr)
    if v=='radio': a=np.tanh(banda(a,sr,450,2700)*5)*.5+banda(rng.standard_normal(len(a)),sr,800,3000)*.02
    if v=='fone': a=np.tanh(banda(a,sr,350,3300)*3)*.5
    if v=='porta':
        a=sosfilt(butter(2,1500,fs=sr,output='sos'),a); b=a.copy()
        for d,g in((.07,.3),(.13,.18)): n=int(d*sr); b[n:]+=a[:-n]*g
        a=b
    sf.write(out/'voice'/f'{i:02d}.wav',a*.8/max(abs(a)) if v!='alex' else a,sr)
    h=math.ceil((len(a)/sr+(.06+gap if gap else 0))*30)
    if i==len(cenas)-1: h+=-(tot+h)%30
    tot+=h; linhas.append(f'{op} hold={h} :: {tx}')
(out/'film.ngi').write_text('\n'.join(linhas)+'\n',encoding='utf-8')
(out/'request.json').write_text(json.dumps(dict(style='B14',ratio='9:16',seconds=tot//30,story=' '.join(c[1] for c in cenas)),ensure_ascii=False,indent=1))
import textwrap
ini=0; cues=[]
for (op,tx,v,gap,nome),l in zip(cenas,linhas[3:]):
    h=int(l.split('hold=')[1].split()[0]); ls=[tx]
    if len(tx)>24:
        w=tx.split(); n=min(range(1,len(w)),key=lambda j:abs(len(' '.join(w[:j]))-len(' '.join(w[j:])))-(14 if w[j-1][-1] in '.,?:' else 0))
        ls=[' '.join(w[:n]),' '.join(w[n:])]
    cues.append(dict(id=nome,start=round(ini/30,3),end=round((ini+h)/30,3),text=tx,lines=ls)); ini+=h
(out/'cues.json').write_text(json.dumps(cues,ensure_ascii=False,indent=1))
print('segundos',tot/30)
