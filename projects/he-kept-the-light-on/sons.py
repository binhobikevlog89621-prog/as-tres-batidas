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
CHUVA=le('rubberduck-water-40/loop_rain.ogg'); AGUA=le('rubberduck-water-40/loop_water_01.ogg'); TROVAO=le('rubberduck-general-100-2/sfx100v2_thunder_01.ogg',.8)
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
temp=[(0,F['nomar'],.20),(I['pai'],F['volta'],.19)]
for a,b,g in temp: fundo(CHUVA,a,b,g); vento(a,b,g*1.1); ondas(a,b,1.5,g*1.25)
# gancho: a luz pisca e morre
sino(.04,.2,440); trovao(em('nunca',.7),.4)
x=em('apaga',.34); estalo(x,.5); estalo(x+.2,.4,.7); estalo(x+.4,.55,.5); grave(x+.4,.6,55,1.2); trovao(em('apaga',.68),.42); trovao(I['nomar']+.06,.2); remo(I['nomar']+.2,F['nomar'],.63,.24)
# quarenta anos: passos na escada, a lâmpada, o cais
for j in range(5): poe(em('escada',(j+.3)/4.4),k('footstep_concrete',j%5,.9),.3)
estalo(em('guia',.25),.45,.7); poe(em('guia',.25)+.05,k('impactBell_heavy',0,1.1),.12); fundo(AGUA,em('guia',.5),F['cais'],.10); passos(*q('cais'),.17,.22,'wood'); sino(em('cais',.05),.06,520)
for t in (I['janela']+.25,): sino(t,.07,990,1)
for j in (9,21): estalo(I['pisca']+j/30,.3,1.3); sino(I['pisca']+j/30,.07,990,.8)
for j in (43,55): estalo(I['pisca']+j/30,.35,.7); sino(I['pisca']+j/30,.08,495,1)
fundo(AGUA,I['janela'],F['pisca'],.07)
# a tempestade
trovao(em('pai',.2),.42); passos(em('pai',.2),em('pai',.58),.15,.3,'wood')
splash(em('parte',.3),.35,8); trovao(em('parte',.5),.3); remo(I['parte'],F['parte'],.45,.28); splash(em('parte',.75),.45,11)
splash(I['acha']+.05,.45,5); poe(em('acha',.34),k('impactSoft_heavy',1,.9),.5); splash(em('acha',.7),.35,12)
t=em('raio',.6); trovao(t,.9); poe(t,k('impactMining',1,.5),.8); poe(t,k('impactGlass_heavy',0,.8),.6); poe(t+.07,k('impactGlass_heavy',2,.7),.5); grave(t,.9,70,1.9); [poe(t+.35+j*.16,k('impactGlass_light',j%5,.9),.2) for j in range(5)]
trovao(em('breu',.45),.2); ronco(I['breu'],F['breu'],.12); splash(em('breu',.5),.35,14); [grave(x+y,.38,58,.35) for x in (em('breu',.08),em('breu',.3)) for y in (0,.2)]
for u in (.5,.68): estalo(em('sinal',u),.4,1.3); sino(em('sinal',u)+.2,.07,990,.8)
for u in (.55,.72): sino(em('pequeno',u),.04,990,.7)
# as portas, a vila acordando
for j in range(3):
    t=em('portas',.03+j*.28)
    for m in range(3): poe(t+m*.085,k('impactWood_heavy',m,.85),.42)
    poe(em('portas',.17+j*.28),le('rubberduck-general-100-2/sfx100v2_door_0%d.ogg'%(j+1)),.4)
passos(*q('portas'),.13,.22)
estalo(I['luz1']+5/30,.55,1); sino(I['luz1']+5/30,.13,523)
for j in range(6): estalo(I['luz2']+(4+j*3.1)/30,.3,1+.05*j); sino(I['luz2']+(4+j*3.1)/30,.09,523*(1,1.125,1.25,1.335,1.5,1.68)[j],1)
for j in range(12): estalo(em('luz3',.7*j/12),.2,1+.04*j); sino(em('luz3',.7*j/12),.05,523*2**((0,4,7,12)[j%4]/12),.9)
sino(em('ve',.45),.16,392,2)
# as duas piscadas: a vila inteira apaga e acende
for j in (20,36): grave(I['duas']+j/30,.75,60,.7); estalo(I['duas']+j/30,.6,.5); sino(I['duas']+(j+8)/30,.2,523); sino(I['duas']+(j+8)/30,.13,784); estalo(I['duas']+(j+8)/30,.45,1)
remo(I['volta'],F['volta'],.42,.28); splash(em('volta',.3),.35,11); splash(em('volta',.7),.3,6)
# em casa
fundo(AGUA,I['trouxe'],T-.1,.09,.5); ondas(I['trouxe'],T-.3,2.6,.10); passos(I['trouxe']+.05,em('trouxe',.33),.13,.16,'grass'); poe(em('trouxe',.34),k('impactSoft_heavy',1),.35)
passos(I['trouxeram']+.05,em('trouxeram',.33),.13,.16,'grass'); sino(em('trouxeram',.5),.09,659,1.5)
x=em('final',.16); estalo(x,.5,.7); sino(x+.05,.13,440,2)
for u in (.62,.72): estalo(em('final',u),.35,1.3); sino(em('final',u)+5/30,.09,990,.9)
sf.write(w/'sons.wav',np.tanh(o[:T*R]*.9)*.8,R)
# trilha por momento: tensão -> piano -> tensão -> silêncio do raio -> piano -> orquestra -> piano
m=np.zeros((T*R,2))
def musica(n,ss,t0,t1,nivel,ent,sai):
    d=t1-t0; raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',str(S/f'music/bgm-{n}.mp3'),'-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,np.float32).reshape(-1,2).copy(); a*=nivel/np.sqrt(np.mean(a**2)); u=np.arange(len(a))/R; a*=(np.minimum(1,u/ent)*np.minimum(1,np.maximum(0,d-u)/sai))[:,None]
    i=int(t0*R); a=a[:len(m)-i]; m[i:i+len(a)]+=a
musica('impact-moderato',5,0,I['escada']+.05,.08,.02,.3); musica('heartbreaking',30,I['escada']-.1,F['pisca']-.1,.075,.4,.5)
musica('impact-moderato',12,I['pai'],em('raio',.6)+.03,.08,.3,.04); musica('heartbreaking',0,em('breu',.5),I['portas']+.3,.075,.6,.4)
musica('five-armies',27,I['portas']-.1,I['duas']+.1,.08,.5,.35); x=em('duas',.66); musica('five-armies',27+x-I['portas'],x,I['trouxe']+.5,.12,.35,.9); musica('heartbreaking',30,I['trouxe']-.1,T,.095,.8,1)
sf.write(w/'musica.wav',np.clip(m,-1,1),R)
