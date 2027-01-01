"""Ferramentas de direção (câmera, luz, atuação, boca sincronizada). Não altera a skill."""
import json,wave
from pathlib import Path
from people42 import *
from film42 import basecam
import cv2,movie42,story42
_person=person
GENTE=("red","rose","old","green","plum")
PELE={"j":"ffedd8",("j","capa"):"ffedd8"}
FORMA=[.5]
VELHO=("driver","velho"); MENINA=("j","capa"); PAI=("green","pai"); CHAPEU={"h",VELHO,MENINA}
# capitão, menina e pai não usam o crachá do figurino original
import line41
SEM_CRACHA=[False]; _P,_L=line41.P,line41.L
def _sem(fn,cores):
    def g(pts,cor=None,*a,**k):
        if not(SEM_CRACHA[0] and cor in cores): return fn(pts,cor,*a,**k)
    return g
line41.P=_sem(_P,(line41.W,)); line41.L=_sem(_L,(line41.U,))
def barba(c,z,g,h):
    """Barba cheia e grisalha com bigode, aberta em volta da boca."""
    B_='c3ccd4'; e_='8f9ba6'
    traco(c,[(-18.2,-7.5),(-19.4,4),(-18.5,13),(-16,18),(-13,20),(-11.5,25),(-7,26),(-4,30.5),(0,31.5),(4,30.5),(7,26),(11.5,25),(13,20),(16,18),(18.5,13),(19.4,4),(18.2,-7.5),(16.4,-1),(13.2,6.5),(g*.5+8,11.5),(g*.5+6,15),(g*.5,16.2),(g*.5-6,15),(g*.5-8,11.5),(-13.2,6.5),(-16.4,-1),(-18.2,-7.5)],B_,1.5*z)
    for x,y in ((-12,14),(-5.5,20),(1,22),(7,20),(13,13.5)): traco(c,[(x,y),(x*.9-.6,y+3),(x*.8,y+5.5)],e_,1.1*z)
    y=7.3+h*.45; traco(c,[(g,y-.8),(g+3,y-1.5),(g+6.5,y+.2),(g+9.3,y+3.4),(g+5.4,y+2),(g+2.4,y+1.2),(g,y+.9),(g-2.4,y+1.2),(g-5.4,y+2),(g-9.3,y+3.4),(g-6.5,y+.2),(g-3,y-1.5),(g,y-.8)],B_,1.15*z)
def gt(i): return (GENTE[i%5],i)   # papel + número da pessoa
def person(x,y,z,t,r='h',d=1,act='idle',m='line',u=0,look=(1,0),tilt=0,**k):
    if not isinstance(r,tuple): return _person(x,y,z,t,r,d,act,m,u,look,tilt,**k)
    r,i=r
    if isinstance(i,str):
        SEM_CRACHA[0]=True; o=_person(x,y,z,t,r,d,act,m,u,look,tilt,**k); SEM_CRACHA[0]=False; c=o[2]; g=d*look[0]
        if i=='velho': pass   # a barba entra depois do rosto, em ator()
        elif i=='capa':  # chapéu de chuva amarelo
            traco(c,[(-18,-5),(-16.5,-17),(-7,-24.5),(7,-24.5),(16.5,-17),(18,-5),(0,-8),(-18,-5)],'f4bd36',1.6*z); traco(c,[(-27,-1),(-14,-7.5),(0,-9.5),(14,-7.5),(27,-1),(13,-3.6),(0,-5),(-13,-3.6),(-27,-1)],'dc9a22',1.5*z)
        elif i=='pai': traco(c,[(-16.8,3),(-12.5,15),(0,19),(12.5,15),(16.8,3),(11.5,9.5),(0,13),(-11.5,9.5),(-16.8,3)],'5b4636',1.1*z); traco(c,[(-18,-6),(-16,-17),(-6,-23),(6,-23),(16,-17),(18,-6),(0,-8),(-18,-6)],'8c3b35',1.5*z)
        return o
    if 'track' not in k: z*=(.93,1.04,.98,1.08,.9)[i%5]
    o=_person(x,y,z,t+i*11,r,d,act,m,u,look,tilt,**k); c=o[2]; g=d*look[0]; q=(i*5+i//6)%7
    if q==1 and r!='rose': traco(c,[(-16.8,3),(-12.5,15),(0,19),(12.5,15),(16.8,3),(11.5,9.5),(0,13),(-11.5,9.5),(-16.8,3)],('5b4636','8a6a4a','3b322d')[i%3],1.1*z)
    elif q==2 and r!='old':
        for s in (-1,1): traco(c,[(g+s*5.6+5*cos(a*pi/4),look[1]+5*sin(a*pi/4)) for a in range(8)]+[(g+s*5.6+5,look[1])],None,.9*z)
    elif q in (3,6) and r!='driver': traco(c,[(-19,-6),(-16.5,-17),(-7,-23),(7,-23),(16.5,-17),(19,-6),(0,-8.5),(-19,-6)],('e8e2d2','c9573f','6f9bb5')[i%3],1.5*z); traco(c,[(0,-22.5),(0,-10)],'00000055' if 0 else '8d8377',1.1*z)
    elif q==4: traco(c,[(-17,-8),(0,-11),(17,-8)],('c9573f','3f7d8a','d9a441')[i%3],3.6*z)
    elif q==5: traco(c,[(g-4.6,4.9),(g,3.4),(g+4.6,4.9)],'5b4636',2*z)
    return o
def escurece(k,azul=1.15):
    a=p.A[:,:,:3].astype(np.float32)*k; a[:,:,0]*=azul; p.A[:,:,:3]=np.clip(a,0,255).astype(np.uint8)
def rocha(x,y,s,a=0,c='8d8377'):
    P([(x+s*(1+.25*sin(j*2.9+s))*cos(a+j*1.05),y+s*.8*(1+.2*cos(j*3.7+s))*sin(a+j*1.05)) for j in range(6)],c,K,1.2)
def poeira(f,n=16):
    for j in range(n): D(164+(j*47+f*.5)%152,(j*53+f*1.2)%215,.8+(j%3)*.5,'e7dcc5')
def pista(f,pts):
    """Valor (ou tupla) entre quadros-chave, com aceleração suave."""
    if f<=pts[0][0]: return pts[0][1:]
    for a,b in zip(pts,pts[1:]):
        if f<=b[0]: u=e(f,a[0],b[0]); return tuple(x+(y-x)*u for x,y in zip(a[1:],b[1:]))
    return pts[-1][1:]
def camera(f,pts,tr=0):
    """pts=(quadro,x,y,aproximação). tr = tremor de câmera na mão."""
    x,y,k=pista(f,pts); k=max(1,k); mx,my=76-76/k,135-135/k
    x+=tr*sin(f*1.9)/k; y+=tr*cos(f*2.7)/k
    basecam(x,max(135-my-60,min(135+my+14,y)),16/9*k)
def desfoca(r):
    """Fundo fora de foco (profundidade de campo)."""
    n=int(r*p.A.shape[1]/270)*2+1; p.A[:]=cv2.GaussianBlur(p.A,(n,n),0)
def clareia(k,cor=(214,240,255)):
    a=p.A[:,:,:3].astype(np.float32); p.A[:,:,:3]=np.clip(a+(np.float32(cor)-a)*k,0,255).astype(np.uint8)
def chicote(k):
    n=int(k*p.A.shape[1]*.22)*2+1; p.A[:]=cv2.blur(p.A,(n,1))
def traco(c,q,cor,g):
    """Linha ou forma curva no espaço do rosto."""
    fecha=q[0]==q[-1]; n=len(q); o=[]
    for i in range(n-1):
        a,b=q[i],q[i+1]; p0=q[i-1] if i else (q[-2] if fecha else a); p3=q[i+2] if i+2<n else (q[1] if fecha else b)
        for k in range(4):
            v=k/4; o.append(c(*[.5*(2*a[m]+(b[m]-p0[m])*v+(2*p0[m]-5*a[m]+4*b[m]-p3[m])*v*v+(3*a[m]-p0[m]-3*b[m]+p3[m])*v**3) for m in (0,1)]))
    o.append(c(*q[-1]))
    if cor and not fecha: L(o,cor,g)
    elif cor: P(o,cor,K if g else None,g)
    else: L(o,K,g)
def cara(c,r,z,d,look,humor,f,b=0):
    """Desenha a expressão por cima do rosto do personagem. b = abertura da boca vinda do volume da voz."""
    w=lambda q,cor=None,g=1.2: traco(c,q,cor,g*.9*z); pele=PELE.get(r,'fffaf0'); gx=d*look[0]; h=look[1]; E=[gx-5.56,gx+5.56]; my=(11 if r==VELHO else 6.9)+h*.45
    h0=h
    if r in CHAPEU and humor in ('medo','surpresa'): h+=.5 if r==VELHO else 2.6   # desce do boné para a sobrancelha aparecer
    def olho(x,a,bb,cor=K): c.eye(x,h,a,bb,cor)
    def tapa(x): w([(x-2.9,h0),(x-2,h0-3.1),(x,h0-3.4),(x+2,h0-3.1),(x+2.9,h0),(x+2,h0+3.3),(x,h0+3.7),(x-2,h0+3.3),(x-2.9,h0)],pele,0)
    def sobr(x,i,dentro,fora,g=1.15): w([(x+i*3.1,h-fora),(x,h-(dentro+fora)/2-.5),(x-i*2.9,h-dentro)],None,g)
    pisca=(f+(23 if r in('j',MENINA) else 0))%71 in (40,41,42) and humor!='surpresa'
    if humor in ('medo','surpresa'):
        g=1 if humor=='medo' else 1.14; tr=.35*sin(f*2.3) if humor=='medo' else 0
        for x in E:
            tapa(x)
            if pisca: w([(x-2.6,h),(x,h+.5),(x+2.6,h)],None,1.2)
            else: olho(x,3.8*g,4.3*g); olho(x,3.*g,3.5*g,'ffffff'); c.eye(x+.75*gx/4+tr,h+.3*h,1.35,1.75)
        for i,x in zip((-1,1),E): sobr(x,i,7.9,5.7) if humor=='medo' else sobr(x,i,7.6,7.3)
    elif humor=='forca':       # um olho espremido, sobrancelhas de sofrimento
        a=(f//48)%2
        for n,(i,x) in enumerate(zip((-1,1),E)):
            tapa(x)
            if n==a: w([(x-2.6,h-1.9),(x+1.9*-i,h),(x-2.6,h+1.9)] if i<0 else [(x+2.6,h-1.9),(x-1.9,h),(x+2.6,h+1.9)],None,1.25)
            else: c.eye(x,h,1.5,2.1); w([(x-2.3,h+3.1),(x,h+3.6),(x+2.3,h+3.1)],None,.6)
            sobr(x,i,5.6,3.9,1.35)
    elif humor=='triste':
        for i,x in zip((-1,1),E):
            sobr(x,i,6.2,3.7); 
            if pisca: tapa(x); w([(x-2.2,h+.5),(x,h+1),(x+2.2,h+.5)],None,1.15)
            else: w([(x-2.2,h-2.5),(x,h-2.9),(x+2.2,h-2.5)],pele,1.4)
    elif humor in ('alivio','grito'):
        for i,x in zip((-1,1),E):
            tapa(x)
            if humor=='alivio': w([(x-2.7,h+.7),(x-1.3,h-1),(x,h-1.4),(x+1.3,h-1),(x+2.7,h+.7)],None,1.35); sobr(x,i,6,4.9)
            else: w([(x-i*-2.7,h-2),(x-i*1.7,h),(x+i*2.7,h+2)],None,1.4); sobr(x,i,5,4.6,1.35)
    elif humor in ('calma','sorriso'):
        for i,x in zip((-1,1),E):
            if pisca: tapa(x); w([(x-2.2,h),(x,h+.6),(x+2.2,h)],None,1.15)
            else: c.eye(x+.5,h-.9,.5,.6,'ffffff')
            sobr(x,i,6.2,5.6 if humor=='calma' else 5.9,.95)
    # boca
    if b>.1 or humor=='grito':
        b=max(b,.75+.2*sin(f*1.3)) if humor=='grito' else b; redondo=FORMA[0]
        a=(3.5-1.3*redondo)*(1.25 if humor=='grito' else 1); bb=.55+(3.6 if humor!='grito' else 4.6)*b; y=my+.5+bb*.25
        pts=[(gx+a*cos(k*pi/6),y+bb*sin(k*pi/6)*(1 if k<=6 else .72)) for k in range(12)]; w(pts+[pts[0]],'6e2529',1.15)
        if bb>1.9: c.eye(gx,y+bb*.5,a*.52,bb*.32,'e0807a')
        if bb>1.3: w([(gx-a*.6,y-bb*.5),(gx+a*.6,y-bb*.5)],'fffdf6',.9)
    elif humor=='forca':
        y=my+.3+.25*sin(f*1.9); pts=[(gx-4.2,y-1.5),(gx,y-1.9),(gx+4.2,y-1.5),(gx+4.5,y+.4),(gx+3.9,y+1.9),(gx,y+2.1),(gx-3.9,y+1.9),(gx-4.5,y+.4)]; w(pts+[pts[0]],'fffdf6',1.1)
        w([(gx-4,y+.1),(gx+4,y+.1)],None,.6); [w([(gx+o,y-1.6),(gx+o,y+1.8)],None,.5) for o in (-2,0,2)]
    elif humor=='medo': w([(gx-2.9,my+1.5),(gx-1.5,my-.2+.3*sin(f*1.7)),(gx+.2,my+.9),(gx+1.5,my-.1),(gx+2.9,my+1.4)],None,1.2)
    elif humor=='surpresa': c.eye(gx,my+.7,1.9,2.5,'6e2529'); 
    elif humor=='triste': w([(gx-3,my+1.9),(gx-1.4,my+.3),(gx+1.4,my+.3),(gx+3,my+1.9)],None,1.2)
    elif humor=='alivio': w([(gx-3.9,my-.9),(gx-1.8,my+1.5),(gx+1.8,my+1.5),(gx+3.9,my-.9)],None,1.3)
    elif humor=='sorriso': pts=[(gx-4.7,my-1.4),(gx,my-.6),(gx+4.7,my-1.4),(gx+2.9,my+2.9),(gx,my+3.9),(gx-2.9,my+2.9)]; w([pts[0],pts[1],pts[2],pts[3],pts[4],pts[5],pts[0]],'6e2529',1.2); c.eye(gx,my+2.2,1.9,1,'e0807a')
    else: w([(gx-3,my-.4),(gx-1.2,my+.7),(gx+1.2,my+.7),(gx+3,my-.4)],None,1.2)
def boca(q,f):
    k=min(f+1,len(q.fala)-1); FORMA[0]=q.forma[k]; return q.fala[k]
def ator(r,x,y,z,t,f,d,humor,look,tilt=0,b=0,act='idle',u=0,lagrima=0,**k):
    out=person(x,y,z,t,r,d,act,'nada',u,look,tilt,pose=(0,0,0,0),**k); c=out[2]; cara(c,r,z,d,look,humor,f,b)
    if r==VELHO: barba(c,z,d*look[0],look[1])
    if lagrima:
        gx=d*look[0]
        for i in (-1,1):
            v=((f*.035+(.5 if i>0 else 0))%1); c.eye(gx+i*6.4,look[1]+4+v*9,1.25,1.9,K); c.eye(gx+i*6.4,look[1]+4+v*9,.85,1.45,'a9dcee')
    return out
def suor(x,y,z,f,n=3):
    for j in range(n):
        k=(f*1.5+j*17)%46; s=(-1,1,-1,1)[j%4]; O(x+s*(17+k*.13)*z,y-8*z+k*.8*z,1.1*z,1.9*z,'a9dcee',K,.5*z)
def gritos(x,y,f,r0=12,lados=(0,)):
    for l in lados:
        for j in range(3):
            v=((f*.07+j/3)%1); r=r0+34*v; L([(x+r*cos(l-.5+m*.125),y+r*sin(l-.5+m*.125)) for m in range(9)],'fffbe8',2.6*(1-v)+.3)
def multidao(t,f,linhas,act,m='tense',mao_y=None,festa=0):
    """Cada pessoa tem altura, gesto, olhar e tempo próprios."""
    for k,(y,z,n,x0,x1) in enumerate(linhas):
        for i in range(n):
            s=i*7+k*5; x=x0+(x1-x0)*i/max(1,n-1)+4*sin(i*4.1+k); pulo=festa*5*z*max(0,sin(f*(.24+.02*(s%4))+s)) if s%3 else 0
            kw=dict(targets={0:(x-9*z,mao_y),1:(x+10*z,mao_y)},down=3+3*sin(f*.5+s)) if mao_y and k==0 else {}
            ac=('wave2','idle','wave','cover','idle','thumb')[s%6] if festa else act; mm=('smile','soft','smile','oh','smile')[s%5] if festa else (('line','oh','oh')[s%3] if m in('oh','line','tense') else m)
            person(x,y+2*sin(i*3.3)-pulo,z,t,gt(s),1 if x<240 else -1,ac,mm,.5+.5*sin(f*.19+s) if festa else 1,(1.2+.6*sin(f*.07+s),-.6+.7*sin(f*.09+s*2)),.06*sin(f*(.12+.02*(s%5))+s),**kw)
def tremula(f,a=1): return a*(1.1*sin(f*.9)+.5*sin(f*2.3))
def volume(i):
    """Abertura da boca, quadro a quadro, medida no áudio da própria fala."""
    w=wave.open(str(Path(__file__).parent/'render'/'b14'/'voice'/f'{i:02d}.wav')); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; s=np.where(abs(a)>.002)[0]; a=a[max(0,s[0]-576):]; n=w.getframerate()//30
    jan=[a[k*n:(k+1)*n] for k in range(len(a)//n)]; v=np.array([np.sqrt(np.mean(x**2)) for x in jan]); v=np.clip(v/np.percentile(v,92),0,1)
    # som grave = boca redonda ("oh"); som agudo = boca larga ("ee", "s")
    fr=np.fft.rfftfreq(n,1/w.getframerate()); c=np.array([np.sum(fr*np.abs(np.fft.rfft(x*np.hanning(n))))/(np.sum(np.abs(np.fft.rfft(x*np.hanning(n))))+1e-6) for x in jan])
    bom=v>.14; lo,hi=np.percentile(c[bom],[15,85]); o=1-np.clip((c-lo)/(hi-lo+1),0,1); o=np.convolve(np.pad(o,1,'edge'),[.25,.5,.25],'valid')
    return [float(x) if x>.14 else 0. for x in v]+[0.]*120,[float(x) for x in o]+[.5]*120
