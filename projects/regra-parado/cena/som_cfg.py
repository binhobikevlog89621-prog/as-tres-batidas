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

[tick(k*.17,.6,350) for k in range(2)];tens(0,.5,1.1,.1);boom(.42,1.7);creak(.4,.2,.5);stab(.56,.45);whoosh(.6,.5,.7);nhac(1.2);pop(1.5,190,.8)
heart(B(2),1.2);boom(B(2)+.5,1.6);whoosh(B(2)+.6,.5,.6);nhac(B(2)+1.0) if False else nhac(B(2)+1.42)
furt(B(3)-.05,B(5)-.1,1.2,.18);[tick(B(3)+k*.31,.5,320) for k in range(12)];[pop(B(3)+d,520+k*80,.6) for k,d in enumerate((.02,1.15,2.45))];put(x,ns(1.1,3),B(3)+1.2,.07);nhe(B(4)+1.1,.5,.5);boom(B(4)+1.2,1.1)
whoosh(B(5)+.2,.5,.7);boom(B(5)+.75,2);stab(B(5)+1.0,.35);heart(B(5)+1.4,1.2);heart(B(5)+1.9,1.2)
boom(B(6),1.7);creak(B(6),.35,.6);horror(B(6)+.1,B(7)-.1);whoosh(B(6)+.6,.9,.8);nhac(B(6)+1.8)
pad([33,39,45],B(7)-.05,B(8)-B(7),.2,3);vento(B(7),B(8),.08);boom(B(7)+.95,1.8);stab(B(7)+1.2,.45)
whoosh(B(8),1.6,.6);cor(B(8)-.05,B(9)-.1,.16,([60,64,67],[53,57,60]));boom(B(8)+1.6,1.8)
pad([45,52,57],B(9)-.05,B(10)-B(9),.15,3);boom(B(10),1.8);boom(B(10)+.9,1.7);stab(B(10)+.92,.3);furt(B(10)-.05,B(11)-.1,.8,.14)
furt(B(11)-.05,B(11)+1.4,1.2,.17);boom(B(11)+1.45,1.9);stab(B(11)+1.46,.4);tens(B(11)+1.45,B(12)-.1,1.3,.13)
pop(B(12)+.2,360,.7);[put(x,sw(70,120,.12)*(.6),B(12)+1.0+k*.12,.35) for k in range(18)];furt(B(12)+.9,B(13)-.1,1.25,.16);boom(B(12)+1.0,1.3)
cor(B(13)-.05,B(14)-.1,.2,([60,64,67],[65,69,72]));piano((76,79,84,88),B(13)+.05,.3,.28);[put(x,ns(.12,3)*.5,B(13)+.1+k*.2,.25) for k in range(6)]
tens(B(14),B(14)+.9,1.6,.1);boom(B(14)+.95,2);stab(B(14)+.96,.35);[whoosh(B(14)+1.0+k*.22,.4,.45) for k in range(8)];[pop(B(14)+1.0+k*.22,400+k*60,.5) for k in range(8)]
furt(B(15)-.05,B(16)+.9,1.05,.17);[ding(B(15)+k*.07,72+[0,4,7,12,16][k],.22) for k in range(5)]
creak(B(16)+.9,1.0,.9);boom(B(16)+1.0,2);horror(B(16)+1.0,B(17)-.05);stab(B(16)+1.1,.35)
boom(B(17),1.5);furt(B(17)-.05,B(18)-.1,.85,.17);boom(B(17)+.8,1.3)
furt(B(18)-.05,DUR-.7,1.1);pop(B(18)+1.45,560,.5);ding(B(18)+1.5,84,.25);boom(DUR-.5,1.1)
