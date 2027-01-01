"""Cenas próprias: sala desabando e porta de aço que cai (a skill não é alterada).
No quadro vertical aparecem x de 164 a 316 e y de 0 a 270."""
from people42 import *
import movie42,story42
GENTE=('red','rose','old','driver','green','plum')
ACO,ACO2,BORDA='6f7d86','55626b','3a444c'
def escurece(k,azul=1.15):
    a=p.A[:,:,:3].astype(np.float32)*k; a[:,:,0]*=azul; p.A[:,:,:3]=np.clip(a,0,255).astype(np.uint8)
def aflito(x,y,z,t,d,m,look,tilt=0,**k):
    """O herói fazendo força: sobrancelhas de esforço, sem cara de bravo."""
    c=person(x,y,z,t,'h',d,'idle',m,0,look,tilt,**k)[2]; gx=look[0]*d+.5; h=look[1]
    for j in (-1,1): L([c(gx+j*8.6,h-2.7),c(gx+j*3.1,h-4.9)],K,1.15*z)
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
def parede(f,rach=1):
    p.sky('a39a8b','8b8174')
    for j in range(7):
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
def segura(q,t):
    f=t-q.start; s=q.state; ceu(t,140); D(214,150,30,'fff3cf'); p.glow(222,150,90,'fff0c0',.55)
    yb=97+1.2*sin(f*.9)
    if s=='open': yb=-10+100*e(f,0,q.n)
    if s=='b': yb=90+12*e(f,0,5)-5*e(f,5,11)+1.3*sin(f*.9)
    ab=s in ('a','on')
    def leva(fundo):
        if not ab: return
        for j in range(8):
            v=(f*.021*(1.25 if q.label=='99' else 1)+j/8+.07*(j%2))
            if s=='on' and q.label=='99' and v>1.05: continue
            v%=1
            if (v>.6)!=fundo: continue
            x0=150 if j%2 else 196; corre(x0,246,1.05,216-8*(j%2),172,.5,v,t+j*9,GENTE[(j+(0 if q.label=='10' else 2))%6])
        if s=='on' and q.label=='99' and not fundo:
            v=e(f,q.n*.30,q.n*1.25); corre(152,240,.72,206,182,.42,min(.59,v),t,'j',10)
    leva(True)
    # parede com o vão
    for a,b in ((60,XA-11),(XB+11,420)): B(a,-60,b-a,270,'968c7e',None)
    for j in range(8): L([(60,8+j*27),(XA-11,8+j*27)],'857b6e',1); L([(XB+11,8+j*27),(420,8+j*27)],'857b6e',1)
    P([(60,200),(XA,200),(XA-4,206),(XB+4,206),(XB,200),(420,200),(420,300),(60,300)],'7d7264',None); L([(60,200),(XA-11,200)],K,1.5); L([(XB+11,200),(420,200)],K,1.5)
    P([(XA+4,202),(XB-4,202),(XB+22,290),(XA-34,290)],'bfae86',None)   # luz no chão
    folha(XA,XB,yb); batente(XA,XB,0,204)
    if s=='open':
        u=e(f,q.n*.35,q.n*.95); tr=lambda k:(330-64*k/5,222-8*k/5,1); person(330-64*u,222-8*u,1,t,'h',-1,'run','wide',.6,(1,-1),track=tr,gait=(u*5,26,.7,1-u))
        for j in range(3): person(190+j*24,232+j*3,.95,t+j*7,GENTE[j],1,'point' if j==1 else 'cover','wide',1,(1,-1.5))
        for m in (-1,1): L([(240+m*40,yb+9),(240+m*40,yb+22)],'f6ead0',2); L([(240+m*40-4,yb+17),(240+m*40,yb+23),(240+m*40+4,yb+17)],'f6ead0',2)
    else:
        x=262; treme=.8*sin(f*1.9); d=5+(6*e(f,0,5)-4*e(f,6,13) if s=='b' else 1.5*sin(f*.25))
        m='oh' if (f//12)%3==1 else 'line'
        aflito(x+treme*.4,212,1.08,t,-1,m,(1,-.2),.05*sin(f*.3),down=d,targets={0:(x-17,yb+1),1:(x+19,yb+1)})
        for j in range(3): k=(f*1.6+j*15)%40; L([(x+(j-1)*19,yb+14+k*.5),(x+(j-1)*21,yb+18+k*.5)],'bfe3ee',1.8)
        if s=='b':
            k=e(f,2,14); [D(x+m*(12+34*k),yb+3,(5-4*k),'e7dcc5') for m in (-1,1)] if k<1 else None
    leva(False)
    queda(f,5,sem=(190,290)); poeira(f); 
    if s=='on':
        u=e(f,0,6); z=1+.45*sin(pi*u); B(203,30-9*z,74,19+12*z,'1b1618','ffd34d',2); txt(240,41,q.label+' / 99',21*z,'ffd34d',70)
def desaba(q,t):
    f=t-q.start; parede(f); chao()
    for j in range(7): person(176+j*21,205+8*(j%2),.72+.1*(j%2),t+j*11,GENTE[j%6],1 if j<4 else -1,'cover','wide',1,(0,-2),.07*sin(f*.3+j))
    person(232,236,1.1,t,'h',1,'cover' if f<22 else 'point','wide',1,(1,-1.6 if f<22 else 0)); person(190,238,.74,t,'j',1,'cover','wide',1,(1,-2))
    u=e(f,3,26)**2   # a laje quebra e desce
    P([(150,-40),(262,-40),(256,8+34*u),(214,14+50*u),(150,6+22*u)],'746a5e',K,2.2); P([(262,-40),(330,-40),(330,8+40*u),(290,4+26*u),(268,10+52*u)],'82776a',K,2.2)
    for x in (192,240,284): L([(x,0),(x+4,24+40*u)],'b4552f',2.2)
    queda(f,13,s=1.15); poeira(f,26)
def saida(q,t):
    f=t-q.start; p.sky('4a433d','5b5249'); cx,cy=240,104
    for k in (2.6,1.75,1.18,.8):
        P([(cx-62*k,cy-58*k),(cx+62*k,cy-58*k),(cx+62*k,cy+48*k),(cx-62*k,cy+48*k)],{2.6:'6a6157',1.75:'7a7064',1.18:'8a8072',.8:'998e7f'}[k],K,1.5)
    P([(cx-24,cy+34),(cx+24,cy+34),(cx+120,290),(cx-120,290)],'cdbb8e',None)
    B(216,64,48,74,'fff3cf',None); yb=72+26*e(f,0,q.n*1.4); folha(216,264,yb,60); B(209,58,7,80,ACO2,K,1.2); B(264,58,7,80,ACO2,K,1.2); p.glow(240,118,95,'fff0c0',.8)
    B(221,40,38,14,'2f6b3c',K,1.2); txt(240,47,'EXIT',10,'f4fff0',34)
    for j in range(7): v=min(1,f*.012+j*.07); corre(168+j*23,262-5*(j%3),1.1,222+j*6,158,.42,v*.8,t+j*8,GENTE[j%6] if j!=3 else 'h')
    queda(f,8,chao=230); poeira(f)
def rosto(q,t):
    f=t-q.start; b=q.state=='b'; parede(f); u=e(f,4,q.n*.75) if b else 0; yb=34+22*u+1.4*sin(f*(1.6 if b else .9))
    z=2.35; y=z*93+98+18*u
    p.glow(190,120,110,'fff0c0',.35)
    falando=not b and (f//5)%2==0
    aflito(240+1.3*sin(f*1.7),y,z,t,-1,'oh' if (falando if not b else u>.55) else 'line',(1.4,.6),.05*sin(f*.3)+.06*u,down=10*u,targets={0:(192,yb+2),1:(290,yb+2)})
    folha(150,330,yb)
    for j in range(4):
        k=(f*1.7+j*21)%70; x=(208,274,262,216)[j]; O(x,y-z*93-2+k,2,3.6,'a9dcee',K,.7)
    queda(f,4,sem=(195,285),chao=230); poeira(f)
def fora(t,y0=-60,abre=0,tarde=False,z=1,cx=240,yc=178):
    """A porta vista de fora: bloco de concreto num campo claro. abre = quanto a porta subiu."""
    ceu(t,yc-8,tarde); w,h=62*z,118*z
    P([(cx-w-34*z,yc),(cx-w-26*z,yc-h-30*z),(cx+w+26*z,yc-h-30*z),(cx+w+34*z,yc)],'b3a994',K,2)
    for j in range(5): L([(cx-w-29*z,yc-h-22*z+j*29*z),(cx-w-12*z,yc-h-22*z+j*29*z)],'978d79',1)
    B(cx-w,yc-h,2*w,h,'1a1518',None); return w,h
def porta_fora(t,abre,z=1,cx=240,yc=178):
    w,h=62*z,118*z; folha(cx-w,cx+w,yc-abre,yc-h); B(cx-w-9*z,yc-h-9*z,2*w+18*z,10*z,ACO2,K,1.6)
    for s in (-1,1): B(cx+s*(w+4.5*z)-4.5*z,yc-h,9*z,h,ACO2,K,1.6)
def fogem(q,t):
    f=t-q.start; z=.72; fora(t,z=z,yc=128,cx=240); yb=46*1
    aflito(252,128,.4,t,-1,'oh',(1,0),0,targets={0:(246,128-yb+1),1:(259,128-yb+1)}); porta_fora(t,yb,z,yc=128)
    for j in sorted(range(13),key=lambda j:(f*.012+j*.0769)%1):
        v=(f*.012+j*.0769)%1; x1=(150,214,278,330,182,246,310)[j%7]; r=GENTE[j%6]
        corre(240,134,.34,x1,262,1.25,v**1.3,t+j*7,r,12)
def bate(q,t):
    f=t-q.start; ceu(t,140); h=q.n-20; u=min(1,.16*e(f,0,h-7)+.84*min(1,max(0,(f-h+7)/7))**2); yb=92+112*u
    for a,b in ((60,XA-11),(XB+11,420)): B(a,-60,b-a,270,'968c7e',None)
    B(60,200,360,110,'7d7264',None); L([(60,204),(420,204)],K,1.5)
    folha(XA,XB,yb); batente(XA,XB,0,204)
    c=e(f,h-6,h+2); person(262+22*c,222,1.08,t,'h',-1,'cover' if f>h-6 else 'idle','wide',1,(1,0),.1*c,down=4+13*c)
    if f>=h:
        k=(f-h)/18
        if k<1:
            for j in range(16): a=pi*j/15; D(240+(62+50*k)*cos(a),206-22*sin(a)*k,(9+j%4*2)*(1-k),'d9ccb4')
            for s in (-1,1): L([(240+s*70,196),(240+s*(84+22*k),186-14*k)],'fff6df',2.6*(1-k)+.2)
    queda(f,6,sem=(190,290)); entulho(244); poeira(f,22)
    if f>=h: escurece(1-.5*e(f,h,h+12))
def batidas(q,f):
    """força de cada uma das três batidas neste quadro"""
    return [max(0,1-(f-a)/9) if f>=a else 0 for a in q.batidas]
def escuro(q,t):
    f=t-q.start; a=q.state=='a'; parede(f); B(60,200,360,110,'7d7264',None)
    bt=batidas(q,f) if a else []; k=max(bt or [0]); trem=1.2*k*sin(f*3)
    folha(XA+trem,XB+trem,204); batente(XA,XB,0,204); entulho(250,9)
    up=e(f,q.batidas[0]+3,q.batidas[0]+10) if a and q.batidas else 0
    person(214,234,1.12,t,'h',1,'cover' if not a else 'idle','line' if up<.5 else 'oh',1-up,(2,1.8-2.8*up),.24*(1-up)-.05*up,down=20-5*up)
    escurece(.30,1.35)
    L([(XA+2,206),(XB-2,206)],'ffe9a8',2.4); p.glow(240,210,70,'ffe2a0',.55); p.glow(222,140,80,'9db4d6',.28)
    for j in range(8): D(190+(j*31+f*.3)%110,80+(j*37+f*.5)%120,.9,'a9b3bd')
    if k>0:
        i=max(range(len(bt)),key=lambda j:bt[j]); x,y=276,168
        for j in range(3): r=(7+j*8)*(1.25-.35*k); L([(x+r*cos(-1+m*.25),y+r*sin(-1+m*.25)) for m in range(9)],'ffe9a8',2.2*k+.3); L([(x-r*cos(-1+m*.25),y+r*sin(-1+m*.25)) for m in range(9)],'ffe9a8',2.2*k+.3)
    if a:
        n=sum(f>=b for b in q.batidas)
        for j in range(n): txt(212+j*28,52,'KNOCK',10+6*max(0,bt[j]),'fff6df',27)
def pequena(q,t):
    f=t-q.start; s=q.state
    if s=='b':    # gancho: silhueta na contraluz, voltando sozinha
        p.sky('2a2430','3d3340'); P([(206,64),(274,64),(330,290),(150,290)],'8a7350',None); B(206,40,68,124,'fff3cf',None); p.glow(240,110,120,'ffe2a0',.9)
        folha(206,274,70,20); B(197,20,9,144,ACO2,K,1.4); B(274,20,9,144,ACO2,K,1.4)
        u=e(f,0,q.n); tr=lambda k:(240,160+5*k,.6+.075*k); person(*tr(u*6),t,'j',1,'idle','line',0,(.3,0),track=tr,gait=(u*6,26,0,1)); return
    if s=='a':    # de perto
        fora(t,z=2.1,yc=262); porta_fora(t,0,2.1,yc=262); z=2.1
        person(236,z*93+88,z,t,'j',1,'idle','line',0,(1.3-1.6*e(f,10,24),-1+2.6*e(f,10,24)),.05*sin(f*.1)); return
    z=1.12; ab=0; fora(t,z=z,yc=190); porta_fora(t,0,z,yc=190); k=0
    if s=='normal': # minúscula diante da porta, batendo
        v=abs(sin(f*.28)); person(222,204,.64,t,'j',1,'idle','line',0,(1.5,-1),.03,targets={1:(243-5*v,160)})
        for j in range(2): r=5+j*6; L([(247+r*cos(-.9+m*.3),160+r*sin(-.9+m*.3)) for m in range(7)],'fff6df',1.8*(1-v)+.2)
    elif s=='turn': # encosta a mão e fala com a porta
        person(214,214,1.02,t,'j',1,'idle','oh' if (f//5)%2 else 'soft',0,(1.8,-.6),.04,targets={1:(252,138),0:(240,146)})
    else:           # agacha e agarra a borda
        u=e(f,3,14); ty=188-2*u; person(216,216,1.02,t,'j',1,'idle','oh' if (f//5)%2 else 'line',0,(2,1),.10*u,down=20*u,targets={1:(252,150+38*u),0:(238,150+38*u)})
def ergue(q,t):
    f=t-q.start; a=q.state=='a'; parede(f); B(60,200,360,110,'7d7264',None); u=e(f,0,9) if not a else 1
    tr=(1.1*sin(f*2.1) if a else .5*sin(f*1.7)*u); folha(XA,XB,203-.9*u+tr*.3); batente(XA,XB,0,204); entulho(252,9)
    cansa=e(f,q.n*.55,q.n*.8) if a else 0
    aflito(238+tr,226,1.18,t,1,'line',(1,1.6),.07+.12*cansa,down=23*u-4*cansa,targets={0:(222+tr,199),1:(262+tr,199)})
    escurece(.42,1.3); L([(XA+2,206),(XB-2,206)],'ffe9a8',2.6+u); p.glow(240,210,80,'ffe2a0',.6)
    if cansa<.5:
        for j in range(3): k=(f*1.8+j*13)%38; O(224+j*17,112+k,1.6,3,'a9dcee',None)
def mao(x,y,z,c,u):
    """Quatro dedos que entram por baixo da porta e agarram a borda."""
    if u<=0: return
    for j in range(4):
        xx=x+(j-1.5)*6.4*z; h=(15+(3 if j in (1,2) else 0))*z*u; L([(xx,y+3),(xx+.5*z,y-h)],K,7.6*z); L([(xx,y+3),(xx+.5*z,y-h)],c,5*z)
    L([(x-15*z,y+4),(x-10*z,y-6*z*u)],K,7.4*z); L([(x-15*z,y+4),(x-10*z,y-6*z*u)],c,4.8*z)
CORES=('ffe9cc','fff9e9','e8c39c','c89a70','f3d9b8','9a6b48','fff9e9','e0b48c','7d5439')
def dedos(q,t):
    f=t-q.start; a=q.state=='a'; n=9 if a else 2; p.sky('3a3436','2b2628')
    sobe=10+(9*e(f,0,q.n) if a else 1.5*e(f,8,16)); yb=168-sobe+.5*sin(f*1.8)
    B(60,yb,360,200,'fff0c0',None); P([(60,176),(420,176),(420,300),(60,300)],'6b6155',None); P([(150,176),(330,176),(360,300),(120,300)],'c8b17a',None)
    folha(100,380,yb); p.glow(240,172,130,'ffe2a0',.55)
    mao(190,yb,.72,'ffe9cc',1)
    lug=[(258,1.15),(302,1.0),(222,1.05),(173,.95),(284,1.2),(238,.95),(312,1.1),(204,1.15),(268,.9)]
    for j in range(n-1 if a else 1):
        x,z=lug[j]; at=(-9 if a and j==0 else 2+(j-(1 if a else 0))*4); mao(x,yb,z,CORES[(j+1)%9],e(f,at,at+5))
def multidao(t,f,linhas,act,m='tense',mao_y=None,yporta=None):
    for k,(y,z,n,x0,x1) in enumerate(linhas):
        for i in range(n):
            x=x0+(x1-x0)*i/max(1,n-1)+3*sin(i*4.1+k); r=GENTE[(i*5+k*2)%6]
            kw=dict(targets={0:(x-9*z,mao_y),1:(x+10*z,mao_y)}) if mao_y and k==0 else {}
            person(x,y+2*sin(i*3.3),z,t+13*i+7*k,r,1 if x<240 else -1,act,m,1,(1,-.6),.04*sin(f*.3+i),**kw)
def todos(q,t):
    f=t-q.start; z=1.12; u=e(f,6,q.n*.85); ab=10+74*u; w,h=fora(t,z=z,yc=172)
    B(240-w,172-h,2*w,h,'3a3230',None); p.glow(240,150,60,'ffe2a0',.35)
    (lambda *a,**k: aflito(*a[:4],1,'line',(0,-.2),**k) if u<.8 else person(*a,**k))(240,180,.84,t,'h',1,'idle','smile',0,(0,-.4),down=34*(1-u)+2,targets={0:(226,172-ab+1),1:(254,172-ab+1)})
    porta_fora(t,ab,z,yc=172)
    for a,b in ((170,206),(272,310)): multidao(t,f,((186,.72,3,a,b),),'idle','line' if u<.8 else 'smile',172-ab+2)
    person(217,200,.62,t,'j',1,'idle','oh' if u<.8 else 'smile',0,(1,-1),targets={1:(226,172-ab*.6),0:(212,172-ab*.6)})
    multidao(t,f,((212,.76,2,162,190),(214,.76,2,288,318),(262,.86,7,158,322),(284,1.0,6,170,314)),'reach' if u<.8 else 'wave2','oh' if u<.8 else 'smile')
def abraco(q,t):
    f=t-q.start; z=1.0; w,h=fora(t,tarde=True,z=z,yc=158); porta_fora(t,96,z,yc=158); p.glow(240,120,110,'ffd98a',.45)
    multidao(t,f,((172,.66,9,160,320),),'idle','smile')
    u=e(f,2,20); xk=192+27*u; yk=226
    person(262,236,1.38,t,'h',-1,'idle','soft',0,(1.2,1.6),.13*u,down=22*u,targets={1:(xk-8*u,186),0:(xk+3,196)} if u>.55 else None)
    tr=lambda k:(192+27*k/4,yk,1.0); person(xk,yk,1.0,t,'j',1,'idle','smile',0,(1.4,-.8),.1*u,**(dict(track=tr,gait=(u*4,26,.5,1)) if u<.98 else {}),targets={1:(260,170),0:(252,180)} if u>.55 else None)
    for j in range(9): D(168+(j*53+f*.35)%146,(200-(f*.6+j*31)%190),1.3,'fff0b8')
def final(q,t):
    f=t-q.start; fora(t,tarde=True,z=.9,yc=140); porta_fora(t,84,.9,yc=140); p.glow(240,110,120,'ffd98a',.4)
    multidao(t,f,((158,.6,10,158,322),(176,.78,8,160,320)),'idle' if q.state!='a' else 'wave','smile')
    person(264,246,1.62,t,'h',-1,'point' if 0 else ('wave' if q.state=='a' else 'idle'),'smile' if q.state=='a' else 'soft',e(f,2,12),(.6,.2),.03*sin(f*.1),targets=None if q.state=='a' else {1:(216,206)})
    person(204,250,1.08,t,'j',1,'wave' if q.state=='a' else 'idle','smile',e(f,5,15),(.6,0),.04*sin(f*.12))
NOVAS=dict(segura=segura,desaba=desaba,saida=saida,rosto=rosto,fogem=fogem,bate=bate,escuro=escuro,pequena=pequena,ergue=ergue,dedos=dedos,todos=todos,abraco=abraco,final=final)
movie42.DIRECT.update(NOVAS); story42.RULES['view']+=list(NOVAS)
def direcao(rows,orig=story42.direct):
    orig(rows)
    for r in rows:
        r['batidas']=[r['n']-62+j*13 for j in range(3)] if r['view']=='escuro' and r['state']=='a' else []
        r['events']=[]   # os sons deste vídeo são feitos em sons.py
