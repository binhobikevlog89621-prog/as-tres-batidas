"""Cenas próprias deste vídeo, desenhadas com as peças do motor B14 (a skill não é alterada).
No quadro vertical aparecem x de 164 a 316 e y de 0 a 270."""
from people42 import *
import movie42,story42,cv2 as cv
from line41 import st
SANGUE='8f211b'
def mancha(x,y,s,n=0):
    P([(x+s*(7+3*sin(j*2.3+n))*cos(j*.7),y+s*(6+3*cos(j*3.1+n))*sin(j*.7)) for j in range(9)],SANGUE,None)
    for j in range(3): L([(x+s*(j*5-5),y),(x+s*(j*5-5),y+s*(9+6*sin(n+j*2)))],SANGUE,1.7*s)
def palma(x,y,s,a=0):
    O(x,y,5*s,6*s,SANGUE,None)
    for j in range(4): L([(x+s*(j*3-4.5),y-3*s),(x+s*(j*4.2-6.3),y-(13-abs(j-1.5))*s)],SANGUE,2.3*s)
    L([(x+4*s,y+1*s),(x+10*s,y-4*s)],SANGUE,2.3*s); L([(x,y+4*s),(x+a*s,y+22*s)],SANGUE,3*s)
def zumbi(x,y,z,t,r,d=1,sujo=True,**k):
    m=person(x,y,z,t,r,d,**k)
    if sujo: mancha(x+d*2*z,y-64*z,.62*z,r)
    return m
def carro(x,y,z,c):
    P([(x-34*z,y-6*z),(x-32*z,y-16*z),(x-18*z,y-18*z),(x-10*z,y-29*z),(x+13*z,y-29*z),(x+21*z,y-17*z),(x+35*z,y-14*z),(x+36*z,y-5*z)],c,K,1.4*z+.3)
    P([(x-13*z,y-18*z),(x-8*z,y-26*z),(x+11*z,y-26*z),(x+16*z,y-18*z)],'52666e',K,z*.7)
    for s in (-20,21): D(x+s*z,y-5*z,6*z,K); D(x+s*z,y-5*z,2.6*z,'8d8d80')
def noite(q,t,chao=128):
    dia=q.light=='day'; verm=q.light=='red'
    p.sky(*(('b8b08f','d6bd8c') if dia else ('5a2b2a','8a4636') if verm else ('18232f','3b4b55')))
    for j in range(8):
        x=150+j*25; h=28+17*abs(sin(j*2.1)); B(x,chao-h,24,h,'8c8570' if dia else '24313a',None)
        if not dia and j%3==0: B(x+8,chao-h+9,4,5,'c9a75e',None)
    B(-80,chao,640,160,'8b8b7d' if dia else '46494a',None)
    for j in range(9): L([(150+j*23,chao+4),(130+j*29,chao+40)],'b9b99f' if dia else '77796f',1.1)
def horda(q,t,linhas,n0=0):
    f=t-q.start
    for k,(y,z,n) in enumerate(linhas):
        for i in range(n):
            x=240+(i-(n-1)/2)*(168/n)+6*sin(i*4.7+k*2)+3*sin(f*.07+i*2+k)
            zumbi(x,y+3*sin(i*3.3),z,t+13*i+7*k,(i*5+k*3+n0)%19,1 if x<240 else -1,(i+k)%3==0,weight=2*sin(f*.11+i))
def caixilho(q,y0=18,y1=214):
    B(100,-60,280,60+y0,'3d5a42',K,1.5); B(100,y1,280,90,'3d5a42',K,1.5)
    for x in (162,238,314): B(x-3,y0,6,y1-y0,'8d9a86',K,1.1)
    for x in (185,262): L([(x+20,y0+14),(x-4,y0+66)],'d9e6de',2.2); L([(x+30,y0+14),(x+16,y0+44)],'d9e6de',1)
def entrada(q,t):
    f=t-q.start; ab=1 if q.state!='open' else e(f,q.cue-4,q.cue+16)
    noite(q,t); carro(190,150,.8,'6d4a42'); carro(296,146,.7,'4b6070')
    if q.state!='open':
        u=q.u*(.5 if q.state=='arrive' else .6)+(0 if q.state=='arrive' else .45)
        tr=lambda v:(244+7*sin(v*.9),158+13*v,.62+.19*v)
        v=u*4.2; x,y,z=tr(v)
        person(x,y,z,t,0,1,track=tr,gait=(v,26,0,1)); mancha(x+1,y-60*z,.9*z,2); mancha(x-4*z,y-36*z,.6*z,5); mancha(x-7*z,y-88*z,.3*z,1)
    tiles(212,True)
    a=38*ab
    for s in (-1,1):
        x=240+s*(a+19)-19
        B(x,40,38,172,None,K,2); B(x+2,42,34,168,None,'9fb4b0',2.6)
        L([(x+26,58),(x+9,104)],'d4e2dc',2); L([(x+30,70),(x+20,98)],'d4e2dc',1)
    B(100,-70,280,110,'3d5a42',K,1.6); B(100,38,98,176,'4d6c50',K,1.6); B(282,38,98,176,'4d6c50',K,1.6)
    B(190,8,100,24,'233a2b',K,1.3); txt(240,20,'ENTRADA',15,'ffdd78',88)
    p.glow(240,-4,70,'ffe9a8',.25)
def ajuda(q,t):
    f=t-q.start; stage_set(q,t); u=e(f,2,16)
    zumbi(283,212,1.42,t,0,-1); mancha(280,150,.8,4); mancha(276,93,.5,2)
    person(203,213,1.42,t,'h',1,'reach','sad',u,(2,-.3))
def morde(q,t):
    f=t-q.start; close_set(q,t,1.6); z=2.75; x,y=222,z*93+92; m=1.6*sin(f*.55)
    b=(x+20*z,y-84*z+m); person(x,y,z,t,0,1,targets={1:b},tilt=.16,weight=1.5*sin(f*.3))
    L([(x+32*z,y-67*z),b],K,3.6*z); mancha(x+15*z,y-84*z+m,1.5,1); mancha(x+5*z,y-60*z,2.1,3); mancha(x-9*z,y-98*z,1,6)
    for j in range(5):
        k=(f*2.6+j*23)%95; O(x+(9+j*3.4)*z,y-80*z+k,1.6,3.4,SANGUE,None)
def batida(q,f,i,sinc):
    """0..1: quão perto do vidro está a mão neste quadro."""
    k=(f+(0 if sinc else i*5))%15; return e(k,0,3)*(1-e(k,4,12))
def vidro(q,t):
    f=t-q.start; s=q.state; noite(q,t)
    if s=='normal':
        for x,y,c in ((188,150,'6d4a42'),(252,146,'4b6070'),(305,151,'8a7a4c')): carro(x,y,.72,c)
        horda(q,t,((142,.42,9),(158,.56,8),(178,.74,7),(203,.95,5)))
    else:
        horda(q,t,((150,.55,8),(172,.8,6)))
        for i,x in enumerate((196,284,240)):
            z=1.34+.05*i; y=226+4*i; r=(1,6,14)[i]; bate=s=='turn' or (s=='b' and i==2); tv=3*sin(f*.1+i*2)
            if bate:
                h=batida(q,f,i,s=='turn'); alvo={j:(x+(j*2-1)*(15+3*h),y-(88+6*h+4*j)*z) for j in (0,1)}
            elif s in('closed','crack') : alvo={j:(x+(j*2-1)*17+tv,y-(82+7*j)*z) for j in (0,1)}
            else: alvo=None
            person(x+tv*.4,y,z,t+17*i,r,1 if i!=1 else -1,targets=alvo,tilt=.06*sin(f*.13+i)); mancha(x,y-62*z,.8,i)
            if alvo:
                for j,(a,b) in alvo.items():
                    O(a,b,5.2,6,K,None)
                    for g in range(4): L([(a+g*3-4.5,b-3),(a+g*4-6,b-11)],K,2.3)
                    if bate and h>.9: p.waves(a,b,7,t/30,.6,n=1)
    caixilho(q)
    if s in ('closed','b','turn'):
        palma(208,78,.9,2); palma(288,112,.8,-2)
        for i,(x,y,w,h,c) in enumerate(((166,176,48,40,'a9794c'),(214,168,54,48,'8a6a48'),(268,180,50,36,'b08a55'),(190,202,64,36,'94693f'),(252,206,62,34,'a9794c'))):
            tr=.9*sin(f*1.1+i) if f%15<4 else 0
            B(x+tr,y,w,h,c,K,1.7); L([(x+tr,y+h*.45),(x+w+tr,y+h*.45)],'d2ab74',3)
def barra(q,t):
    f=t-q.start; r=dict(vars(q)); noite(q,t); horda(q,t,((158,.7,6),)); caixilho(q); tiles(214,True)
    u=e(f,0,q.n*.72); x=300-58*(1-u)-0; k=abs(sin(f*.35))*(1-e(f,q.n*.7,q.n*.8))
    B(262,150,70,68,'8a6a48',K,1.8); B(268,118,58,34,'b08a55',K,1.8)
    bx=188+46*u
    B(bx,112,48,104,'9c7149',K,2); 
    for j in range(3): B(bx+4,118+j*32,40,26,'5d4630',K,1); item(('can','bread','apple')[j],bx+15,134+j*32,1.1,t); item(('bottle','can','jar')[j],bx+32,132+j*32,1.1,t)
    px=bx-31; person(px,218,1.3,t,'h',1,'idle','tense',1,(2,0),.12,gait=(u*5,26,0,1-e(f,q.n*.7,q.n*.8)),targets={1:(bx,150),0:(bx,166)},weight=5)
def frio(q,t):
    f=t-q.start; ap=q.state=='off'; pisca=q.state=='flash' and (f//3*7)%5 in (0,3)
    p.sky('3a4347' if ap or pisca else '9fb0a8')
    for i in range(3):
        on=not (pisca or ap and f>q.cue-8+i*7); x=158+i*56
        B(x,30,54,172,'59676b',K,1.9); B(x+5,40,44,150,'cfeaf0' if on else '27343b',K,1.3)
        for j in range(4):
            yy=72+j*36; L([(x+6,yy),(x+48,yy)],'6c7b7f',2)
            for k in range(3): item(('bottle','can','jar','fish')[(i+j)%4],x+14+k*13,yy-9,.95,t)
        if not on:
            a=cv.addWeighted(p.A,1,p.A,0,0) if 0 else None
            for k in range(3): L([(x+12+k*15,190),(x+12+k*15,194+((f*.5+k*9)%13))],'a9d4de',1.8)
        L([(x+47,96),(x+47,130)],'d9ded2',2.6)
        if on: p.glow(x+27,110,46,'dff6ff',.25)
    tiles(202,True); O(232,232,48,7,'7fa3ab',None); B(100,-60,280,76,'46545c',K,1.4); B(196,2,88,9,'5a5f58' if ap or pisca else 'fff5d3',K,1)
def porta(q,t):
    f=t-q.start; s=q.state; d=0
    for a,_ in q.batidas:
        k=f-a
        if 0<=k<6: d=(3.2,-2.2,1.5,-1,.5,0)[k]
    p.sky('46494a','5c5a50'); tiles(214,True)
    for j in range(6): L([(150,24+j*34),(330,24+j*34)],'3c3f3f',.9)
    B(184,26,112,190,'2a2521',K,2.4)
    ab={'open':e(f,2,q.n-4),'crack':.2*e(f,q.cue+34,q.cue+62)}.get(s,0); w=100*(1-.72*ab)
    B(190,32,100,184,'0b0a0b',None)
    B(190+d,32+abs(d)*.3,w,184,'7c5a3c' if s!='closed' else '68727a',K,2.2)
    for y in (48,128): B(190+w*.13+d,y,w*.74,62,'6a4b31' if s!='closed' else '59636b',K,1.2)
    D(190+w*.9+d,128,4.4,'d4a453',K,1.3)
    B(190+w*.14+d,96,w*.72,20,'e9dcb4',K,1.2); txt(190+w*.5+d,106,'SAÍDA' if s=='closed' else 'DEPÓSITO',13,K,w*.64)
    if s=='closed':
        for a,b in (((180,66),(302,92)),((180,166),(302,142))): L([a,b],K,13); L([a,b],'a87b4a',10)
        for j in range(12): O(182+j*10.6,126+3*sin(j),6,3.4,None,'c3c6bb',2)
        B(231,122,20,20,'d4a453',K,1.7); L([(236,122),(236,114),(246,114),(246,122)],'c3c6bb',2.6); D(241,131,2.6,K)
    if s=='crack' and ab>.1:
        for j in range(4): O(190+w+1,118+j*6.4,6,3,'8d9482',K,1.1)   # dedos escuros na fresta
    for a,_ in q.batidas:
        if 0<=f-a<8:
            for s0 in (-1,1):
                for j in (-1,0,1): L([(240+s0*60,110+j*18),(240+s0*(66+2*(f-a)),110+j*25)],'ffe7a6',2.6)
    if s=='normal' or s=='open': p.glow(240,130,110,'ffe09a',.22)
def caixas(q,t):
    f=t-q.start; stage_set(q,t); u=e(f,4,20)
    person(244,(266-16*u) if q.state!='b' else 250,1.5,t,'j',-1,'cover','wide' if f%40<28 else 'oh',.5,(-1,-.5),.04*sin(f*.9))
    for x,y,w,h,c in ((168,168,62,52,'a9794c'),(256,176,64,46,'b08a55'),(200,172,78,60,'94693f'),(160,214,60,50,'8a6a48'),(262,214,64,50,'a9794c'),(206,230,70,46,'8a6a48')):
        B(x,y,w,h,c,K,1.8); L([(x,y+h*.42),(x+w,y+h*.42)],'d2ab74',3.6)
    p.glow(242,142,92,'ffe39a',.2)
def dupla(q,t):
    f=t-q.start; stage_set(q,t); g=q.state
    a=person(206,214,1.45,t,'h',1,'thumb' if g=='on' else 'idle','smile' if g=='on' else 'line' if g!='b' else 'oh',e(f,6,16),(2,1))
    b=person(277,216,1.04,t+9,'j',-1,'point' if g!='on' else 'idle','smile' if g=='on' else 'oh',e(f,3,13)*(1-.7*e(f,38,50)),(-2,-1.4))
def maos(q,t):
    f=t-q.start; stage_set(q,t); u=e(f,4,18); m=(244,166)
    person(210,216,1.5,t,'h',1,'idle','line',0,(2,1.1),targets={1:pair_(m,(222,172),u)}); person(276,218,1.07,t+9,'j',-1,'idle','oh' if f<24 else 'soft',0,(-2,-1.5),targets={1:pair_(m,(262,178),u)})
    if u>.9: D(*m,5.4,K)
pair_=lambda a,b,u:(b[0]+(a[0]-b[0])*u,b[1]+(a[1]-b[1])*u)
def corredor(q,t):
    f=t-q.start; depth41.tunnel(20,t,240,102,exit='SAÍDA'); u=1 if q.state!='a' else .35+.65*e(f,0,10)
    if q.state=='a':
        for x,y,s,a in ((183,88,1.5,3),(196,128,1.1,2),(301,76,1.6,-4),(288,120,1.1,-2),(206,84,.8,1),(277,94,.8,-1)): palma(x,y,s*.72*u,a)
        for j in range(5): O(240+9*sin(j*2.2),140+j*24,(3+2.4*j)*u,(1+j*.8)*u,SANGUE,None)
        L([(178,112),(200,107),(221,103)],SANGUE,4.4*u)
    k=e(f,0,q.n)
    if q.state in ('normal','b'):
        tr=lambda v:(226,246-13*v,1.2-.13*v); tj=lambda v:(262,248-13*v,.86-.095*v); v=(3.6 if q.state=='b' else 2.4)*k
        st.key='round'; x,y,z=tr(v); person(x,y,z,t,'h',1,track=tr,gait=(v,26,0,1),turn=None)
        x,y,z=tj(v); c=person(x,y,z,t,'j',1,'idle','line',0,track=tj,gait=(v,26,0,1))[2]; O(*c(0,-1.5),17.6*z,18.4*z,'9f502e',K,1.6*z); O(*c(0,-15),8*z,7.4*z,'a05433',K,1.4*z)
def alcapao(q,t):
    f=t-q.start; p.sky('4b5152','6d6a5c'); tiles(96,True); racks(150,-10,84,104,2); racks(240,-10,84,104,4)
    ab=1 if q.state=='open' else 0
    P([(180,140),(300,140),(318,214),(162,214)],'2a2521',K,2.2)
    if ab:
        P([(187,145),(293,145),(309,209),(171,209)],'08090a',None)
        for s in (-1,1): L([(240+s*24,147),(240+s*27,209)],'8d8672',3.4)
        for j in range(5): L([(216-j*.6,154+j*12),(264+j*.6,154+j*12)],'8d8672',2.8)
        P([(180,140),(300,140),(292,62),(188,62)],'7c5a3c',K,2.2); P([(196,130),(284,130),(279,74),(201,74)],'6a4b31',K,1.2)
        palma(222,112,1.1,3); palma(262,98,.9,-3); mancha(206,222,1.1,3); mancha(276,226,.8,1)
        p.glow(240,178,58,'5f8f86',.25+.1*sin(f*.16))
    else:
        P([(187,145),(293,145),(309,209),(171,209)],'7c5a3c',K,1.6)
        for j in range(1,4): L([(187+26.5*j,145),(171+34.5*j,209)],'54391f',1.6)
        O(240,192,13,6,None,K,4.4); O(240,192,13,6,None,'c3c6bb',2.3)
        u=e(f,8,20); L([(330,262),(312-28*u,238-20*u),(292-34*u,214-14*u)],K,6.5)
def monstro(x,y,z,t):
    """Criatura enorme: só silhueta, sem explicar o que é."""
    c='101317'; w=sin(t*.13)
    for j,(a,b) in enumerate(((-46,-20),(-22,8),(20,-8),(44,20))):
        k=9*sin(t*.13+j*1.7); L([(x+a*.5*z,y-92*z),(x+(a+k*.6)*z,y-50*z),(x+(a+b*.3+k)*z,y)],c,12*z)
    for s in (-1,1):
        L([(x+s*26*z,y-132*z),(x+s*62*z,y-(118+8*w*s)*z),(x+s*(58+6*w)*z,y-58*z)],c,10*z)
        for g in (-7,0,7): L([(x+s*(58+6*w)*z,y-58*z),(x+(s*(58+6*w)+g)*z,y-40*z)],c,3.6*z)
    P([(x-40*z,y-88*z),(x-44*z,y-128*z),(x-22*z,y-156*z),(x+18*z,y-158*z),(x+44*z,y-130*z),(x+38*z,y-88*z)],c,None)
    hx=x+14*z+3*w; O(hx,y-166*z,20*z,17*z,c,None)
    for j in range(4): L([(x+(-34+j*15)*z,y-146*z),(x+(-42+j*15)*z,y-(172+5*(j%2))*z)],c,5*z)
    for a,b in ((-7,-168),(6,-170),(14,-163),(-1,-160)): D(hx+a*z,y+b*z,2.7*z,'ffdf86'); p.glow(hx+a*z,y+b*z,11*z,'ff9a4a',.5)
def camera(q,t):
    f=t-q.start; s=q.state; r=q; noite(r,t,118)
    if s=='off':
        p.sky('404945')
        for j in range(22): y=(j*37+t*5)%300-10; B(100,y,280,1+j%4,'5d6860',None)
        txt(240,118,'SEM SINAL',26,'d2dfc9',128)
    elif s=='normal':
        B(150,26,180,86,'4d6c50',K,1.6); B(186,64,108,18,'233a2b',K,1); txt(240,73,'MERCADO',13,'ffdd78',96); B(198,86,84,26,'cfd9b8',K,1.5)
        horda(q,t,((132,.46,7),(152,.6,7),(182,.8,5)))
    elif s=='turn':
        carro(200,140,.8,'6d4a42'); carro(290,138,.75,'4b6070')
        for k,(y,z,n) in enumerate(((142,.5,2),(166,.68,1),(202,.95,1)) if q.label=='CAM 06' else ((142,.5,7),(166,.68,6),(202,.95,5))):
            for i in range(n):
                v=f*.17+i*.7; x=(i*62+k*27+f*(3.1+.4*k)+150)%360+90
                person(x,y+3*sin(i*3),z,t+7*i,(i*5+k)%19,1,gait=(v,50,1,1),tilt=.1)
    else:
        u=q.u
        if s=='shark': x,y,z=150+120*u,186,.8
        else: x,y,z=240+4*sin(f*.1),206+18*e(u,0,1),.86+.2*e(u,0,1)
        monstro(x,y,z,t)
        for cx,cy,cz,c in ((196,206,.95,'6d4a42'),(287,212,1,'4b6070')): carro(cx,cy+2*abs(sin(f*.13)),cz,c)
        for i in range(5):
            v=f*.19+i; person((i*41+f*4)%300+120,236,.5,t+5*i,(i*5)%19,1,gait=(v,50,1,1))
    cv.multiply(p.A,(.80,.95,.72,1),dst=p.A); p.A[::p.S*3]//=2
    for x,d in ((174,1),(306,-1)):
        for y,h in ((42,1),(190,-1)): L([(x+20*d,y),(x,y),(x,y+18*h)],W,1.5)
    txt(203,54,q.label or 'CAM 02',11,W,60)
    if t%30<21: D(296,54,4.2,'df604c',K,.9)
def choro(q,t):
    f=t-q.start; close_set(q,t,1.6); z=3.1; x,y=236,z*93+96
    face=person(x,y,z,t,'j',-1,'idle','oh',0,(-.6,.8),.05*sin(f*.25),down=1.5*sin(f*.5))[2]
    for s in (-1,1): L([face(s*9.5,-3.2),face(s*3.2,-6.6)],K,1.3*z)
    for s in (-1,1):
        for j in range(2):
            k=((f+j*15+s*4)%30)/30; a,b=face(s*5.6+.6,4+13*k); O(a,b,2.4*(1-k*.3),4.6*(1-k*.3),'8fd0ea',K,.8)
NOVAS=dict(entrada=entrada,ajuda=ajuda,morde=morde,vidro=vidro,barra=barra,frio=frio,porta=porta,caixas=caixas,dupla=dupla,maos=maos,corredor=corredor,alcapao=alcapao,camera=camera,choro=choro)
movie42.DIRECT.update(NOVAS); story42.RULES['view']+=[v for v in NOVAS]
# sons das batidas, na hora certa da animação
def direcao(rows,orig=story42.direct):
    orig(rows)
    for r in rows:
        r['batidas']=[]
        if r['view']=='porta' and r.get('count'):
            r['batidas']=[(r['cue']+j*11,0) for j in range(3) if r['cue']+j*11<r['n']-1]
            r['events']+=[[a,'thud',1.0] for a,_ in r['batidas']]
        if r['view']=='vidro' and r['state'] in ('b','turn'):
            r['events']+=[[a,'thud',.5] for a in range(3,r['n']-2,15)]
        r['events'].sort()
# cartão com o nome do dia no começo de cada capítulo
DIAS={1:'O REFÚGIO',2:'O SILÊNCIO',3:'A ENERGIA',4:'A MENINA',5:'O AVISO',6:'A DESCOBERTA',7:'A ÚLTIMA PORTA'}
quadro0=movie42.Movie.frame
def quadro(self,i):
    a=quadro0(self,i)
    for k,q in enumerate(self.shots):
        if q.day and (k==0 or self.shots[k-1].day!=q.day) and 0<=i-q.start<46:
            f=i-q.start; u=e(f,0,7)*(1-e(f,39,46)); p.cam(135,240); y=-60+97*u
            B(33,y,204,50,'1b1618','ffdd78',2); txt(135,y+15,'DIA %d'%q.day+' ',17,'ffdd78',150); txt(135,y+35,DIAS[q.day],21,'fffdf6',188); p.cam()
    return a
movie42.Movie.frame=quadro
