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
    while t<b:d=min(1.9,b-t+.1);pad(C[i%4],t,d,g,3);t+=1.8;i+=1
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
vento(0,B(3),.12);ding(0,84,.25);[ding(k*.08,84+k*4,.16) for k in range(4)];furt(.05,2.6,1.1,.17);whoosh(.1,1.6,.9);put(x,sw(500,1500,1.5),.15,.12)
whoosh(2.4,.8,1.3);boom(2.7,2);stab(2.72,.4);tens(2.7,B(2)-.05,1.6,.12)
heart(B(2)+.02,1);whoosh(B(2)+.15,1,1.2);boom(B(2)+.28,2.1);stab(B(2)+.3,.45);put(x,sw(300,1600,1),B(2)+.32,.16)
furt(B(3)-.05,B(5)-.1,1.05,.18);[(whoosh(B(3)+d-.15,.45,.8),pop(B(3)+d+.15,p,.6)) for d,p in((.05,420),(1.05,500),(2.0,640))];[put(x,sw(700,330,.13),B(3)+2.6+k*.24,.3) for k in range(3)]
[pop(B(4)+k*.3,380+(k%3)*80,.22) for k in range(9)];tens(B(5)-.05,B(6)-.1,.9,.2);[passo(B(5)+.2+k*.62,1.1) for k in range(4)]
feliz(B(6)-.05,B(8)-.1,.17);piano((72,76,79,84,79,76),B(6)+.05,.36,.25)
furt(B(8)-.05,B(9)-.1,1.1,.18);[pop(B(8)+1.3+k*.18,300-k*18,.6) for k in range(6)]
vento(B(9)-.2,B(13)+1.5,.2);tens(B(9)-.05,B(10)-.1,1.9,.12);boom(B(9)+.3,1.7);creak(B(9)+.6,.9,.6)
heart(B(10)+.1,1.2);heart(B(10)+.65,1.2);creak(B(10)+.5,.7,.7);whoosh(B(10)+1.2,.9,1.1);boom(B(10)+1.35,2);stab(B(10)+1.36,.45);put(x,sw(300,1600,1),B(10)+1.4,.15)
boom(B(11),1.8);stab(B(11)+.02,.3);heart(B(12)+.1,1.1);heart(B(12)+.7,1.1)
cor(B(13)-.05,B(16)-.1,.17,([57,60,64],[53,57,60],[52,56,59],[57,60,64]));piano((76,74,72,69,68,69),B(13)+.1,.5,.26,2);boom(B(15)+.8,1.9);stab(B(15)+.82,.25)
furt(B(16)-.05,B(17)-.1,.8,.22);[ding(B(16)+1.2+k*.14,96-k*3,.18) for k in range(6)];cor(B(17)-.05,B(18)-.05,.16,([60,64,67],[65,69,72]));piano((79,84,88),B(17)+.1,.25,.3)
furt(B(18)-.05,B(20)-.1,.95,.2);vento(B(18),B(19),.09);[tick(B(18)+1.1+k*.07,.4,1800+(k%2)*400) for k in range(20)];put(x,sw(300,900,1),B(19)+.05,.16);put(x,sw(900,250,1),B(19)+.95,.16);boom(B(19)+1.75,.9)
furt(B(20)-.05,B(21)-.1,1.1,.18);[ding(B(20)+1.9+k*.05,84+k*5,.25) for k in range(4)]
furt(B(21)-.05,B(22)-.1,1.35,.15);[(pop(B(21)+d,520+i*90,.8),boom(B(21)+d,.9)) for i,d in enumerate((.1,.45,1.35,2.5))]
vento(B(22),B(23)+.6,.16);tens(B(22)-.05,B(22)+.8,1.3,.12);feliz(B(22)+.7,B(24)-.1,.2);piano((60,64,67,72,76,79,84,88,91),B(22)+.8,.3,.3);whoosh(B(22)+.6,1.6,1);whoosh(B(23)+.2,.6,1);[ding(B(23)+.85+k*.07,84+k*3,.22) for k in range(6)]
feliz(B(24)-.05,B(26)-.1,.18);[pop(B(24)+d,f,.8) for d,f in((.9,420),(1.75,500),(2.5,640))];[put(x,sw(700,330,.13),B(24)+3.3+k*.22,.3) for k in range(2)];piano((79,76,79,84),B(25)+.1,.3,.25)
tens(B(26)-.05,B(27)-.1,1.6,.12);[heart(B(26)+k*.6,1.1) for k in range(4)];creak(B(26)+.9,.9,.5)
vento(B(26),B(29),.1);tens(B(27)-.05,B(28)-.1,1.3,.14);boom(B(27)+.95,1.6);cor(B(28)-.05,B(29)-.05,.17,([57,60,64],[53,57,60]));piano((72,69,68,69),B(28)+.1,.5,.25,2)
put(x,ns(.8,3)*np.sin(np.pi*T(.8)/.8)*.5,B(29)+.15,.3);heart(B(29)+.7,1.2);bang(B(29)+1.25);boom(B(29)+1.25,1.9);[ding(B(29)+1.25+k*.05,84+k*4,.24) for k in range(5)]
tens(B(30)-.05,B(30)+1.2,1.9,.11);boom(B(30)+1.35,2.1);stab(B(30)+1.36,.35);feliz(B(30)+1.3,B(32)-.1,.21);piano((84,88,91,96,91,96),B(30)+1.4,.2,.3,1)
whoosh(B(31)+.1,1.6,1);piano((79,84,88,91,88,84,79,84,88),B(31)+.1,.28,.28);[boom(B(31)+k*.55,1.1) for k in range(4)]
vento(B(32)-.2,B(32)+1.3,.14);cor(B(32)-.05,B(34)-.1,.16,([60,64,67],[57,60,64],[65,69,72]));piano((84,79,76,72,76,79,84),B(32)+.9,.45,.26,2)
feliz(B(34)-.05,B(35)-.05,.22);boom(B(34)+.05,1.4);piano((84,88,91,96),B(34)+.1,.2,.3,1)
fim(B(35),DUR)
