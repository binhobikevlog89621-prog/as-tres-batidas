"""Cenas próprias: sala desabando e porta de aço que cai (a skill não é alterada).
No quadro vertical aparecem x de 164 a 316 e y de 0 a 270."""
import json,wave
from pathlib import Path
from people42 import *
from film42 import basecam
import cv2,movie42,story42
GENTE=('red','rose','old','driver','green','plum')
_person=person
def gt(i): return (GENTE[i%6],i)   # papel + número da pessoa: cada uma tem altura e detalhes próprios
def person(x,y,z,t,r='h',d=1,act='idle',m='line',u=0,look=(1,0),tilt=0,**k):
    if not isinstance(r,tuple): return _person(x,y,z,t,r,d,act,m,u,look,tilt,**k)
    r,i=r
    if 'track' not in k: z*=(.93,1.04,.98,1.08,.9)[i%5]
    o=_person(x,y,z,t+i*11,r,d,act,m,u,look,tilt,**k); c=o[2]; g=d*look[0]; q=(i*5+i//6)%7
    if q==1 and r!='rose': traco(c,[(-16.8,3),(-12.5,15),(0,19),(12.5,15),(16.8,3),(11.5,9.5),(0,13),(-11.5,9.5),(-16.8,3)],('5b4636','8a6a4a','3b322d')[i%3],1.1*z)
    elif q==2 and r!='old':
        for s in (-1,1): traco(c,[(g+s*5.6+5*cos(a*pi/4),look[1]+5*sin(a*pi/4)) for a in range(8)]+[(g+s*5.6+5,look[1])],None,.9*z)
    elif q in (3,6) and r!='driver': traco(c,[(-19,-6),(-16.5,-17),(-7,-23),(7,-23),(16.5,-17),(19,-6),(0,-8.5),(-19,-6)],('e8e2d2','c9573f','6f9bb5')[i%3],1.5*z); traco(c,[(0,-22.5),(0,-10)],'00000055' if 0 else '8d8377',1.1*z)
    elif q==4: traco(c,[(-17,-8),(0,-11),(17,-8)],('c9573f','3f7d8a','d9a441')[i%3],3.6*z)
    elif q==5: traco(c,[(g-4.6,4.9),(g,3.4),(g+4.6,4.9)],'5b4636',2*z)
    return o
ACO,ACO2,BORDA='6f7d86','55626b','3a444c'
def escurece(k,azul=1.15):
    a=p.A[:,:,:3].astype(np.float32)*k; a[:,:,0]*=azul; p.A[:,:,:3]=np.clip(a,0,255).astype(np.uint8)
def ceu(t,y=150,tarde=False):
    p.sky(*(('e79a6a','fbd9a0') if tarde else ('7fb9d6','f6e6bd'))); D(286,42,17,'fff1c0'); p.glow(286,42,80,'ffd98a',.5)
    for j in range(3): O(190+j*45+3*sin(t*.01+j),34+j*17,20,4.5,'fff6df',None)
    for j in range(5): O(150+j*48,y+6,46,20+6*sin(j*2),'8fae74' if not tarde else '9a8a5c',None)
    B(60,y,360,200,'a9bd7c' if not tarde else 'c2a368',None)
def rocha(x,y,s,a=0,c='8d8377'):
    P([(x+s*(1+.25*sin(j*2.9+s))*cos(a+j*1.05),y+s*.8*(1+.2*cos(j*3.7+s))*sin(a+j*1.05)) for j in range(6)],c,K,1.2)
def queda(f,n,x0=164,x1=316,chao=215,s=1,sem=None):
    """Blocos caindo em ciclos, com poeira quando batem no chão."""
    for j in range(n):
        per=34+(j*7)%17; k=(f+j*13)%per; x=x0+((j*61.8)%100)/100*(x1-x0); r=(3.5+(j*5)%8)*s; fim=chao+(j%4)*9
        if sem and sem[0]<x<sem[1]: continue
        cai=per*.62; y=-15+(fim+15)*min(1,k/cai)**2
        if k<cai: rocha(x,y,r,k*.12+j); L([(x-r*.5,y-r-16),(x-r*.5,y-r-4)],'cfc4b0',1)
        else:
            u=(k-cai)/(per-cai); rocha(x,fim,r,j)
            for m in (-1,0,1): D(x+m*(6+12*u)*s,fim-2-6*u,(5-4.4*u)*s,'c9bca6')
def poeira(f,n=16):
    for j in range(n): D(164+(j*47+f*.5)%152,(j*53+f*1.2)%215,.8+(j%3)*.5,'e7dcc5')
def entulho(y=222,n=9):
    for j in range(n): rocha(160+j*20,y+4*sin(j*2.3),8+4*sin(j*1.7)**2,j,('8d8377','7c7268','9b9184')[j%3])
def parede(f,rach=1,top=('a39a8b','8b8174')):
    p.sky(*top)
    for j in range(-3,7):
        y=8+j*29; L([(100,y),(380,y)],'857b6e',1)
        for k in range(6): L([(150+k*36+(j%2)*18,y),(150+k*36+(j%2)*18,y+29)],'857b6e',1)
    if rach:
        for x,y,d in ((172,0,1),(304,0,-1),(240,-2,1)):
            a=[(x,y)]
            for j in range(6): a.append((a[-1][0]+d*(5-9*(j%2)),a[-1][1]+9+j%3*3))
            L(a,K,1.7); L([a[3],(a[3][0]+d*11,a[3][1]+9)],K,1.1)
def chao(y=196): B(60,y,360,140,'7d7264',None); L([(60,y),(420,y)],K,1.6); [L([(240+(x-240)*1,y),(240+(x-240)*2.3,290)],'6b6155',1) for x in range(150,340,24)]
def folha(x0,x1,yb,topo=-60):
    """A porta pesada: chapas de aço, rebites e faixa de perigo embaixo."""
    w=x1-x0; B(x0,topo,w,yb-topo,ACO,K,2.2)
    y=yb-14; n=int(w//13)+2
    k=w/118
    while y>topo:
        y-=40*max(.8,k*.8); L([(x0+2,y),(x1-2,y)],BORDA,2.2); L([(x0+2,y+2),(x1-2,y+2)],'91a0a8',.9)
        for j in range(7): D(x0+w*(j+.5)/7,y+7*k,1.7*k,ACO2,K,.6)
    h=13*max(.8,k)
    B(x0,yb-h,w,h,'f0b52e',K,1.6); m=w/8
    for j in range(8): P([(x0+j*m,yb-1),(x0+j*m+m*.45,yb-1),(x0+j*m+m*.95,yb-h+1),(x0+j*m+m*.5,yb-h+1)],'2b2320',None)
    L([(x0,yb),(x1,yb)],K,2.4)
def batente(x0,x1,y0,y1):
    for x in (x0-11,x1): B(x,-60,11,y1+60,ACO2,K,1.8); [D(x+5.5,j*24+8,1.5,'91a0a8',K,.5) for j in range(9)]
def corre(x0,y0,z0,x1,y1,z1,v,t,r,passos=9,pace=.7):
    tr=lambda k:(x0+(x1-x0)*k/passos,y0+(y1-y0)*k/passos,z0+(z1-z0)*k/passos)
    k=max(0,min(passos,v*passos)); x,y,z=tr(k); person(x,y,z,t,r,1 if x1>x0 else -1,'run','oh',.6,(1.5,0),track=tr,gait=(k,26,pace,1))
XA,XB=178,302
def fora(t,y0=-60,abre=0,tarde=False,z=1,cx=240,yc=178):
    """A porta vista de fora: bloco de concreto num campo claro. abre = quanto a porta subiu."""
    ceu(t,yc-8,tarde); w,h=62*z,118*z
    P([(cx-w-34*z,yc),(cx-w-26*z,yc-h-30*z),(cx+w+26*z,yc-h-30*z),(cx+w+34*z,yc)],'b3a994',K,2)
    for j in range(5): L([(cx-w-29*z,yc-h-22*z+j*29*z),(cx-w-12*z,yc-h-22*z+j*29*z)],'978d79',1)
    B(cx-w,yc-h,2*w,h,'1a1518',None); return w,h
def porta_fora(t,abre,z=1,cx=240,yc=178):
    w,h=62*z,118*z; folha(cx-w,cx+w,yc-abre,yc-h); B(cx-w-9*z,yc-h-9*z,2*w+18*z,10*z,ACO2,K,1.6)
    for s in (-1,1): B(cx+s*(w+4.5*z)-4.5*z,yc-h,9*z,h,ACO2,K,1.6)
def mao(x,y,z,c,u):
    """Quatro dedos que entram por baixo da porta e agarram a borda."""
    if u<=0: return
    for j in range(4):
        xx=x+(j-1.5)*6.4*z; h=(15+(3 if j in (1,2) else 0))*z*u; L([(xx,y+3),(xx+.5*z,y-h)],K,7.6*z); L([(xx,y+3),(xx+.5*z,y-h)],c,5*z)
    L([(x-15*z,y+4),(x-10*z,y-6*z*u)],K,7.4*z); L([(x-15*z,y+4),(x-10*z,y-6*z*u)],c,4.8*z)
CORES=('ffe9cc','fff9e9','e8c39c','c89a70','f3d9b8','9a6b48','fff9e9','e0b48c','7d5439')

# ---------- direção: câmera, foco, luz e transições ----------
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
def transicao(q,f):
    fim=q.n-1-f; a,b=ENTRA.get(q.view),SAI.get(q.view)
    if a=='chicote' and f<4: chicote((4-f)/4)
    if b=='chicote' and fim<3: chicote((3-fim)/3)
    if a=='clarao' and f<8: clareia(.95*(1-f/8)**1.5)
    if b=='clarao' and fim<12: clareia((1-fim/12)**1.5)
    if b=='pedra' and fim<5:
        basecam(240,135,16/9); u=(5-fim)/5; rocha(240,-130+265*u,190,.4,'6b6156')
    if a=='pedra' and f<9:
        basecam(240,135,16/9); u=f/9
        for j in range(16): D(160+(j*47)%165,(j*61)%280+20*u,52*(1-u)**1.2,('b9ad99','c9bca6','a89c8a')[j%3],None)
        desfoca(9*(1-u))
ENTRA=dict(rachadura='clarao',desaba='chicote',saida='pedra',menor='chicote',fogem='chicote',abraco='clarao',viram='chicote')
SAI=dict(volta='chicote',exceto='chicote',rachadura='chicote',desaba='pedra',noventa='chicote',sobe='clarao')
# ---------- atuação: olhos, sobrancelhas e boca sincronizada com a voz ----------
PELE=dict(j='ffedd8')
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
    w=lambda q,cor=None,g=1.2: traco(c,q,cor,g*.9*z); pele=PELE.get(r,'fffaf0'); gx=d*look[0]; h=look[1]; E=[gx-5.56,gx+5.56]; my=6.9+h*.45
    h0=h
    if r=='h' and humor in ('medo','surpresa'): h+=2.6   # desce do boné para a sobrancelha aparecer
    def olho(x,a,bb,cor=K): c.eye(x,h,a,bb,cor)
    def tapa(x): w([(x-2.9,h0),(x-2,h0-3.1),(x,h0-3.4),(x+2,h0-3.1),(x+2.9,h0),(x+2,h0+3.3),(x,h0+3.7),(x-2,h0+3.3),(x-2.9,h0)],pele,0)
    def sobr(x,i,dentro,fora,g=1.15): w([(x+i*3.1,h-fora),(x,h-(dentro+fora)/2-.5),(x-i*2.9,h-dentro)],None,g)
    pisca=(f+(23 if r=='j' else 0))%71 in (40,41,42) and humor!='surpresa'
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
def ator(r,x,y,z,t,f,d,humor,look,tilt=0,b=0,act='idle',u=0,lagrima=0,**k):
    out=person(x,y,z,t,r,d,act,'nada',u,look,tilt,pose=(0,0,0,0),**k); c=out[2]; cara(c,r,z,d,look,humor,f,b)
    if lagrima:
        gx=d*look[0]
        for i in (-1,1):
            v=((f*.035+(.5 if i>0 else 0))%1); c.eye(gx+i*6.4,look[1]+4+v*9,1.25,1.9,K); c.eye(gx+i*6.4,look[1]+4+v*9,.85,1.45,'a9dcee')
    return out
FORMA=[.5]
def boca(q,f):
    k=min(f+1,len(q.fala)-1); FORMA[0]=q.forma[k]; return q.fala[k]   # a boca abre um quadro antes do som
def suor(x,y,z,f,n=3):
    for j in range(n):
        k=(f*1.5+j*17)%46; s=(-1,1,-1,1)[j%4]; O(x+s*(17+k*.13)*z,y-8*z+k*.8*z,1.1*z,1.9*z,'a9dcee',K,.5*z)
def gritos(x,y,f,r0=12,lados=(0,)):
    for l in lados:
        for j in range(3):
            v=((f*.07+j/3)%1); r=r0+34*v; L([(x+r*cos(l-.5+m*.125),y+r*sin(l-.5+m*.125)) for m in range(9)],'fffbe8',2.6*(1-v)+.3)
# ---------- cenários ----------
def paredao():
    for a,b in ((0,XA-11),(XB+11,480)): B(a,-90,b-a,300,'968c7e',None)
    for j in range(-3,8): L([(0,8+j*27),(XA-11,8+j*27)],'857b6e',1); L([(XB+11,8+j*27),(480,8+j*27)],'857b6e',1)
    P([(0,200),(XA,200),(XA-4,206),(XB+4,206),(XB,200),(480,200),(480,330),(0,330)],'7d7264',None); L([(0,200),(XA-11,200)],K,1.5); L([(XB+11,200),(480,200)],K,1.5)
XA,XB=178,302
def vao(t,yb,tras=None,foco=0,luz=1):
    """Vista de dentro: o vão da porta, com o lado de fora claro atrás."""
    ceu(t,140); p.glow(222,150,105,'fffdf0',.95)
    if tras: tras()
    if foco: desfoca(foco)
    paredao(); P([(XA+4,202),(XB-4,202),(XB+22,290),(XA-34,290)],'bfae86',None); folha(XA,XB,yb); batente(XA,XB,0,204)
def leva(t,f,n,ritmo,fundo,ult=99):
    for j in range(n):
        v=f*.021*ritmo+j/n+.07*(j%2)
        if v>ult: continue
        v%=1
        if (v>.6)!=fundo: continue
        x0=150 if j%2 else 194; corre(x0,246,1.05,216-8*(j%2),172,.5,v,t+j*9,gt(j))
def heroi(t,f,yb,humor,look,b=0,peso=5,x=262,tilt=0,esq=None,desl=0,**k):
    """Ele segurando a porta: joelhos cedem, cabeça treme com o esforço. esq = ponto para onde a mão esquerda aponta; desl = mão escorregando."""
    tr=.8*sin(f*1.9); resp=.5+.5*sin(f*.21); cab=.045*sin(f*.3)+.03*sin(f*.83)+.05*sin(f*.11)
    look=(look[0]+.25*sin(f*.17),look[1]+.3*sin(f*.13)); e0=esq or (x-17+desl,yb+1+abs(desl)*.3)
    ator('h',x+tr*.4,212,1.08,t,f,-1,humor,look,tilt+cab,b,down=peso+2.2*resp,targets={0:e0,1:(x+19,yb+1)},**k)
    if not esq: mao(x-17+desl,yb+abs(desl)*.35,.4,'fffaf0',1)
    mao(x+19,yb,.4,'fffaf0',1); suor(x-1,212-88*1.08+peso*1.4,1.0,f)
def placa(f,num,y=41,titulo='SAVED',cor='ffd34d',x=240):
    """Painel da porta: diz o que o número é."""
    u=e(f,0,7); z=1+.35*sin(pi*u); B(x-38,y-17-4*(z-1),76,33+8*(z-1),'1b1618',cor,2); txt(x,y-9,titulo,9,'fff6df',60); txt(x,y+5,num,15*z,cor,70)
def alarme(f,k=1):
    """Luz vermelha girando: perigo."""
    v=.5+.5*sin(f*.28); p.glow(178,30,120,'ff3a2a',.42*v*k); p.glow(302,30,120,'ff3a2a',.42*(1-v)*k)
def faiscas(x,y,f,n=7):
    for j in range(n):
        k=(f*1.3+j*7)%22; a=(j*2.4)%3.1; L([(x+cos(a)*k*1.5,y+k*.9+sin(a)*3),(x+cos(a)*(k*1.5+3),y+k*.9+sin(a)*3+3)],('ffe08a','ff9d3c')[j%2],1.5*(1-k/22)+.2)
def tremula(f,a=1): return a*(1.1*sin(f*.9)+.5*sin(f*2.3))
# 1. gancho
def tonelada(yb,f): txt(251,yb-24,'20 TONS',11,'f4ead2',54)
def gancho1(q,t):
    f=t-q.start; cai=5*e(f,q.n*.45,q.n*.7); yb=97+tremula(f,1.4)+cai; camera(f,[(0,252,116,2.0),(q.n,254,122,2.25)],1.6+cai*.5)
    vao(t,yb,lambda:leva(t,f,7,1.2,True),2.5); tonelada(yb,f); heroi(t,f,yb,'forca' if f<q.n*.5 else 'medo',(1.2,.4),peso=7+cai*1.6,desl=-5*e(f,q.n*.4,q.n*.75)); leva(t,f,7,1.2,False)
    faiscas(292,yb-2,f); faiscas(196,yb-2,f+9); queda(f,5,sem=(222,290)); poeira(f); alarme(f+6)
def gancho2(q,t):
    f=t-q.start; g=f+23; yb=97+tremula(g)+4*e(f,q.n*.55,q.n*.62)-3*e(f,q.n*.68,q.n*.85)
    camera(f,[(0,258,126,2.45),(13,240,135,1),(q.n,240,137,1.06)],1.6*(1+2*e(f,q.n*.55,q.n*.6)*(1-e(f,q.n*.7,q.n*.9))))
    vao(t,yb,lambda:leva(t,g,9,1.2,True)); tonelada(yb,f); heroi(t,g,yb,'medo' if f<9 or f>q.n*.55 else 'forca',(1.6,.4),peso=8+6*e(f,q.n*.55,q.n*.62),desl=-5*(1-e(f,4,10))); leva(t,g,9,1.2,False); faiscas(292,yb-2,g); queda(g,7,sem=(200,290)); poeira(g); alarme(g+6)
def gancho3(q,t):
    f=t-q.start; yb=98+tremula(f,.8); camera(f,[(0,246,140,1.35),(q.n,258,128,2.25)],.8)
    vao(t,yb,lambda:leva(t,f+70,6,1.1,True,2.6),1.5); olhar=pista(f,[(0,2.6,.6),(q.n*.5,2.6,.6),(q.n*.68,.1,0)])
    heroi(t,f,yb,'triste' if f>q.n*.5 else 'forca',olhar,peso=9); queda(f,4,sem=(225,290)); poeira(f); alarme(f+50,.7)
# 2. a sala
def lampada(f,a=.05):
    x=240+26*sin(a*f); L([(240,-60),(x,34)],K,1.4); P([(x-13,42),(x-5,32),(x+5,32),(x+13,42)],'566d83',K,1.5); D(x,44,4,'fff3c0',K,.8); p.glow(x,52,110,'ffdf9a',.5)
def rachadura(q,t):
    f=t-q.start; u=e(f,q.n*.4,q.n*.72); camera(f,[(0,238,148,1.55),(q.n*.38,240,140,1.15),(q.n*.52,236,48,2.1),(q.n*.68,236,52,2.0),(q.n*.84,240,140,1.25),(q.n,240,140,1.35)],.2+1.6*e(f,q.n*.5,q.n))
    parede(f,0,('c2b6a0','a39781')); chao(); lampada(f,.05+.02*u)
    placa(9,'99',66,'PEOPLE INSIDE')
    a=[(244,-12),(238,0),(246,10),(231,24),(240,36),(224,52),(232,70),(214,84),(220,100)]; n=1+u*(len(a)-1); b=a[:int(n)+1]
    if int(n)+1<len(a): i=int(n); w=n-i; b=a[:i+1]+[(a[i][0]+(a[i+1][0]-a[i][0])*w,a[i][1]+(a[i+1][1]-a[i][1])*w)]
    L(b,K,2.6)
    for i in (2,4,6):
        if n>i+.3: w=min(1,n-i-.3); s=1 if i%4 else -1; L([a[i],(a[i][0]+s*17*w,a[i][1]+9*w),(a[i][0]+s*25*w,a[i][1]+22*w)],K,1.5)
    for j in range(10): k=(f*2.2+j*19)%90; D(222+(j*7)%22,40+k*1.4,1.2+j%3*.5,'e7dcc5') if f>q.n*.5 else None
    viu=q.n*.62
    for j in range(11): x=160+j*16; s=f>viu+4+(j*3)%7; person(x,188+j%3*3,.56,t,gt(j+3),1 if (j*3)%5<3 else -1,('idle','point','idle','wave','shrug')[j%5] if not s else ('idle','cover')[j%2],'wide' if s else ('line','smile','oh')[(j+f//9)%3],.6 if not s else .8,(.4,-3) if s else (1.5,.3*sin(f*.1+j)),.05*sin(f*.08+j*2))
    for j,(x,i,d) in enumerate(((172,1,1),(198,2,-1),(286,11,1),(308,3,-1))):
        s=f>viu+j*2; person(x,208,.8,t,gt(i),d,('point' if j==3 else 'cover') if s and j%2 else ('shrug','point','wave','idle')[j] if not s else 'idle','wide' if s else ('oh' if (f//4+j)%2 and j%2==(f//20)%2 else 'smile'),.7,(.4,-3.4) if s else (1.5,.3),-.07*d if s else .05*sin(f*.15+j))
    s=f>viu; puxa_=.5+.5*sin(f*.5)
    ator('j',222,224,.72,t,f,1,'surpresa' if s else 'sorriso',(.4,-3) if s else (1.4,-1.8),.05*sin(f*.25),targets=None if s else {1:(242-3*puxa_,178)}); ator('h',254,226,1.1,t,f,-1,'surpresa' if s else 'calma',(.5,-3) if s else (1.8,1.8),.06 if s else -.05-.02*sin(f*.25),targets=None if s else {0:(240-3*puxa_,176)})
    if s: alarme(f,.8)
def desaba(q,t):
    f=t-q.start; camera(f,[(0,240,128,1.25),(q.n,240,140,1.1)],3.2*(1-.5*e(f,0,q.n))); parede(f); chao()
    for j in range(7): person(170+j*23,205+8*(j%2),.72+.1*(j%2),t+j*11,gt(j+2),1 if j<4 else -1,('cover','point','cover','reach','cover','idle','cover')[j],('wide','oh')[j%2],1,(0,-2+(j%3)),.09*sin(f*(.3+.05*j)+j),down=(j%3)*6*e(f,2+j,9+j))
    u=e(f,0,22)**2; P([(150,-60),(262,-60),(256,8+40*u),(214,14+62*u),(150,6+28*u)],'746a5e',K,2.2); P([(262,-60),(330,-60),(330,8+46*u),(290,4+30*u),(268,10+66*u)],'82776a',K,2.2)
    for x in (192,240,284): L([(x,-20),(x+4,24+46*u)],'b4552f',2.2)
    queda(f,13,s=1.15,sem=(208,262)); g=e(f,3,11)   # ele se curva por cima da menina
    ator('j',222,238,.72,t,f,1,'medo',(1,-1.4),.05*sin(f*.9),down=7*g,act='cover',u=1); ator('h',250-8*g,238,1.12,t,f,-1,'medo',(1.4,1.6-2*(1-g)),.16*g,down=6*g,targets={0:(214,166),1:(238,164)})
    for j in range(3):
        k=(f-9-j*5)/9
        if 0<k<1: rocha(262+j*9+30*k,150-26*sin(pi*k)+70*k*k,6,k*5+j)   # pedra que quica nas costas dele
    poeira(f,26)
def corredor(f,t,g,yb):
    p.sky('4a433d','5b5249'); cx,cy=240,104
    for k in (2.6,1.75,1.18,.8): P([(cx-62*k,cy-58*k),(cx+62*k,cy-58*k),(cx+62*k,cy+48*k),(cx-62*k,cy+48*k)],{2.6:'6a6157',1.75:'7a7064',1.18:'8a8072',.8:'998e7f'}[k],K,1.5)
    P([(cx-24,cy+34),(cx+24,cy+34),(cx+120,300),(cx-120,300)],'cdbb8e',None); B(216,64,48,74,'fff3cf',None); folha(216,264,yb,60); B(209,58,7,80,ACO2,K,1.2); B(264,58,7,80,ACO2,K,1.2); p.glow(240,118,95,'fff0c0',.8)
    lig=(g//6)%2; B(221,40,38,14,'2f8b46' if lig else '24502f',K,1.2); txt(240,47,'EXIT',10,'f4fff0' if lig else '9fc0a5',34)
    if lig: p.glow(240,47,45,'7dffa0',.3)
def saida(q,t,g0=0):
    f=t-q.start; g=f+g0; yb=70+38*e(g,8,62); corredor(f,t,g,yb)
    camera(g,[(0,240,135,1),(31,240,116,1.35),(64,240,100,1.85)],1.5); corredor(f,t,g,yb)
    for j in range(7): v=min(.98,g*.011+j*.06); corre(166+j*24,266-5*(j%3),1.1,226+j*4,162,.44,v,t+j*8,gt(j) if j!=3 else 'h')
    queda(g,8,chao=230,sem=(215,265)); poeira(g)
def fechando(q,t): saida(q,t,31)
def pega(q,t):
    f=t-q.start; h=9; yb=-4+104*min(1,f/h)**1.6 if f<h else 97+9*max(0,1-(f-h)/5)+tremula(f,.8)
    camera(f,[(0,240,135,1),(h-1,240,135,1.05),(h+2,256,134,1.75),(q.n,256,132,1.95)],1+5*max(0,1-abs(f-h-1)/7) if f>=h else .6)
    fundo=lambda:[person(184+j*17,182,.55,t+j*7,gt(j),1,'point' if j==1 else 'cover','wide',1,(1,-1.5)) for j in range(3)]
    vao(t,yb,fundo)
    if f<h: x=322-60*e(f,0,h-1); tr=lambda k:(322-60*k/4,212,1.08); person(x,212,1.08,t,'h',-1,'idle','wide',0,(1,-2),track=tr,gait=(e(f,0,h-1)*4,26,.7,1),targets={0:(x-15,112-10*e(f,3,8)),1:(x+15,112-10*e(f,3,8))} if f>2 else None)
    else:
        heroi(t,f,max(yb,97) if f>=h else 97,'surpresa' if f<h+3 else 'forca',(.8,-1.5 if f<h+4 else .3),peso=3+15*e(f,h-1,h+2)-8*e(f,h+5,h+14))
        k=(f-h)/12
        if 0<=k<1: [D(262+m*(14+50*k),yb+2-9*k*abs(m),6*(1-k),'e7dcc5') for m in (-1,-.6,.6,1)]; [L([(262+m*26,yb-6),(262+m*(34+24*k),yb-16-12*k)],'fff6df',2.4*(1-k)+.2) for m in (-1,1)]
    queda(f,5,sem=(195,290)); poeira(f)
def vai(q,t):
    f=t-q.start; yb=97+tremula(f); camera(f,[(0,250,134,1.8),(q.n,254,130,2.35)],1); vao(t,yb,lambda:leva(t,f+9,8,1.3,True),2.2)
    b=boca(q,f); heroi(t,f,yb,'medo' if b>.1 else 'forca',(2.2,.3),b,peso=6,tilt=-.05*b); leva(t,f+9,8,1.3,False); queda(f,4,sem=(210,290)); poeira(f)
def conta(q,t,n,cam,peso,humor,ritmo,g0):
    f=t-q.start; g=f+g0; yb=97+tremula(g,1+peso*.04); camera(f,cam,1+peso*.08); vao(t,yb,lambda:leva(t,g,9,ritmo,True)); heroi(t,g,yb,humor,(1.6,.5),peso=peso); leva(t,g,9,ritmo,False)
    queda(g,5,sem=(200,290)); poeira(g); placa(f,n+' / 99',44 if cam[0][3]<1.3 else 66)
def dez(q,t): conta(q,t,'10',[(0,240,135,1),(q.n,240,133,1.06)],5,'forca',1.2,0)
def cinquenta(q,t):
    """O mesmo instante visto de fora: a multidão sai correndo na direção da câmera."""
    f=t-q.start; g=f+20; ab=92-tremula(g); camera(f,[(0,244,140,1.3),(q.n,242,138,1.12)],1.2); fora(t,z=Z,yc=190)
    pess=sorted(((g*.03+j*.143)%1,j) for j in range(7)); [corre(226,192,.56,(150,206,306,178,330,232,140)[j],268,1.3,v**1.3,t+j*7,gt(j+int(g*.03+j*.143)*7),9) for v,j in pess if v<.25]
    ator('h',266,192,.84,t,g,-1,'forca',(1.4,.3),.05*sin(g*.3),down=8,targets={0:(253,191-ab),1:(280,191-ab)}); porta_fora(t,ab,Z,yc=190); mao(253,190-ab,.3,'fffaf0',1); mao(280,190-ab,.3,'fffaf0',1)
    [corre(226,192,.56,(150,206,306,178,330,232,140)[j],268,1.3,v**1.3,t+j*7,gt(j+int(g*.03+j*.143)*7),9) for v,j in pess if v>=.25]
    placa(f,'50 / 99',63)
def noventa(q,t):
    """A mão escorrega, a porta cede e ele segura de novo."""
    f=t-q.start; g=f+50; c=e(f,q.n*.3,q.n*.42)-.75*e(f,q.n*.55,q.n*.8); yb=97+10*c+tremula(g,1.5); camera(f,[(0,242,122,1.45),(q.n*.4,246,122,1.6),(q.n,246,119,1.65)],1.5+4*c)
    vao(t,yb,lambda:leva(t,g,9,2.1,True)); heroi(t,g,yb,'medo' if .28<f/q.n<.7 else 'forca',(.6,-1) if c>.4 else (1.6,.5),peso=11+17*c,desl=-8*e(f,q.n*.25,q.n*.38)*(1-e(f,q.n*.55,q.n*.72))); leva(t,g,9,2.1,False)
    faiscas(292,yb-2,g); queda(g,6,sem=(200,290)); poeira(g); placa(f,'98 / 99',66,x=244); alarme(g,.6)
# 3. a menina
def dupla(q,t,f,cam,tr,mh,lh,bh,mj,lj,peso=12,jx=212,saiu=None,treme=1,tilt=0,foco=0):
    yb=99+tremula(f); camera(f,cam,tr); vao(t,yb,None,foco); heroi(t,f,yb,mh,lh,bh,peso=peso,tilt=tilt)
    if saiu is None: ator('j',jx+.9*treme*sin(f*2.1),216,.68,t,f,1,mj,lj,.03*sin(f*.7),act='cover' if treme else 'idle',u=.55 if treme else 0)
    queda(f,5,sem=(196,290)); poeira(f)
def menor(q,t):
    f=t-q.start; dupla(q,t,f,[(0,240,135,1.02),(q.n*.35,238,140,1.1),(q.n,216,164,2.1)],1,'forca',(2.2,1.4),0,'medo',(1.4,-1.8)); placa(f,'1',44,'LEFT INSIDE','ff7a5c')
def travada(q,t):
    f=t-q.start; cai=q.n*.45; camera(f,[(0,213,164,2.7),(q.n,212,162,3.0)],.8+4*max(0,1-abs(f-cai-5)/6)); yb=99+tremula(f); vao(t,yb,None,3); k=min(1,max(0,(f-cai+4)/8))
    s=f>cai+3; ator('j',212+1.1*sin(f*2.1)+5*e(f,cai+2,cai+6),216,.68,t,f,1,'medo',(-1.5,1.6) if s else (1.3,-1.6),.12*e(f,cai+2,cai+6),act='cover',u=.55+.45*e(f,cai+1,cai+5),down=7*e(f,cai+1,cai+5),lagrima=1)
    rocha(193,60+150*k*k,9,f*.1 if k<1 else 1)
    if k>=1: v=(f-cai-4)/12; [D(193+m*(8+16*v),206-8*v,5*(1-v),'e7dcc5') for m in (-1,-.4,.4,1)] if v<1 else None
    poeira(f)
def olha(q,t):
    """Ele baixa o rosto até ela, acalma, tira uma mão da porta e faz um carinho na cabeça dela."""
    f=t-q.start; b=boca(q,f); u=f/q.n; ap=e(u,.58,.68)*(1-e(u,.9,1)); yb=99+tremula(f)+5*ap; camera(f,[(0,236,144,1.5),(q.n*.5,238,142,1.85),(q.n,234,142,1.6)],.5+ap); vao(t,yb,None,1)
    heroi(t,f,yb,'forca' if u<.08 or u>.92 else 'medo' if .58<u<.7 and b<.1 else 'calma',(2.6,3.2-1.4*ap),b,peso=11+7*ap,tilt=-.12+.05*sin(f*.35),esq=(248-31*ap,104+32*ap+1.5*sin(f*.6)) if ap>.08 else None)
    sim=e(u,.5,.6); ator('j',208+.9*(1-sim)*sin(f*2.1),216,.68,t,f,1 if u<.84 else -1,'medo' if u<.4 else 'surpresa' if u<.56 else 'calma',(2.2,-2.6+2.4*max(0,sin((u-.66)*22)) if .66<u<.82 else -2.6),.03*sin(f*.4),act='cover' if u<.4 else 'idle',u=.5*(1-u))
    if ap>.08: mx,my=248-31*ap,104+32*ap+1.5*sin(f*.6); [O(mx-2.5*j,my+.5*j,3.4,2.7,'fffaf0',K,1) for j in (0,1,2)]   # a mão pousa na cabeça dela
    queda(f,4,sem=(196,290)); poeira(f)
def todos99(q,t):
    f=t-q.start; yb=99+tremula(f); v=e(f,0,q.n*.85); camera(f,[(0,232,146,1.45),(q.n*.5,232,132,1.4),(q.n,246,126,1.6)],.8)
    def sai():
        if v>.45: corre(212,216,.68,206,166,.34,v,t,'j',10)
    vao(t,yb,sai); heroi(t,f,yb,'forca' if f<q.n*.4 else 'alivio',(2.4,1.2),peso=13)
    if v<=.45: corre(212,216,.68,206,166,.34,v,t,'j',10)
    queda(f,5,sem=(190,290)); poeira(f); placa(f-int(q.n*.35),'99 / 99' if f>=q.n*.35 else '98 / 99',66,cor='8ff0a0' if f>=q.n*.35 else 'ffd34d')
def exceto(q,t):
    """O sorriso dele some: percebe que ninguém ficou para segurar a porta para ele."""
    f=t-q.start; u=f/q.n; yb=100+tremula(f,1.3)+3*e(u,.5,.7); camera(f,[(0,256,132,2.2),(q.n,257,130,2.75)],.5); vao(t,yb,None,2.5)
    heroi(t,f,yb,'alivio' if u<.25 else 'calma' if u<.38 else 'medo',pista(f,[(0,2.4,.8),(q.n*.35,2.4,.8),(q.n*.5,.4,-1.6),(q.n*.72,.4,-1.6),(q.n*.85,2.2,.4)]),peso=13+5*e(u,.5,.7)); queda(f,3,sem=(220,295)); poeira(f); alarme(f,.5)
def fogem(q,t):
    f=t-q.start; z=.72; camera(f,[(0,250,104,2.3),(q.n*.25,250,106,2.2),(q.n*.7,240,135,1),(q.n,240,137,1)],.6); fora(t,z=z,yc=128); yb=46
    ator('h',252,128,.4,t,f,-1,'medo',(1,0),targets={0:(246,83),1:(259,83)}); porta_fora(t,yb,z,yc=128)
    L_=[((f*.012+j*.0769)%1,j) for j in range(13)]
    for v,j in sorted(L_):
        x1=(150,214,278,330,182,246,310)[j%7]; r='j' if j==9 else gt(j); s=.62 if r=='j' else 1
        if f<q.n*.3 and v>.45 and 200<240+(x1-240)*v<300: continue
        corre(240,134,.34*s,x1,262,1.25*s,v**1.3,t+j*7,r,12)
def bracos(q,t):
    f=t-q.start; u=e(f,q.n*.25,q.n*.95); yb=98+26*u+tremula(f,1.2+u); camera(f,[(0,256,128,2.1),(q.n,258,146,2.4)],1+2.5*u); vao(t,yb,None,2.5)
    heroi(t,f,yb,'forca' if f<q.n*.45 else 'medo',(.8-.6*u,.4-1.6*u),peso=8+19*u,tilt=.03*u); queda(f,4,sem=(220,295)); poeira(f)
def bate(q,t):
    f=t-q.start; h=q.n-24; u=min(1,.16*e(f,0,h-7)+.84*min(1,max(0,(f-h+7)/7))**2); yb=118+86*u
    camera(f,[(0,250,150,1.35),(h-2,248,150,1.25),(h+1,240,140,1.0),(q.n,240,140,1.04)],.8+(7*max(0,1-(f-h)/11) if f>=h else 0)); ceu(t,140); paredao(); folha(XA,XB,yb); batente(XA,XB,0,204)
    c=e(f,h-6,h+2); seg=f<h-6; ator('h',262+20*c,216,1.08,t,f,-1,'medo' if seg else 'surpresa',(.6+.9*c,-1+1.4*c),.12*c,act='idle' if seg else 'cover',u=c,down=22+6*e(f,0,h-6) if seg else 24-4*c,targets={0:(245,yb+1),1:(281,yb+1)} if seg else None)
    if seg: mao(245,yb,.4,'fffaf0',1); mao(281,yb,.4,'fffaf0',1); suor(261,140,1,f)
    if f>=h:
        k=(f-h)/20
        if k<1:
            for j in range(18): a=pi*j/17; D(240+(62+58*k)*cos(a),206-26*sin(a)*k,(10+j%4*2)*(1-k),'d9ccb4')
            for s in (-1,1): L([(240+s*70,196),(240+s*(84+22*k),186-14*k)],'fff6df',2.6*(1-k)+.2)
    queda(f,6,sem=(190,300)); entulho(250); poeira(f,22)
    if f>=h: escurece(1-.62*e(f,h+4,h+20),1+.25*e(f,h+4,h+20))
    if h<=f<h+3: clareia(.5-.16*(f-h))
# 4. o escuro
def breu(t,f,tr=0):
    parede(f); B(0,200,480,130,'7d7264',None); folha(XA+tr,XB+tr,204); batente(XA,XB,0,204); entulho(250,9)
def penumbra(luz=1):
    escurece(.34,1.35); L([(XA+2,206),(XB-2,206)],'ffe9a8',2.4); p.glow(240,210,70*luz,'ffe2a0',.55); p.glow(228,140,85,'9db4d6',.34)
def chama(q,t):
    f=t-q.start; b=boca(q,f); u=f/q.n; cede=e(u,.42,.72); soco=max(0,sin(f*.75))*(1-e(u,.32,.4)); camera(f,[(0,242,146,1.75),(q.n*.34,242,146,1.85),(q.n,240,140,1.0)],.4+2*soco); breu(t,f,1.2*soco*sin(f*3))
    grita=b if u<.34 else 0
    ator('h',230-3*cede,229,1.14,t,f,1,'medo' if u<.4 else 'triste',(1.6-.8*cede,-.6+2.6*cede),.06*soco+.10*cede,max(grita,.2*soco),down=3+25*cede,targets={1:(263-5*soco,120+3*soco),0:(246+6*soco,134)} if u<.44 else None,lagrima=u>.62); penumbra()
    if u<.4: gritos(252,126,f,14,(0,))
    for j in range(8): D(190+(j*31+f*.3)%110,80+(j*37+f*.5)%120,.9,'a9b3bd')
def batidas(q,t):
    f=t-q.start; bt=[max(0,1-(f-a)/10) if f>=a else 0 for a in q.batidas]; k=max(bt); a0=q.batidas[0]; up=e(f,a0+2,a0+9)
    camera(f,[(0,240,140,1.25),(a0,242,146,1.4),(a0+12,243,146,1.55),(q.n,238,146,1.85)],.3+1.6*k); breu(t,f,1.3*k*sin(f*3))
    ator('h',222,230,1.13,t,f,1,'triste' if f<a0+2 else 'surpresa',(.5+1.6*up,2.6-2.6*up),.10*(1-up),down=28-8*up,lagrima=f<a0); penumbra(1+.5*k)
    for i,(v,kk) in enumerate(zip(q.batidas,bt)):
        if kk>0: x,y=262,160; [L([(x+s*(6+j*8)*(1.3-.4*kk)*cos(-.9+m*.25),y+(6+j*8)*(1.3-.4*kk)*sin(-.9+m*.25)) for m in range(8)],'ffe9a8',2.2*kk+.3) for j in range(3) for s in (-1,1)]
# 5. ela voltou
Z=1.12
def la_fora(t,ab=0,foco=0,tarde=False): fora(t,z=Z,yc=190,tarde=tarde); porta_fora(t,ab,Z,yc=190); desfoca(foco) if foco else None
def segurou(q,t):
    f=t-q.start; b=boca(q,f); camera(f,[(0,232,152,1.25),(q.n*.5,224,142,2.0),(q.n,224,141,2.2)],.3); la_fora(t,0,1.2)
    ator('j',216,212,.9,t,f,1,'triste',(1.9,-.2),.03*sin(f*.15),b,targets={1:(252,136),0:(244,150)},lagrima=1); D(253,135,3.6,'ffedd8',K,1.2); D(245,149,3.6,'ffedd8',K,1.2)
def seguro(q,t):
    f=t-q.start; b=boca(q,f); u=e(f,q.n*.3,q.n*.62); camera(f,[(0,224,142,2.1),(q.n*.5,228,160,1.8),(q.n,230,164,1.95)],.3); la_fora(t,0,1.2)
    ator('j',216+4*u,212,.9,t,f,1,'calma' if u<.5 else 'forca' if f>q.n*.8 and b<.1 else 'calma',(1.8,-.2+1.6*u),.10*u,b,down=21*u,targets={1:(252,138+51*u),0:(238,146+43*u)})
    if u<=.7: D(253,137+51*u,3.6,'ffedd8',K,1.2); D(239,145+43*u,3.6,'ffedd8',K,1.2)
    if u>.7: mao(252,190,.34,'ffedd8',1); mao(238,190,.34,'ffedd8',1)
def dividida(q,t,para):
    """Tela dividida pela própria porta: ela puxa por fora, ele empurra por dentro."""
    f=t-q.start; a=e(f,2,8) if not para else 1; meio=q.n*.42 if not para else 0; h2=p.A.shape[0]//2; c=e(f,q.n*.45,q.n*.75) if para else 0; u=min(1,f/max(1,q.n)); tr=tremula(f,.5*(1-c))
    camera(f,[(0,236,206,1.52),(q.n,236,206,1.62)],.5*(1-c)); la_fora(t,0,1.2)
    ator('j',220-3*a+tr,212,.9,t,f,1,'forca' if c<.5 else 'triste',(1.6,1.2),.10-.24*a*(1-c),down=20,targets={1:(252,189),0:(238,189)}); mao(252,190,.34,'ffedd8',1); mao(238,190,.34,'ffedd8',1); suor(222,136,.8,f,2) if c<.5 else None
    cima=p.A[:h2].copy(); b=e(f,meio,meio+7)
    camera(f,[(0,240,118,1.2),(q.n,240,118,1.3)],.5*(1-c)); breu(t,f,tr*.3*b); ator('h',238+tr*b,226,1.18,t,f,1,'forca' if b>.3 and c<.5 else 'triste',(1.2,1.4),.05+.08*b,down=23,targets={0:(222,199),1:(262,199)}); penumbra(); suor(246,142,1.1,f,2) if b>.5 and c<.5 else None
    p.A[:h2]=cima; basecam(240,135,16/9); B(150,131.5,180,7,'f0b52e',K,1.6); [P([(150+j*18,138),(157+j*18,138),(165+j*18,132),(158+j*18,132)],'2b2320',None) for j in range(10)]
def puxa(q,t): dividida(q,t,False)
def naomexe(q,t): dividida(q,t,True)
def grito(q,t):
    f=t-q.start; v=e(f,2,9); camera(f,[(0,230,146,1.6),(q.n,232,138,2.2)],.3); la_fora(t,0,2)   # larga a porta, vira e toma fôlego
    if f<5: ator('j',222,212,.9,t,f,1,'triste',(1.6-2*v,1),.1,down=14*(1-v),lagrima=1)
    else: u=e(f,9,q.n); ator('j',232,212,.9,t,f,-1,'medo',(1.2-.6*u,-.3-.8*u),-.10*u,.45*e(f,q.n-8,q.n),down=6*(1-v)-3*u,lagrima=1)
def volta(q,t):
    f=t-q.start; b=boca(q,f); g=e(f,0,4); camera(f,[(0,232,138,2.2),(5,230,136,2.6),(q.n,230,138,2.0)],3*g*(b>.05)+.3); la_fora(t,0,2); cheio=max(q.fala[max(0,f-5):f+5] or [0])>.05
    ator('j',232,212,.9,t,f,-1,'grito' if cheio else 'triste',(.6,-1.6*g),.14*g,b,down=3*(1-g),targets={1:(210,147),0:(254,147)},lagrima=1)
    if cheio: gritos(230,130,f,17,(0,pi))
def viram(q,t):
    f=t-q.start; ceu(t,120); camera(f,[(0,232,140,1.15),(q.n*.45,236,138,1.3),(q.n,244,140,1.12)],.6); ceu(t,120); [O(150+j*40,150,34,9,'98b06e',None) for j in range(6)]
    pes=[(238,232,1.12,'old',.20),(196,214,.95,'red',.34),(282,216,.95,gt(10),.42),(168,236,1.12,gt(3),.52),(308,238,1.12,gt(7),.58),(220,188,.66,gt(22),.5),(258,186,.66,gt(25),.62),(300,184,.62,gt(12),.68),(180,186,.64,gt(17),.72)]
    for j,(x,y,z,r,a) in sorted(enumerate(pes),key=lambda v:v[1][1]):
        T=a*q.n; 
        if f<T: tr=lambda k,x=x,y=y,z=z:(x-k*6+T*.9,y,z); k=f*.15; person(x+(T-f)*.9,y,z,t+j*7,r,-1,'run',('oh','wide')[j%2],.6,(1.5,0),track=lambda k,x=x,y=y,z=z:(x+T*.9-k*6,y,z),gait=(k,26,.7,1))
        elif f-T<15 or j%3==1: v=f-T; w=e(v,0,6); ator(r,x,y-5*sin(pi*min(1,v/6)),z,t+j*7,f+j*9,1,'surpresa' if v<9+j%4 else ('medo','triste','forca')[j%3],(1.9+.3*sin(f*.3+j),-.3+.2*(j%3)),-.07*w+.04*sin(f*.2+j),act=('idle','cover','point','idle')[j%4],u=e(v,4,10)*.8)
        else: k=(f-T-15)*.17; person(x+k*13,y,z,t+j*7,r,1,'run','oh',.6,(1.6,0),track=lambda k,x=x,y=y,z=z:(x+k*13,y,z),gait=(k,26,.8,1))
# 6. as mãos
def dedos(q,t,n,g0=0):
    f=t-q.start; camera(f,[(0,240,158,1.5),(3,240,156,1.62),(q.n,240,156,1.7)] if n<3 else [(0,240,156,1.45),(q.n,240,154,1.15)],.4+(3*max(0,1-abs(f-5)/5) if n<3 else 1.6)); p.sky('3a3436','2b2628')
    sobe=10+(9*e(f,0,q.n) if n>2 else 2*e(f,5,11)); yb=168-sobe+tremula(f,.3); B(0,yb,480,200,'fff0c0',None); P([(0,176),(480,176),(480,330),(0,330)],'6b6155',None); P([(150,176),(330,176),(360,320),(120,320)],'c8b17a',None)
    folha(100,380,yb); p.glow(240,172,130,'ffe2a0',.55); mao(206,yb,.72,'ffedd8',1)
    lug=[(252,1.15),(298,1.0),(178,1.0),(230,.95),(276,1.2),(318,1.05),(192,1.15),(216,1.1),(264,.9)]
    for j in range(n-1): x,z=lug[j]; at=(-9 if n>2 and j==0 else 2+(j-(1 if n>2 else 0))*2.4); mao(x,yb,z,CORES[(j+1)%9],e(f,at,at+4))
CORES=('ffe9cc','fff9e9','e8c39c','c89a70','f3d9b8','9a6b48','fff9e9','e0b48c','7d5439')
def mao1(q,t): dedos(q,t,2)
def mao10(q,t): dedos(q,t,10)
def multidao(t,f,linhas,act,m='tense',mao_y=None,festa=0):
    """Cada pessoa tem altura, gesto, olhar e tempo próprios."""
    for k,(y,z,n,x0,x1) in enumerate(linhas):
        for i in range(n):
            s=i*7+k*5; x=x0+(x1-x0)*i/max(1,n-1)+4*sin(i*4.1+k); pulo=festa*5*z*max(0,sin(f*(.24+.02*(s%4))+s)) if s%3 else 0
            kw=dict(targets={0:(x-9*z,mao_y),1:(x+10*z,mao_y)},down=3+3*sin(f*.5+s)) if mao_y and k==0 else {}
            ac=('wave2','idle','wave','cover','idle','thumb')[s%6] if festa else act; mm=('smile','soft','smile','oh','smile')[s%5] if festa else (('line','oh','oh')[s%3] if m in('oh','line','tense') else m)
            person(x,y+2*sin(i*3.3)-pulo,z,t,gt(s),1 if x<240 else -1,ac,mm,.5+.5*sin(f*.19+s) if festa else 1,(1.2+.6*sin(f*.07+s),-.6+.7*sin(f*.09+s*2)),.06*sin(f*(.12+.02*(s%5))+s),**kw)
def mao99(q,t):
    f=t-q.start; camera(f,[(0,236,172,1.9),(q.n*.75,240,140,1),(q.n,240,139,1)],1.2); u=e(f,q.n*.3,q.n); ab=8+20*u+tremula(f,.5); w,h=fora(t,z=Z,yc=172); B(240-w,172-h,2*w,h,'3a3230',None); p.glow(240,165,50,'ffe2a0',.35); porta_fora(t,ab,Z,yc=172)
    for a,b in ((170,206),(262,310)): multidao(t,f,((188,.74,3 if a<200 else 4,a,b),),'idle','line',172-ab+2)
    ator('j',228,200,.66,t,f,1,'forca',(1,.5),.05,down=10,targets={1:(240,172-ab),0:(222,172-ab)})
    multidao(t,f,((222,.84,3,162,190),(224,.84,3,284,318),(262,.98,7,158,322)),'reach','oh')
# 7. a porta sobe
POVO=(184,208,262,284,302)
def dentro(q,t,f,yb,u,humor_povo):
    def povo():
        p.glow(240,150,130,'fffdf0',.95)
        for j,x in enumerate(POVO):
            hp=humor_povo(j); ator(gt(j*5+1),x,203+j%2*3,.86,t,f+j*13,1 if x<240 else -1,hp,(1.2,.2),.05*sin(f*.4+j),targets={0:(x-7,yb+1),1:(x+8,yb+1)},down=5*(1-u)+2*sin(f*.5+j))
    vao(t,yb,povo); [mao(x+s,yb,.34,CORES[(j*2+1)%9],1) for j,x in enumerate(POVO) for s in (-7,8)]
def arranco(f,ts,passo):
    """A porta sobe aos trancos: um puxão de cada vez."""
    return sum(passo*(1.25*e(f,a,a+5)-.25*e(f,a+6,a+12)) for a in ts)
def junto(q,t):
    """Ele vê as mãos, agacha do lado de dentro e puxa junto. Dois trancos: a porta cede pouco a pouco."""
    f=t-q.start; n=q.n; h=arranco(f,(n*.5,n*.76),9); yb=195-h+tremula(f,.8); k=max([0]+[1-(f-a)/8 for a in (n*.5,n*.76) if 0<=f-a<8]); camera(f,[(0,240,176,1.9),(n*.3,234,172,1.75),(n,234,166,2.0)],.5+2.5*k)
    dentro(q,t,f,yb,0,lambda j:'forca'); g=e(f,n*.12,n*.34)
    ator('h',230,226,1.14,t,f,1,'surpresa' if f<n*.26 else 'forca',(.9,2.6-1.6*g),.06+.08*g-.05*k,down=26-7*k,targets={1:(264,yb+1),0:(199,yb+1)} if g>.35 else None); [mao(x,yb,.42,'fffaf0',1) for x in (199,264)] if g>.35 else None; suor(238,136,1.1,f,2)
    escurece(.40+.006*h,1.3); L([(XA+2,yb+2),(XB-2,yb+2)],'fff0b8',2.6) if f<n*.34 else None; p.glow(240,206,80+2*h,'ffe9b0',.65)
def sobe(q,t):
    """Um instante de tensão, e a porta vai embora para cima: a luz entra, ele se ergue, ela corre até ele."""
    f=t-q.start; n=q.n; h=18+arranco(f,(3,12),7)+66*e(f,20,n*.52); u=(h-18)/80; yb=195-h+tremula(f,.9*(1-min(1,u))); camera(f,[(0,234,170,1.9),(18,236,172,1.7),(n*.42,234,146,1.25),(n*.6,232,142,1.3),(n,232,140,1.85)],1.8*(1-min(1,u))+.1)
    dentro(q,t,f,yb,min(1,u),lambda j:'forca' if f<n*.5+j*3 else ('sorriso','alivio','sorriso','alivio','calma')[j]); solta=e(f,n*.4,n*.5); luz=e(f,n*.34,n*.42)*(1-e(f,n*.56,n*.66)); chegou=e(f,n*.56,n*.86)
    alvo={1:(264,yb+1),0:(199,yb+1)} if f<n*.36 and yb>110 else {1:(246,122)} if luz>.2 else {0:(212-4*chegou,184),1:(250,178)} if chegou>.75 else None
    ator('h',228,228,1.14,t,f,1 if chegou<.35 else -1,'forca' if f<n*.34 else 'surpresa' if f<n*.62 else 'alivio',(.9+.4*luz,.8-.8*u) if chegou<.35 else (1,1.4),.12*(1-min(1,u))-.05*luz+.08*chegou,down=24*(1-e(f,16,n*.46))+12*e(f,n*.74,n*.95),targets=alvo,lagrima=f>n*.55)
    if f<n*.36 and yb>110: [mao(x,yb,.42,'fffaf0',1) for x in (199,264)]
    escurece(min(1,.50+.5*u),1.3-.3*min(1,u)) if u<1 else None
    if chegou>0: corre(160,214,.72,203,230,.76,min(.985,chegou),t,'j',5) if chegou<.97 else ator('j',203,230,.76,t,f,1,'alivio',(1.2,-1.2),.08,targets={1:(222,176),0:(216,182)})
    p.glow(240,170,150,'fff0c0',.35*min(1,u))
def abraco(q,t):
    f=t-q.start; camera(f,[(0,232,160,1.35),(q.n,230,154,1.85)],.15); fora(t,tarde=True,z=1,yc=158); porta_fora(t,96,1,yc=158); p.glow(240,120,110,'ffd98a',.45)
    multidao(t,f,((172,.66,8,160,320),(184,.74,7,166,318)),'idle','smile',festa=1); desfoca(1); u=.82+.18*e(f,0,10); bal=.025*sin(f*.13)
    ator('h',258,236,1.38,t,f,-1,'alivio',(1.2,1.2),.13*u+bal,down=24*u,targets={1:(206,184),0:(214,196)},lagrima=1); ator('j',218,230,1.0,t,f,1,'alivio',(1.2,-.6),.10*u+bal,targets={1:(256,172),0:(250,182)})
    for j in range(9): D(168+(j*53+f*.35)%146,(200-(f*.6+j*31)%190),1.3,'fff0b8')
def final(q,t):
    """Os dois se olham e depois olham para quem está assistindo."""
    f=t-q.start; n=q.n; camera(f,[(0,236,150,1.3),(n*.35,238,148,1.34),(n,241,146,1.56)],.12); fora(t,tarde=True,z=.9,yc=140); porta_fora(t,84,.9,yc=140); p.glow(240,110,120,'ffd98a',.4); multidao(t,f,((160,.6,5,160,232),(160,.6,2,304,322),(182,.78,4,160,226),(184,.8,1,312,312)),'idle','smile',festa=1); desfoca(1)
    v=e(f,n*.3,n*.45); w=e(f,n*.55,n*.7); ator('h',262,246,1.55,t,f,-1,'alivio' if f<n*.16 else 'calma' if w<.5 else 'sorriso',(2.4-2.1*v,1.9-1.8*v),-.07*(1-v)+.03*sin(f*.14),down=2*sin(f*.12),targets={0:(216,172)})
    ator('j',208,250,1.05,t,f,1,'sorriso' if f<n*.3 or w>.4 else 'calma',(2.2-2*v,-2+2*v),.07*(1-v)+.05*sin(f*.16),down=1.5+1.5*sin(f*.2),act='wave' if w>.1 else 'idle',u=w)
ids=[c[4] for c in json.loads((Path(__file__).parent/'cenas.json').read_text())]
def com_transicao(fn):
    def roda(q,t): fn(q,t); transicao(q,t-q.start)
    return roda
NOVAS={n:com_transicao(globals()[n]) for n in ids}
movie42.DIRECT.update(NOVAS); story42.RULES['view']+=ids
def volume(i):
    """Abertura da boca, quadro a quadro, medida no áudio da própria fala."""
    w=wave.open(str(Path(__file__).parent/'render'/'b14'/'voice'/f'{i:02d}.wav')); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.; s=np.where(abs(a)>.002)[0]; a=a[max(0,s[0]-576):]; n=w.getframerate()//30
    jan=[a[k*n:(k+1)*n] for k in range(len(a)//n)]; v=np.array([np.sqrt(np.mean(x**2)) for x in jan]); v=np.clip(v/np.percentile(v,92),0,1)
    # som grave = boca redonda ("oh"); som agudo = boca larga ("ee", "s")
    fr=np.fft.rfftfreq(n,1/w.getframerate()); c=np.array([np.sum(fr*np.abs(np.fft.rfft(x*np.hanning(n))))/(np.sum(np.abs(np.fft.rfft(x*np.hanning(n))))+1e-6) for x in jan])
    bom=v>.14; lo,hi=np.percentile(c[bom],[15,85]); o=1-np.clip((c-lo)/(hi-lo+1),0,1); o=np.convolve(np.pad(o,1,'edge'),[.25,.5,.25],'valid')
    return [float(x) if x>.14 else 0. for x in v]+[0.]*120,[float(x) for x in o]+[.5]*120
def direcao(rows,orig=story42.direct):
    orig(rows)
    for i,r in enumerate(rows):
        r['batidas']=[r['n']-52+j*13 for j in range(3)]; r['events']=[]; r['fala'],r['forma']=volume(i)   # os sons são feitos em sons.py
