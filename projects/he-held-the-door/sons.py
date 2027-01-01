"""Efeitos sonoros do vídeo (batidas CC0 da Kenney + graves sintetizados), no tempo das cenas."""
import json,os,subprocess,sys
from pathlib import Path
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
S=Path(os.environ.get('SKILL',Path.home()/'.claude/skills/directing-stickman-videos'))/'assets/b-audio-library/audio'
w=Path(sys.argv[1]); R=48000; cues=json.load(open(w/'cues.json')); T=json.load(open(w/'request.json'))['seconds']
o=np.zeros(T*R+R); rng=np.random.default_rng(7)
I=[c['start'] for c in cues]+[T]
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
def seg(a,b): return I[a],I[b+1]
ronco(*seg(0,0),.30); passos(*seg(0,0),.1,.16); pedras(*seg(0,0),.5,.2)
ronco(I[2],I[10],.34); ronco(*seg(11,11),.34)
poe(I[2]+.1,k('impactMining',1,.45),.4); grave(I[2]+.1,.35); pedras(*seg(2,3),.2,.33); pedras(*seg(4,9),.45,.24); pedras(*seg(11,11),.35,.25)
range_(I[4],I[5]-I[4],.24); poe(I[5]+.08,k('impactMetal_heavy',1,.6),.45); grave(I[5]+.08,.35); range_(I[5]+.3,.6,.1)
for c in (7,8,9): passos(*seg(c,c),.085,.17); poe(I[c],k('impactBell_heavy',0,1.25),.14)
passos(*seg(10,10),.07,.2,'grass'); range_(*(I[11],I[12]-I[11]),.22,.4)
t=I[13]-20/30   # a porta bate
for n,i,tom,g in (('impactMetal_heavy',2,.42,.9),('impactPlate_heavy',1,.5,.8),('impactMining',3,.5,.5)): poe(t,k(n,i,tom),g)
grave(t,.95,70,1.8); range_(I[12],t-I[12],.12,.4); pedras(t+.3,t+.9,.25,.18)
for j in range(3):   # coração no escuro
    for d in (0,.2): grave(I[13]+.15+j*.85+d,.42 if d==0 else .3,58,.35)
b=(I[15]-I[14])*30
for j in range(3): x=I[14]+(round(b)-62+13*j)/30; poe(x,k('impactMetal_medium',j,.72),.5); poe(x,k('impactWood_heavy',1,.8),.4)
for j in range(3): poe(I[15]+.25+j*.37,k('impactMetal_light',j,.9),.16)
poe(I[18]+.35,k('impactSoft_medium',1),.3); range_(I[19]+.25,.5,.16); range_(I[20]+.1,.9,.2,.35); poe(I[20]+1.1,k('impactMetal_heavy',3,.6),.3)
poe(I[21]+.12,k('impactPlate_medium',1,.8),.45)
for j in range(8): poe(I[22]+(2+4*j)/30,k('impactPlate_medium',j%5,.75+.06*j),.34)
range_(I[23]+.1,I[24]-I[23]-.5,.3,.5); ronco(I[23],I[24],.22); passos(I[23],I[23]+.5,.07,.18,'grass'); poe(I[24]-.45,k('impactMetal_heavy',4,.55),.5); grave(I[24]-.45,.4)
poe(I[24]+.6,k('impactSoft_heavy',1),.3); poe(I[24]+.1,k('impactBell_heavy',2,1.0),.16)
sf.write(w/'sons.wav',np.tanh(o[:T*R]*.9)*.8,R)
