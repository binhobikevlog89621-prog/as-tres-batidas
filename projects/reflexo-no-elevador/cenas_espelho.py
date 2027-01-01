"""Cenas de "Se o seu reflexo piscar": o elevador antigo, o espelho e o andar que não existe.
No quadro vertical aparecem x de 164 a 316 e y de 0 a 270.
A pista: no espelho as letras da camisa (LEO) ficam invertidas. Depois do apagão, elas estão invertidas em VOCÊ."""
from luz import *
FRIA=(190,235,215); VERM=(255,70,50); AMAR=(255,214,150); CAB=(.50,.47,.50)
MX0,MX1,MY0,MY1=184,297,48,204
def tremula_(f,s=0): return .25 if (f*7+s*13)%23 in (3,4,11) else 1
def visor(x,y,n,s=1,cor='ff5a3c',seta=1):
    """Mostrador do andar."""
    B(x-19*s,y-12*s,38*s,24*s,'1a1414','d9a441',2*s); txt(x-(5*s if seta else 0),y,str(n),(13.5 if seta else 15)*s,cor,30*s); p.glow(x,y,24*s,cor,.35)
    if seta: P([(x+9.5*s,y+3*s),(x+13*s,y-4*s),(x+16.5*s,y+3*s)],cor,None)
def paineis(y0=-60,y1=400,x0=60,x1=420):
    B(x0,y0,x1-x0,y1-y0,'8f5c3c',None); [B(x,y0,1.6,y1-y0,'6f432c',None) for x in range(x0+4,x1,22)]; [L([(x+5,-40+(x*7)%60),(x+6,40+(x*5)%70)],'7d4f33',1) for x in range(x0+4,x1,22)]
def botoeira(x,y,f,ace=None,fim=12,n13=0):
    """Chapa de latão com os botões."""
    B(x-10,y-38,20,76,'c8963c',K,1.5)
    for j in range(12): bx,by=x-4.4+8.8*(j%2),y+29-j//2*10.5; D(bx,by,3.1,'ffe9a8' if ace==j+1 else 'efe3c8',K,.9); (p.glow(bx,by,10,'ffc45e',.7) if ace==j+1 else None)
def cabine(f,refl=None,lado=1,ace=None,andar=None,claro=1):
    """A cabine vista de dentro. lado = onde fica a botoeira (troca de lado no mundo do espelho)."""
    # o que aparece dentro do espelho
    B(MX0-4,MY0-4,MX1-MX0+8,MY1-MY0+8,'b98d68',None); B(205,64,70,160,'8e979c',K,1.4); L([(240,64),(240,210)],K,1.5); [L([(x,66),(x,204)],'a9b2b6',1.2) for x in (214,228,252,266)]; B(MX0-4,MY0-4,MX1-MX0+8,12,'d8c49a',None)
    botoeira(MX1-13 if lado<0 else MX0+13,132,f) if 0 else None
    refl and refl()
    for a in (0,1): P([(MX0+14+a*13,MY0),(MX0+20+a*13,MY0),(MX0+1+a*9,MY0+58),(MX0,MY0+52-a*8)],'d5cdbb',None) if 0 else L([(MX0+10+a*9,MY0+4),(MX0+4+a*3,MY0+26+a*14)],'e6efef',1.5)
    L([(MX1-6,MY1-30),(MX1-20,MY1-5)],'e6efef',1.3)
    # parede em volta
    for x0,y0,x1,y1 in ((60,-60,MX0,400),(MX1,-60,420,400),(MX0-2,-60,MX1+2,MY0),(MX0-2,MY1,MX1+2,400)):
        B(x0,y0,x1-x0,y1-y0,'8f5c3c',None); [B(x,y0,1.6,y1-y0,'6f432c',None) for x in range(64,420,22) if x0<x<x1-1]
    for g,c in ((6.4,K),(4,'d9a441')): L([(MX0,MY0),(MX1,MY0),(MX1,MY1),(MX0,MY1),(MX0,MY0)],c,g)
    L([(60,216),(420,216)],K,5.4); L([(60,216),(420,216)],'d9a441',3); B(60,240,360,160,'53302a',K,1.6); [L([(240+(x-240)*.7,240),(240+(x-240)*1.5,300)],'3f2420',1.2) for x in range(120,380,26)]
    botoeira(309 if lado>0 else 172,132,f,ace); B(60,-60,360,82,'e9d9ad',K,1.6); B(196,2,88,11,'fffbe8',K,1.3)
    if andar: visor(240,33,andar,.8)
def par(f,t,hum,rhum,look=(1.7,-.1),rlook=None,trocado=0,b=0,tilt=0,rtilt=None,x=203,act='idle',u=0,rx=262,**k):
    """Você na frente e o reflexo no espelho (mesma pose, lado oposto)."""
    a,c=(OELO,LEO) if trocado else (LEO,OELO)
    def refl(): ator(c,rx,232,1.0,t,f,-1,rhum,rlook or look,-(tilt if rtilt is None else rtilt),b,act=act,u=u)
    return refl,lambda: ator(a,x,258,1.2,t,f,1,hum,look,tilt,b,act=act,u=u,**k)
def luzcab(f,k=1,cor=AMAR,amb=CAB): ilumina(tuple(v*(.35+.65*k) for v in amb),[(240,40,150,cor,.62*k)])
def portas(ab,x0,x1,y0,y1,cor='9aa4aa'):
    """Portas de aço que correm. ab 0 fechadas, 1 abertas."""
    m=(x0+x1)/2; w=(m-x0)*(1-ab)
    for s in (-1,1):
        if w>1: a=x0 if s<0 else x1-w; B(a,y0,w,y1-y0,cor,K,1.7); [L([(a+w*j/3,y0+4),(a+w*j/3,y1-4)],'7f8a91',1.1) for j in (1,2)]; L([((a+w-2.4) if s<0 else a+2.4,y0+3),((a+w-2.4) if s<0 else a+2.4,y1-3)],'c9d2d6',1.3)
# ---------- saguão ----------
def saguao(f,ab=0,dentro=None,num='T'):
    p.sky('4c4f6b','3c3f59'); [L([(60,y),(420,y)],'434663',1.3) for y in (34,86,138)]; [L([(x,-40),(x,190)],'434663',1.3) for x in range(150,340,38)]
    B(60,192,360,200,'57503f',K,1.7); [P([(240+(x-240)*.9,192),(240+(x-240)*.9+17,192),(240+(x-240)*1.7+32,290),(240+(x-240)*1.7,290)],'6a624d',None) for x in range(60,420,38)]
    P([(222,192),(226,168),(242,168),(246,192)],'a8633f',K,1.5); [P([(234,168),(234+a*.5,150-abs(a)*.1),(234+a,138+abs(a)*.7),(234+a*.35,158)],c_,K,1.2) for a,c_ in ((-20,'3c7a55'),(20,'3c7a55'),(-9,'4b9468'),(10,'4b9468'))]
    if dentro: dentro()
    else: B(250,62,62,130,'2a2028',None)
    portas(ab,250,312,62,192); [L(q_,c,g) for g,c in ((8,K),(5,'d9a441')) for q_ in ([(248,193),(248,59),(314,59),(314,193)],)]; visor(281,45,num,.62,seta=0)
def balcao(x=196,y=150):
    B(x-44,y,74,58,'7b4a33',K,1.8); B(x-48,y-5,82,8,'a86b45',K,1.6); [B(x-38+j*23,y+10,18,38,'6a3e2b',K,1.1) for j in range(3)]
    L([(x-32,y-5),(x-32,y-22),(x-24,y-30)],K,2); P([(x-32,y-31),(x-20,y-34),(x-13,y-25),(x-27,y-22)],'3e8f6a',K,1.4); p.glow(x-20,y-20,26,'ffd98a',.6)
def caixa(x,y,z=1,a=0):
    """Caixa de pizza na mão."""
    R=lambda u,v:(x+z*(u*cos(a)-v*sin(a)),y+z*(u*sin(a)+v*cos(a))); P([R(-19,-4),R(19,-4),R(19,5),R(-19,5)],'e9dcc0',K,1.5*z); P([R(-19,-4),R(-14,-8),R(24,-8),R(19,-4)],'f6ecd6',K,1.3*z); L([R(-14,.6),R(14,.6)],'c8322f',2*z)
# ---------- corredor do 13 ----------
def corredor_(f,ab=1,u=None,hum='grin',luz=1,frente=None,quem=OELO,tilt=0):
    """Vista da cabine para fora: um corredor que não devia existir. u = distância dele (0 longe, 1 na porta)."""
    t=f; vx,vy=240,122; p.sky('2d3a38','25302f')
    def pt(x,y,k): return (vx+(x-vx)*k,vy+(y-vy)*k)
    P([pt(150,240,.12),pt(330,240,.12),pt(330,240,1.3),pt(150,240,1.3)],'5d4a44',None); P([pt(206,240,.12),pt(274,240,.12),pt(274,240,1.3),pt(206,240,1.3)],'8c3a3a',K,1.1)
    for s in (150,330): P([pt(s,24,.12),pt(s,240,.12),pt(s,240,1.3),pt(s,24,1.3)],'71877a',K,1.4); P([pt(s,160,.12),pt(s,240,.12),pt(s,240,1.3),pt(s,160,1.3)],'4f655b',None)
    P([pt(150,24,.12),pt(330,24,.12),pt(330,24,1.3),pt(150,24,1.3)],'9aa79b',K,1.2); B(*pt(150,24,.12),21.6,26,'18201f',K,1)
    for k0,k1 in ((.2,.26),(.34,.45),(.6,.82)):
        for s in (150,330): P([pt(s,80,k0),pt(s,238,k0),pt(s,238,k1),pt(s,80,k1)],'5a3a2c',K,1.2); D(*pt(s,165,k0+(k1-k0)*.82),1.6*k1+.4,'d9a441',None)
    L_=[]
    for j,k in enumerate((.17,.3,.52,.95)): x,y=pt(240,26,k); O(x,y,17*k,4*k,'f2ffe9' if luz>.5 else '66756b',K,1); L_.append((x,y+20*k,60*k+8,FRIA,.42*luz))
    if u is not None: z=.2+.92*u; ator(quem,240,134+104*u,z,t,f,1,hum,(0,0),tilt+.02*sin(f*.7),targets=None)
    ilumina((.16,.21,.21),L_+([(240,150,46,FRIA,.5*luz*min(1,u+.3))] if u is not None else [])); [p.glow(x,y-20*0,10+18*k_,'dffff0',.14*luz) for (x,y,_,_,_),k_ in zip(L_,(.17,.3,.52,.95))]
    # moldura da porta, já na luz da cabine
    portas(ab,176,304,34,236)
    for x0,x1 in ((60,176),(304,420)): B(x0,-60,x1-x0,460,'7a4f35',None); [B(x,-60,1.6,460,'5f3a27',None) for x in range(64,420,22) if x0<x<x1-1]
    B(60,-60,360,94,'7a4f35',None); B(60,236,360,160,'452823',K,1.6); [L(q_,c,g) for g,c in ((8,K),(5,'d9a441')) for q_ in ([(175,236),(175,33),(305,33),(305,236)],)]
# ---------- 1. gancho ----------
def pisca(q,t):
    f=t-q.start; n=q.n; A,B_=int(n*.40),int(n*.62); fe=A<=f<A+8 or B_<=f<B_+8; d=f>=B_+6
    camera(f,[(0,236,149,1.38),(A-7,237,148,1.46),(A-1,259,147,2.35),(A+12,259,147,2.45),(B_-4,238,147,1.46),(n,236,148,1.52)],.25); refl,eu=par(f,t,'medo' if d else 'calma','fecha' if fe else 'calma' if f<A else 'triste',(1.9,-.3),tilt=.02*sin(f*.12),rtilt=.02*sin(f*.12)); cabine(f,refl,ace=12); eu(); luzcab(f,tremula_(f,1) if A-4<f<B_+12 else 1)
def ficou(q,t):
    f=t-q.start; n=q.n; ab=1-e(f,n*.15,n*.8)
    camera(f,[(0,281,116,1.45),(n,281,114,1.9)],.3)
    def d_(): B(250,62,62,130,'8f5c3c',None); [B(x,62,1.6,130,'6f432c',None) for x in range(256,312,12)]; B(262,80,40,62,'b98d68','d9a441',3); ator(OELO,290,172,.5,t,f,-1,'triste',(0,0)); B(302,80,10,62,'8f5c3c',None); B(262,142,40,40,'8f5c3c',None); ator(LEO,277,194,.74,t,f,1,'medo',(0,-.3),.02*sin(f*.2)); p.glow(281,70,60,'ffe2a8',.25)
    saguao(f,ab,d_,13); ilumina((.30,.32,.45),[(281,120,46+6*ab,AMAR,.9*ab+.1),(281,45,16,VERM,.8)])
# ---------- 2. as regras ----------
def entrega(q,t):
    f=t-q.start; n=q.n; v=e(f,0,n*1.05)*.96; camera(f,[(0,222,138,1.12),(n,236,134,1.3)],.2); saguao(f,0); balcao(188,152) if 0 else None
    O(206,58,15,15,'efe6d0',K,2); a=-pi/2+2*pi*(2.95/12); L([(206,58),(206+7*cos(a),58+7*sin(a))],K,2); a=-pi/2+2*pi*57/60; L([(206,58),(206+11*cos(a),58+11*sin(a))],K,1.5); D(206,58,1.2,K,None)
    x=150+84*v; tr=lambda k:(150+84*k/5.5,240,1.15); hx,hy=x+27,176+2*abs(sin(f*.38)); ator(LEO,x,240,1.15,t,f,1,'sorriso',(1.7,-.2),.03*sin(f*.38),track=tr,gait=(v*5.5,25,.2,1),targets={1:(hx,hy),0:(hx-12,hy+1)}); caixa(hx+6,hy-4,1.05,.04*sin(f*.38))
    ilumina((.50,.50,.66),[(206,70,60,AMAR,.5),(281,45,26,VERM,.5),(x+20,150,70,AMAR,.45)])
def ze_(f,t,q,x=196,hum='calma',look=(1.6,-.1),b=0,tg=None,tilt=0,z=1.15): ator(ZE,x,236,z,t,f,1,hum,look,tilt+.03*sin(f*.15),b,targets=tg)
def luzbal(f,x=176,y=150): ilumina((.36,.36,.52),[(x,y,78,AMAR,.95)])
def braco(q,t):
    f=t-q.start; n=q.n; b=boca(q,f); u=e(f,0,5); camera(f,[(0,238,146,1.18),(5,236,143,1.25),(n,235,142,1.33)],.3+3*max(0,1-f/8)); saguao(f,0)
    x=272-5*u; ator(LEO,x,240,1.15,t,f,-1 if f>6 else 1,'surpresa' if f>3 else 'sorriso',(1.6,-.1),-.07*u,targets={0:(x+24,188),1:(x+14,190)}); caixa(x+20,183,1.05,.12*u)
    ze_(f,t,q,200,'calma',(1.8,-.2),b,{1:(x-9,172-6*(1-u)),0:(182,196)},.05*u); D(x-9,171-6*(1-u),4.4,'fffaf0',K,1.3); luzbal(f,206,130)
def dedos(x,y,n_,z=1):
    """Punho de lado, com os dedos levantados a partir do indicador."""
    for j in range(n_): a=-pi/2-.20+j*.27; x0=x-5*z+j*4.2*z; q_=[(x0,y),(x0+12*z*cos(a),y+12.5*z*sin(a))]; L(q_,K,5.4*z); L(q_,'fffaf0',3*z)
    O(x,y+1*z,8*z,6*z,'fffaf0',K,1.4*z); [L([(x-1+j*3*z,y-3.6*z),(x-1+j*3*z,y-.6*z)],K,1*z) for j in range(3-n_) if n_<3]; L([(x-6.5*z,y+2.4*z),(x-1*z,y+3.4*z),(x+2*z,y+1.6*z)],K,1.1*z)
def regra(f,t,q,num,k=0):
    """O porteiro de perto, à luz do abajur, contando nos dedos."""
    n=q.n; b=boca(q,f); u=e(f,0,6); hx,hy=262,172-26*u; ze_(f,t,q,214,'calma',(1.2,-.1) if (f//26)%2 else (1.6,.1),b,{1:(hx,hy+4),0:(196,200)},.04+.05*k,1.3); dedos(hx,hy,num,1.15)
def r1(q,t):
    f=t-q.start; n=q.n; camera(f,[(0,232,138,1.62),(n,234,136,1.78)],.2); saguao(f,0); regra(f,t,q,1); luzbal(f,256,150)
def r2(q,t):
    f=t-q.start; n=q.n; camera(f,[(0,232,138,1.78),(n,236,132,1.95)],.2); saguao(f,0); regra(f,t,q,2); luzbal(f,256,150)
def r2b(q,t):
    f=t-q.start; n=q.n; c=0
    if 1:    # a botoeira: entre o 12 e o telhado, um buraco tapado
        g=f-c; u=e(g,0,n-c); camera(g,[(0,240,122,1.5),(n-c,240,98,2.0)],.3); paineis(); B(196,30,88,230,'c8963c',K,2.4); B(200,34,80,222,'d8a64a',None); [D(x,y,2,'8a6424',K,.8) for x in (202,278) for y in (37,253)]
        for j in range(12): x,y=221+38*(j%2),236-j//2*29; D(x,y,11.5,'efe3c8',K,1.8); txt(x,y,str(j+1),10,K,20)
        D(240,60,11.5,'5c4426',K,1.8); [L([(232+j*5,52+j*3),(235+j*5,69-j*2)],'2c1f12',1.4) for j in range(4)]; L([(230,50),(250,70)],K,3.2); L([(250,50),(230,70)],K,3.2); r=max(0,sin(g*.35)); p.glow(240,60,30,'ff3b2a',.25+.5*r)
        ilumina((.42,.38,.44),[(240,90,90,AMAR,.7),(240,60,26,VERM,.5*r)])
def r3(q,t):
    f=t-q.start; n=q.n; k=e(f,n*.2,n*.8); camera(f,[(0,232,138,1.62),(n,234,136,1.78)],.15); saguao(f,0); regra(f,t,q,3,k); ilumina(tuple(v*(1-.18*k) for v in (.32,.32,.48)),[(262,158,60,AMAR,.95)])
def sobe(q,t):
    f=t-q.start; n=q.n; c=int(n*.44)
    if f<c: b=.25+.5*abs(sin(f*.75)) if f>3 else 0; camera(f,[(0,262,142,1.7),(c,264,142,1.85)],.2); saguao(f,0); ator(LEO,262,240,1.15,t,f,-1,'sorriso' if b<.3 else 'alivio',(1.5,-.5),-.10+.05*sin(f*.75),b,targets={0:(290,188),1:(282,190)},down=1.5*abs(sin(f*.75))); caixa(286,182,1.05,.05*sin(f*.75)); luzbal(f,250,130)
    else:
        g=f-c; m=n-c; ab=1-e(g,m*.35,m*.9); camera(g,[(0,250,136,1.15),(m,272,126,1.6)],.15)
        def d_(): B(250,62,62,130,'8f5c3c',None); B(262,78,40,66,'b98d68','d9a441',3); ator(OELO,272,170,.5,t,f,-1,'calma',(0,0)); B(250,78,10,66,'8f5c3c',None); B(262,144,40,40,'8f5c3c',None); ator(LEO,284,194,.72,t,f,-1,'sorriso',(1.2,0),targets={1:(270,140+2*sin(f*.5)),0:(290,158)}); p.glow(281,70,60,'ffe2a8',.3)
        saguao(f,ab,d_,'T'); ator(ZE,196,238,1.1,t,f,1,'triste',(1.8,-.2),.06,targets={0:(184,200)}); ilumina((.36,.36,.52),[(281,120,50,AMAR,.9*ab+.1),(190,130,46,AMAR,.45)])
# ---------- 3. o andar 13 ----------
def conta(q,t):
    f=t-q.start; n=q.n; k=min(2,int(3*f/(n*.9))); g=f-k*n*.3; camera(f,[(0,240,126,1.2),(n,240,120,1.36)],.25); refl=lambda:(ator(OELO,264,214,1.0,t,f,-1,'calma',(1.2,-1.9),.03,targets={1:(241,168),0:(250,170)}),caixa(240,163,.92))
    cabine(f,refl,ace=12); visor(240,62,10+k,1.3+.18*max(0,1-g/5)); ator(LEO,210,240,1.2,t,f,1,'calma',(1.0,-2.2),.02+.02*sin(f*.2),targets={1:(238,186),0:(226,188)}); caixa(238,180,1.1); luzcab(f); p.glow(240,66,46,'ff5a3c',.3)
def treze(q,t):
    f=t-q.start; n=q.n; l=tremula_(f) if f<n*.5 else 1; ver=e(f,2,8); camera(f,[(0,240,120,1.36),(6,240,112,1.5),(n,240,114,1.45)],.4+4*max(0,1-f/10)); cai=max(0,f-n*.5); q_=.55*cai*cai; a_=.03*cai; refl=lambda:(ator(OELO,264,214,1.0,t,f,-1,'medo',(1.2,-1.9),.03,targets={1:(241,168),0:(250,170)}),caixa(240,min(199,163+q_*.8),.92,-a_ if q_<45 else 0))
    cabine(f,refl,ace=None); visor(240,62,13,1.5,'ff2a1c',0); ator(LEO,210,240,1.2,t,f,1,'medo',(1.0,-2.2),-.03,targets={1:(238,186),0:(226,188)}); caixa(238,min(236,180+q_),1.1,a_ if q_<56 else 0); ilumina(tuple(v*(1-.45*ver)*(.5+.5*l) for v in CAB),[(240,62,90,VERM,1.05*ver*l),(240,40,120,AMAR,.5*(1-ver))]); p.glow(240,66,60,'ff2a1c',.45*l)
def abre(q,t):
    f=t-q.start; n=q.n; c=int(n*.44)
    if f<c: ab=e(f,2,c*.9); camera(f,[(0,240,134,1.05),(c,240,130,1.3)],.5); corredor_(f,ab,None); caixa(238,250,1.15,.05); ator(LEO,196,254,1.2,t,f,1,'medo',(1.7,-.3),-.05*ab,down=2); feixe(240,40,0,210,46,.10*ab,(200,255,225)) if 0 else None
    else:
        g=f-c; m=n-c; A,B_=int(m*.45),int(m*.68); fe=A<=g<A+7 or B_<=g<B_+7; camera(g,[(0,236,149,1.35),(A,240,147,1.5),(m,246,147,1.7)],.35); refl,eu=par(f,t,'medo','fecha' if fe else 'triste',(1.9,-.2),rlook=(1.9,.1)); cabine(f,refl); eu(); ilumina((.34,.38,.38),[(262,150,64,FRIA,.75),(240,40,100,AMAR,.25)])
def dilema(q,t):
    """Duas regras, uma de cada lado. A cabeça dele não decide."""
    f=t-q.start; n=q.n; m=int(n*.5); esq=f<m; camera(f,[(0,240,140,1.28),(m,240,140,1.33),(n,240,140,1.35)],.35); corredor_(f,1,None); s=-1 if esq else 1; g=f if esq else f-m; v=e(g,0,5)
    ator(LEO,240,262,1.3,t,f,s,'medo',(.4+1.4*v,-.1),.09*s*v)
    for on,x,nn,tx_,c in ((1,211,2,'NÃO SAIA','e2382c'),(f>=m,269,3,'SAIA','3fae62')):
        if not on: continue
        k=e(f if nn==2 else f-m,0,6); y=70-46*(1-k)+1.2*sin(f*.2+nn); viva=(nn==2)==esq; B(x-26,y-20,52,40,c if viva else '5d5a58',K,2.4); txt(x,y-8,'REGRA '+str(nn),7,'fff3d6',44); txt(x,y+7.5,tx_,10.5,'ffffff',46)
def vulto(u0,u1,f,n,q,luzes,hum='calma'): pass
def corredor(q,t):
    f=t-q.start; n=q.n; l=.15 if f%19 in (4,5,6) or f<3 else 1; camera(f,[(0,240,138,1.15),(n,232,132,1.5)],.4); corredor_(f,1,.07,'calma',l,tilt=.0); ator(LEO,196,258,1.2,t,f,1,'medo',(1.7,-.6),-.03)
def roupa(q,t):
    f=t-q.start; n=q.n; l=.12 if f%23 in (9,10,11) else 1; camera(f,[(0,240,112,3.3),(n,240,114,4.3)],.25); corredor_(f,1,.16,'calma' if f<n*.62 else 'grin',l,tilt=.16*e(f,n*.5,n*.75))
def perto(q,t):
    f=t-q.start; n=q.n; P_=(.16,.34,.56,.82); T=n/4.2; k=min(3,int(f/T)); g=f-k*T; l=0 if g<4 and k else (.3 if g<6 and k else 1); camera(f,[(0,240,134,1.15),(n,240,130,1.3)],.4+2.5*(k==3)*max(0,1-g/12)); ABRE[0]=.7+.12*k; corredor_(f,1,P_[k],'grin',l,tilt=(.16,-.14,.2,0)[k]); ABRE[0]=1.
    k<3 and ator(LEO,194,260,1.2,t,f,1,'medo',(1.7,-.5),-.06-.02*k,down=3)
    l==0 and escurece(.16,1.2)
def botao(q,t):
    """O dedo no botão e a fresta fechando."""
    f=t-q.start; n=q.n; c=int(n*.66)
    if f<c: b=boca(q,f); h=abs(sin(f*pi/8)); camera(f,[(0,250,140,1.7),(c,254,140,1.95)],1.4); paineis(); B(262,92,40,96,'c8963c',K,2); D(282,118,11,'ffe9a8' if h<.35 else 'efe3c8',K,1.8); L([(277,113),(277,123)],K,2); P([(287,113),(287,123),(281,118)],K,None); P([(270,118),(270,113),(275,118),(270,123)],K,None) if 0 else None; D(282,152,11,'efe3c8',K,1.8); L([(282,146),(282,154)],K,2.4); D(282,159,1.5,K,None); ator(LEO,222,246,1.25,t,f,1,'medo',(1.9,-.1),.08,b,targets={1:(276-9*(1-h),119),0:(206,150)}); hx=277-9*(1-h); D(hx,119,5,'fffaf0',K,1.4); ilumina((.40,.38,.42),[(282,118,60,AMAR,.75),(190,120,70,FRIA,.5)])
    else: g=f-c; m=n-c; ab=1-.72*e(g,0,m); camera(g,[(0,240,132,1.3),(m,240,126,1.8)],1); corredor_(f,ab,.86+.1*e(g,0,m),'grin',1)
def fechou(q,t):
    f=t-q.start; n=q.n; d=int(n*.24); ab=.28*(1-e(f,0,d)); camera(f,[(0,240,122,2.3),(d,236,126,1.8),(n,222,140,1.3)],.3+5*(f>=d)*max(0,1-(f-d)/8)); corredor_(f,ab,.97,'grin',1)
    if f>d+2: ator(LEO,214,252,1.25,t,f,1,'medo' if f<n*.55 else 'alivio',(1.6,-.3),.03,down=7*e(f,n*.5,n*.75)); ilumina((.78,.72,.74),[(240,90,120,AMAR,.3)])
# ---------- 4. a troca ----------
def olhos(x,y,z,f,ab=1,larg=5.6):
    for s in (-1,1): O(x+s*larg*z,y,3.6*z,max(.3,4.2*ab)*z,'f4f6ff',None); D(x+s*larg*z,y,1.1*z,'05060a',None) if ab>.4 else None
def apaga(q,t):
    """Breu. Só os seus olhos. Depois, outro par bem ao lado."""
    f=t-q.start; n=q.n; d=int(n*.24); camera(f,[(0,232,150,1.45),(d,232,150,1.5),(n,236,148,1.9)],.3)
    if f<d: l=(1,.3,1,.15,.8,0)[min(5,f*6//d)]; refl,eu=par(f,t,'medo','medo',(1.7,-.5)); cabine(f,refl); eu(); luzcab(f,l,amb=(.5,.47,.5) if l>.2 else (.16,.15,.18)); return
    p.sky('05060a','05060a'); g=f-d; m=n-d; dx=(2.2 if g>m*.62 else -2 if g>m*.3 else 1.2*sin(g*.2)); pis=0 if m*.16<g<m*.16+4 else 1
    if pis: olhos(206+dx,154,1.2,f)
    ab=e(g,m*.42,m*.50); ab and olhos(254,151,1.2,f,ab); 
    if g>m*.60:   # os dentes
        k=e(g,m*.60,m*.78); a=16*k; w=[(254-a,160-4*k),(254-a*.5,164),(254,165),(254+a*.5,164),(254+a,160-4*k),(254+a*.7,167),(254,171),(254-a*.7,167)]; P(w,'e9ecf6',None); [L([(254+a*o,160),(254+a*o,172)],'05060a',1) for o in (-.66,-.4,-.13,.13,.4,.66)]
def volta(q,t):
    """A luz volta. Parece tudo igual. A botoeira mudou de lado e as letras também."""
    f=t-q.start; n=q.n; l=0 if f<2 else .4 if f in (4,5) else 1; camera(f,[(0,238,150,1.35),(n,236,150,1.5)],.3); lk=pista(f,[(0,1.6,-.1),(n*.3,-1.4,.1),(n*.6,1.7,-.2),(n,1.8,-.1)]); refl,eu=par(f,t,'medo','medo' if f<n*.6 else 'calma',lk,rlook=lk,trocado=1,tilt=.03*sin(f*.3)); cabine(f,refl,lado=-1); eu(); luzcab(f,l)
def sorri(q,t):
    f=t-q.start; n=q.n; k=e(f,n*.28,n*.85); camera(f,[(0,246,148,1.5),(n,259,146,2.5)],.2); ABRE[0]=.45+.65*k; refl,eu=par(f,t,'medo','calma' if f<n*.26 else 'grin',(1.9,-.1),rlook=(1.2,.1),trocado=1,rtilt=.13*k,x=196); cabine(f,refl,lado=-1); eu(); ABRE[0]=1.; ilumina(tuple(v*(1-.35*k) for v in CAB),[(262,146,60,AMAR,.65)])
def naosorri(q,t):
    f=t-q.start; n=q.n; camera(f,[(0,234,150,1.35),(n,234,150,1.46)],.5); refl,eu=par(f,t,'medo','grin',(1.9,-.2),rlook=(1.3,0),trocado=1,rtilt=.13,act='cover',u=.55*e(f,2,10)) if 0 else par(f,t,'medo','grin',(1.9,-.2),rlook=(1.3,0),trocado=1,rtilt=.13); cabine(f,refl,lado=-1); eu(); luzcab(f,1)
def palma(x,y):
    O(x,y,6.5,7.5,'fffaf0',K,1.4)
    for j in range(4): q_=[(x-5+j*3.3,y-4),(x-6.4+j*4.3,y-12)]; L(q_,K,4.4); L(q_,'fffaf0',2.3)
def vidroborda():
    for g,c in ((15,K),(11,'d9a441')): L([(172,-6),(308,-6),(308,290),(172,290),(172,-6)],c,g)
    for a in (0,1): L([(186+a*12,14),(178+a*5,52+a*20)],'dfeaf0',2)
def costas(x,y,z,t,f):
    """O duplo de costas: nuca, boné visto por trás, camisa sem letras."""
    person(x,y,z,t,'red',1,'idle','nada',0,(0,0),0,pose=(0,0,0,0)); hx,hy=x,y-90*z
    P([(x-9*z,y-71*z),(x+9*z,y-71*z),(x+11.5*z,y-41*z),(x-11.5*z,y-41*z)],'d22b28',None); [L([(x+i*9.5*z,y-70*z),(x+i*12*z,y-40*z)],K,1.7*z) for i in (-1,1)]
    O(hx,hy,18.6*z,18.6*z,'f6dfc8',K,1.7*z); P([(hx+17.8*z*cos(a),hy+17.2*z*sin(a)) for a in [pi+.25-k*(pi+.5)/16 for k in range(17)]],'5d3324',None); P([(hx+15*z*cos(a),hy+6*z+9*z*sin(a)) for a in [k*pi/10 for k in range(11)]],'5d3324',None)
    P([(hx+20.5*z*cos(a),hy-1*z+22.5*z*sin(a)) for a in [pi+k*pi/18 for k in range(19)]],'d22b28',K,1.7*z); P([(hx+6*z*cos(a),hy-1*z+7*z*sin(a)) for a in [pi+k*pi/10 for k in range(11)]],'5d3324',K,1.3*z); D(hx,hy-22.5*z,1.8*z,'f4dcb0',K,z)
def sai(q,t):
    """Visto de dentro do espelho: ele se vira e vai embora na sua luz."""
    f=t-q.start; n=q.n; ab=e(f,n*.22,n*.48); w=e(f,n*.52,n*1.02); camera(f,[(0,240,136,1.06),(n*.5,240,134,1.1),(n,244,126,1.3)],.2)
    p.sky('ffdf9e','f2b870'); B(60,190,360,200,'b58a5a',None); P([(212,190),(268,190),(300,300),(180,300)],'d8a86c',None); B(214,90,52,100,'8a6a58',K,1.4); [L([(x,92),(x,188)],'74574a',1.2) for x in (226,240,254)]; ator(ZE,284,196,.62,t,f,-1,'medo' if w>.5 else 'calma',(1.4,0))
    if w>0: x=246-2*w; y=252-44*w; z=1.16-.42*w; costas(x,y-abs(2*sin(f*.42)),z,t,f)
    portas(ab,196,284,40,236)
    for x0,x1 in ((60,196),(284,420)): B(x0,-60,x1-x0,460,'8f5c3c',None); [B(x,-60,1.6,460,'6f432c',None) for x in range(64,420,22) if x0<x<x1-1]
    B(60,-60,360,100,'8f5c3c',None); P([(196,236),(284,236),(360,330),(120,330)],'53302a',K,1.5); [L(q_,c,g) for g,c in ((7,K),(4.4,'d9a441')) for q_ in ([(195,236),(195,39),(285,39),(285,236)],)]; visor(240,24,'T',.7,seta=0)
    if w<=0: ator(LEO,246,252,1.16,t,f,-1,'grin',(1.4,0),.06)
    ilumina((.44,.42,.48),[(240,140,70,AMAR,1.0*ab),(240,30,60,AMAR,.3)])
    ator(OELO,196,262,1.25,t,f,1,'medo',(1.5,-.3),.04+.03*sin(f*.5),targets={0:(221,184+3*sin(f*1.1))}); palma(222,178+3*sin(f*1.1)); vidroborda()
def vidro(q,t):
    """De fora: cabine vazia, e você batendo do lado de dentro do espelho."""
    f=t-q.start; n=q.n; h=abs(sin(f*.42)); s=int(f*.42/pi)%2; camera(f,[(0,240,138,1.2),(n,240,134,1.6)],.3+1.6*(h<.25))
    def refl():
        m=(210,132) if s else (209,139); w_=(271,139) if s else (272,132); k=6*h; ator(OELO,240,246,1.3,t,f,1,'grito' if f%30>9 else 'medo',(.2,-.1),.05*sin(f*.42),.8 if f%30>9 else 0,lagrima=1,targets={0:(m[0],m[1]-(k if not s else 0)),1:(w_[0],w_[1]-(k if s else 0))})
        for (x,y),on in ((m,not s),(w_,s)): y-=k if on else 0; O(x,y,6.5,7.5,'fffaf0',K,1.4); [(L([(x-5+j*3.3,y-4),(x-6.4+j*4.3,y-12)],K,4.4),L([(x-5+j*3.3,y-4),(x-6.4+j*4.3,y-12)],'fffaf0',2.3)) for j in range(4)]
    cabine(f,refl); luzcab(f,.85)
    if h<.3:
        x,y=((209,132) if not s else (272,132)); [L([(x+14*cos(a),y+14*sin(a)),(x+20*cos(a),y+20*sin(a))],'f2fbff',1.6) for a in [j*pi/4 for j in range(8)]]
def camisa(q,t):
    camisa_(q,t,0)
def letras(q,t): camisa_(q,t,1)
def camisa_(q,t,perto):
    f=t-q.start; n=q.n; c=0 if perto else int(n*.5); camera(f,[(0,240,178,2.6),(7,240,178,3.4),(n,240,178,3.8)] if perto else [(0,240,138,1.6),(n,240,150,2.0)],.25)
    B(60,-60,360,460,'6e7c84',None); B(205,-20,70,300,'87959b',K,1.4); L([(240,-20),(240,280)],K,1.4)
    ator(OELO,240,262,1.35,t,f,1,'triste' if f<c else 'medo',(.3,1.8 if perto else 1.8*e(f,c-3,c+6)),.05,targets={1:(276,214),0:(206,214)}); ilumina((.48,.52,.60),[(240,176,70,AMAR,.42 if perto else .3),(240,130,70,FRIA,.22)])
def rua(f):
    p.sky('1d2444','3c4470'); [D(150+(j*53)%180,(j*37)%70,.8,'fffbe0',None) for j in range(16)]; D(292,34,12,'fdf3cf',None)
    for j,(x,y,w) in enumerate(((140,70,50),(196,48,44),(246,80,40),(292,58,46))): B(x,y,w,160,('2f3658','38406a','2b3152','343b62')[j],K,1.5); [B(x+7+a*12,y+10+b*17,6,9,'ffd983' if (a*3+b*5+j)%4==0 else '4a5380',None) for a in range(3) for b in range(6)]
    B(60,204,360,200,'4b4f66',K,1.6); B(60,204,360,9,'6d7188',K,1.2); L([(178,214),(178,70),(196,64)],K,4); L([(178,214),(178,70),(196,64)],'59607a',2); O(200,66,8,4,'ffe9a8',K,1.3)
def pergunta(q,t):
    """Ele, na rua, com a sua vida. Acena para quem assiste."""
    f=t-q.start; n=q.n; u=e(f,n*.12,n*.3); camera(f,[(0,240,138,1.15),(n,242,136,1.5)],.2); rua(f); ator(LEO,240,246,1.25,t,f,1,'grin',(0,0),.14*e(f,n*.4,n*.7),targets={1:(276+5*sin(f*.55)*u,150-16*u)}); palma(276+5*sin(f*.55)*u,147-16*u); ilumina((.52,.54,.80),[(220,140,80,AMAR,.75)]); p.glow(200,70,36,'ffe2a0',.5)
def outra(f,t,rh,hum='calma',on=1,pisc=0,k=0):
    """A próxima vítima: o reflexo dela é você, pedindo ajuda."""
    refl=lambda:(ator(OELO if on else BIA,262,232,1.0,t,f,-1,rh,(1.9,-.2),.02*sin(f*.12),lagrima=rh!='calma'))
    return refl,lambda:ator(BIA,203,258,1.2,t,f,1,hum,(1.7,1.2) if k<1 else (1.9,-.3),.05*(1-k),targets={1:(228,186),0:(220,190)} if k<1 else {0:(196,200)})
def celular(x,y): P([(x-5,y-9),(x+5,y-8),(x+4,y+9),(x-6,y+8)],'22252e',K,1.3); P([(x-3.6,y-6.5),(x+3.6,y-6),(x+2.8,y+6),(x-4.4,y+5.5)],'a9dcff',None)
def proximo(q,t):
    f=t-q.start; n=q.n; tr=int(n*.55); on=f>=tr; l=.12 if tr-3<=f<tr+3 else 1; camera(f,[(0,236,148,1.15),(n,237,148,1.4)],.2); refl,eu=outra(f,t,'triste' if on else 'calma','calma',on); cabine(f,refl); eu(); celular(229,178); luzcab(f,l); p.glow(229,178,20,'a9dcff',.35)
def final(q,t):
    f=t-q.start; n=q.n; A,B_=int(n*.38),int(n*.62); fe=A<=f<A+8 or B_<=f<B_+8; camera(f,[(0,237,148,1.4),(A,238,147,1.48),(B_,238,147,1.5),(n,234,150,1.22)],.25); k=f>B_+4; refl,eu=outra(f,t,'fecha' if fe else 'triste','surpresa' if k else 'calma',1,k=int(k)); cabine(f,refl); eu(); k or celular(229,178); luzcab(f,tremula_(f,1) if f>A-4 else 1)
# ---------- montagem ----------
ENTRA=dict(entrega='preto',sobe='chicote',corredor='chicote',vidro='preto',pergunta='preto',proximo='preto')
SAI=dict(ficou='preto',r3='chicote',dilema='chicote',sai='preto',letras='preto',pergunta='preto')
def transicao(q,f):
    fim=q.n-1-f; a,b=ENTRA.get(q.view),SAI.get(q.view)
    if a=='chicote' and f<4: chicote((4-f)/4)
    if b=='chicote' and fim<3: chicote((3-fim)/3)
    if a=='preto' and f<5: escurece((f+1)/6,1)
    if b=='preto' and fim<5: escurece((fim+1)/6,1)
ids=[c[4] for c in json.loads((Path(__file__).parent/'cenas.json').read_text())]
def com_transicao(fn):
    def roda(q,t): fn(q,t); transicao(q,t-q.start)
    return roda
CENAS={n:globals()[n] for n in ids}
movie42.DIRECT.update({n:com_transicao(fn) for n,fn in CENAS.items()}); story42.RULES['view']+=ids
def direcao(rows,orig=story42.direct):
    orig(rows)
    for i,r in enumerate(rows): r['events']=[]; r['fala'],r['forma']=volume(i)
