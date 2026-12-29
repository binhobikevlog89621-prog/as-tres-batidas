import numpy as np,wave,subprocess,sys,json
SR=44100;K=sys.argv[1];DUR=float(sys.argv[2]);N=int(DUR*SR);rg=np.random.default_rng(5);m=np.zeros(N);x=np.zeros(N)
I=[f['inicio'] for f in json.load(open(f'{K}/frases.json'))];B=lambda n:I[n-1]
def put(b,a,t,g=1):
    i=int(t*SR)
    if 0<=i<N:n=min(len(a),N-i);b[i:i+n]+=a[:n]*g
T=lambda d:np.arange(int(d*SR))/SR
H=lambda n:440*2**((n-69)/12);S=lambda f,t:np.sin(6.2832*f*t)
def ns(d,c):n=rg.standard_normal(int(d*SR));return np.convolve(n,np.ones(c)/c,'same')*np.sqrt(c)
def sw(a,b,d,k=1):t=T(d);f=a*(b/a)**((t/d)**k);return np.sin(6.2832*np.cumsum(f)/SR)*np.sin(np.pi*np.minimum(1,t/d))**.5
def knock(t,g=.9):q=T(.22);put(x,(S(118,q)+.6*S(187,q)+.35*S(331,q)+ns(.22,5)*.5*np.exp(-q*90))*np.exp(-q*28),t,g)
def heart(t,g=.8):
    for o,k in((0,1),(.19,.7)):q=T(.22);put(x,np.sin(6.2832*(58*q+3*(1-np.exp(-q*30))))*np.exp(-q*16),t+o,g*k)
def boom(t,g=.9):q=T(1.6);put(x,(np.sin(6.2832*(44*q+8*(1-np.exp(-q*9))))*np.exp(-q*3)+ns(1.6,60)*.5*np.exp(-q*5)),t,g)
def whoosh(t,d=.4,g=.35):q=T(d);put(x,ns(d,12)*np.sin(np.pi*q/d)**2,t,g)
def ding(t,n=84,g=.3):q=T(1.2);put(x,(S(H(n),q)+.4*S(H(n)*2.76,q)*np.exp(-q*5))*np.exp(-q*4),t,g)
def pop(t,f=520,g=.3):put(x,sw(f,f*2.2,.1),t,g)
def stab(t,g=.32):
    q=T(1.3);a=sum(np.sign(S(H(n)*(1+.003*np.sin(6.28*6*q)),q))*.2+S(H(n)*1.007,q)*.4 for n in(76,77,83));a=np.convolve(a,np.ones(7)/7,'same');put(x,a*np.exp(-q*3)*np.minimum(1,q*200),t,g)
def pad(ns_,t0,d,g=.1,br=3):
    q=T(d);e=np.minimum(1,q/.6)*np.minimum(1,(d-q)/.6)
    for n in ns_:
        for k in range(1,br+1):put(m,S(H(n)*k*(1+.0015*(k%2)),q)*e/k**1.5,t0,g)
def tick(t,g=.18,f=2600):q=T(.04);put(x,S(f,q)*np.exp(-q*140),t,g)
def pluck(n,t,g=.15,d=.7):q=T(d);put(m,(S(H(n),q)+.4*S(H(n)*2,q)*np.exp(-q*6)+.15*S(H(n)*3,q)*np.exp(-q*12))*np.exp(-q*5)*np.minimum(1,q*300),t,g)
def creak(t,d=2.2,g=.22):q=T(d);f=190+70*np.sin(q*2.1)+40*np.sin(q*7);p=np.cumsum(f)/SR;put(x,np.convolve(np.sign(np.sin(6.2832*p))*(.5+.5*np.sin(q*37))*(rg.random(len(q))*.3+.7),np.ones(9)/9,'same')*np.sin(np.pi*q/d),t,g)
def fire(t,d,g=.2):q=T(d);cr=(rg.random(len(q))>.9993)*rg.random(len(q));cr=np.convolve(cr,np.exp(-T(.012)*400),'full')[:len(q)];put(x,(ns(d,40)*.5+cr*3)*np.minimum(1,q*4)*np.minimum(1,(d-q)*4),t,g)
def horror(a,b):
    t=a;i=0
    while t<b:
        d=min(4.6,b-t+.6);pad([[33,40],[32,39],[33,41],[31,38]][i%4],t,d,.17,4);pluck([76,75,77,71][i%4],t+.4,.09,2.2);pluck([72,71,74,68][i%4],t+2.2,.07,2.2);t+=4;i+=1
exec(open(f'{K}/som_cfg.py').read())
def sv(b,n):
    w=wave.open(n,'wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((np.clip(b,-1,1)*32000).astype('<i2').tobytes());w.close()
e=np.minimum(1,(N-np.arange(N))/SR/.5);sv(np.tanh(m*e),f'{K}/mus.wav');sv(np.tanh(x*e),f'{K}/sfx.wav')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{K}/narracao.mp3','-i',f'{K}/mus.wav','-i',f'{K}/sfx.wav','-filter_complex',f"[0]aresample=44100,apad,atrim=0:{DUR},volume=1.6,asplit=2[v][k];[1]volume=.8[mm];[mm][k]sidechaincompress=threshold=.04:ratio=4:attack=15:release=280[md];[2]volume=.55[s];[v][md][s]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]",'-map','[a]',f'{K}/mix.wav'],check=True)
