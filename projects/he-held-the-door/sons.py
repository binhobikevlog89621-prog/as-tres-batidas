"""Efeitos sonoros do vídeo (batidas CC0 da Kenney + graves sintetizados), no tempo das cenas."""
import json,os,subprocess,sys
from pathlib import Path
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
S=Path(os.environ.get('SKILL',Path.home()/'.claude/skills/directing-stickman-videos'))/'assets/b-audio-library/audio'
w=Path(sys.argv[1]); R=48000; cues=json.load(open(w/'cues.json')); T=json.load(open(w/'request.json'))['seconds']
o=np.zeros(T*R+R); rng=np.random.default_rng(7)
I={c["id"]:c["start"] for c in cues}; F={c["id"]:c["end"] for c in cues}
def le(n,tom=1.0):
    raw=subprocess.run(['ffmpeg','-v','error','-i',str(S/n),'-af',f'asetrate={int(44100*tom)},aresample={R}','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,np.float32).copy(); return a/max(1e-6,abs(a).max())
def poe(t,a,g=1):
    i=int(max(0,t)*R); a=a[:len(o)-i]; o[i:i+len(a)]+=a*g
def k(n,i,tom=1.0): return le(f'kenney-impact/{n}_00{i}.ogg',tom)
def banda(a,lo,hi): return sosfilt(butter(2,[lo,hi],fs=R,btype='band',output='sos'),a)
def ronco(t0,t1,g):
    n=int((t1-t0)*R); a=banda(rng.standard_normal(n),35,140); a/=abs(a).max(); u=np.arange(n)/R
    a*=(.7+.3*np.sin(2*np.pi*2.3*u))*np.minimum(1,np.minimum(u/.15,(t1-t0-u)/.25)); poe(t0,a,g)
def grave(t,g,f0=75,d=1.1):
    u=np.arange(int(d*R))/R; poe(t,np.sin(2*np.pi*(f0*u-f0*.3*u*u))*np.exp(-4.5*u/d),g)
def range_(t,d,g,tom=.45):   # aço raspando
    n=int(d*R); u=np.arange(n)/R; a=banda(rng.standard_normal(n),260*tom*2,900*tom*2)*(np.sin(2*np.pi*(38+9*np.sin(5*u))*u)>0); a/=abs(a).max(); poe(t,a*np.sin(np.pi*u/d)**.6,g)
def pedras(t0,t1,cada,g):
    t=t0+.1
    while t<t1-.1: poe(t,k('impactMining',rng.integers(0,5),.6+.3*rng.random()),g*(.5+.5*rng.random())); t+=cada*(.6+.8*rng.random())
def passos(t0,t1,cada,g,piso='concrete'):
    t=t0
    while t<t1-.05: poe(t,k('footstep_'+piso,rng.integers(0,5)),g*(.6+.4*rng.random())); t+=cada*(.7+.6*rng.random())
def q(i): return I[i],F[i]
def golpe(t,g,tom=.6): poe(t,k('impactMetal_heavy',1,tom),g); grave(t,g*.75)
# gancho: ferro rangendo, tremor e passos
ronco(0,F['gancho3'],.34); golpe(.0,.3,.55); range_(.1,.9,.2,.4); passos(I['gancho1']+.3,F['gancho2'],.085,.17); pedras(0,F['gancho3'],.45,.2); golpe(I['gancho2']+(F['gancho2']-I['gancho2'])*.57,.4); range_(I['gancho3']+.2,.9,.12,.38)
# a rachadura: estalos no silêncio
for d,g in ((.02,.5),(.22,.3),(.4,.42),(.62,.5),(.85,.35)): poe(I['rachadura']+d,k('impactPlank_medium',int(d*10)%5,.55),g); poe(I['rachadura']+d+.03,k('impactMining',int(d*7)%5,1.2),g*.4)
ronco(I['rachadura']+.7,F['rachadura'],.25)
ronco(I['desaba'],F['pega'],.4); t=I['desaba']+.15; poe(t,k('impactMining',1,.45),.5); grave(t,.5); pedras(*q('desaba'),.16,.4); poe(F['desaba']-.16,k('impactMining',3,.4),.6); grave(F['desaba']-.16,.55)
pedras(I['saida'],F['fechando'],.3,.28); passos(I['saida'],F['fechando'],.09,.15); range_(I['saida']+.2,F['fechando']-I['saida']-.2,.2,.42)
for j in range(4): poe(I['saida']+.1+j*.4,k('impactBell_heavy',1,1.9),.1)
golpe(I['pega']+.3,.55,.5); poe(I['pega']+.3,k('impactPlate_heavy',1,.55),.5); range_(I['pega']+.45,.5,.15)
ronco(I['vai'],F['bracos'],.3); pedras(I['vai'],F['bracos'],.5,.2)
for c in ('dez','cinquenta','noventa'): passos(*q(c),.085 if c!='noventa' else .055,.17); poe(I[c],k('impactBell_heavy',0,1.25),.14)
range_(I['noventa']+.1,.8,.14)
t=I['travada']+(F['travada']-I['travada'])*.45+.13; poe(t,k('impactMining',2,.7),.55); grave(t,.3)
passos(I['todos99']+.02,I['todos99']+.55,.11,.24); poe(I['todos99']+(F['todos99']-I['todos99'])*.35,k('impactBell_heavy',2,1.5),.22)
passos(*q('fogem'),.065,.2,'grass'); range_(I['bracos']+.2,F['bracos']-I['bracos'],.24,.4)
t=F['bate']-24/30   # a porta bate, e a música some junto
range_(I['bate'],t-I['bate'],.14,.4)
for n,i,tom,g in (('impactMetal_heavy',2,.42,.95),('impactPlate_heavy',1,.5,.85),('impactMining',3,.5,.5)): poe(t,k(n,i,tom),g)
grave(t,1,70,1.9); pedras(t+.3,t+.8,.25,.16)
ronco(F['bate']-.2,F['batidas'],.07)
for a in ('chama','ninguem'):   # coração no escuro
    x=I[a]+.1
    while x<F[a]-.3: grave(x,.4,58,.35); grave(x+.2,.28,58,.35); x+=.85
for j in range(3): poe(I['chama']+.12+j*.34,k('impactPunch_heavy',j,.7),.3)
b=F['batidas']-52/30
for j in range(3): x=b+13*j/30; poe(x,k('impactMetal_medium',j,.72),.55); poe(x,k('impactWood_heavy',1,.8),.42)
poe(I['seguro']+.95,k('impactSoft_medium',1),.3); range_(I['puxa']+.15,1.3,.18,.4); range_(I['naomexe'],.6,.14,.34); poe(I['naomexe']+.62,k('impactMetal_heavy',3,.6),.35)
passos(I['viram'],I['viram']+1.0,.1,.13,'grass')
golpe(I['mao1']+.12,.4,.8); poe(I['mao1']+.12,k('impactPlate_medium',1,.8),.5)
for j in range(9): poe(I['mao10']+(3+2.4*j)/30,k('impactPlate_medium',j%5,.7+.05*j),.36)
passos(I['mao99'],I['mao99']+.9,.06,.18,'grass'); ronco(I['mao99']+.4,F['sobe']-.5,.26); range_(I['mao99']+.5,F['sobe']-I['mao99']-1.1,.26,.5)
poe(F['sobe']-.55,k('impactMetal_heavy',4,.55),.55); grave(F['sobe']-.55,.45); passos(F['sobe']-.9,F['sobe']-.1,.12,.2); poe(I['abraco']+.05,k('impactSoft_heavy',1),.3)
sf.write(w/'sons.wav',np.tanh(o[:T*R]*.9)*.8,R)
# trilha por momento: tensão -> silêncio no escuro -> piano triste -> orquestra -> piano
m=np.zeros((T*R,2))
def musica(n,ss,t0,t1,nivel,ent,sai):
    d=t1-t0; raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',str(S/f'music/bgm-{n}.mp3'),'-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,np.float32).reshape(-1,2).copy(); a*=nivel/np.sqrt(np.mean(a**2)); u=np.arange(len(a))/R; a*=(np.minimum(1,u/ent)*np.minimum(1,np.maximum(0,d-u)/sai))[:,None]
    i=int(t0*R); a=a[:len(m)-i]; m[i:i+len(a)]+=a
bt=F['bate']-24/30
musica('impact-moderato',5,0,I['rachadura']+.1,.085,.02,.12); musica('impact-moderato',12,I['desaba']-.1,bt+.02,.095,.15,.03)
musica('heartbreaking',0,b+1.2,I['mao1']+.4,.08,.8,.5); musica('five-armies',27,I['mao1'],I['abraco']+.9,.105,.35,1.1); musica('heartbreaking',30,I['abraco']-.1,T,.1,.9,.9)
sf.write(w/'musica.wav',np.clip(m,-1,1),R)
