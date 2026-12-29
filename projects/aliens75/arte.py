"""Rostos de alien desenhados em 960x960 (48 células de 20px) e reduzidos para 48x48 blocos."""
import numpy as np, cv2, sys
S=960; U=20; G=48
Y,X=np.mgrid[0:S,0:S].astype(np.float32)/U
def rgb(h):
    if not isinstance(h,str): return np.array(h,np.float32)
    h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)
def el(cx,cy,rx,ry=None,rot=0):
    ry=ry or rx; a=np.deg2rad(rot); dx=X-cx; dy=Y-cy
    u=(dx*np.cos(a)+dy*np.sin(a))/rx; v=(-dx*np.sin(a)+dy*np.cos(a))/ry
    d=(1-np.sqrt(u*u+v*v))*min(rx,ry)*U
    return np.clip(d+.5,0,1)
def pol(*p):
    m=np.zeros((S,S),np.uint8); cv2.fillPoly(m,[np.int32(np.array(p,float)*U*8)],255,cv2.LINE_AA,3); return m/255.
def lin(pts,w):
    m=np.zeros((S,S),np.uint8); cv2.polylines(m,[np.int32(np.array(pts,float)*U)],False,255,max(1,int(w*U)),cv2.LINE_AA); return m/255.
def ret(x,y,w,h): return pol((x,y),(x+w,y),(x+w,y+h),(x,y+h))
def uni(*m): return np.maximum.reduce(m)
def esp(m): return m[:,::-1]
def dois(m): return np.maximum(m,m[:,::-1])
def dil(m,w): return cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(w*U)*2+1,)*2))
def cabeca(cx=24,cy=25,a=19,bt=19,bb=20,af=.34):
    t=np.linspace(0,2*np.pi,160); s,c=np.sin(t),np.cos(t)
    x=cx+a*c*np.where(s>0,1-af*s**1.4 if False else 1-af*np.abs(s)**1.3,1); y=cy+np.where(s>0,bb*s,bt*s)
    return pol(*zip(x,y))
class A:
    def __init__(s,fundo): s.i=fundo.astype(np.float32).copy()
    def p(s,m,c,c2=None,ang=60,o=None,w=.55,branco=0,alfa=1):
        if branco: s._m(dil(m,w+branco),rgb('#ffffff'))
        if o is not None: s._m(dil(m,w),rgb(o))
        c=rgb(c)
        if c2 is not None:
            c2=rgb(c2); a=np.deg2rad(ang); pr=X*np.cos(a)+Y*np.sin(a); q=pr[m>.5]
            if len(q):
                k=np.clip((pr-q.min())/(q.max()-q.min()+1e-6),0,1)[...,None]; c=c*(1-k)+c2*k
        s._m(m*alfa,c); return s
    def _m(s,m,c): m=m[...,None]; s.i=s.i*(1-m)+c*m
    def luz(s,m,cx,cy,r,f=.35):
        k=np.clip(1-np.hypot(X-cx,Y-cy)/r,0,1)**1.5*f*m; s._m(k,rgb('#ffffff'))
    def fim(s): return np.clip(cv2.resize(s.i,(G,G),interpolation=cv2.INTER_AREA),0,255)
def grad(c1,c2,ang=90):
    a=np.deg2rad(ang); p=X*np.cos(a)+Y*np.sin(a); k=((p-p.min())/(p.max()-p.min()))[...,None]; return rgb(c1)*(1-k)+rgb(c2)*k
def radial(c1,c2,cx=24,cy=24,r=34):
    k=np.clip(np.hypot(X-cx,Y-cy)/r,0,1)[...,None]; return rgb(c1)*(1-k)+rgb(c2)*k
def raios(c1,c2,n=16):
    k=(np.sin(np.arctan2(Y-24,X-24)*n)>0)[...,None]; return np.where(k,rgb(c1),rgb(c2)).astype(np.float32)
def ceu(c1='#2c1860',c2='#6d35c4',n=26,seed=1,cor=('#ffffff','#ffe98a','#8ee8ff')):
    f=radial(c2,c1,24,30,36); r=np.random.RandomState(seed)
    for k in range(n):
        x,y=r.randint(0,48,2); f[y*U:(y+1)*U,x*U:(x+1)*U]=rgb(cor[k%len(cor)])
    return f
def bolas(b,c,seed=2,n=22,r0=1.2,r1=2.6):
    a=A(b); r=np.random.RandomState(seed)
    for k in range(n): a.p(el(r.uniform(0,48),r.uniform(0,48),r.uniform(r0,r1)),c)
    return a.i
def olhos(a,c1='#2b2370',c2='#120d38',p='#ffb63a',o='#161026',cx=13.4,cy=22,rx=7.6,ry=5.4,rot=30,pup=None,brilho=True,iris=None):
    for e in (0,1):
        x=cx if not e else 48-cx; r=rot if not e else -rot
        a.p(el(x,cy,rx,ry,r),c1,c2,90,o=o,w=.6)
        if iris: a.p(el(x+(1.6 if not e else -1.6),cy+.6,3.5),iris[0],iris[1],90); a.p(el(x+(1.9 if not e else -1.9),cy+.8,1.7),'#0b0814')
        if pup=='fenda': a.p(el(x+(.8 if not e else -.8),cy+.3,1.0,3.7,8 if not e else -8),'#0b0814')
        elif p: a.p(el(x+(3 if not e else -3),cy+2.6,.9),p)
        if brilho:
            a.p(el(x-1.6,cy-2.0,1.55),'#ffffff'); a.p(el(x+.9,cy-3.2,.8),'#ffffff')
def boc(a,cor='#ff7fa6'): a.p(dois(el(13,31.6,2.6,1.5)),cor)
def alien(f,c1,c2,o='#1b1430',cont=1,**k):
    a=A(f); m=cabeca(**k); a.p(m,c1,c2,55,o=o,branco=.75*cont); a.luz(m,17,11,14,.45); return a,m
def sorriso(a,cy=36.5,w=4.6,c='#1b1430',lingua=None):
    m=el(24,cy,w,3.2)*(Y>cy); a.p(m,c)
    if lingua: a.p(m*el(24,cy+3,w*.55,1.9),lingua)
T={}
def tema(nome,tag,emo):
    def d(fn): T[fn.__name__]=(nome,tag,emo,fn); return fn
    return d
def nariz(a,c='#ff7fa6',y=30.4): a.p(pol((22,y),(26,y),(24,y+2.3)),c)
def bigodes(a,c='#ffffff',y=32):
    for d in (-1.6,.6,2.8): a.p(dois(lin([(3.5,y+d*1.4),(12,y+d*.6)],.5)),c)

@tema('CAT','cat','🐱')
def cat():
    a=A(raios('#ff9ecb','#ffb7d9',12))
    a.p(dois(pol((5,1.5),(20,8),(8,20))),'#ff9a3d','#e06f16',90,o='#4a1f0c',branco=.7); a.p(dois(pol((7.6,5.2),(15.4,8.8),(9.4,14.5))),'#ffc2d4')
    m=cabeca(a=19.3,af=.26,cy=26,bb=18.5); a.p(m,'#ffb45e','#ee7d1f',60,o='#4a1f0c',branco=.7); a.luz(m,17,13,13,.35)
    a.p(m*uni(pol((22.6,6),(25.4,6),(24.7,14.5),(23.3,14.5)),dois(pol((16.5,7),(19.2,6.4),(20.4,13.2)))),'#a8470c')
    a.p(m*dois(uni(lin([(4,28),(9.5,29)],1.1),lin([(5,33),(10.5,32.6)],1.1))),'#a8470c')
    a.p(m*el(24,35.5,8.4,6.2),'#fff1dc'); olhos(a,'#8dff6e','#1f9d3f',None,'#331306',pup='fenda'); nariz(a); a.p(dois(lin([(24,33),(22.6,35.6),(19.6,35.6)],.75)),'#4a1f0c'); bigodes(a); return a
@tema('PUPPY','dog','🐶')
def puppy():
    a=A(raios('#5ec8ff','#7fd6ff',12)); m=cabeca(a=17.6,af=.2,cy=25)
    a.p(m,'#ffe6bd','#e5b06b',60,o='#3a1d0c',branco=.7); a.p(m*el(33.5,20,10,11,-20),'#a8622d')
    a.p(dois(el(6.6,20,5,14.5,14)),'#8a4a20','#5b2b10',90,o='#3a1d0c',branco=.7)
    a.p(el(24,34,9.6,7.2),'#fff8ec'); olhos(a,'#3b2a7a','#130b33','#ffcf4a','#2a1208',rx=6.6,ry=5.4,cx=15); a.p(el(24,30.4,3.5,2.4),'#24140f'); a.p(el(23,29.7,.9,.6),'#ffffff')
    a.p(lin([(24,32.5),(24,35.4)],.7),'#3a1d0c'); a.p(dois(lin([(24,35.4),(20.4,36.6),(18,34.6)],.8)),'#3a1d0c'); a.p(el(24,39.2,2.7,3.6),'#ff6f91','#e2406b',90,o='#3a1d0c',w=.4); return a
@tema('BUNNY','bunny','🐰')
def bunny():
    a=A(bolas(grad('#bdf3c4','#7fdca0'),'#fff6a8',4,14,.8,1.4))
    a.p(dois(el(14,9.5,4.3,11.5,-10)),'#ffffff','#dcd3ee',90,o='#5a4a7c'); a.p(dois(el(14.2,10.5,2.1,8.2,-10)),'#ff9dbf')
    m=cabeca(cy=29,bt=14.5,bb=16.5,a=18.6,af=.24); a.p(m,'#ffffff','#cfc4e8',60,o='#5a4a7c'); olhos(a,'#ff6fa8','#a51f5f','#ffffff','#3c1636',cy=26.5,ry=5); boc(a,'#ffb0cb'); a.p(dois(el(13,35.2,2.6,1.5)),'#ffb0cb')
    nariz(a,'#ff6fa0',33); a.p(ret(21.6,37.4,2.3,4.2),'#ffffff',o='#5a4a7c',w=.4); a.p(ret(24.2,37.4,2.3,4.2),'#ffffff',o='#5a4a7c',w=.4); a.p(dois(lin([(24,35.4),(21.4,37.2),(18.6,36.6)],.7)),'#5a4a7c'); return a
@tema('LION','lion','🦁')
def lion():
    a=A(grad('#8fd8ff','#ffe9a6'))
    for k in range(18):
        t=k/18*6.283; a.p(el(24+17.5*np.cos(t),24.5+17.2*np.sin(t),6.6),'#c4530f' if k%2 else '#8e3408',o='#4d1a05',w=.5)
    a.p(el(24,24.5,18),'#b2470c'); a.p(dois(el(9,9.5,4.2)),'#ffc24d',o='#4d1a05'); a.p(dois(el(9,9.8,2)),'#8e3408')
    m=cabeca(a=15.4,bt=15,bb=17,af=.22,cy=25); a.p(m,'#ffd66b','#ee9d27',60,o='#6d2a06'); a.luz(m,18,14,10,.4); a.p(m*el(24,36,8.2,6),'#fff0cd'); olhos(a,'#5dffb0','#0c8f5c',None,'#4d1a05',cx=15.4,rx=6.2,ry=4.6,pup='fenda'); a.p(pol((20.6,30),(27.4,30),(24,33.6)),'#6d2a06'); a.p(dois(lin([(24,33.5),(22.4,36.2),(19,36)],.8)),'#6d2a06'); return a
@tema('MONKEY','monkey','🐵')
def monkey():
    a=A(raios('#4fb648','#6bcb52',14)); a.p(dois(el(5.6,24,5,6)),'#8d5529',o='#3d1f0b',branco=.6); a.p(dois(el(6,24.4,2.7,3.6)),'#ffc894')
    m=cabeca(a=18,af=.22); a.p(m,'#a86a36','#6b3a16',60,o='#3d1f0b',branco=.6); a.luz(m,17,11,11,.3); a.p(uni(dois(el(16,22,8,8.4)),el(24,34.5,11.6,8.6)),'#ffd6a6','#f3b479',90); olhos(a,'#352a80','#120b36','#ffcf4a',cx=15.2,rx=6.3,ry=4.9); a.p(dois(el(22.4,31,.8,.6)),'#3d1f0b'); sorriso(a,34,6.4,'#5b1414','#ff7f92'); a.p(uni(ret(19,34,10,1.3)),'#ffffff'); return a
@tema('FROG','frog','🐸')
def frog():
    a=A(bolas(grad('#3ec7d6','#1577a8'),'#7fe9ef',6,16,.8,1.8)); g='#0b4a22'
    a.p(dois(el(12,10,8,8.6)),'#7ee04e','#3fae35',90,o=g,branco=.6); m=cabeca(cy=28,bt=16,bb=17,a=20.6,af=.12); a.p(m,'#8df05c','#2f9e36',70,o=g,branco=.6)
    a.p(dois(el(12,10.6,8,8.2)),'#8df05c','#5fcf45',90); a.p(m*el(24,40,14,7),'#e8ffb0'); a.p(dois(el(12,10.8,5.9,5.9)),'#ffe14a','#ff9d1e',90,o='#0b3018'); a.p(dois(el(12.6,11,4.6,2.2)),'#0c0a18'); a.p(el(10.2,9.6,1.2),'#fff'.replace('fff','ffffff')); a.p(el(34,9.6,1.2),'#ffffff')
    a.p(lin([(7.5,30),(14,34.4),(24,36),(34,34.4),(40.5,30)],1.2),g); a.p(dois(el(22,28.4,.8,.6)),g); boc(a,'#ffa35c'); a.p(m*uni(el(18,23,1.5),el(31,24.6,1.9),el(25,21.4,1)),'#2c8a30'); return a
@tema('BEE','bee','🐝')
def bee():
    f=grad('#ffd24a','#ff9f1c'); a=A(f)
    for r in range(7):
        for c in range(7):
            x=c*8+(4 if r%2 else 0); y=r*7; a.p(lin([(x+4.2*np.cos(t),y+4.2*np.sin(t)) for t in np.linspace(.5236,6.807,7)],.7),'#e07c10')
    a.p(dois(el(6.6,30,6.4,9.5,-28)),'#dff6ff','#8ed2ff',90,o='#31506e',branco=.5); a.p(dois(lin([(18,8),(13.4,2.6)],1.1)),'#241505'); a.p(dois(el(13,2.8,2)),'#241505')
    m=cabeca(a=17); a.p(m,'#ffe24d','#ffb11f',60,o='#241505',branco=.7); a.luz(m,17,11,11,.4)
    for y in (9.8,33.4,39.6): a.p(m*lin([(3,y+1.5),(24,y-1.5 if y<20 else y+2),(45,y+1.5)],2.7),'#2b1a08')
    olhos(a,'#46307f','#130b33','#7fe9ff','#241505'); boc(a,'#ff8a5c'); return a
@tema('KOALA','koala','🐨')
def koala():
    a=A(raios('#8fd460','#a5e06f',10)); a.p(dois(el(8,13,7.8,7.8)),'#9aa5b8','#6d788e',90,o='#2d3444',branco=.6); a.p(dois(el(8.6,13.6,4.4,4.8)),'#ffc7d8')
    m=cabeca(a=17.6,af=.18); a.p(m,'#c3ccdb','#7f8ba3',60,o='#2d3444',branco=.6); a.luz(m,17,12,12,.35); olhos(a,'#33407f','#0d1236','#ffcf4a','#1c2132',cx=13.6,rx=6.2,ry=4.8); a.p(el(24,29.4,4.2,6.6),'#39404f','#161a24',90,o='#1c2132',w=.3); a.p(el(22.6,26.2,1.2,1.8),'#8e98ab'); a.p(lin([(19.5,38),(24,40),(28.5,38)],.9),'#2d3444'); boc(a,'#ffb3c6'); return a
@tema('FOX','fox','🦊')
def fox():
    a=A(grad('#3a2a7a','#ff8a5c')); a.p(dois(pol((4.5,1),(20,9),(7,22))),'#ff7a2e','#d94f12',90,o='#3a1206',branco=.7); a.p(dois(pol((7,5),(14.6,9.4),(8.6,15))),'#3a1206')
    m=cabeca(af=.52,a=19.6,bb=20.5); a.p(m,'#ff9a45','#e8571a',70,o='#3a1206',branco=.7); a.luz(m,17,12,12,.35); a.p(m*dois(el(9,37,11.5,10.5,30)),'#fff6e8'); a.p(m*pol((19,30),(29,30),(27.5,46),(20.5,46)),'#fff6e8'); olhos(a,'#ffe35a','#e88a00',None,'#3a1206',pup='fenda',ry=4.9); a.p(el(24,40.6,2.9,2.1),'#22100a'); a.p(el(23.2,40,.7),'#ffffff'); return a
@tema('PENGUIN','penguin','🐧')
def penguin():
    a=A(bolas(grad('#8fdcff','#e8fbff'),'#ffffff',9,30,.6,1.1)); m=cabeca(af=.16,a=18.6); a.p(m,'#3d4d7a','#141b38',60,o='#0b1024',branco=.8); a.luz(m,16,10,11,.4)
    a.p(m*uni(dois(el(15.6,23,8.6,9.4)),el(24,36,13.4,10)),'#ffffff','#cfe3f5',90); olhos(a,'#2f7bff','#0a2c86','#ffffff','#0b1024',cx=14.6,rx=6.4,ry=4.9); a.p(pol((18.4,30),(29.6,30),(24,36.6)),'#ffb52e','#ff7d14',90,o='#6b2e04',w=.45); a.p(lin([(19.6,31.6),(28.4,31.6)],.5),'#a8480a'); boc(a); a.p(pol((21.4,6.8),(24.6,1.4),(25,6.6)),'#141b38'); return a
@tema('COW','cow','🐮')
def cow():
    a=A(raios('#7ccf52','#93dd66',12)); a.p(dois(lin([(13,9),(8.5,6),(8.6,1.6)],2.6)),'#f4e2b8',o='#4a3620',w=.4); a.p(dois(el(4.6,17,5,3.2,25)),'#ffffff',o='#201820',branco=.5); a.p(dois(el(5,17.2,2.8,1.6,25)),'#ffa9bf')
    m=cabeca(a=17,af=.12); a.p(m,'#ffffff','#d8dbe8',60,o='#201820',branco=.5); a.p(m*uni(el(33,15,9.5,11,-20),el(8,32,6,6.4),el(20,7,4,3)),'#2b232d'); a.p(el(24,37.4,12.4,7.4),'#ffb9c9','#f0869f',90,o='#201820',w=.4); a.p(dois(el(19,36.4,1.5,2)),'#a33a56'); a.p(lin([(18.6,41.2),(24,42.4),(29.4,41.2)],.7),'#a33a56'); olhos(a,'#5a3fae','#160c3c','#ffcf4a','#201820',cy=21,cx=14.4,rx=6.4,ry=5); return a
@tema('PIG','pig','🐷')
def pig():
    a=A(raios('#6fe0c8','#8decd8',12)); a.p(dois(pol((4.5,4.5),(18,8),(8,18))),'#ff9dbb','#f06c95',90,o='#6e1f3d',branco=.6); a.p(dois(pol((7.6,7.4),(13.6,9),(9.4,13.6))),'#c93f6c')
    m=cabeca(af=.14,a=18.6); a.p(m,'#ffc4d6','#f884a8',60,o='#6e1f3d',branco=.6); a.luz(m,17,12,12,.4); olhos(a,'#4a2f8f','#170c3a','#ffcf4a','#4a1230',cy=21.4,cx=14,rx=6.6,ry=5); a.p(el(24,32.6,7.2,5.2),'#ff8fb2','#e5608b',90,o='#6e1f3d',w=.5); a.p(dois(el(21.2,32.6,1.4,2.3)),'#7a1f42'); sorriso(a,39,4,'#7a1f42','#ff5f7f'); boc(a,'#ff6f98'); return a
@tema('DINO','dinosaur','🦖')
def dino():
    a=A(grad('#ff7a3c','#ffd76b')); a.p(pol((2,48),(10,30),(20,48)),'#7a3d1f'); a.p(pol((30,48),(40,32),(48,48)),'#7a3d1f')
    for x,y in ((9,11),(15.5,5.5),(24,3.2),(32.5,5.5),(39,11)):
        t=np.arctan2(y-26,x-24); a.p(pol((x+5*np.cos(t),y+4.4*np.sin(t)),(x-3.4*np.sin(t),y+3.4*np.cos(t)),(x+3.4*np.sin(t),y-3.4*np.cos(t))),'#ffd23f','#ff8f1f',90,o='#0e4738',w=.5)
    m=cabeca(af=.16,a=18.4,bt=17.4,cy=26); a.p(m,'#5fe3a0','#12906a',60,o='#0e4738',branco=.6); a.luz(m,17,13,12,.35); a.p(m*uni(el(10,33,1.6),el(13,36.4,1.1),el(37.4,31.6,1.8),el(34,35.4,1),el(24,11.5,1.6),el(29,13.6,1)),'#0d7a59'); olhos(a,'#ffe95a','#ff8a00',None,'#0c3328',pup='fenda',cy=21.4); a.p(dois(el(21.6,30,.9,.7)),'#0e4738'); mm=pol((13,34),(35,34),(32,41.4),(16,41.4)); a.p(mm,'#6d1530',o='#0e4738',w=.5)
    for x in range(14,34,4): a.p(pol((x,34),(x+4,34),(x+2,37.4)),'#ffffff')
    for x in range(17,31,4): a.p(pol((x,41.6),(x+4,41.6),(x+2,38.8)),'#ffffff')
    return a
@tema('OCTOPUS','octopus','🐙')
def octopus():
    a=A(bolas(grad('#1fb6e8','#0b3f91'),'#8fe6ff',8,18,.7,1.6)); o='#4b0f52'
    for x,d in ((6,-3),(13,-1.5),(20,.6)): 
        mk=lin([(x+3,33),(x+d,39),(x+d*2+1.4,44),(x+d*2-1.6,47)],4.6); a.p(dois(mk),'#e14fb0','#a8248a',90,o=o,w=.5); a.p(dois(uni(el(x+d,39,.9),el(x+d*2+1,43.4,.8))),'#ffc0e6')
    m=cabeca(cy=22,bt=19,bb=15.6,a=19.4,af=.2); a.p(m,'#ff8ad4','#c23aa3',60,o=o,branco=.6); a.luz(m,16,9,13,.45); a.p(m*uni(el(33,8,2),el(37,12.4,1.3),el(28.6,6.4,1.1)),'#a8248a'); olhos(a,'#3a2c96','#110a38','#6ff0ff','#2d0a35',cy=20.6); a.p(el(24,31.4,2.1,2.4),'#5c1048'); boc(a,'#ffb0dc'); return a
@tema('OWL','owl','🦉')
def owl():
    a=A(ceu('#101a4a','#2f4bb0',22,5)); a.p(el(40.5,6.5,4.6),'#fff3b0'); a.p(dois(pol((5,2),(17,9),(8,17))),'#8a5a34','#5c3519',90,o='#2a1508',branco=.6)
    m=cabeca(af=.12,a=18.4,bb=19); a.p(m,'#b27c4b','#6b4020',60,o='#2a1508',branco=.6)
    for r in range(3):
        for c in range(6): a.p(m*el(10.5+c*5+(2.5 if r%2 else 0),36+r*3.6,2,1.5),'#f2d3a0')
    a.p(dois(el(14.8,21.6,9.4)),'#ffe9c4','#e8bd84',90,o='#4a2a10',w=.4); a.p(dois(el(15.2,21.6,6.4)),'#ffb21f','#ff7a00',90,o='#2a1508',w=.5); a.p(dois(el(15.8,21.8,3.6)),'#100a18'); a.p(el(13.8,19.4,1.6),'#ffffff'); a.p(el(30.4,19.4,1.6),'#ffffff'); a.p(pol((21,27),(27,27),(24,33.4)),'#ffd23f','#e88a10',90,o='#2a1508',w=.4); a.p(pol((13,10),(24,16),(35,10),(24,19.5)),'#5c3519'); return a
@tema('ANGEL','angel','😇')
def angel():
    a=A(bolas(grad('#7cc8ff','#e9f8ff'),'#ffffff',3,14,2,4))
    for k in range(4): a.p(dois(el(6.4-k*.6,19+k*5.4,7.6-k,3.4,-34+k*9)),'#ffffff','#cfe0ff',90,o='#7d92c9',w=.4)
    m=cabeca(a=16,cy=26.5,bt=17,bb=19); a.p(m,'#fff0d2','#f2c49a',60,o='#7a5030',branco=.4); a.p(m*uni(el(24,10,13,4.6),dois(el(11,14,4.6,5))),'#ffd84a','#f2a71f',90); olhos(a,'#4fb7ff','#0f55b5','#ffffff','#3a2440',cx=15,cy=24,rx=6.4,ry=4.8); boc(a); a.p(lin([(20.4,37),(24,38.8),(27.6,37)],.9),'#a8482f')
    a.p(np.clip(el(24,4.4,12.6,3.4)-el(24,4.4,10,1.6),0,1),'#ffe45a','#ffb81f',90,o='#b36f00',w=.35); return a
@tema('GHOST','ghost','👻')
def ghost():
    a=A(ceu('#0d0a24','#3b2a78',16,7)); m=uni(cabeca(cy=24,a=18,bt=20,bb=10,af=0),ret(6,24,36,14.6),*[el(x,38.6,3.9,5.6) for x in (9.6,16.8,24,31.2,38.4)]); a.p(dil(m,1.8),'#6fd6ff',alfa=.45); a.p(m,'#ffffff','#b9cdf6',70,o='#53619c'); olhos(a,'#1d1740','#070512','#6ff0ff','#53619c',cy=20.4); a.p(el(24,33,3.4,4.8),'#1d1740'); a.p(el(24,35.6,2,1.8),'#ff6f9a'); boc(a,'#a6c4ff'); return a
@tema('WEREWOLF','werewolf','🐺')
def werewolf():
    a=A(ceu('#0b0f2c','#27397d',18,3)); a.p(el(24,12,19),'#fff0a8','#f2c94a',70); a.p(uni(el(12,7,2),el(37,9,2.6)),'#e0b23a'); o='#14121f'
    a.p(dois(pol((4,2),(17,9),(6.4,21))),'#6b6f86','#3d4056',90,o=o,branco=.5); a.p(dois(pol((6.6,6.4),(12.6,10),(8,15))),'#c98a9b')
    m=cabeca(af=.3,a=18); tu=uni(*[dois(pol((x,y),(x+5,y-4),(x+4,y+4))) for x,y in ((1.6,27),(3.4,33.4),(7,39.4))]); a.p(uni(m,tu),'#8d92ad','#474b66',70,o=o,branco=.5); a.p(m*uni(el(24,35,9,9)),'#cfd3e4'); olhos(a,'#ffef4a','#ff6a00',None,o,pup='fenda',ry=4.8); a.p(dois(lin([(6,15),(18.5,19.5)],1.7)),'#2b2d40'); a.p(el(24,29.4,3.2,2.2),'#14121f'); a.p(pol((16.5,34),(31.5,34),(28.6,40),(19.4,40)),'#7a1530',o=o,w=.4)
    for x in (17.2,28): a.p(pol((x,34),(x+2.8,34),(x+1.4,38.6)),'#ffffff')
    a.p(ret(20.4,34,7.2,1.2),'#ffffff'); return a
@tema('WITCH','witch','🧙‍♀️')
def witch():
    a=A(ceu('#1b0d33','#5e2a96',20,9)); a.p(dois(lin([(9,18),(5,30),(6.6,44)],5.4)),'#ff8a2a','#c44b10',90,o='#3a1206',w=.4); m=cabeca(cy=28,bt=16,bb=17.6,a=16.6); a.p(m,'#a6ea5b','#4e9a2a',60,o='#173a10',branco=.4); olhos(a,'#ff8df0','#a01fb0',None,'#1d0f28',cy=26,cx=15,rx=6.4,ry=4.7,pup='fenda'); a.p(el(24,33,1.9,2.3),'#4e9a2a'); a.p(el(30.4,37,1),'#2f6b18'); a.p(lin([(18.4,38),(24,40.4),(30,37.4)],1),'#173a10')
    a.p(pol((12,14),(20,2),(30,-1),(28,4),(36,14)),'#4a2d86','#241046',90,o='#0f0620',w=.6); a.p(el(24,14.6,22,3.8),'#5a37a0','#2d1558',90,o='#0f0620',w=.6); a.p(pol((13.4,10.4),(34,10.4),(36,14),(11.6,14)),'#ff9d1f'); a.p(ret(21.4,9.6,5.4,5),'#ffe45a'); a.p(ret(22.8,11,2.6,2.2),'#241046'); return a
@tema('PUNK','punk','🤘')
def punk():
    a=A(raios('#2a2140','#3b2c5c',14))
    for k,(x,h) in enumerate(((14,8),(17.5,4),(21,1),(24,-.6),(27,1),(30.5,4),(34,8))): a.p(pol((x-3.4,14),(x+(x-24)*.22,h),(x+3.4,14)),'#ff3fae','#8a1fff',90,o='#26062e',w=.5)
    m=cabeca(cy=27.5,bt=17,bb=18,a=17.4); a.p(m,'#7df0d0','#1f9d94',60,o='#0a3138',branco=.6); a.luz(m,17,15,11,.35); olhos(a,'#ff5a7f','#8f0f3f','#ffe45a','#14081c',cy=25,ry=5); a.p(dois(lin([(6,17.4),(19,21)],1.6)),'#0a3138'); a.p(np.clip(el(24,33.4,2.2)-el(24,33.4,1.1),0,1),'#e8ecf5'); a.p(uni(el(38.6,27,.9),el(39,29.6,.9),el(38.4,32,.9)),'#ffe45a'); a.p(lin([(18.8,39),(24,40),(29.6,37.8)],1.1),'#0a3138'); a.p(pol((10,38),(13,33),(12,37.4),(15,37),(10.6,43),(11.8,38.8)),'#ffe45a'); return a
@tema('NERD','nerd','🤓')
def nerd():
    a=A(grad('#2f5fd0','#5b9bff'));
    for k in range(0,48,6): a.p(uni(ret(k,0,.5,48),ret(0,k,48,.5)),'#86b8ff',alfa=.6)
    m=cabeca(); a.p(m,'#b6f56a','#4fae34',60,o='#1a4316',branco=.7); a.luz(m,17,11,12,.4); a.p(m*uni(el(18,6.4,11,4.6,-14),pol((9,6),(30,4),(40,13),(30,9.4),(8,14))),'#7a4420','#54290e',90)
    olhos(a,'#3a2c86','#130b38','#ffcf4a','#1a1430',cx=14,rx=5.6,ry=4.8,rot=16); a.p(dois(np.clip(el(13.8,22.2,9)-el(13.8,22.2,7.3),0,1)),'#17131f'); a.p(ret(22.2,20.4,3.6,1.7),'#17131f'); a.p(ret(22,20,4,2.6),'#ffffff'); sorriso(a,36,5,'#1a4316'); a.p(uni(ret(21.6,36,2.2,2.6),ret(24.2,36,2.2,2.6)),'#ffffff'); boc(a,'#ff9d6b'); return a
@tema('BABY','baby','👶')
def baby():
    a=A(bolas(grad('#a9e4ff','#ffd3ea'),'#ffffff',12,18,.8,1.6)); m=cabeca(af=.14,a=18.8); a.p(m,'#c9f7a5','#79cf6b',60,o='#2d6a35',branco=.7); a.luz(m,17,12,13,.5); a.p(lin([(24,7),(22.6,3.4),(25.6,1.8),(27.6,3.8),(25.2,5)],1.1),'#7a4420'); olhos(a,'#4f9dff','#1538a5','#ffffff','#1f2350',cy=22.6,rx=7.2,ry=6,rot=22); boc(a); a.p(el(24,36,6.4,4),'#ff8ab8','#e8508f',90,o='#7a1f4c',w=.5); a.p(np.clip(el(24,38.4,4.2)-el(24,38.4,2.4),0,1),'#ffe45a',o='#a86a00',w=.3); a.p(el(24,35.4,2.2),'#ffffff'); return a
@tema('BANDIT','thief','🥷'.replace('🥷','💰'))
def bandit():
    a=A(grad('#1c2136','#3c4a78')); 
    for k in range(-48,48,9): a.p(pol((k,48),(k+4,48),(k+52,0),(k+48,0)),'#4b5c94',alfa=.5)
    m=cabeca(); a.p(m,'#8df58a','#2a9a56',60,o='#0c2f22',branco=.7); a.luz(m,17,14,11,.3); a.p(m*(Y<13.5),'#2a2c38','#14151d',90); a.p(m*ret(0,11.6,48,2.6),'#4a4d60'); a.p(uni(m*ret(0,16.4,48,12.6)),'#1b1c28'); olhos(a,'#ffffff','#cfe3ff',None,'#0a0a12',rx=6.4,ry=4.5,brilho=False,iris=('#ffb21f','#c46a00')); sorriso(a,35.6,5.4,'#0c2f22'); a.p(ret(19,35.6,10,1.4),'#ffffff'); a.p(ret(26.6,35.6,2,1.6),'#ffd23f'); a.p(m*uni(*[el(x,y,.45) for x in range(12,38,3) for y in (33,41)]),'#1d6b40'); return a
@tema('DIVER','diver','🤿')
def diver():
    a=A(bolas(grad('#22c4e6','#07367c'),'#9deaff',14,20,.7,1.7)); m=cabeca(); a.p(m,'#a88dff','#5a3cc4',60,o='#1c0f4c',branco=.7); a.luz(m,17,11,12,.4); a.p(m*ret(0,19,48,3.6),'#1a1c2b'); g=uni(dois(el(14.6,22,10,8.6)),ret(14,14,20,13)); a.p(g,'#ffcf2e','#ff9a14',90,o='#3d2300'); g2=uni(dois(el(14.8,22,8,6.7)),ret(15,15.8,18,8)); a.p(g2,'#8ff0ff','#2f9fdc',70); olhos(a,'#2a2370','#110b34','#ffb63a','#120c30',rx=5.6,ry=4.4,cx=14.8); a.p(pol((17,17),(20,17),(14,27),(12.4,26)),'#ffffff',alfa=.35); a.p(lin([(27,37),(38,36),(42.6,29),(42.6,3)],2.4),'#ff5a3c',o='#4c1208',w=.4); a.p(ret(40.8,2,3.6,5),'#ffe45a'); a.p(el(24,37,5,2.7),'#2a2c3c',o='#0d0e18',w=.4); return a
@tema('PILOT','pilot','✈️')
def pilot():
    a=A(bolas(grad('#4db7ff','#d6f1ff'),'#ffffff',10,12,2.2,4.4)); m=cabeca(); a.p(m,'#ffab6b','#d9572f',60,o='#4a150c',branco=.7); a.p(m*uni(cv2.GaussianBlur((Y<18).astype(np.float32),(0,0),2),dois(pol((3,14),(10,16),(12,30),(8,36),(3,30)))),'#8a5226','#5a3012',90); a.p(m*uni(ret(23.4,5,1.2,13),lin([(6,18.6),(24,17),(42,18.6)],1)),'#3a1c08'); a.p(m*dois(el(7.4,31,3.2,3.6)),'#ffe9c4'); a.p(ret(4,20,40,3.4),'#2c1a10'); a.p(dois(el(14.4,22,9,7.6)),'#f2c24a','#b97a14',90,o='#3a1c08',w=.5); a.p(dois(el(14.4,22,7,5.7)),'#b9f2ff','#4fb0e0',90); olhos(a,'#2b2370','#120d38','#ffb63a','#120d38',cx=14.6,rx=5,ry=4,rot=24); a.p(uni(lin([(24,36),(19,37.6),(14.6,35)],2),lin([(24,36),(29,37.6),(33.4,35)],2)),'#4a2410'); return a
@tema('LAVA','lava','🌋')
def lava():
    a=A(bolas(grad('#2a0d12','#ff5a14'),'#ffc43a',15,24,.5,1.3)); m=cabeca(); a.p(dil(m,2),'#ff7a1f',alfa=.5); a.p(m,'#5a3038','#2b1218',60,o='#ff9d1f',w=.8); r=np.random.RandomState(4)
    for k in range(17):
        x,y=r.uniform(7,41),r.uniform(6,44); p=[(x,y)]
        for j in range(4): x+=r.uniform(-4,4); y+=r.uniform(1,4.6); p.append((x,y))
        a.p(m*lin(p,1.7),'#ff5414'); a.p(m*lin(p,.8),'#ffd84a')
    olhos(a,'#fff3a0','#ff7a00',None,'#1a0608',pup='fenda'); mm=pol((15,35),(20,37),(24,35.6),(28,37),(33,35),(29.6,41),(18.4,41)); a.p(mm,'#ffd84a','#ff5414',90,o='#1a0608',w=.4); return a
@tema('ELECTRIC','electric','⚡')
def electric():
    a=A(grad('#141046','#3a1f8f')); z=[(0,0),(5,7),(2,8),(8,17),(3,16),(5,26)]
    for x,y,e in ((3,2,1),(40,1,.9),(1,27,.8),(41,28,.8)): a.p(lin([(x+p*e*.9,y+q*e*.8) for p,q in z],1.3),'#8ff3ff')
    for x in (12,18,24,30,36): a.p(pol((x-3,11),(24+(x-24)*1.45,1 if x!=24 else -1),(x+3,11)),'#fff35a','#ffb800',90,o='#3a2500',w=.5)
    m=cabeca(cy=26,bt=18,bb=19); a.p(m,'#fff56a','#ffb414',60,o='#3a2500',branco=.7); a.luz(m,17,13,12,.5); olhos(a,'#35e6ff','#0a5bd0','#ffffff','#1a1246'); a.p(lin([(14,37),(18,34.8),(21,39),(25,34.8),(28,39),(33.6,35.6)],1.3),'#1a1246'); a.p(dois(pol((9.6,30),(13,30),(11.6,32.4),(14,32.4),(9.4,37),(10.6,33.6),(8.6,33.6))),'#ff5a2e'); return a
@tema('WATERMELON','watermelon','🍉')
def watermelon():
    a=A(raios('#ffe27a','#ffef9f',12)); m=cabeca(af=.24,a=19.6); a.p(m,'#48c254','#1d7f36',60,o='#0c3a1a',branco=.7); m1=cabeca(af=.24,a=17.3,bt=17,bb=18); a.p(m1,'#f2ffd8'); m2=cabeca(af=.24,a=16.2,bt=15.9,bb=16.9); a.p(m2,'#ff6b7f','#e8243f',70); a.luz(m2,17,12,12,.35)
    for x,y in ((14,12.6),(20,10.4),(28,10.4),(34,12.6),(11,31),(37,31),(15,36.4),(33,36.4),(24,14.4),(20,41),(28,41)): a.p(el(x,y,.9,1.4),'#22120f')
    olhos(a,'#2f2a80','#110a34','#7dff8a','#3b0a14'); sorriso(a,34.4,4.4,'#6d0a1e','#ff9db0'); a.p(lin([(24,6),(23,2),(27,1)],1.4),'#6b4a1f'); return a
@tema('DONUT','donut','🍩')
def donut():
    a=A(bolas(grad('#8fe6e0','#5cc4d8'),'#ffffff',5,16,.7,1.3)); m=cabeca(af=.12,a=20,bt=20); a.p(m,'#f0b467','#b9702c',60,o='#4f2508',branco=.7); r=np.random.RandomState(3); g=uni(cabeca(af=.16,a=18,bt=18,bb=14),*[el(x,37+d,2.8,4.4) for x,d in ((11,-3),(17,1),(23.6,-.6),(30,1.6),(36.6,-2.6))]); a.p(g,'#ff9fd2','#f05aa6',60,o='#a02a6b',w=.4); a.luz(g,16,10,12,.5); cs=('#ffe45a','#4fd4ff','#ffffff','#8dff6e','#ff5a3c')
    for k in range(40):
        x,y=r.uniform(8,40),r.uniform(7.5,37); t=r.uniform(0,3.1); a.p(g*lin([(x-.8*np.cos(t),y-.8*np.sin(t)),(x+.8*np.cos(t),y+.8*np.sin(t))],.85),cs[k%5])
    olhos(a,'#3a2c86','#130b38','#ffe45a','#4a1238'); sorriso(a,32.4,4,'#7a1f52','#ff5a7f'); return a
@tema('PIZZA','pizza','🍕')
def pizza():
    a=A(np.where((((X//4)+(Y//4))%2>0)[...,None],rgb('#e8443a'),rgb('#fff4e6')).astype(np.float32)); m=cabeca(af=.62,a=20.4,bt=18,bb=22.6,cy=22.5); a.p(m,'#ffd75a','#f7a823',80,o='#6b2c08',branco=.7); a.p(m*(1-cabeca(af=.62,a=20.4,bt=13.4,bb=24,cy=22.5)),'#d98a3c','#a85a1c',90)
    for x,y,q in ((9.4,31.4,2.8),(38.4,31,2.8),(18.4,11.6,2.5),(31.4,12.2,2.7),(20,38.4,2.3)): a.p(m*el(x,y,q),'#e8402c','#b81f1a',90); a.p(m*el(x-.6,y-.7,q*.28),'#ff9a80')
    a.p(m*uni(el(13.4,35.4,1.8,.9,40),el(27.6,41.6,1.6,.8,-30),el(25,10.4,1.8,.8,20),el(34.6,35.2,1.6,.8,-40)),'#3fae3c'); olhos(a,'#2f2a80','#110a34','#ffe45a','#4a1a08'); sorriso(a,33.4,4.2,'#6b1a08','#ff7a6b'); return a
def imagem(k):
    im=T[k][3]().fim(); hsv=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); hsv[...,1]=np.clip(hsv[...,1]*1.06,0,255); im=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)
    lum=im.mean(2,keepdims=True); im=np.where(lum<46,im+(46-lum),im); return im.clip(0,255).astype(np.uint8)
def blocos(im,c=21):
    n=im.shape[0]; o=np.full((n*c,n*c,3),(24,22,24),np.uint8); b=np.repeat(np.repeat(im,c,0),c,1)
    g=np.arange(n*c)%c; M=np.zeros((n*c,n*c),bool); q=(g>=1)&(g<c-1); M=q[:,None]&q[None]; q2=(g>=2)&(g<c-2); M2=q2[:,None]&q2[None]
    lig=np.clip(b.astype(int)*.72+72,0,255).astype(np.uint8); o[M]=lig[M]; o[M2]=b[M2]; return o
if __name__=="__main__":
    ks=sys.argv[1:] or list(T); L=[]
    for k in ks: b=blocos(imagem(k),8); cv2.putText(b,k,(6,376),0,.7,(255,255,255),2); L.append(cv2.copyMakeBorder(b,4,4,4,4,cv2.BORDER_CONSTANT))
    while len(L)%6: L.append(np.zeros_like(L[0]))
    cv2.imwrite('/tmp/folha.png',np.vstack([np.hstack(L[i:i+6]) for i in range(0,len(L),6)])[...,::-1]); print(len(T))
