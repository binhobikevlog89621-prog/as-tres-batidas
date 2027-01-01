"""Efeitos sonoros do vídeo (sons CC0 da biblioteca + síntese), no tempo das cenas."""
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
def em(i,u): return I[i]+(F[i]-I[i])*u   # instante dentro da cena (0..1)
def fundo(a,t0,t1,g,e=.25,lo=None,hi=None):   # som contínuo em laço, com entrada e saída suaves
    n=int((t1-t0)*R); m=min(4800,len(a)//4); f=np.linspace(0,1,m); b=a[:-m].copy(); b[:m]=a[:m]*f+a[-m:]*(1-f); x=np.tile(b,n//len(b)+1)[:n]   # emenda sem estalo
    if lo: x=banda(x,lo,hi); x/=max(1e-6,abs(x).max())
    u=np.arange(n)/R; poe(t0,x*np.minimum(1,np.minimum(u/e,(t1-t0-u)/e)),g)
CHUVA=None; AGUA=None; TROVAO=None
def vento(t0,t1,g):
    n=int((t1-t0)*R); u=np.arange(n)/R; x=banda(rng.standard_normal(n),220,620); x/=abs(x).max(); poe(t0,x*(.55+.45*np.sin(2*np.pi*.27*u+1))*np.minimum(1,np.minimum(u/.4,(t1-t0-u)/.4)),g)
def ondas(t0,t1,cada,g):   # cada onda sobe e quebra
    t=t0
    while t<t1-.4:
        d=min(1.7,t1-t); n=int(d*R); u=np.arange(n)/R; x=banda(rng.standard_normal(n),90,1500); x/=abs(x).max(); poe(t,x*np.sin(np.pi*u/d)**2.2,g*(.7+.3*rng.random())); t+=cada*(.8+.4*rng.random())
def trovao(t,g): poe(t,TROVAO,g); grave(t,g*.9,62,1.6)
def splash(t,g,i=3): poe(t,le(f'rubberduck-water-40/splash_{i:02d}.ogg',.8),g)
def sino(t,g,f0=660,d=1.5):
    u=np.arange(int(d*R))/R; poe(t,sum(a*np.sin(2*np.pi*f0*m*u)*np.exp(-u*(2.5+m)) for m,a in ((1,1),(2.01,.45),(3.02,.2))),g)
def remo(t0,t1,cada,g):
    t=t0; j=0
    while t<t1-.3: poe(t,le('rubberduck-general-100-2/sfx100v2_wood_0%d.ogg'%(1+j%4),.7),g*.5); splash(t+.2,g,(1,4,7,9)[j%4]); t+=cada; j+=1
def estalo(t,g,tom=.8): poe(t,le('rubberduck-general-100-2/sfx100v2_switch_01.ogg',tom),g)
def zumbido(t0,t1,g,f0=120):   # lâmpada fluorescente
    n=int((t1-t0)*R); u=np.arange(n)/R; x=sum(a*np.sin(2*np.pi*f0*m*u) for m,a in ((1,.7),(2,1),(3,.35),(5,.18)))*(.85+.15*np.sin(2*np.pi*7.3*u)); poe(t0,x*np.minimum(1,np.minimum(u/.06,(t1-t0-u)/.06)),g)
def motor(t0,t1,g):   # o elevador andando
    ronco(t0,t1,g); zumbido(t0,t1,g*.10,58)
def faisca(t,g):
    n=int(.09*R); x=banda(rng.standard_normal(n),1800,7000); poe(t,x/abs(x).max()*np.exp(-np.arange(n)/R*40),g)
def coracao(t0,t1,g,cada=.8):
    t=t0
    while t<t1-.3: grave(t,g,58,.35); grave(t+.19,g*.7,58,.35); t+=cada
def porta(t0,d,g): range_(t0,d,g*.45,.34); ronco(t0,t0+d,g); golpe(t0+d,g*1.5,.6)
def agudo(t,d,g,f0=1500):   # corda de violino desafinando
    n=int(d*R); u=np.arange(n)/R; x=sum(np.sin(2*np.pi*f0*m*u*(1+.012*np.sin(2*np.pi*6*u))) for m in (1,1.06,1.122,.944)); poe(t,x/4*np.sin(np.pi*np.minimum(1,u/d))**.7,g)
def clique(t,g,tom=1): poe(t,le('rubberduck-general-100-2/sfx100v2_switch_02.ogg',tom),g)
def ding(t,g,f0=880): sino(t,g,f0,1.6)
fr=lambda i,f: I[i]+f/30
N=lambda i: round((F[i]-I[i])*30)
# gancho: a piscada tem som
motor(0,F['pisca'],.16); zumbido(0,F['pisca'],.018)
for u in (.40,.62): t=fr('pisca',int(N('pisca')*u)); clique(t,.4,.6); grave(t,.5,64,.5); faisca(t-.1,.10)
agudo(fr('pisca',int(N('pisca')*.62)),1.1,.05)
porta(em('ficou',.15),(F['ficou']-I['ficou'])*.62,.34)
# saguão
passos(I['entrega'],F['entrega'],.30,.24); t=I['entrega']
while t<F['r3']: clique(t,.07,1.6); t+=1   # relógio de parede
poe(I['braco']+.08,k('impactSoft_heavy',1,1),.45); grave(I['braco']+.08,.4)
for c in ('r1','r2','r3'): poe(I[c]+.1,k('impactWood_light',1,.8),.16)
grave(I['r2b']+.1,.5,55,1.4); zumbido(I['r2b'],F['r2b'],.03,90); agudo(em('r3',.55),.9,.03,1250)
t=em('sobe',.44)+(F['sobe']-I['sobe'])*.56*.35; porta(t,(F['sobe']-I['sobe'])*.56*.55,.30)
# os andares
motor(I['conta'],I['treze'],.24)
for j in range(3): ding(I['conta']+j*(F['conta']-I['conta'])*.3+.02,.11,880)
ding(I['treze']+.04,.2,415); golpe(I['treze']+.04,.55,.45); zumbido(I['treze'],F['treze'],.04,98); [faisca(I['treze']+x,.2) for x in (.1,.35,.5)]; t=fr('treze',int(N('treze')*.5)+14); poe(t,k('impactPlank_medium',1,1.1),.5); poe(t,k('impactSoft_medium',1),.3)
# o corredor que não existe
range_(I['abre']+.07,(F['abre']-I['abre'])*.36,.16,.3); ronco(I['abre'],em('abre',.44),.26); zumbido(em('abre',.1),F['botao'],.022); vento(em('abre',.1),F['botao'],.13)
m=F['abre']-em('abre',.44)
for u in (.45,.68): t=em('abre',.44)+m*u; clique(t,.4,.6); grave(t,.5,64,.5)
coracao(em('abre',.6),F['roupa'],.42,.85)
for j in (0,1): poe(I['dilema']+j*(F['dilema']-I['dilema'])*.5+.02,k('impactPlate_heavy',j,.7),.34); grave(I['dilema']+j*(F['dilema']-I['dilema'])*.5,.35)
for i in ('corredor','roupa'): [faisca(I[i]+x/30,.16) for x in range(4,N(i),21)]
agudo(em('roupa',.55),1.0,.07,1180); grave(em('roupa',.6),.6,50,1.3)
T_=(F['perto']-I['perto'])/4.2
for j in range(4): t=I['perto']+j*T_; faisca(t,.34); poe(t+.13,k('impactPunch_heavy',j,.55),.4+.1*j); grave(t+.13,.45+.14*j,66,.8); agudo(t+.13,.35,.03+.012*j,1100+170*j)
coracao(I['perto'],F['botao'],.45,.48)
t=I['botao']
while t<em('botao',.64): clique(t+.13,.5,1.1); poe(t+.13,k('impactPlate_light',1,1.2),.2); t+=8/30
t=em('botao',.66); d=F['botao']-t+(F['fechou']-I['fechou'])*.24; range_(t,d,.2,.34); golpe(t+d,.8,.55); poe(t+d+.04,k('impactPunch_heavy',2,.5),.5)
# a luz apaga: tudo some junto
motor(I['fechou']+.5,em('apaga',.22),.16); [faisca(em('apaga',x),.3) for x in (.03,.1,.17)]; t=em('apaga',.24); clique(t,.7,.5); grave(t,.8,60,1.4)
d=F['apaga']-t; coracao(t+.35,t+d*.40,.34,.7); grave(t+d*.43,.5,44,1.2); agudo(t+d*.60,d*.40,.085,1620)
clique(I['volta']+.06,.6,.9); faisca(I['volta']+.13,.25); zumbido(I['volta'],F['naosorri'],.022); motor(I['volta'],F['naosorri'],.15)
agudo(em('sorri',.28),(F['sorri']-I['sorri'])*.7,.06,990); grave(em('naosorri',.05),.6,52,1.3); coracao(I['naosorri']+.3,F['naosorri'],.4,.5)
ding(I['sai']+.03,.17); porta(em('sai',.22),(F['sai']-I['sai'])*.26,.24); passos(em('sai',.52),F['sai'],.24,.24)
# os murros no vidro, abafados
j=0
while I['vidro']+(j*np.pi/.42)/30<F['vidro']-.1:
    t=I['vidro']+(j*np.pi/.42)/30; poe(t,k('impactGlass_heavy',j%5,.45),.34); poe(t,k('impactSoft_heavy',j%5,.7),.55); grave(t,.35,80,.4); j+=1
grave(I['camisa']+.05,.45,50,1.3); poe(I['letras']+.02,k('impactPunch_heavy',1,.5),.5); grave(I['letras']+.02,.8,58,1.8); agudo(I['letras']+.05,1.4,.05,1320)
motor(I['proximo'],T-.05,.15); ding(I['proximo']+.05,.1); faisca(em('proximo',.55),.3); faisca(em('proximo',.6),.2); zumbido(I['proximo'],T-.02,.018)
for u in (.38,.62): t=fr('final',int(N('final')*u)); clique(t,.45,.6); grave(t,.6,64,.5)
agudo(em('final',.64),(F['final']-I['final'])*.34,.06)
sf.write(w/'sons.wav',np.tanh(o[:T*R]*.9)*.8,R)
# trilha: suspense, silêncio no apagão, suspense
m=np.zeros((T*R,2))
def musica(n,ss,t0,t1,nivel,ent,sai):
    d=t1-t0; raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',str(S/f'music/bgm-{n}.mp3'),'-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,np.float32).reshape(-1,2).copy(); a*=nivel/np.sqrt(np.mean(a**2)); u=np.arange(len(a))/R; a*=(np.minimum(1,u/ent)*np.minimum(1,np.maximum(0,d-u)/sai))[:,None]
    i=int(t0*R); a=a[:len(m)-i]; m[i:i+len(a)]+=a
musica('classic-horror-1',16.5,0,I['entrega']+.1,.06,.02,.3); musica('darkest-child',0,I['entrega'],I['treze']+.06,.06,.4,.05)
musica('classic-horror-1',22,I['abre'],F['fechou']-.5,.065,.6,.5)
musica('darkest-child',24,I['sorri'],I['letras']+.02,.065,.6,.05); musica('classic-horror-1',68,I['pergunta']-.35,T,.06,.4,.25)
sf.write(w/'musica.wav',np.clip(m,-1,1),R)
