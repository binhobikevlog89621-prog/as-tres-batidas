"""Cenas próprias deste vídeo, desenhadas com as peças do motor B14 (a skill não é alterada).
No quadro vertical aparecem x de 164 a 316 e y de 0 a 270."""
from people42 import *
import movie42,story42
from water42 import foam
CAB='4a3226'
def ceu(q,t,y=128):
    sky(q,t,False)
    if q.weather=='clear':
        c='f7edce' if q.light=='night' else 'ffd98a' if q.light=='sunset' else 'ffedbd'
        sx,sy=(286,104) if q.light=='sunset' else (286,44); D(sx,sy,17,c); p.glow(sx,sy,58,'ffc870' if q.light!='night' else 'dfe8d0',.35)
        for j in range(3 if q.light!='night' else 0): bird(182+j*26+6*sin(t*.03+j),40+9*j,.5,t+9*j)
    noite=is_dark(q) or q.weather!='clear'; waves(-80,y,660,240,t,noite)
    if q.light=='sunset': p.glow(286,y+14,70,'ffb35c',.4)
def onda(q,t,y):
    """Faixa de água na frente do barco."""
    n=is_dark(q) or q.weather!='clear'; a=7 if q.weather=='storm' else 2.6
    P([(100,290)]+[(100+j*8,y+a*sin(j*.55+t*.11)+a*.5*sin(j*.23-t*.07)) for j in range(36)]+[(388,290)],'3c6270' if n else '5b8f9b',None)
    for k in range(4): L([(100+j*8,y+9+k*15+a*.7*sin(j*.5+t*.1+k*2)) for j in range(36)][(k*7)%9:(k*7)%9+22],'6f95a0' if n else 'a9d0ce',1.1)
    L([(100+j*8,y+a*sin(j*.55+t*.11)+a*.5*sin(j*.23-t*.07)) for j in range(36)],'a9c6c8' if n else 'd9efe6',2)
def barba(face,z,dia):
    """A barba e o cabelo crescem com os dias no mar."""
    g=min(1,dia/260) if dia else 0
    if g<.05: return
    c=face; b=8+15*g
    P([c(-16.5,3),c(-13,9),c(-6,10.5),c(0,11.2),c(6,10.5),c(13,9),c(16.5,3),c(15,12),c(8,10+b),c(0,13+b),c(-8,10+b),c(-15,12)],CAB,K,1.2*z)
    for j in (-1,0,1): L([c(j*5,15),c(j*5.6,11+b)],'2e1f18',.7*z)
    if g>.3:
        for s in (-1,1): L([c(s*16.5,-5),c(s*19,4),c(s*18,8+16*g)],CAB,4.4*z)
def sal(q,t,x,y,z,d=1,act='idle',m='line',u=0,look=(1,0),tilt=0,**k):
    r=person(x,y,z,t,'h',d,act,m,u,look,tilt,**k); barba(r[2],z,getattr(q,'dia',q.day)); return r
def eze(q,t,x,y,z,d=-1,act='idle',m='line',u=0,look=(-1,0),tilt=0,**k):
    return person(x,y,z,t,'green',d,act,m,u,look,tilt,**k)
def casco(q,t,y,caixa=True,aberta=0):
    """Barco aberto de pesca, visto de lado."""
    if caixa:
        B(258,y-24,40,28,'e8e4d4',K,1.6); B(258,y-10,40,4,'5d8ea6',None)
        if aberta<.5: B(255,y-30,46,8,'f6f2e2',K,1.5)
    P([(166,y-7),(316,y-11),(300,y+36),(184,y+38)],'f0ead6',K,2.1)
    P([(169,y+1),(313,y-3),(310,y+8),(173,y+12)],'c3492f',None); L([(166,y-7),(316,y-11)],'8a5a3a',3.6)
def balanco(q,t): return (9 if q.weather=='storm' else 2.6)*sin(t*(.17 if q.weather=='storm' else .075))
def barco(q,t):
    f=t-q.start; s=q.state; ceu(q,t); y=176+balanco(q,t); r=.05*sin(t*.075); u=e(f,6,18)
    if s=='normal': sal(q,t,222,y+46,1.15,1,'point','smile',u,(2,-.4),r)
    elif s=='b':
        sal(q,t,205,y+46,1.15,1,'idle','smile',0,(2,0),r,targets={1:(236,y-30+3*sin(f*.3))}); L([(236,y-30+3*sin(f*.3)),(176,y-70)],'6a4b31',2.2); L([(176,y-70),(170,y+30)],'e9e6d6',.6)
        eze(q,t,273,y+46,1.1,-1,'wave' if f<60 else 'idle','smile',u,(-2,0),-r)
    elif s=='turn':
        sal(q,t,207,y+48,1.15,1,'cover','wide',1,(2,1),.16*sin(t*.17)); eze(q,t,268,y+48,1.1,-1,'cover','wide',1,(-2,1),-.16*sin(t*.17))
    elif s in ('calm','put'):
        # Ezequiel sentado, quieto, de olhos fechados
        eze(q,t,272,y+60,1.1,-1,'sleep','line',0,(-1,2),.16,down=6)
        fala=s=='put' and (f//9)%2==0
        sal(q,t,205,y+(46 if s=='calm' else 52),1.15,1,'reach' if s=='calm' else 'shrug','oh' if fala else 'line',u*(1 if s=='calm' else .5+.5*sin(f*.13)),(2.4,1),r,**({'targets':{1:(240,y-20)}} if s=='calm' else {}))
        if s=='calm': item('fish',246,y-22,1.5,t)
    elif s=='empty':
        sal(q,t,214,y+60,1.15,1,'cover','line',1,(1,2.4),.14,down=5)
    casco(q,t,y,caixa=s in ('normal','empty')); onda(q,t,y+26)
    if q.weather!='clear': chuvisco(t,q.weather=='storm')
    if s=='turn' and f%38 in (3,4,5): flash_ceu()
def flash_ceu():
    L([(292,0),(276,38),(288,44),(266,92)],'fff3c4',3.4); import cv2; cv2.add(p.A,(46,46,50,0),dst=p.A)
def chuvisco(t,forte):
    for i in range(70 if forte else 46):
        x=150+(71*i*1.31-t*3.1*(1+(i%5)*.1))%190; y=(i*91.3+t*11*(1+(i%6)*.07))%290-14; L([(x+3,y-10),(x,y)],'c4d8de',.8)
def longe(q,t):
    ceu(q,t,104); b=1.6*sin(t*.07)
    boat_=(222,150+b); x,y=boat_
    person(x-5,y+10,.24,t,'h',1)
    if q.dia<120 and q.state!='a': person(x+6,y+10,.23,t,'green',-1)
    P([(x-20,y),(x+20,y-1),(x+15,y+8),(x-15,y+8)],'f0ead6',K,1); L([(x-18,y+3),(x+18,y+2)],'c3492f',1.6)
    for k in range(9):
        yy=116+k*17; L([(160+(k*37+t*.3)%80+j*9,yy+1.6*sin(j+t*.1+k)) for j in range(7)],'8fb6ba' if q.light!='night' else '5f8490',.8+k*.1)
    foam(x,y+9,t,46)
    if q.weather!='clear': chuvisco(t,False)
def rosto(q,t):
    f=t-q.start; ceu(q,t,150); z=2.75; y=z*93+84+3*sin(t*.07); m=q.mood
    r=sal(q,t,238,y,z,1,'cover' if q.state=='on' else 'idle',m if f>3 else 'line',0 if q.state!='on' else .0,(1.4*sin(f*.05)+.6,-.4),.03*sin(t*.07))
    P([(140,238),(340,232),(340,290),(140,290)],'f0ead6',K,2.2); L([(140,238),(340,232)],'8a5a3a',6); L([(140,254),(340,248)],'c3492f',9)   # borda do barco
    if q.state=='on': # ilha refletida ao longe
        palm(296,150,.5,t); O(298,152,26,5,'d8c48e',None)
    if q.weather!='clear': chuvisco(t,True)
def objeto(q,t):
    f=t-q.start; ceu(q,t,140); y=128+5*sin(t*.16); a=.07*sin(t*.2); morre=f>q.n*.72
    L([(196,290),(216,y+52)],K,13); L([(300,290),(268,y+52)],K,13)
    item(q.prop,240,y,5,t,a,0 if morre else 1)
    if not morre: p.waves(240,y-30,46,t/30,1.7,n=3)
    chuvisco(t,True)
def peixe(q,t):
    f=t-q.start; ceu(q,t); y=176+balanco(q,t); k=q.n/2
    if f<k:
        u=e(f,4,k*.45); g=e(f,k*.45,k*.6); px,py=252+16*sin(f*.3)*(1-u),y+50-88*u
        sal(q,t,205,y+46,1.15,1,'idle','oh' if g<.5 else 'smile',0,(2,1),0,targets={1:(246-12*(1-g),py if g>.1 else y-12)})
        item('fish',px,py,2.3,t,.5*sin(f*.6))
    else:
        h=f-k; u=e(h,2,k*.5); bx,by=300-50*u,40+74*u
        sal(q,t,205,y+46,1.15,1,'idle','smile' if u>.95 else 'oh',0,(2,-1.5),0,targets={1:(226+18*u,y-58-10*u)})
        bird(bx,by+(0 if u<1 else 2*sin(h*.8)),1.5,t*2,-1)
    casco(q,t,y); onda(q,t,y+26)
def chuva(q,t):
    f=t-q.start; ceu(q,t); y=176+balanco(q,t); u=e(f,3,14)
    sal(q,t,216,y+46,1.2,1,'idle','smile',0,(1,-2.4),-.2*u,targets={1:(276,y-72*u),0:(254,y-72*u)})
    item('bucket',265,y-74*u,1.9,t); casco(q,t,y,False); onda(q,t,y+26); chuvisco(t,True)
def tartaruga(q,t):
    f=t-q.start; ceu(q,t); y=176+balanco(q,t); u=e(f,4,20)
    sal(q,t,203,y+46,1.15,1,'idle','oh' if f<26 else 'line',0,(2,1.6),.06,targets={1:(246,y-22),0:(238,y-16)})
    casco(q,t,y,False); play_pet('turtle',272,y-4-6*(1-u),1.7,t,-1,True,.5,f); onda(q,t,y+30)
def caixa(q,t):
    f=t-q.start; p.sky('f3d489','f0b872'); D(240,18,26,'fff3c4'); p.glow(240,18,150,'ffd26a',.5)
    waves(-80,118,660,200,t); y=150+balanco(q,t)
    for j in range(5): L([(190+j*25+3*sin(t*.2+j+k*.8),70+k*9) for k in range(5)],'fff0c0',1.3)
    d=e(f,2,20) if q.state!='a' else 1
    sal(q,t,215,y+126-10*d+6*(1-d),1.3,1,'idle','line' if q.state!='a' else 'soft',0,(2,.6),.05)
    eze(q,t,268,y+124-10*d+6*(1-d),1.25,-1,'idle','line',0,(-2,.6),-.05)
    B(176,y+30,128,76,'e8e4d4',K,2.2); B(176,y+62,128,9,'5d8ea6',None); txt(240,y+46,'GELO',17,'5d8ea6',70)
    yy=y-50-8*(1-d)
    P([(168,yy+10),(312,yy+2),(312,yy+15),(168,yy+23)],'f6f2e2',K,2.1)   # tampa como telhado
    P([(140,y+104),(340,y+104),(340,290),(140,290)],'f0ead6',K,2.2); L([(140,y+118),(340,y+118)],'c3492f',9)
def navio(q,t):
    f=t-q.start; ceu(q,t); u=q.u; x=(150+70*u) if q.state!='a' else 262+70*u; z=1 if q.state!='a' else .7
    P([(x-46*z,116),(x+52*z,114),(x+42*z,130),(x-40*z,130)],'5b3a3a',K,1.3)
    for j in range(6): B(x+(-30+j*12)*z,116-(9+6*(j%3))*z,11*z,(9+6*(j%3))*z,('b4563a','547392','d9a441')[j%3],K,.7)
    B(x-44*z,98,12*z,18,'ece6cb',K,1)
    for j in range(4): O(x-(42+j*9+f*.15)*z,92-j*5,5+j*2,3+j,'8d9a9c',None)
    waterl=[(150+j*9,131+1.4*sin(j+t*.1)) for j in range(22)]; L(waterl,'cfe3da',1.4)
    y=190+balanco(q,t)
    if q.state!='a': sal(q,t,226,y+46,1.2,1,'wave2','wide' if (f//8)%2 else 'oh',1,(0,-2.2),0)
    else: sal(q,t,226,y+56,1.2,1,'idle','line',0,(2,1),.1,down=5)
    casco(q,t,y); onda(q,t,y+26)
def palm(x,y,z,t):
    b=5*sin(t*.05); pts=[(x,y),(x+5*z,y-26*z),(x+(14+b*.5)*z,y-58*z)]; L(pts,K,8*z); L(pts,'8a6238',5*z); a,c=pts[-1]
    for j in range(7):
        h=-2.9+j*.48+.05*sin(t*.07+j); L([(a,c),(a+18*z*cos(h),c+14*z*sin(h)-5*z),(a+34*z*cos(h),c+20*z*sin(h)+6*z)],'3f7a4c',5*z)
    for j in (-1,1): D(a+j*4*z,c+4*z,3.2*z,'6a4528',K,z)
def ilha(q,t):
    f=t-q.start; ceu(q,t,118); u=e(f,0,q.n*.8)
    O(250,206,150,62,'e9d6a0',None); O(250,232,190,70,'f0dfad',None)
    for x,y,z in ((188,158,1.1),(298,162,1.35),(270,150,.85)): palm(x,y,z,t)
    L([(140+j*9,172-22*sin(j*.16)+2*sin(t*.09+j)) for j in range(25)],'eaf6ee',3)
    if q.state!='a':
        x=176+26*u; P([(x-34,186),(x+30,183),(x+23,200),(x-27,201)],'f0ead6',K,1.5); L([(x-32,191),(x+28,188)],'c3492f',3)
        sal(q,t,x+52*u,216,.95,1,'wave2' if u>.9 else 'idle','smile',e(f,q.n*.7,q.n*.85),(1.5,0),gait=(u*4,26,0,1-e(f,q.n*.7,q.n*.8)))
    else:
        z=1.55; x,y=236,236
        sal(q,t,x,y,z,1,'wave2','smile',e(f,4,16),(1,-.5),.05*sin(f*.2))
        # no lugar do colete: pele e a cueca rasgada
        P([(x-10*z,y-77*z),(x+9*z,y-77*z),(x+11*z,y-52*z),(x+11*z,y-43*z),(x-11*z,y-43*z),(x-10*z,y-52*z)],'fffaf0',K,1.6*z)
        P([(x-11*z,y-53*z),(x+11*z,y-53*z),(x+12*z,y-40*z),(x+6*z,y-44*z),(x+1*z,y-39*z),(x-5*z,y-44*z),(x-12*z,y-40*z)],'8fa6b0',K,1.5*z)
def mapa(q,t):
    f=t-q.start; p.sky('d9c79c','c9b382'); B(168,40,144,170,'9cc3c6',K,2)
    for j in range(8): L([(176+j*17,60+(j%3)*50),(186+j*17,57+(j%3)*50),(194+j*17,60+(j%3)*50)],'c8e0dc',1)
    P([(312,46),(276,46),(283,66),(296,82),(304,98),(312,104)],'d9a441',K,1.5); txt(294,58,'MÉXICO',9,K,34)
    for a,b in ((184,158),(190,166),(180,170)): D(a,b,3.4,'5c8f5a',K,1)
    txt(200,186,'ILHAS MARSHALL',8.5,K,58)
    pts=[(298-j*5.1,96+j*3.05+9*sin(j*.55)) for j in range(23)]
    u=e(f,0,q.n*.8)*len(pts) if q.state!='a' else 1
    for j in range(int(u)): D(*pts[j],1.7,'c3492f')
    a,b=pts[max(0,min(len(pts)-1,int(u)))]; P([(a-9,b-4),(a+9,b-4),(a+6,b+3),(a-6,b+3)],'f0ead6',K,1.3); L([(a,b-4),(a,b-13)],K,1.4); P([(a,b-13),(a+7,b-10),(a,b-7)],'c3492f',None)
    if q.state=='a': p.waves(298,96,6,t/30,1.2,n=2)
def jornal(q,t):
    f=t-q.start; u=e(f,0,9); p.sky('6b5a48','8a7355'); y=34+180*(1-u); a=q.state=='a'
    B(172,y,136,176,'f1e9d2',K,2); txt(240,y+14,'JORNAL',13,K,110); L([(178,y+24),(302,y+24)],K,1.4)
    txt(240,y+42,q.label,23,'2f6b3c' if a else 'b4321f',124)
    B(182,y+58,116,70,'9cc3c6',K,1.5); O(240,y+128,50,9,'e9d6a0',None)
    d=q.dia; q.dia=438; z=.6; sal(q,t,240 if not a else 220,y+126,z,1,'idle' if not a else 'wave','line' if not a else 'smile',e(f,8,18),(1,0))
    if a: person(258,y+126,.55,t,'rose',-1,'wave','smile',e(f,10,20)); person(282,y+126,.4,t,'j',-1,'wave','smile',e(f,13,22))
    q.dia=d
    for j in range(4): L([(184,y+138+j*9),(296-(j%3)*14,y+138+j*9)],'8b8170',1.8)
    if not a and f>10: 
        for s,x in ((-1,196),(1,286)): txt(x,y+74,'?',26*e(f,10,16)+1,'b4321f',30)
NOVAS=dict(barco=barco,longe=longe,rosto=rosto,objeto=objeto,peixe=peixe,chuva=chuva,tartaruga=tartaruga,caixa=caixa,navio=navio,ilha=ilha,mapa=mapa,jornal=jornal)
movie42.DIRECT.update(NOVAS); story42.RULES['view']+=list(NOVAS)
def direcao(rows,orig=story42.direct):
    orig(rows)
    for r in rows:
        r['dia']=r['day'] or 0; r['day']=r['dia'] if r['dia'] in (1,438) else 0   # na tela, só os dias confirmados pelas fontes
        if r['view'] in ('chuva','tartaruga','peixe','ilha'): r['events'].append([6,'splash',.6])
        if r['weather']=='storm': r['events'].append([1,'splash',.7])
        r['events'].sort()
