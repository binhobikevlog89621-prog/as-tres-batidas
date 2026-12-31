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

def prr(t,d=.7,g=1,f=95):
    z=T(d);fr=f*(1+.35*np.sin(z*23)+.2*np.sin(z*61))*np.linspace(1.15,.75,len(z));ph=np.cumsum(fr)/44100 if False else np.cumsum(fr)*(z[1]-z[0])
    s=np.sign(np.sin(6.2832*ph))*.6+np.sin(6.2832*ph*2)*.4;put(x,s*np.minimum(1,z*40)*np.minimum(1,(d-z)*14)*(.65+.35*np.sin(6.2832*ph*.5)),t,.42*g)
def sobe(t,d=1.0,g=1):put(x,sw(300,2000,d),t,.16*g);whoosh(t,d,.8*g)
def fogo(t,g=1):boom(t,2*g);put(x,ns(.4,3)*np.exp(-T(.4)*8),t,.4*g);stab(t+.01,.4*g)
nhe(.05,.4,.5);prr(.5,.55,1.25);fogo(.5,.8);sobe(.55,1.1)
prr(B(2),.4,1,120);sobe(B(2)+.3,1.6);[prr(B(2)+.5+k*.45,.3,.6,130-k*12) for k in range(4)]
pad([45,52,57],B(3)-.05,B(4)-B(3),.15,3);[ding(B(3)+.2+k*.5,88-(k%3)*5,.14) for k in range(5)];prr(B(3)+1.4,.25,.6,150)
furt(B(4)-.05,B(7)-.1,1,.17);boom(B(4)+.8,1.3);[ding(B(5)+.8+k*.07,72+[0,4,7,12,16][k],.2) for k in range(5)];pop(B(6)+.4,520,.5)
rugi(B(7)+1.35,1.1,1.3);boom(B(7)+1.4,1.5);heart(B(7)+2.5,1.1);furt(B(8)-.05,B(9)-.1,.85,.16);rugi(B(8)+.8,.7,.8)
tens(B(9)-.05,B(10)-.1,1.9,.12);[nhe(B(9)+.2+k*.6,.45,.5) for k in range(4)];heart(B(9)+1.7,1.2)
fogo(B(10)+.1,.9);put(x,sw(900,150,2.4),B(10),.2);horror(B(10)-.05,B(11)-.1);tens(B(11)-.05,B(11)+1.3,1.8,.12);[tick(B(11)+k*.09,.5,320) for k in range(14)];ding(B(11)+1.4,88,.35);ding(B(11)+1.52,91,.3)
prr(B(12)+.3,1.0,1.4,85);boom(B(12)+.3,1.5);sobe(B(13)-.05,1.7,1.1);prr(B(13),1.5,.6,120);tens(B(13)-.05,B(13)+1.65,2.1,.12);fogo(B(13)+1.7,1.2)
boom(B(14)+.5,1.5);piano((64,62,60,57),B(14)+.1,.3,.25);[prr(B(15)+.2+k*.33,.25,.5,150-k*14) for k in range(5)];rugi(B(15)+.4,1.2,.7)
feliz(B(16)-.05,B(18)-.1,.18);[prr(B(16)+.1+k*.28,.3,.7,[90,130,110,160,100,140,120,95,150][k%9]) for k in range(9)];sobe(B(16)+.1,2,.7);boom(B(16)+1.2,1.4)
[prr(B(17)+k*.25,.3,.6,[120,95,150,105][k%4]) for k in range(10)];put(x,sw(400,1900,1.7),B(17)+1.2,.2);fogo(B(17)+1.2,.9);[ding(B(17)+2.6+k*.05,90+k*2,.2) for k in range(4)]
[ding(B(18)+k*.07,72+[0,4,7,12,16,19][k],.24) for k in range(6)];furt(B(18)-.05,B(20)-.1,1.05,.16);[prr(B(19)+.9+k*.55,.35,.7,120-k*18) for k in range(4)]
fim(B(20),DUR);prr(DUR-.95,.4,.9,110)
