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

tens(0,.7,1.5,.12);heart(.1,1.2);heart(.45,1.2);boom(.72,2);stab(.73,.5);rugi(.74,.8,1.2);heart(1.6,1)
pad([33,39,45],B(2)-.05,B(3)-B(2),.2,3);[(boom(B(2)+.2+k*.3,1.4),stab(B(2)+.21+k*.3,.18)) for k in range(3)]
nhe(B(3)+.1,.6,.5);stab(B(3)+.75,.45);[passo(B(3)+.8+k*.15,.6) for k in range(9)];whoosh(B(3)+1.2,1,.6)
furt(B(4)-.05,B(5)-.1,1,.17);[(pop(B(4)+d,520+k*60,.6),boom(B(4)+d+.02,.8)) for k,d in enumerate((.1,1.1,2.25))]
pad([38,44,50],B(5)-.05,B(7)-B(5),.18,3);vento(B(5),B(6),.13);heart(B(5)+1,1.1);heart(B(5)+1.7,1.1);creak(B(6)+.7,1.2,.5);horror(B(6)+.8,B(7)-.1)
tens(B(7)-.05,B(8)-.1,1.4,.12);boom(B(7)+.95,1.7);rugi(B(8),1.2,1);boom(B(8),1.9);heart(B(9)+.1,1.3)
stab(B(9)+.78,.45);tens(B(9)+.8,B(12)-.1,1.9,.12);[passo(B(9)+.85+k*.17,.6) for k in range(7)];[passo(B(10)+k*.39,1.4) for k in range(8)];boom(B(11),2);rugi(B(11),.9,1.1)
heart(B(12)+.1,1.3);heart(B(12)+.5,1.3);whoosh(B(12)+.7,.3,.8);boom(B(12)+.95,2);stab(B(12)+.96,.5)
horror(B(13)-.05,B(14)-.1);boom(B(13)+.1,1.8);rugi(B(13)+.2,1.2,1)
creak(B(14)+.1,1.1,.7);boom(B(14)+1.2,1.9);piano((60,64,67,72),B(14)+1.5,.4,.26);cor(B(14)+1.3,B(17)-.1,.14,([57,60,64],[53,57,60],[60,64,67],[55,59,62]))
piano((72,76,79,76,72,69,72,76),B(16)+.05,.45,.26);feliz(B(17)-.05,B(19)-.1,.13);piano((79,76,72,76,79,84,79,76,72,67),B(17)+.05,.48,.26);vento(B(17),B(18),.06)
piano((69,67,64,60),B(19)+.1,.5,.25);feliz(B(20)-.05,B(22)-.1,.18);[ding(B(20)+.2+k*.07,72+[0,4,7,12,16][k],.22) for k in range(5)];piano((72,76,79,84,79,76,79,84,86,88),B(20)+.4,.5,.26);boom(B(22)-1.0,1.4);stab(B(22)-.99,.2)
fim(B(22),DUR)
