"""Cenas de "He Kept The Light On": farol, mar revolto, vila e barco, com luz dinâmica.
No quadro vertical aparecem x de 164 a 316 e y de 0 a 270."""
from direcao import *
from math import atan2
# ---------- luz ----------
def ilumina(amb,luzes=()):
    """Escurece a cena e acende só o que está perto de cada luz: (x,y,raio,(R,G,B),força)."""
    h,w=p.A.shape[:2]; n=8; yy,xx=np.mgrid[0:h//n,0:w//n].astype(np.float32)*n; m=np.empty((h//n,w//n,3),np.float32); m[:]=amb[::-1]
    for x,y,r,c,k in luzes:
        if k<=0: continue
        u,v=p.at(x,y); rr=max(1,r*p.H); m+=(k*np.exp(-((xx-u)**2+(yy-v)**2)/rr**2))[:,:,None]*(np.float32(c[::-1])/255)
    m=cv2.resize(m,(w,h),interpolation=cv2.INTER_LINEAR); p.A[:]=np.clip(p.A.astype(np.float32)*m,0,255).astype(np.uint8)
NOITE=(.34,.42,.66); QUENTE=(255,196,110)
def feixe(x,y,dx,dy,abre,k=1,cor=(255,236,170)):
    """Facho de luz que se abre e some com a distância."""
    h,w=p.A.shape[:2]; n=4; a=np.array(p.at(x,y),np.float32)/n; b=np.array(p.at(x+dx,y+dy),np.float32)/n; d=b-a; c=np.hypot(*d)
    if c<4 or k<=0: return
    q=np.array([-d[1],d[0]])/c*abre*p.H/n; m=np.zeros((h//n,w//n),np.float32); cv2.fillPoly(m,[np.int32([a+q*.06,b+q,b-q,a-q*.06])],1.)
    yy,xx=np.mgrid[0:h//n,0:w//n].astype(np.float32); m*=np.clip(1-np.hypot(xx-a[0],yy-a[1])/c,0,1)**.8; m=cv2.resize(cv2.GaussianBlur(m,(0,0),3),(w,h))
    p.A[:]=np.clip(p.A+m[:,:,None]*np.float32(cor[::-1])*k,0,255).astype(np.uint8)
def facho(x,y,f,k=1,tam=300):
    """O farol girando: dois fachos opostos e um clarão quando aponta para nós."""
    if k<=0: return
    a=f*.06+.5; c=cos(a); feixe(x,y,tam*c,16*sin(a),26+14*abs(sin(a)),.62*k); feixe(x,y,-tam*c,-10*sin(a),22,.38*k); p.glow(x,y,32+46*(1-abs(c))**2,'fff0b8',.62*k); p.glow(x,y,13,'ffffff',k)
def relampago(x,y0,y1,s=0,k=1):
    pts=[(x,y0)]
    while pts[-1][1]<y1: n=len(pts); pts.append((pts[-1][0]+13*sin(n*2.7+s)+3,pts[-1][1]+11+5*sin(n*1.9+s)))
    L(pts,'cfe0ff',5*k); L(pts,'ffffff',2.2*k); m=pts[len(pts)//2]; L([m,(m[0]+14,m[1]+13),(m[0]+19,m[1]+27)],'dfeaff',1.5*k); p.glow(m[0],m[1],110,'9fb8ff',.7*k)
def clarao(f,a,d=7): return max(0,1-(f-a)/d) if f>=a else 0
def pisca(f,ts,d=5): return 0 if any(a<=f<a+d for a in ts) else 1
# ---------- tempo e mar ----------
def nuvens(f,cor='3d4a63',y=18,n=9):
    for j in range(n): O(130+(j*41+f*.35)%230,y+9*sin(j*2.3),34+7*sin(j),13+4*cos(j*1.7),cor,None)
def ceu(f,tempest=1):
    if tempest: p.sky('2c3850','5f7390'); nuvens(f,'46546f',34); nuvens(f*1.5+70,'374359',14)
    else:
        p.sky('2a3566','6f7fb8'); [D(150+(j*53)%180,(j*37)%105,.7+.5*(j%3==0)+.3*sin(f*.1+j),'fffbe0') for j in range(38)]; D(196,38,12,'fdf3cf',None); D(201,35,10.5,'3a4677',None)
def chuva(f,n=75,k=1):
    for j in range(n):
        x=140+(j*37.7-f*5.2)%205; y=(j*53.3+f*(17+j%5))%330-30; L([(x,y),(x-4.5*k,y+15)],('9db3cb','b9cbe0')[j%2],.55+.25*(j%3==0))
def alt(x,f,c): y,a,l,v,s=c; return y+a*sin(x/l+f*v+s)+.34*a*sin(x/l*2.3-f*v*1.3+s)
def onda(f,c,cor,crista='a9c6d8',g=1.7,base=420):
    pts=[(x,alt(x,f,c)) for x in range(40,441,7)]; P(pts+[(440,base),(40,base)],cor,None); L(pts,crista,g)
    for j in range(13):
        x=150+(j*29+f*c[3]*-9)%180; L([(x,alt(x,f,c)+6+j%4*6),(x+9,alt(x+9,f,c)+6+j%4*6)],crista,.8)
def espuma(x,y,f,n=12,r=26):
    for j in range(n): k=((f*1.7+j*9)%24)/24; a=pi*(1.05+.9*((j*.618)%1)); D(x+cos(a)*r*k*1.3,y+sin(a)*r*k*1.5+20*k*k,3.2*(1-k)+.4,'dfeef5',None)
def pedra(x,y,s,c='47505f'):
    P([(x-20*s,y+30),(x-15*s,y-10*s),(x-7*s,y-16*s),(x-3*s,y-38*s),(x+4*s,y-30*s),(x+9*s,y-12*s),(x+17*s,y-6*s),(x+22*s,y+30)],c,K,1.7); L([(x-3*s,y-36*s),(x-1*s,y-18*s),(x-6*s,y-4*s)],'6b7688',1.2)
# ---------- construções ----------
def farol(x,y,z,quebrado=0,aceso=1):
    """Torre listrada. Devolve o ponto da lâmpada."""
    l=lambda k:(15-5.5*k)*z; H=112*z
    for j in range(6): a,b=j/6,(j+1)/6; P([(x-l(a),y-H*a),(x+l(a),y-H*a),(x+l(b),y-H*b),(x-l(b),y-H*b)],('f1ece0','c9473c')[j%2],K,1.5*z**.5)
    P([(x+l(0)*.35,y),(x+l(0),y),(x+l(1),y-H),(x+l(1)*.35,y-H)],'00000000' and 'a89f97' if 0 else None,None,0) if 0 else None
    B(x-4.5*z,y-17*z,9*z,17*z,'6b4630',K,1.2); [B(x-2*z,y-(38+j*32)*z,4*z,7*z,'4b5a70',K,.9) for j in (0,1)]
    B(x-14*z,y-H-5*z,28*z,5*z,'59616e',K,1.4); [L([(x+u*z,y-H-5*z),(x+u*z,y-H-12*z)],K,.9) for u in (-12,-6,0,6,12)]; L([(x-13*z,y-H-12*z),(x+13*z,y-H-12*z)],K,1)
    B(x-8*z,y-H-24*z,16*z,19*z,'ffe9a0' if aceso else '4a5668',K,1.4); [L([(x+u*z,y-H-24*z),(x+u*z,y-H-5*z)],K,.9) for u in (-3,3)]
    if quebrado: P([(x-10*z,y-H-24*z),(x-9*z,y-H-31*z),(x-3*z,y-H-29*z),(x+1*z,y-H-35*z),(x+5*z,y-H-27*z),(x+10*z,y-H-24*z)],'8b3029',K,1.4)
    else: P([(x-10.5*z,y-H-24*z),(x-6*z,y-H-33*z),(x,y-H-38*z),(x+6*z,y-H-33*z),(x+10.5*z,y-H-24*z)],'b23c33',K,1.4); L([(x,y-H-38*z),(x,y-H-45*z)],K,1.3)
    return x,y-H-14*z
def penhasco(y=150,x=250,c='5a6470'):
    P([(x-26,y+70),(x-20,y+34),(x-10,y+22),(x-6,y+6),(x+8,y),(x+60,y-4),(x+180,y-8),(x+180,y+200),(x-30,y+200)],c,K,1.9); P([(x-6,y+6),(x+8,y),(x+60,y-4),(x+180,y-8),(x+180,y+6),(x+50,y+8),(x+6,y+9)],'6f8a62',None)
    for a,b in ((4,30),(26,22),(44,40),(60,24)): L([(x+a,y+b),(x+a+5,y+b+12),(x+a+1,y+b+24)],'444d58',1.2)
def navio(x,y,z,f):
    y+=2*sin(f*.1); P([(x-22*z,y-6*z),(x+24*z,y-8*z),(x+17*z,y+5*z),(x-17*z,y+5*z)],'8a4a3a',K,1.3); B(x-10*z,y-17*z,16*z,10*z,'e9e0cc',K,1.1); [B(x+u*z,y-14*z,3*z,4*z,'ffdf7e',None) for u in (-7,-1)]; L([(x+10*z,y-7*z),(x+10*z,y-28*z)],K,1.2)
def casa(x,y,z,i): 
    c=('d8c2a0','b9c7c9','d9a58c','c7bfa9','a9b99a')[i%5]; w=11*z; B(x-w,y-17*z,2*w,17*z,c,K,1.1); P([(x-w-3*z,y-17*z),(x,y-(28+i%3*3)*z),(x+w+3*z,y-17*z)],('8c4a3c','56677b','7a5a48')[i%3],K,1.1); return [(x-5*z,y-10*z),(x+5*z,y-10*z)] if i%2 else [(x,y-10*z)]
def janelas(ps,z,k=1,halo=1,caixa=1):
    for x,y in ps:
        if k>0 and caixa: B(x-2.6*z,y-3.2*z,5.2*z,6.4*z,'ffe08a',K,.8)
        if k>0: p.glow(x,y,15*z*halo,'ffc45e',.75*k)
VILA=[(x+5*sin(j*1.7+r*2),y,z,j+r*7) for r,(y,z,n,a,b) in enumerate(((118,.62,11,166,318),(135,.8,9,162,320),(156,1.,7,168,316))) for j,x in enumerate([a+(b-a)*k/(n-1) for k in range(n)])]
def lampada(x,y,z,on=1):
    L([(x-3.5*z,y-7*z),(x,y-11*z),(x+3.5*z,y-7*z)],K,1.2*z); B(x-4*z,y-7*z,8*z,10*z,'ffe28a' if on else '5b6472',K,1.3*z); B(x-5*z,y+3*z,10*z,2.4*z,'7b4a33',K,1*z); B(x-4.6*z,y-9*z,9.2*z,2.4*z,'7b4a33',K,1*z)
    if on: D(x,y-2*z,1.9*z,'ffffff',None)
def brilho(x,y,r=46,k=1):
    if k>0: p.glow(x,y,r,'ffc25a',.62*k); p.glow(x,y,r*.28,'fff3c4',.9*k)
# ---------- barco ----------
def barco(f,x,z,c,quem,frente,inc=0,remo=True):
    """Barco boiando na onda c. quem = lista de funções que recebem R (ponto do barco -> ponto da cena)."""
    y=alt(x,f,c)-3*z; a=.75*atan2(alt(x+22*z,f,c)-alt(x-22*z,f,c),44*z)+inc; R=lambda u,v:(x+z*(u*cos(a)-v*sin(a)),y+z*(u*sin(a)+v*cos(a)))
    P([R(-46,-9),(R(-20,-13)),R(20,-13),R(48,-13),R(34,2),R(-32,2)],'5a3325',K,1.6*z**.5)
    for q_ in quem: q_(R,a)
    P([R(-47,-10),R(-20,-5),R(16,-5),R(50,-14),R(39,10),R(28,16),R(-30,16),R(-40,8)],'b5502f',K,1.9*z**.5); L([R(-45,-5),R(-18,0),R(16,0),R(47,-8)],'f3e4c6',2.4*z); L([R(-36,10),R(30,10)],'8d3c24',1.2*z)
    if remo: s=sin(f*.33); g=R(6+9*s,-22); m=R(-22-20*s,20+7*cos(f*.33)); L([g,m],K,4*z); L([g,m],'c99a62',2.2*z); P([m,(m[0]-5*z,m[1]+10*z),(m[0]+3*z,m[1]+13*z),(m[0]+5*z,m[1]+3*z)],'c99a62',K,1.2)
    frente and frente(); return R
def remador(t,f,z,humor,look,b=0,u=-6,**k):
    def fn(R,a):
        x,y=R(u,10); s=sin(f*.33); ator(VELHO,x,y,.82*z,t,f,1,humor,look,a*.7+.06*s,b,targets={1:R(6+9*s,-23),0:R(3+9*s,-27)},down=7+2*s,**k)
    return fn
# ---------- 1. gancho ----------
def costa(f,on=1,quebrado=0,barquinho=None,amb=NOITE,flash=0,giro=None,tempest=1,chuv=70):
    """A costa na tempestade, com o farol."""
    ceu(f,tempest); flash and relampago(205,-10,128,3,flash); onda(f,(150,4,17,.05,0),'41607a','7f9db5',1.1); penhasco(150,252); lx,ly=farol(282,151,.86,quebrado,on>0)
    if barquinho: barquinho()
    onda(f,(176,9,24,.085,1),'35566f'); pedra(238,186,.5); onda(f,(203,11,30,.1,3),'2b475e'); espuma(240,184,f); onda(f,(236,12,36,.11,5),'213a50'); chuva(f,chuv) if tempest else None
    k=.9*flash; ilumina(tuple(v+k for v in amb),[(lx,ly,60,(255,225,150),1.1*on)]); facho(lx,ly,f if giro is None else giro,on); return lx,ly
def nunca(q,t):
    f=t-q.start; n=q.n; cm=[(0,270,74,1.95),(n*.55,246,120,1.12),(n,240,130,1)]; camera(f,cm,.5); costa(f+8,1,barquinho=lambda:(navio(150+f*.7,160,1,f),navio(176+f*.4,152,.5,f+20)),flash=clarao(f,int(n*.7),6))
def apaga(q,t):
    f=t-q.start; n=q.n; d=int(n*.34); on=1 if f<d else (1,0,.7,0,0,.45)[(f-d)//2] if f<d+12 else 0; fl=max(clarao(f,int(n*.68),9),.7*clarao(f,int(n*.8),5)); camera(f,[(0,244,126,1.1),(d+10,262,100,1.5),(n,270,88,1.75)],.5)
    costa(f+83,on,flash=fl,amb=NOITE if on else (.2,.25,.42)); clareia(.25*fl)
def nomar(q,t):
    f=t-q.start; n=q.n; fl=max(clarao(f,2,10),clarao(f,int(n*.62),8)); camera(f,[(0,240,135,1.0),(n*.4,238,126,1.35),(n,238,112,1.9)],1.2); ceu(f); fl>.1 and relampago(286,-10,140,1,fl)
    onda(f,(140,16,34,.09,2),'41607a','8fb0c6'); pos=[0]; c=(186,15,40,.12,0)
    def gente(R,a): remador(t,f,1.35,'medo',(pista(f,[(0,1.4,-1),(n*.45,1.4,-1),(n*.6,-1.2,-.6),(n,-1,-.8)])))(R,a); pos[0]=R(36,-22); lampada(*pos[0],1)
    barco(f,240,1.35,c,[gente],lambda:onda(f,(212,13,32,.13,1),'2b475e')); onda(f,(246,14,38,.14,4),'213a50'); espuma(196,206,f); chuva(f,85)
    ilumina(tuple(v+.85*fl for v in (.26,.32,.52)),[(pos[0][0],pos[0][1],62,QUENTE,1.25)]); brilho(*pos[0],40); clareia(.18*fl)
# ---------- 2. quarenta anos ----------
def escada(q,t):
    f=t-q.start; n=q.n; v=f/n*4.2; X=lambda k:182+k*17; Y=lambda x:232-(x-160)*.62
    camera(f,[(0,X(0)+8,Y(X(0))-46,1.7),(n,X(4.2)+4,Y(X(4.2))-46,1.55)],.2); p.sky('b9a184','8f7860')
    for j in range(-3,12): L([(120,j*24),(240,j*24+9),(360,j*24)],'7a6550',1.1); [L([(150+k*34+(j%2)*17,j*24+5),(150+k*34+(j%2)*17,j*24+29)],'7a6550',1) for k in range(6)]
    O(214,70,17,23,'6b5747',K,2); O(214,70,13,19,'31406e',None); [D(206+j*6,60+(j*7)%18,1,'fffbe0',None) for j in range(4)]; L([(201,70),(227,70)],K,1.5); L([(214,51),(214,89)],K,1.5)
    for j in range(16): x=136+j*14; B(x,Y(x+7)+1,16,120,('a58c72','97806a')[j%2],K,1.3)
    L([(130,Y(130)-34),(350,Y(350)-34)],K,4.4); L([(130,Y(130)-34),(350,Y(350)-34)],'8a5a3c',2.4); [L([(136+j*21,Y(136+j*21)),(136+j*21,Y(136+j*21)-34)],K,1.7) for j in range(11)]
    x=X(v); y=Y(x)+2; z=.94; tr=lambda k:(X(k),Y(X(k))+2,z); lx,ly=x+25,y-50+1.5*sin(f*.35)
    ator(VELHO,x,y,z,t,f,1,'calma',(1.8,-.9),-.04+.03*sin(f*.35),track=tr,gait=(v,25,0,1),targets={1:(lx,ly-10)}); lampada(lx,ly,1)
    ilumina((.34,.32,.40),[(lx,ly,78,QUENTE,1.15)]); brilho(lx,ly,50)
def guia(q,t):
    f=t-q.start; n=q.n; c=int(n*.5)
    if f<c:   # ele acende a grande lâmpada
        u=e(f,c*.35,c*.6); camera(f,[(0,232,128,1.5),(c,238,122,1.7)],.3); p.sky('2b3768','53629a'); [D(150+(j*47)%180,(j*31)%120,.9,'fffbe0',None) for j in range(20)]; B(60,200,360,140,'6b5747',K,2)
        for x in (170,214,258,302): L([(x,-60),(x,200)],K,5); L([(x,-60),(x,200)],'8a929c',2.6)
        B(262,168,34,34,'6b7480',K,1.8); [O(279,128,24-j*6,40-j*9,('bcd3da','dbe8e6','fff2bd','ffffff')[j],K,1.4) for j in range(4)]; B(258,82,42,7,'6b7480',K,1.6)
        ator(VELHO,222,206,1.16,t,f,1,'calma' if u<.6 else 'sorriso',(1.7,.4-.5*u),.03,targets={1:(262+4*u,158+12*u)}); L([(262,172),(262+6*u,154+14*u)],K,3.4); D(262+4*u,156+13*u,3.4,'fffaf0',K,1.1)
        ilumina(tuple(v+.35*u for v in (.42,.44,.62)),[(279,128,120,(255,226,150),1.2*u)]); p.glow(279,128,130,'ffe9a0',.5*u); feixe(279,128,-170,-16,34,.22*u)
    else:     # e os barcos seguem a luz
        g=f-c; camera(g,[(0,240,128,1.15),(n-c,240,132,1)],.2); ceu(f,0); onda(f,(150,2,17,.04,0),'3f5f8a','8fa9cf',1); penhasco(150,252); lx,ly=farol(282,151,.86); [navio(150+g*1.1+j*33,160+j*9,.55+.2*j,f+j*9) for j in range(3)]; onda(f,(188,4,24,.05,1),'35527c','8fa9cf'); onda(f,(226,5,30,.06,3),'294368','7d97bf')
        ilumina((.55,.6,.85),[(lx,ly,70,(255,225,150),1)]); facho(lx,ly,f*.9+54,1)
def anda(x0,x1,y,z,v,t,r,passos,d=None):
    tr=lambda k:(x0+(x1-x0)*k/passos,y,z); k=v*passos; person(x0+(x1-x0)*v,y,z,t,r,1 if x1>x0 else -1,'idle','line',0,(1.8,0),track=tr,gait=(k,25,0,1))
def cais(q,t):
    f=t-q.start; n=q.n; u=f/n; camera(f,[(0,240,135,1.05),(n,240,122,1.6)],.15); p.sky('f2a36b','fbe0ab'); D(276,92,20,'fff0c0',None); p.glow(276,92,90,'ffd08a',.5); onda(f,(128,2.5,15,.05,0),'5f8fa8','d6e3dd',1.1); navio(196,126,.9,f); navio(300,122,.6,f+30)
    B(60,172,360,140,'a9794f',K,1.8); [L([(60,172+j*16),(420,172+j*16)],'7d5536',1.2) for j in range(1,8)]; [B(x,150,8,30,'7d5536',K,1.5) for x in (170,232,304)]
    for j in (0,1): anda(330-j*26,150-j*26,182,.84,min(1,u*.9+.05),t+j*9,gt(3+j*4),6.5)
    w=e(f,n*.05,n*.25)*(1-e(f,n*.55,n*.8)); ator(VELHO,240,206,1.1,t,f,1,'sorriso' if u<.45 else 'calma' if u<.62 else 'triste',pista(f,[(0,1.8,0),(n*.3,1.8,0),(n*.6,-1.6,0),(n,-.4,1.8)]),.09*e(f,n*.6,n),act='idle',targets={1:(262+3*sin(f*.7),170-44*w)} if w>.05 else None)
    for j in (0,1): anda(150-j*34,330-j*34,224+j*9,1.16,min(1,u*.85+.1),t+j*13,gt(6+j*7),6)
def menina_janela(f,t,on,humor='sorriso',acena=0):
    """Ela dentro da janela de casa, com a lanterna."""
    p.sky('7d8fa8','6d7f98'); [L([(100,j*17),(380,j*17)],'5f7088',1.1) for j in range(-4,20)]; B(190,58,100,112,'f0e6d2',K,2.4); B(198,66,84,96,'c98f55',None)
    ator('j',232,262,1.35,t,f,1,humor,(1.2,-.2),.05*sin(f*.15),targets={1:(266,128+2*sin(f*.2)),0:(208,122-9*abs(sin(f*.3))) if acena else (214,166)}); lampada(266,132+2*sin(f*.2),1.25,on)
    P([(198,66),(216,66),(208,100),(198,128)],'e7b9a0',K,1.3); P([(282,66),(266,66),(274,92),(282,118)],'e7b9a0',K,1.3); B(190,162,100,10,'f0e6d2',K,2); B(60,172,360,160,'6d7f98',None); [L([(100,182+j*17),(380,182+j*17)],'5f7088',1.1) for j in range(7)]; [D(198+j*12,163-j%2*3,5,('d9605a','f0c24e','e58ab0')[j%3],K,1) for j in range(8)]; B(192,164,96,13,'8a5a3c',K,1.6)
    ilumina((.44,.5,.78),[(266,130,74,QUENTE,1.15*on)]); brilho(266,130,52,on)
def janela(q,t): f=t-q.start; camera(f,[(0,240,128,1.1),(q.n,244,122,1.6)],.15); menina_janela(f,t,1,acena=1)
def pisca_(q,t):
    f=t-q.start; n=q.n; c=int(n*.74)
    if f<c:
        a=pisca(f,(9,21),6); b=pisca(f,(43,55),6); camera(f,[(0,208,142,1.7),(28,214,136,1.55),(40,262,98,1.4),(c,258,104,1.3)],.1); ceu(f,0); onda(f,(150,2,17,.04,0),'3f5f8a','8fa9cf',1); penhasco(150,252)
        P([(120,178),(160,158),(214,160),(232,176),(240,300),(120,300)],'5d7a58',K,1.6); js=[]; [casa(x,y,1,i) for x,y,i in ((176,164,1),)]; J=casa(204,166,1.5,2); lx,ly=farol(282,151,.86,0,b); onda(f,(196,4,24,.05,1),'35527c','8fa9cf'); onda(f,(230,5,30,.06,3),'294368','7d97bf')
        ilumina((.5,.56,.82),[(J[0][0],J[0][1],34,QUENTE,a),(lx,ly,60,(255,225,150),b)]); janelas(J,1.5,a,1.9); p.glow(lx,ly,46,'fff0b8',.9*b); feixe(lx,ly,-190,26,30,.55*b); feixe(lx,ly,90,-8,20,.3*b)
    else:
        g=f-c; camera(g,[(0,236,116,2.0),(n-c,236,114,2.25)],.1); p.sky('2b3768','53629a'); [D(150+(j*47)%180,(j*31)%200,.9,'fffbe0',None) for j in range(30)]; [(L([(x,-60),(x,300)],K,5),L([(x,-60),(x,300)],'8a929c',2.6)) for x in (196,284)]
        ator(VELHO,236,212,1.16,t,f,-1,'alivio',(1.4,.6),.05*sin(f*.2)); ilumina((.45,.48,.68),[(282,120,90,(255,226,150),1)]); p.glow(300,120,90,'ffe9a0',.4)
# ---------- 3. a noite ----------
def pier(f):
    onda(f,(150,10,26,.1,0),'41607a','8fb0c6'); B(60,186,270,140,'86603f',K,1.8); [L([(60,186+j*15),(330,186+j*15)],'5f4029',1.2) for j in range(1,8)]; [B(x,160,9,34,'5f4029',K,1.5) for x in (186,296)]; L([(300,170),(310,186),(306,204),(312,222)],'d6c08f',2.4)
def pai(q,t):
    f=t-q.start; n=q.n; u=e(f,n*.42,n*.62); camera(f,[(0,262,150,1.35),(n*.3,256,146,1.22),(n*.62,230,142,1.3),(n,226,146,1.55)],.5); ceu(f); pier(f); fl=clarao(f,int(n*.2),7)
    lx,ly=276,172+sin(f*.3); w=e(f,n*.2,n*.58); tr=lambda k:(150+48*k/4,214,1.1)
    if w<.98: ator(VELHO,150+48*w,214,1.1,t,f,1,'medo',(1.8,.6),track=tr,gait=(w*4,25,.4,1))
    else: ator(VELHO,198,214,1.1,t,f,1,'triste',(1.9,1.6),.10*u,down=10*e(f,n*.58,n*.72),targets={1:(238,165)})
    ator(MENINA,246,218,.84,t,f,1 if f<n*.62 else -1,'medo' if f<n*.62 else 'triste',(1.9,-.3) if f<n*.62 else (1.5,-1.9),.03*sin(f*.3),targets={1:(lx,ly-8)} if f<n*.62 else {0:(lx-4,ly-8)},lagrima=1); lampada(lx,ly,.95)
    if w>.98: D(238,164,4,'fffaf0',K,1.2)
    chuva(f,80); ilumina(tuple(v+.8*fl for v in (.36,.43,.66)),[(lx,ly,70,QUENTE,1.1)]); brilho(lx,ly,44)
def parte(q,t):
    f=t-q.start; n=q.n; fl=clarao(f,int(n*.5),7); x=190+74*e(f,0,n*.95); camera(f,[(0,206,142,1.35),(n,250,112,1.5)],1.4); ceu(f); fl>.1 and relampago(206,-10,110,5,fl); onda(f,(138,13,30,.08,2),'41607a','8fb0c6'); pos=[0]
    c=(182-26*e(f,n*.15,n*.8),20,52,-.05,1.3)   # o barco sobe a parede de água
    def g(R,a): remador(t,f*1.5,1.1,'forca',(1.8,-.6))(R,a); pos[0]=R(38,-22); lampada(*pos[0],.9)
    barco(f,x,1.1,c,[g],lambda:onda(f,(c[0]+17,20,52,-.05,1.3),'2b475e','cfe2ec',2.4),inc=-.20); espuma(x+46,alt(x+46,f,c),f,16,40); onda(f,(234,13,36,.13,4),'213a50'); chuva(f,90,1.5); ilumina(tuple(v+.8*fl for v in (.34,.41,.64)),[(pos[0][0],pos[0][1],66,QUENTE,1.15)]); brilho(*pos[0],42)
def acha(q,t):
    f=t-q.start; n=q.n; b=boca(q,f); u=e(f,n*.12,n*.34); s=e(f,n*.55,n*.95); camera(f,[(0,247,138,1.2),(n*.35,252,134,1.3),(n,251,134,1.25)],1); ceu(f); onda(f,(138,14,32,.09,2),'41607a','8fb0c6'); c=(190,8,44,.1,0); pos=[0]; mx,my=272-4*s,152-12*s+2*sin(f*.3)
    def g(R,a): x,y=R(0,10); ator(VELHO,x,y,1.1,t,f,1,'forca' if b<.1 else 'medo',(1.9,1.1),.12+.05*s,b,down=14-6*s,targets={1:(mx-3-16*(1-u),my-12*(1-u)),0:R(30,-15)}); pos[0]=R(-34,-24); lampada(*pos[0],1)
    barco(f,214,1.35,c,[g],None,remo=False)
    ator(PAI,296-6*s,268-22*s+2*sin(f*.2),1.05,t,f,-1,'medo' if s<.5 else 'surpresa',(1.6,-1.2),-.06,targets={1:(mx+3+12*(1-u),my+10*(1-u)),0:(306,186-10*s)}); D(mx,my,4.6,'fffaf0',K,1.3) if u>.9 else None; D(mx+3,my+3,4,'ffedd8',K,1.3) if u>.9 else None
    onda(f,(212,9,34,.12,2),'2b475e'); espuma(292,206,f,14,26); onda(f,(244,11,38,.13,4),'213a50'); chuva(f,80); ilumina((.38,.45,.68),[(pos[0][0],pos[0][1],90,QUENTE,1.1)]); brilho(*pos[0],46)
def raio(q,t):
    f=t-q.start; n=q.n; h=int(n*.6); g=f-h; fl=max(clarao(f,h,13),.5*clarao(f,h+15,5)); camera(f,[(0,262,92,1.35),(h,276,74,1.6),(h+3,278,70,1.9),(n,266,98,1.25)],.5+(6*max(0,1-g/16) if g>=0 else 0))
    ceu(f); lx,ly=costa(f+40,1 if g<0 else 0,quebrado=g>=0,amb=NOITE if g<0 else (.24,.3,.48))
    if g>=0:
        if g<7: relampago(300,-40,ly-8,2,1.5*(1-g/8))
        for j in range(16): a=j*2.4; k=g/22; x=lx+cos(a)*(14+j*3)*min(1,k*1.6); y=ly+sin(a)*16*k-16*k+58*k*k; (rocha(x,y,2.6+j%3,g*.2+j,('b23c33','59616e','ffe9a0')[j%3]) if k<1 else None)
        for j in range(7): k=((g*1.2+j*6)%40)/40; D(lx+10*k*sin(j*2)-16*k,ly-8-46*k,(4+10*k)*(1-k*.5),'39414f',None)
        p.glow(lx,ly,26,'ff8a3a',.8*max(.25,1-g/20)+.1*sin(g)); clareia(.85*clarao(f,h,5))
def breu(q,t):
    f=t-q.start; n=q.n; fl=max(clarao(f,int(n*.45),12),.6*clarao(f,int(n*.62),6)); camera(f,[(0,238,114,2.0),(n*.3,238,118,1.8),(n*.55,240,135,1.02),(n,240,135,1)],.9); ceu(f); fl>.1 and relampago(252,-10,140,7,fl)
    onda(f,(144,11,30,.08,2),'41607a','8fb0c6'); pedra(182,168,1.5); pedra(306,166,1.7); c=(190,9,42,.11,0); pos=[0]
    def g(R,a):
        x,y=R(18,10); ator(PAI,x,y,1.0,t,f,-1 if f<n*.3 else 1,'medo',(1.5,-.3),a*.6,down=8,targets={0:R(4,-22),1:R(33,-16)})
        x,y=R(-16,10); ator(VELHO,x,y,1.06,t,f,1 if f%40<22 else -1,'medo',(1.8,-.6),a*.6,down=6,targets={1:R(2,-20),0:R(-34,-16)}); pos[0]=R(40,-24); lampada(*pos[0],.9)
    barco(f,240,1.25,c,[g],lambda:onda(f,(210,9,34,.12,1),'2b475e'),remo=False); pedra(170,232,1.25,'3a424f'); pedra(314,236,1.1,'3a424f'); onda(f,(244,11,38,.13,4),'213a50'); espuma(184,214,f); espuma(304,216,f+9); chuva(f,90)
    ilumina(tuple(v+.95*fl for v in (.19,.24,.40)),[(pos[0][0],pos[0][1],44,QUENTE,.85)]); brilho(*pos[0],30,.8); clareia(.14*fl)
# ---------- 4. a menina e a vila ----------
def beira(f):
    ceu(f); onda(f,(150,8,22,.08,0),'35566f','7f9db5',1.2); P([(60,196),(150,190),(262,194),(284,206),(294,240),(300,330),(60,330)],'4f6a50',K,1.9); [L([(168+j*19,200+j%3*5),(171+j*19+3*sin(f*.3+j),190+j%3*5)],'6f8f66',1.5) for j in range(6)]
def sinal(q,t):
    f=t-q.start; n=q.n; T=(int(n*.5),int(n*.68)); on=pisca(f,T,6); camera(f,[(0,236,138,1.35),(n*.4,240,126,1.75),(n,242,122,2.05)],.5); beira(f); lx,ly=268,104+1.5*sin(f*.3); up=e(f,2,10)
    ator(MENINA,232,214,1.02,t,f,1,'medo' if f<n*.35 else 'triste',(1.9,-.5),.04*sin(f*.4),targets={1:(lx-2,ly+6+40*(1-up)),0:(246,150)},lagrima=1); lampada(lx,ly+40*(1-up),1.1,on); chuva(f,85); ilumina((.3,.37,.6),[(lx,ly,80,QUENTE,1.25*on)]); brilho(lx,ly+40*(1-up),52,on)
def pequeno(q,t):
    """Plano enorme: a luz dela é um pontinho. O barco, longe, não vê."""
    f=t-q.start; n=q.n; on=pisca(f,(int(n*.55),int(n*.72)),4); camera(f,[(0,286,112,3.4),(n*.6,244,132,1.05),(n,240,135,1)],.4); ceu(f); onda(f,(140,7,22,.07,0),'41607a','7f9db5',1.2); penhasco(128,262,'4b5562'); farol(304,126,.62,1,0); onda(f,(176,10,28,.09,1),'35566f'); pedra(214,184,.8); pedra(250,176,.6)
    barco(f,186,.42,(200,8,26,.1,2),[lambda R,a:(ator(VELHO,*R(-14,10),.42,t,f,1,'medo',(1,0)),ator(PAI,*R(16,10),.4,t,f,1,'medo',(1,0)))],lambda:onda(f,(210,9,30,.11,3),'2b475e'),remo=False); onda(f,(240,12,36,.11,5),'213a50'); ator(MENINA,282,129,.2,t,f,-1,'triste',(1,0)); chuva(f,80)
    ilumina((.27,.32,.50),[(276,112,16,QUENTE,1.1*on)]); p.glow(276,112,13,'ffd27a',.95*on)
def porta_casa(x,y,ab,f,t,i):
    """Porta que se abre e solta luz. ab 0..1"""
    B(x-15,y-62,30,62,'f0e6d2',K,1.8); B(x-12,y-59,24,59,'ffdb8a' if ab>0 else '3a2a22',K,1.2)
    if ab>.25: person(x+1,y,.5,t,gt(i),-1,'idle','oh',0,(1.4,.8))
    w=24*(1-.78*ab); P([(x-12,y-59),(x-12+w,y-59+5*ab),(x-12+w,y-4*ab),(x-12,y)],('8c3b35','3f6b7a','6b7a3f')[i%3],K,1.5); D(x-12+w*.82,y-28,1.6,'f3d27a',K,.6)
def portas(q,t):
    f=t-q.start; n=q.n; u=f/n; X=170+118*e(u,0,1)**1.0; camera(f,[(0,188,150,1.5),(n,270,148,1.5)],.8); p.sky('4b5a78','3e4b66'); 
    for j,x in enumerate((186,236,286)): B(x-26,66,52,136,('b98f74','8fa3a8','c2a86f')[j],K,2); P([(x-31,70),(x,34),(x+31,70)],('8c4a3c','56677b','7a5a48')[j],K,2)
    B(60,200,360,140,'7d8088',K,1.8); [O(170+j*22,214+j%3*14,10,3.5,'696d76',None) for j in range(9)]; L_=[]
    for j,x in enumerate((186,236,286)): ab=e(u,.16+j*.28,.30+j*.28); porta_casa(x,201,ab,f,t,j+1); L_.append((x,172,48,QUENTE,1.1*ab))
    tr=lambda k:(170+118*k/7,222,.84); k=(X-170)/118*7; bate=max(0,sin(f*1.1)); ator(MENINA,X,222,.84,t,f,1,'grito' if int(f/7)%2 else 'medo',(1.8,-.5),.05,track=tr,gait=(k,26,.8,1),targets={1:(X+17+4*bate,160-3*bate),0:(X+20,178)}); lampada(X+20,186,.8); chuva(f,80); ilumina((.36,.42,.64),L_+[(X+20,184,48,QUENTE,1)]); brilho(X+20,184,34); [p.glow(a,b,40,'ffcf70',.4*k_/1.1) for a,b,_,_,k_ in L_]
def luz1(q,t):
    f=t-q.start; n=q.n; on=e(f,5,8); camera(f,[(0,240,128,1.3),(n,240,126,1.55)],.3); p.sky('8a7468','7b675c'); [L([(100,j*15),(380,j*15)],'6b594f',1.1) for j in range(-5,24)]; B(196,72,88,100,'f0e6d2',K,2.4); B(203,79,74,86,'ffd983' if on else '3b4560',K,1.4)
    if on: person(240,262,1.3,t,gt(2),1,'reach','oh',.8,(1.3,-.2))
    L([(240,79),(240,165)],'f0e6d2',3.4); L([(203,120),(277,120)],'f0e6d2',3.4); B(190,165,100,10,'f0e6d2',K,2); B(60,175,360,160,'7b675c',None); [L([(100,190+j*15),(380,190+j*15)],'6b594f',1.1) for j in range(7)]; chuva(f,60); ilumina((.34,.39,.58),[(240,122,90,QUENTE,.72*on)]); p.glow(240,122,110,'ffc860',.28*on)
def luz2(q,t):
    f=t-q.start; n=q.n; camera(f,[(0,240,138,1.25),(n,240,132,1.05)],.3); ceu(f); P([(229,124),(251,124),(276,340),(204,340)],'7d8088',K,1.6); W=[]
    for k in range(6):
        z=.6+.30*k; y=130+15*k+1.5*k*k
        for s in (-1,1): x=240+s*(23+10.5*k); W.append((casa(x,y,z,k*2+(s>0)),z,4+k*2.8+(s>0)*1.4))
    chuva(f,70); ac=[(ps,z,e(f,a,a+2)) for ps,z,a in W]; ilumina((.3,.36,.56),[(ps[0][0],ps[0][1],20*z+14,QUENTE,.55*k) for ps,z,k in ac]); [janelas(ps,z,k,1.5) for ps,z,k in ac]
def coro(f,frac,pis=1,pessoas=1):
    """A vila inteira vista do mar. frac = parte das janelas acesas; pis = 0 quando todas piscam."""
    P([(60,120),(150,112),(200,96),(262,92),(320,104),(420,118),(420,210),(60,210)],'46604c',K,1.7); J=[(casa(x,y,z,i),z,(i*5)%27/27) for x,y,z,i in VILA]; farol(300,94,.42,1,0); P([(60,160),(160,158),(240,162),(320,158),(420,160),(420,240),(60,240)],'4b5562',K,1.7)
    gen=[(168+j*9.3,167+3*sin(j*1.9)) for j in range(17)]; [person(x,y+5,.2,f+j*5,gt(j),1 if j%2 else -1,'idle','line',0,(1,0)) for j,(x,y) in enumerate(gen)] if pessoas else None
    return [(ps,z) for ps,z,o in J if o<frac],gen
def acende(J,gen,k,f,pessoas=1,caixa=1):
    [janelas(ps,z,k,1.5,caixa) for ps,z in J]
    if pessoas and k>0: [(D(x+2,y-8,1.7,'fff3c4',None),p.glow(x+2,y-8,12,'ffc45e',.9*k)) for x,y in gen]
def luz3(q,t):
    f=t-q.start; n=q.n; fr=e(f,0,n*.7)*1.01; pe=f>n*.45; camera(f,[(0,244,128,1.7),(n,240,132,1)],.3); ceu(f); J,gen=coro(f,fr,1,1); onda(f,(188,8,26,.09,1),'35566f'); onda(f,(226,11,34,.11,4),'213a50'); chuva(f,70); ilumina((.28+.1*fr,.33+.07*fr,.5),[(240,140,110,QUENTE,.5*fr)]); acende(J,gen if pe else gen[:int(17*e(f,n*.2,n*.45))],1,f)
def ve(q,t):
    f=t-q.start; n=q.n; u=e(f,n*.4,n*.62); camera(f,[(0,240,128,1.3),(n*.4,236,118,1.75),(n,232,112,2.4)],.7); ceu(f); onda(f,(144,10,30,.08,2),'41607a','8fb0c6'); c=(190,7,42,.1,0); pos=[0]
    def g(R,a):
        x,y=R(20,10); ator(PAI,x,y,1.0,t,f,1,'medo' if f<n*.3 else 'surpresa',(1.7,-.4),a*.6,down=7,targets={1:(R(20,10)[0]+34*u+10,118+20*(1-u)),0:R(6,-20)})
        x,y=R(-16,10); ator(VELHO,x,y,1.06,t,f,-1 if f<n*.34 else 1,'triste' if f<n*.34 else 'surpresa',(1.2,1.4) if f<n*.34 else (1.9,-.5),a*.6,down=7-4*u,targets={1:R(0,-20),0:R(-32,-16)}); pos[0]=R(-40,-24); lampada(*pos[0],.8)
    barco(f,240,1.25,c,[g],lambda:onda(f,(210,8,34,.12,1),'2b475e'),remo=False); onda(f,(244,11,38,.13,4),'213a50'); chuva(f,int(70-30*u)); ilumina((.22+.06*u,.27+.06*u,.44),[(pos[0][0],pos[0][1],40,QUENTE,.7),(330,110,150,QUENTE,1.15*u)]); brilho(*pos[0],26,.7); p.glow(330,110,110,'ffc45e',.5*u)
def duas(q,t):
    """O momento: a vila inteira apaga e acende, duas vezes, igual à menina fazia."""
    f=t-q.start; n=q.n; c=int(n*.68); T=(20,36)
    if f<c:
        on=pisca(f,T,8); camera(f,[(0,240,132,1.0),(c,240,126,1.22)],.15); ceu(f); J,gen=coro(f,1); onda(f,(188,6,26,.08,1),'35566f'); 
        if on: [L([(170+j*11+3*sin(f*.3+j*2),196+(j*13)%40),(178+j*11+3*sin(f*.3+j*2),196+(j*13)%40)],'ffcf70',1.6) for j in range(14)]
        onda(f,(218,8,34,.1,3),'2b475e'); barco(f,240,.95,(238,6,40,.1,0),[lambda R,a:(ator(PAI,*R(18,10),.95,t,f,1,'calma',(1,0)),ator(VELHO,*R(-16,10),1.0,t,f,-1,'calma',(1,0)))] if 0 else [],lambda:onda(f,(252,7,36,.11,2),'213a50'),remo=False) if 0 else None
        onda(f,(250,10,36,.11,2),'213a50'); chuva(f,40); ilumina((.36,.38,.5) if on else (.13,.16,.27),[(240,140,120,QUENTE,.55*on)]); acende(J,gen,on,f)
    else:
        g=f-c; camera(g,[(0,236,112,2.1),(n-c,236,110,2.5)],.3); ceu(f); onda(f,(150,7,30,.08,2),'41607a','8fb0c6'); ator(VELHO,234,212,1.2,t,f,1,'surpresa' if g<6 else 'alivio',(1.7,-.4),.04*sin(f*.2),lagrima=1); chuva(f,35); ilumina((.34,.37,.5),[(320,110,130,QUENTE,1.15)]); p.glow(326,110,110,'ffc45e',.45)
def volta(q,t):
    f=t-q.start; n=q.n; camera(f,[(0,206,150,1.5),(n,250,138,1.15)],1.1); ceu(f); J,gen=coro(f,1); [janelas(ps,z,.01) for ps,z in J]; onda(f,(186,6,26,.08,1),'35566f'); [pedra(x+(-26-j*10)*e(f,0,n),y,z) for j,(x,y,z) in enumerate(((214,202,1.0),(314,198,1.15)))]; c=(206,12,40,.14,0); pos=[0]; x=196+52*e(f,0,n)
    [L([(222+j*9+3*sin(f*.3+j*2),192+(j*7)%18),(230+j*9+3*sin(f*.3+j*2),192+(j*7)%18)],'ffcf70',1.7) for j in range(10)]
    def g(R,a): ator(PAI,*R(20,10),.74,t,f,1,'sorriso',(1.8,-.4),a*.6,down=6,targets={1:R(44,-44),0:R(8,-20)}); remador(t,f*1.5,.95,'forca' if f<n*.5 else 'sorriso',(1.8,-.4),u=-14)(R,a); pos[0]=R(40,-22); lampada(*pos[0],.7)
    barco(f,x,.95,c,[g],lambda:onda(f,(226,12,40,.14,.2),'2b475e','cfe2ec',2.2),inc=-.07); espuma(x+44,206,f,14,30); pedra(176-30*e(f,0,n),252,1.2,'3a424f'); onda(f,(252,11,38,.14,4),'213a50'); chuva(f,45); ilumina((.38,.42,.58),[(250,140,110,QUENTE,.55),(pos[0][0],pos[0][1],44,QUENTE,.9)]); acende(J,gen,.42,f,0,0); brilho(*pos[0],30)
# ---------- 5. em casa ----------
def praia(f):
    p.sky('2c3a66','7788b4'); [D(150+(j*53)%180,(j*37)%80,.8,'fffbe0',None) for j in range(22)]; onda(f,(132,3,22,.06,0),'3f6488','b8d0e0',1.3); B(60,160,360,180,'c6ab7c',None); L([(x,160+3*sin(x*.06+f*.06)) for x in range(60,421,10)],'e9f1f2',3)
def lanternas(t,f,pts):
    """Gente com lanterna na mão, cada uma no seu tempo. Devolve as luzes."""
    o=[]
    for j,(x,y,z,i) in enumerate(pts):
        d=1 if x<240 else -1; lx,ly=x+d*13*z,y-(68+8*sin(f*.16+j*1.7)+12*(j%3))*z; person(x,y-2*max(0,sin(f*.22+j)),z,t,gt(i),d,'idle',('smile','soft','oh')[j%3],0,(1.4,-.2+.4*sin(f*.1+j)),.05*sin(f*.13+j),targets={1:(lx,ly-8*z)}); lampada(lx,ly,.72*z); o.append((lx,ly,z))
    return o
def acende_l(o,amb,extra=()):
    ilumina(amb,[(x,y,34*z,QUENTE,.55) for x,y,z in o]+list(extra)); [brilho(x,y,20*z,.8) for x,y,z in o]
def trouxe(q,t):
    """Pai e filha se abraçam. O velho olha de longe, sozinho."""
    f=t-q.start; n=q.n; v=e(f,0,n*.34); camera(f,[(0,268,142,1.45),(n*.45,271,144,1.6),(n*.72,216,138,1.5),(n,206,134,1.75)],.2); praia(f); c=(150,1.5,40,.05,0); barco(f,176,.8,c,[],None,remo=False,inc=-.08); o=lanternas(t,f,[(236,172,.6,2),(262,169,.6,5),(284,171,.62,7),(306,173,.6,11)])
    if v<.97: corre_(310,272,212,.8,v,t,f,MENINA,5); ator(PAI,250,214,1.15,t,f,1,'surpresa',(1.5,1),.05,down=14*v,targets={1:(276,160),0:(270,172)})
    else: ator(PAI,254,214,1.15,t,f,1,'alivio',(1.2,1.2),.14+.02*sin(f*.15),down=24,targets={1:(290,172),0:(282,182)},lagrima=1); ator(MENINA,276,212,.84,t,f,-1,'alivio',(1,-.6),.08,targets={1:(256,150),0:(262,160)},lagrima=1)
    w=e(f,n*.45,n*.8); ator(VELHO,200,216,1.12,t,f,1,'calma' if w<.6 else 'triste',(1.8-1.2*w,.2+1.6*w),.07*w,lagrima=0,targets={0:(188,170),1:(212,168)}); acende_l(o,(.5,.55,.76),[(270,170,70,QUENTE,.5)])
def corre_(x0,x1,y,z,v,t,f,r,passos):
    tr=lambda k:(x0+(x1-x0)*k/passos,y,z); ator(r,x0+(x1-x0)*v,y,z,t,f,1 if x1>x0 else -1,'sorriso',(1.7,-.6),.05,track=tr,gait=(v*passos,26,.8,1))
def trouxeram(q,t):
    """Todos se viram para ele. A menina entrega a lanterna dela."""
    f=t-q.start; n=q.n; v=e(f,0,n*.34); u=e(f,n*.36,n*.56); camera(f,[(0,236,140,1.1),(n*.45,232,140,1.35),(n,222,132,1.95)],.15); praia(f)
    o=lanternas(t,f,[(168,176,.64,3),(234,170,.6,12),(252,170,.62,2),(278,172,.62,5),(304,175,.66,7),(292,196,.86,16)]); ator(PAI,278,206,1.04,t,f,-1,'sorriso',(1.6,0),.03*sin(f*.2),targets={0:(262,146)}); 
    lx,ly=232,170-16*u; hum='triste' if f<n*.2 else 'surpresa' if f<n*.5 else 'alivio'; ator(VELHO,206,218,1.16,t,f,1,hum,(1.7,1.5),.10*u,down=8*u,targets={1:(226,160),0:(222,166)} if u>.3 else None,lagrima=f>n*.45)
    if v<.97: corre_(290,250,220,.84,v,t,f,MENINA,4)
    else: ator(MENINA,250,220,.84,t,f,-1,'sorriso',(1.6,-1.8),-.03,targets={1:(lx+5,ly),0:(lx+7,ly+6)})
    bx,by=(290-40*v-13,186) if v<.97 else (lx,ly); lampada(bx,by,.95); acende_l(o,(.44,.49,.70),[(bx,by,66,QUENTE,.62)]); brilho(bx,by,40,.75)
def final(q,t):
    """Tempestade passou. O farol acende de novo, e a menina pisca para quem assiste."""
    f=t-q.start; n=q.n; T=(int(n*.62),int(n*.72)); on=pisca(f,T,5); fa=e(f,n*.14,n*.24); camera(f,[(0,252,110,1.35),(n*.3,246,122,1.18),(n,243,125,1.22)],.1); ceu(f,0); onda(f,(150,2,17,.04,0),'3f5f8a','8fa9cf',1); penhasco(150,252); lx,ly=farol(282,151,.86,0,fa); [D(282+(8 if j%2 else -8)*(1-j*.05),148-j*13,1.9,'ffe08a',None) for j in range(8)]
    P([(60,206),(170,198),(250,202),(330,196),(420,204),(420,340),(60,340)],'5d7a58',K,1.8); v=e(f,n*.36,n*.5); w=e(f,n*.5,n*.6)
    mx,my=250+3*v,170-26*w; ator(VELHO,212,246,1.3,t,f,1,'calma' if f<n*.2 else 'sorriso' if f>n*.5 else 'alivio',(1.7-1.5*v,-.9+.9*v),.03*sin(f*.14)); ator(MENINA,262,248,.98,t,f,-1 if 0 else 1,'sorriso',(1.4-1.3*v,-1+1*v),.04*sin(f*.17),targets={0:(mx-16+8,my+8) if 0 else (236,186),1:(282,my+8)}); lampada(282,my,1.1,on)
    ilumina((.52,.57,.82),[(282,my,70,QUENTE,1*on),(lx,ly,70,(255,225,150),fa)]); facho(lx,ly,f*.8+70,fa); brilho(282,my,46,on); [p.glow(282+(8 if j%2 else -8)*(1-j*.05),148-j*13,9,'ffc45e',.8) for j in range(8)]
# ---------- montagem ----------
def transicao(q,f):
    fim=q.n-1-f; a,b=ENTRA.get(q.view),SAI.get(q.view)
    if a=='chicote' and f<4: chicote((4-f)/4)
    if b=='chicote' and fim<3: chicote((3-fim)/3)
    if a=='clarao' and f<8: clareia(.95*(1-f/8)**1.5,(190,235,255))
    if b=='clarao' and fim<9: clareia((1-fim/9)**1.5,(190,235,255))
    if a=='preto' and f<6: escurece((f+1)/7,1)
    if b=='preto' and fim<5: escurece((fim+1)/6,1)
ENTRA=dict(escada='clarao',pai='preto',portas='chicote',trouxe='clarao',parte='chicote',sinal='preto',final='preto')
SAI=dict(pisca='preto',pai='chicote',volta='clarao',breu='preto',pequeno='chicote',trouxeram='preto')
pisca_cena=pisca_
ids=[c[4] for c in json.loads((Path(__file__).parent/'cenas.json').read_text())]
def com_transicao(fn):
    def roda(q,t): fn(q,t); transicao(q,t-q.start)
    return roda
NOMES={n:('pisca_' if n=='pisca' else n) for n in ids}
NOVAS={n:com_transicao(globals()[NOMES[n]]) for n in ids}
movie42.DIRECT.update(NOVAS); story42.RULES['view']+=ids
def direcao(rows,orig=story42.direct):
    orig(rows)
    for i,r in enumerate(rows): r['events']=[]; r['fala'],r['forma']=volume(i)
