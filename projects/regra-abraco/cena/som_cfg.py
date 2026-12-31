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
ding(0,84,.25);[ding(k*.08,84+k*4,.16) for k in range(4)];ploft(.45,1.15);heart(1.3,1)
tens(B(2)-.05,B(3)-.1,1.4,.12);[creak(B(2)+.1+k*.6,.45,.7) for k in range(3)];boom(B(2)+.8,1.5)
furt(B(3)-.05,B(5)-.1,1.05,.18);[pop(B(3)+.2+k*.78,(420 if k%2 else 560),.6) for k in range(4)];[pop(B(4)+k*.22,380+(k%3)*80,.25) for k in range(11)]
piano((69,72,76,74,72,69,67,64),B(5)+.05,.42,.27);cor(B(5)-.05,B(8)-.05,.15,([57,60,64],[53,57,60],[60,64,67],[55,59,62]));piano((72,76,74,72,69,67),B(6)+.8,.42,.26)
put(x,ns(.9,3)*.5*(1+np.sin(T(.9)*150)),B(8)+.1,.12);boom(B(8)+1.1,1.8);stab(B(8)+1.12,.35)
tens(B(9)-.05,B(10)-.1,2,.11);whoosh(B(9)+.5,.9,.9);[tick(B(9)+k*.14,.6,300) for k in range(5)];put(x,sw(300,1200,1),B(9)+.5,.16);ploft(B(10),1.3);[ploft(B(10)+.5,.4)]
heart(B(11)+.1,1.2);heart(B(11)+.7,1.2);tens(B(11)-.05,B(12)-.1,1.2,.12);creak(B(12)+.3,.9,.7);ploft(B(12)+1.4,1.1)
furt(B(13)-.05,B(14)-.1,1.25,.16);[ploft(B(13)+d,.9) for d in(.1,1.0,2.1)]
[pop(B(14)+k*.14,260+k*24,.5) for k in range(18)];tens(B(14)-.05,B(15)-.1,1.9,.11);boom(B(14)+1.5,1.8)
[boom(B(15)+k*.27,1.3) for k in range(8)];put(x,sw(80,160,2.2),B(15),.25);tens(B(15)-.05,B(16)+.9,2.2,.11)
boom(B(16)+.95,2.1);stab(B(16)+.96,.55);put(x,ns(.5,4)*np.exp(-T(.5)*7),B(16)+.95,.5);creak(B(16)+1.0,.5,1)
[pop(B(17)+.05+k*.12,400+k*80,.6) for k in range(6)];feliz(B(17)-.05,B(18)-.1,.17);horror(B(18)-.05,B(19)-.1);boom(B(18)+.4,1.6);put(x,sw(700,120,1.2),B(18)+.2,.14)
[ding(B(19)+.1+k*.12,84+k*3,.2) for k in range(4)];feliz(B(20)-.05,B(21)-.1,.2);boom(B(20)+.05,1.5);piano((84,88,91,96),B(20)+.1,.2,.27,1)
fim(B(21),DUR)
