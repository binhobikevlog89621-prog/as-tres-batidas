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

ding(0,84,.25);tens(0,.55,1.1,.09);whoosh(.18,.3,.7);vira(.62);heart(1.4,1)
whoosh(B(2)+.4,.35,.6);vira(B(2)+1.1);horror(B(2)-.05,B(2)+1.0)
furt(B(3)-.05,B(5)-.1,1.05,.17);[pop(B(3)+d,520+k*90,.7) for k,d in enumerate((.05,1.2,2.35))];boom(B(4)+.8,1.2)
ding(B(5)+.05,79,.25);ding(B(5)+.15,83,.25);boom(B(5)+.9,1.7);stab(B(5)+.92,.4);heart(B(5)+1.5,1.1)
tens(B(6)-.05,B(8)-.1,1.1,.12);boom(B(6)+.5,1.2);[bang(B(7)+d) for d in(.35,.85,1.4,1.9,2.6)]
furt(B(8)-.05,B(10)-.1,1,.17);[pop(B(8)+.3+k*.25,640+k*90,.45) for k in range(3)];[ding(B(9)+k*.09,76+[0,4,7,12,16][k],.24) for k in range(5)]
pad([38,44,50],B(10)-.05,B(12)-B(10),.18,3);boom(B(10)+1.7,1.7);stab(B(10)+1.72,.4);[heart(B(11)+.1+k*.42,1.2) for k in range(4)]
tens(B(12)-.05,B(13)+.5,2.2,.12);put(x,sw(300,900,1.6),B(12)+.2,.16)
whoosh(B(13)+.3,.3,1);boom(B(13)+.55,2);stab(B(13)+.56,.5);put(x,ns(.5,3)*np.exp(-T(.5)*6),B(13)+.55,.45)
put(x,sw(1100,300,1.6),B(14)+1.0,.2);horror(B(14)-.05,B(15)-.1);boom(B(14)+1.3,1.4);stab(B(15)+.05,.4);tens(B(15)-.05,B(17)-.1,1.9,.12)
[pop(B(16)+.55*k,900-k*130,.6) for k in range(1,4)];[tick(B(16)+k*.19,.5,300) for k in range(12)]
furt(B(17)-.05,B(18)-.1,1.15,.18);boom(B(17)+.2,1.2);pop(B(17)+.7,300,.6)
boom(B(18)+.1,1.4);vento(B(18),B(19),.07);nhe(B(18)+.5,1.2,.5);pad([45,52,57],B(18)-.05,B(20)-B(18),.14,3);ding(B(19)+.1,84,.15)
piano((69,72,76,72,69,67,64,67,69,64,60,57),B(20)+.1,.55,.28);cor(B(20)-.05,B(22)-.1,.12,([57,60,64],[53,57,60],[50,53,57],[52,56,59]));[tick(B(21)+k*.5,.5,1300) for k in range(9)]
tens(B(22)-.05,B(23)-.1,1.4,.13);boom(B(22)+.8,1.8);trov(B(22)+.85,.6);stab(B(22)+1.9,.42)
furt(B(23)-.05,B(24)-.1,.95,.16);pop(B(23)+.05,420,.7);heart(B(23)+1.6,1);heart(B(23)+2.1,1)
boom(B(24),2);stab(B(24)+.01,.45);[ding(B(24)+k*.05,84+k*3,.2) for k in range(4)]
cor(B(25)-.05,B(29)-.1,.17,([60,64,67],[65,69,72],[57,60,64],[55,59,62]));[pop(B(25)+.5+k*.1,500+k*50,.4) for k in range(7)];furt(B(26)-.05,B(27)-.1,1.2,.15);piano((72,76,79,84,79,76,79,84,86,88),B(26)+.1,.36,.26)
whoosh(B(27)+2.45,.35,.6);[ding(B(27)+2.75+k*.07,72+[0,4,7,12,16,19][k],.24) for k in range(6)]
boom(B(28)+.2,1.5);[pop(B(28)+.55+k*.32,400+k*100,.8) for k in range(3)];piano((84,88,91,96),B(28)+.8,.2,.26)
pad([38,45,50],B(29)-.05,B(30)-B(29),.2,3);heart(B(29)+.3,1.2);heart(B(29)+.9,1.2);boom(B(30),2);stab(B(30)+.01,.45);ding(B(30)+.1,91,.3)
furt(B(31)-.05,B(33)-.1,1.05,.17);[ding(B(32)+.8+k*.07,72+[0,4,7,12,16][k],.22) for k in range(5)]
furt(B(33)-.05,DUR-.7,1.1);pop(B(33)+1.45,560,.5);ding(B(33)+1.5,84,.25);boom(DUR-.5,1.1)
