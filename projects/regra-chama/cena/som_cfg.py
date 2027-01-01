def ch(a,b,g=.05):put(x,ns(b-a,3)*np.minimum(1,np.minimum(T(b-a)*5,(b-a-T(b-a))*4)),a,g)
def furt(a,b,g=1,st=.22):
    C=[[57,60,64],[56,59,64],[55,58,63],[56,59,62]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4]
        if i%2==0:pluck(q[(i//2)%3],t,.17*g,.25)
        if i%4==0:pluck(q[0]-12,t,.34*g,.35)
        if i%4==3:tick(t,.12*g,1800)
        i+=1
def tens(a,b,g=1,st=.13):
    n=[45,45,48,45,51,50,48,47];i=0
    while a+i*st<b:
        t=a+i*st;pluck(n[(i//2)%8],t,.24*g,.22)
        if i%4==0:z=T(.25);put(m,np.sin(6.2832*(50*z+4*(1-np.exp(-z*35))))*np.exp(-z*12),t,.5*g)
        i+=1
def trov(t,g=.7):put(x,ns(.12,1)*np.exp(-T(.12)*22),t,.5*g);z=T(1.3);put(m,np.convolve(ns(1.3,2),np.ones(220)/220,'same')[:len(z)]*np.exp(-z*2.8),t+.02,2.4*g);boom(t,g)

def nhe(t,d=.6,g=.3):creak(t,d,g)
def sinal(t,d=1.1,g=.16):
    q=T(d);put(x,np.sign(np.sin(6.2832*24*q))*(S(1850,q)+S(2470,q)*.7)*np.minimum(1,(d-q)*12),t,g)
def vento(a,b,g=.07):
    q=T(b-a);put(x,ns(b-a,22)*(.6+.4*np.sin(q*2.3))*np.sin(np.pi*q/(b-a)),a,g*2)
def piano(L,t,st=.5,g=.24,d=1.8):
    for i,n in enumerate(L):
        if n:pluck(n,t+i*st,g,d)
def cor(a,b,g=.12,C=([57,60,64],[53,57,60],[48,55,64],[55,59,62])):
    t=a;i=0
    while t<b:d=min(1.9,b-t+.1);pad(C[i%len(C)],t,d,g,3);t+=1.8;i+=1
def coro(a,b,g=.05):put(x,(np.sin(6.2832*(520+9*np.sin(T(b-a)*7))*T(b-a))+np.sin(6.2832*(654+8*np.sin(T(b-a)*6))*T(b-a)))*np.sin(np.pi*T(b-a)/(b-a)),a,g)
def escreve(t,d,g=.2):
    k=0
    while k*.16<d:put(x,ns(.12,3)*np.sin(np.pi*T(.12)/.12),t+k*.16,g);k+=1
def vira(t):whoosh(t-.3,.35,.6);boom(t,1.9);stab(t+.01,.45);[pop(t+k*.05,900-k*90,.35) for k in range(5)];[ding(t+k*.05,96-k*4,.12) for k in range(5)]
def nhac(t):boom(t,1.9);put(x,ns(.18,4)*np.exp(-T(.18)*18),t,.5);tick(t+.03,.9,500);tick(t+.08,.8,400);stab(t+.01,.4)
def bang(t):put(x,ns(.09,4)*np.exp(-T(.09)*40),t,.5);boom(t,1.1);tick(t,.8,600)

def passo(t,g=1):boom(t,1.1*g);put(x,ns(.08,3)*np.exp(-T(.08)*40),t,.25*g)
def rugi(t,d=.8,g=1):
    z=T(d);put(m,np.sign(np.sin(6.2832*(58*z+3*np.sin(z*17))))*np.sin(np.pi*z/d)*(.6+.4*np.sin(z*60)),t,.3*g)
def suga(t,d=.45):put(x,sw(200,1700,d)*np.linspace(.2,1,len(T(d))),t,.22);whoosh(t,d,.8);boom(t+d,1.8);stab(t+d+.01,.4)
def fim(B,DUR):
    furt(B-.05,DUR-.7,1.1);pop(B+1.45,560,.5);ding(B+1.5,84,.25);boom(DUR-.5,1.1)
def feliz(a,b,g=.16):cor(a,b,g,([60,64,67],[65,69,72],[57,60,64],[55,59,62]))

def ploft(t,g=1):put(x,ns(.3,3)*np.exp(-T(.3)*12),t,.4*g);pop(t,200,.9*g);pop(t+.05,150,.8*g);boom(t,1.7*g);stab(t+.01,.35*g)
def aura(t,g=.16):[ding(t+k*.045,76+k*4,g) for k in range(6)];whoosh(t-.05,.4,.7);boom(t,1.2)
def nana(t,g=.16):
    for i,n in enumerate((76,72,76,72,69)):ding(t+i*.34,n,g)
def chamado(t,n=1):
    boom(t,1.5);put(x,sw(700,420,.5),t,.16);nana(t+.15,.14);heart(t+.5,1)
def chinela(t):put(x,ns(.12,1)*np.exp(-T(.12)*45),t,1);tick(t,1,900);boom(t,2.5);stab(t+.01,.5);put(x,ns(.9,6)*np.exp(-T(.9)*5),t,.4)
boom(.0,2);stab(.02,.4);nhe(.05,.7,.3);tens(.2,B(2)-.1,1,.16);boom(B(1)+.9,1.8)
furt(B(2)-.05,B(2)+.9,.9,.2);chinela(B(2)+.88);horror(B(2)+.9,B(3)-.05)
tens(B(3)-.05,B(4)-.1,1,.17);[passo(B(3)+.2+k*.6,1) for k in range(6)];[pop(B(3)+1.5+k*.45,520+k*120,.5) for k in range(3)];vento(B(3),B(4),.05)
tens(B(4)-.05,B(5)-.1,1.2,.15);[(tick(B(4)+.1+k*.38,.9,900),boom(B(4)+.1+k*.38,1.3)) for k in range(3)];suga(B(4)+2.05,.6)
furt(B(5)-.05,B(5)+1.5,1,.2);pop(B(5)+.75,700,.5);put(x,sw(1800,300,.35),B(5)+1.5,.3);boom(B(5)+1.5,1.8);piano((69,65,62),B(5)+1.9,.25,.25)
[ding(B(6)+.1+k*.75,57,.35) for k in range(3)];[tick(B(6)+k*.25,.35,1700) for k in range(9)];horror(B(6)+1.2,B(7)-.05)
chamado(B(7),1);vento(B(7),B(8),.04)
tens(B(8)-.05,B(9)-.1,1,.17);heart(B(8)+.3,1);heart(B(8)+1.1,1)
tens(B(9)-.05,B(9)+1.4,.9,.19);boom(B(9)+1.45,2.3);stab(B(9)+1.46,.5);put(x,ns(.2,3)*np.exp(-T(.2)*20),B(9)+1.45,.6);[heart(B(9)+1.8+k*.5,1.1) for k in range(3)]
put(x,ns(.8,1)*np.sin(np.pi*T(.8)/.8),B(10)-.05,.16);cor(B(10)-.05,B(11)-.1,.13,([57,60,64],[53,57,60]))
cor(B(11)-.05,B(12)-.1,.14,([57,60,64],[56,59,62]));boom(B(11)+.4,1.3);whoosh(B(11)+.2,1.5,.3)
horror(B(12)-.05,B(13)-.05);boom(B(12)+.5,1.9);stab(B(12)+.52,.3)
chamado(B(13),2);tens(B(13),B(14)-.1,.8,.18)
cor(B(14)-.05,B(15)-.1,.13,([57,60,64],[56,59,62]));nana(B(14)+.2,.1)
put(x,sw(2400,1300,1.2),B(15)+.2,.08);[ding(B(15)+.3+k*.09,96-k,.12) for k in range(9)];tens(B(15),B(16)-.1,.9,.18);vento(B(15),B(16),.07)
tens(B(16)-.05,B(17)-.1,1.3,.14);boom(B(16)+.75,2);stab(B(16)+.76,.4);[heart(B(16)+.2+k*.45,1.2) for k in range(4)]
import json as _j
_f=_j.load(open('chama/frases.json'));_t=[q['inicio'] for q in _j.load(open('chama/palavras.json')) if q['inicio']>=_f[16]['inicio']-.02][:6]
[(pop(q,420+k*90,.6),boom(q,1.2+k*.1),pluck(57+k*2,q,.4,.4)) for k,q in enumerate(_t[:5])];boom(_t[5],2.6);stab(_t[5]+.01,.6);horror(_t[5],B(18)-.05)
tens(B(18)-.05,B(19)-.1,1.5,.12);boom(B(18)+.3,2);chamado(B(18)+.8,3)
chinela(B(19));sinal(B(19)+.05,.5,.1);[(boom(B(19)+q,1.9),stab(B(19)+q+.01,.35)) for q in(.35,.85)];[tick(B(19)+1.2+k*.05,.5,700+k%3*300) for k in range(18)];furt(B(19)+1,B(20)-.05,1.1,.16)
aura(B(20),.24);coro(B(20),B(21)-.05,.07);feliz(B(20),B(21)-.05,.24)
furt(B(21)-.05,B(22)-.1,1.1,.18);[put(x,sw(700,250,.18),B(21)+.3+k*.55,.25) for k in range(4)]
feliz(B(22)-.05,B(23)-.1,.22);piano((72,76,79,84,88),B(22)+.45,.14,.34,1);boom(B(22)+.45,1.8)
nhe(B(23),.8,.35);horror(B(23),B(23)+.9);suga(B(23)+.9,1.2);put(x,sw(160,900,1.9),B(23)+.9,.26);tens(B(23)+.8,B(24)-.1,1.8,.1);rugi(B(23)+.9,1.6,1)
pop(B(24)+.1,300,.5);[whoosh(B(24)+.7+k*.19,.22,.9) for k in range(8)];tens(B(24)+.7,B(25)-.05,1.5,.1);aura(B(24)+.75,.2)
boom(B(25),2.2);stab(B(25)+.01,.5);tens(B(25),B(26)+.2,1.7,.09)
chinela(B(26)+.3);[(pop(B(26)+.45+k*.11,380+k*110,.55),ding(B(26)+.45+k*.11,72+k*2,.2)) for k in range(10)];feliz(B(26)+.6,B(28)-.1,.24);coro(B(26)+1.2,B(27),.05)
piano((79,84,88,91,88,91),B(27)+.1,.3,.3,1);aura(B(27)+.05,.16)
furt(B(28)-.05,B(29)-.1,1.1,.2);[put(x,sw(900,500,.25),B(28)+.2+k*.35,.1) for k in range(4)];boom(B(28)+.3,1.3)
furt(B(29)-.05,B(30)-.1,1.2,.18);chinela(B(29)+.1);[tick(B(29)+.5+k*.07,.5,1600+k%3*300) for k in range(9)]
feliz(B(30)-.05,B(31)-.1,.2);furt(B(30)-.05,B(31)-.1,1,.2);[put(x,ns(.16,2)*np.sin(np.pi*T(.16)/.16),B(30)+k*.22,.14) for k in range(10)];[pop(B(30)+k*.17,600+(k*173)%700,.16) for k in range(13)]
cor(B(31)-.05,B(31)+1.2,.14,([60,64,67],[57,60,64]));horror(B(31)+1.2,B(32)-.02)
boom(B(32),2.3);stab(B(32)+.01,.5);rugi(B(32),1.4,.7);nana(B(32)+.2,.14);[(boom(B(32)+q,1.8)) for q in(.4,.95)]
horror(B(33)-.05,B(34)-.15);boom(B(33)+.55,2.4);stab(B(33)+.56,.5);[heart(B(33)+.1+k*.42,1.3) for k in range(4)]
fim(B(34),DUR);chinela(B(34)+1.5)
