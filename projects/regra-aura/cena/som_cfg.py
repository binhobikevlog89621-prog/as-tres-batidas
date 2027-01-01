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
aura(.02,.2);furt(.1,B(2)-.1,1.1,.17);boom(.75,2);stab(.77,.4)
feliz(B(2)-.05,B(2)+.9,.16);put(x,sw(250,1500,1.5),B(2)+.9,.2);tens(B(2)+.9,B(3)-.1,1.2,.13);whoosh(B(2)+1,1.4,.7)
furt(B(3)-.05,B(3)+2,1.1,.2);[passo(B(3)+.2+k*.4,.6) for k in range(4)];aura(B(3)+.5,.12);put(x,sw(900,150,.7),B(3)+2.05,.25);boom(B(3)+2.05,1.8)
furt(B(4)-.05,B(4)+1.7,1.1,.2);aura(B(4)+.2,.14);put(x,sw(900,150,.7),B(4)+1.75,.25);boom(B(4)+1.75,1.8);stab(B(4)+1.77,.3)
cor(B(5)-.05,B(7)-.1,.16,([57,60,64],[53,57,60]));put(x,sw(700,120,1.2),B(5)+.3,.15);[passo(B(6)+k*.5,.7) for k in range(5)]
furt(B(7)-.05,B(8)-.1,.9,.22);tens(B(8)-.05,B(9)-.1,.9,.16);heart(B(8)+.3,1)
aura(B(9)+.5,.2);feliz(B(9)+.4,B(10)-.1,.2)
furt(B(10)-.05,B(10)+.6,.9,.18);put(x,ns(.25,3)*np.exp(-T(.25)*14),B(10)+.68,.5);boom(B(10)+.72,2);aura(B(10)+.74,.2)
tens(B(11)-.05,B(11)+1.2,1.3,.11);[bang(B(11)+.15+k*.3) for k in range(4)];boom(B(11)+1.3,2.1);aura(B(11)+1.32,.22)
pad([60,64,67,71],B(12),B(13)-B(12),.16,3);piano((72,76,79,84),B(12)+.2,.5,.24,2);put(x,sw(900,200,1.2),B(12)+.9,.12);aura(B(12)+1.6,.1)
[put(x,sw(500,1100,.34)if k%2 else sw(1100,500,.34),B(13)+.1+k*.34,.22) for k in range(13)];tens(B(13)-.05,B(15)-.1,1.5,.12);boom(B(13)+.5,1.9);stab(B(14)+.02,.3);sinal(B(14)+.1,.5)
put(x,sw(250,1300,2.1),B(15)+.15,.2);tens(B(15)-.05,B(16)-.1,1.8,.11);[heart(B(15)+.3+k*.6,1) for k in range(4)]
[tick(B(16)+.4+k*.045,.5,700+(k%3)*300) for k in range(28)];tens(B(16)-.05,B(17)-.05,1.9,.1);put(x,sw(200,1600,1.9),B(16)+.6,.2)
[tick(B(17)+k*.03,.6,900+(k%3)*300) for k in range(44)];tens(B(17)-.05,B(18)+.7,2.1,.09);put(x,sw(700,2400,1.7),B(17)+.1,.16)
boom(B(18)+.75,2.4);bang(B(18)+.75);stab(B(18)+.77,.5);put(x,ns(1.2,5)*np.exp(-T(1.2)*4),B(18)+.75,.5);aura(B(18)+1.1,.2);aura(B(18)+1.5,.2);feliz(B(18)+1.0,B(19)-.1,.22)
cor(B(19)-.05,B(22)-.1,.18,([57,60,64],[53,57,60],[52,56,59],[57,60,64]));piano((76,74,72,69,68,69,72,71,69),B(19)+.2,.75,.26,2.2)
cor(B(22)-.05,B(24)-.1,.15,([60,64,67],[65,69,72]));piano((72,76,79,84),B(22)+.2,.3,.26);ding(B(22)+1.3,91,.25);aura(B(23)+.1,.16)
tens(B(24)-.05,B(24)+.7,1.1,.13);boom(B(24)+.75,2.1);stab(B(24)+.77,.4);aura(B(24)+.78,.24);coro(B(24)+.8,B(25)-.05,.07);feliz(B(24)+.75,B(27)-.05,.24);piano((84,88,91,96,91,96),B(24)+.9,.22,.3,1)
aura(B(25),.18);coro(B(25),B(26)-.1,.05);aura(B(26)+.1,.14);piano((79,84,88,91,88,91,96),B(26)+.2,.3,.28,1)
fim(B(27),DUR)
