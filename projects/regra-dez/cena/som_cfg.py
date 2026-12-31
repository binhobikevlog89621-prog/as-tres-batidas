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
def pedra(t,d=.45,g=1):put(x,ns(d,6)*np.linspace(.3,1,len(T(d)))*(.6+.4*np.sin(T(d)*160)),t,.4*g);creak(t,d,.35*g);boom(t+d,1.8*g);tick(t+d,.8*g,700)
def balao(t):pop(t,560,.6)

def vira(t):whoosh(t-.3,.35,.6);boom(t,1.9);stab(t+.01,.45);[pop(t+k*.05,700-k*70,.35) for k in range(5)]
ding(0,84,.3);ding(.1,88,.3);tens(.2,.6,1.2,.09);vira(.62);heart(1.4,1)
horror(B(2)-.05,B(3)-.1);boom(B(2)+.8,1.4);stab(B(2)+.82,.3)
furt(B(3)-.05,B(6)-.1,1.05,.17);boom(B(3)+1.0,1.1);[pop(B(4)+.4+k*.12,460+k*50,.35) for k in range(6)];escreve(B(5)+.2,2,.3)
pad([38,44,50],B(6)-.05,B(8)-B(6),.17,3);boom(B(6)+1.0,1.8);stab(B(6)+1.02,.4);tens(B(7)-.05,B(8)-.1,1.6,.11);boom(B(7),1.3);heart(B(7)+.8,1)
put(x,sw(300,1300,1.1),B(8)+.2,.2);tens(B(8)-.05,B(9)-.1,1.5,.12);boom(B(8)+1.75,1.8);pop(B(8)+1.76,300,.8);stab(B(8)+1.78,.35)
boom(B(9),1.6);sinal(B(9)+.02,.7,.13);furt(B(9)+.6,B(10)-.1,1.2,.16);trov(B(9)+1.3,.4)
tens(B(10)-.05,B(11)-.1,1.3,.13);[pop(B(10)+d,560,.6) for d in(.15,.55,.95,1.3)]
furt(B(11)-.05,B(13)-.1,1,.18);ding(B(11)+.7,88,.35);ding(B(11)+.82,91,.3);ding(B(12)+.8,76,.2)
q=max(1.4,B(14)-B(13)-.95);tens(B(13)-.05,B(13)+q-.05,1.9,.1);put(x,sw(120,900,q),B(13),.25);[heart(B(13)+.2+k*.45,1.2) for k in range(3)];boom(B(13)+q,2);stab(B(13)+q+.01,.5)
[ding(B(14)+i*.07,72+[0,4,7,12,16,19][i],.24) for i in range(6)];cor(B(14)-.05,B(15)-.1,.16,([60,64,67],[65,69,72]));put(x,sw(900,250,.8),B(14)+.35,.14);pop(B(14)+1.2,240,.6)
heart(B(15)+.2,1.1);heart(B(15)+.8,1.1);boom(B(15)+1.4,1.5);stab(B(15)+1.42,.32);vento(B(15),B(16),.06)
cor(B(16)-.05,B(17)-.05,.14,([57,60,64],[53,57,60]));piano((76,74,72),B(16)+.05,.4,.25)
boom(B(17)+.3,1.7);tens(B(17)+.3,B(17)+1.3,1.5,.1);vira(B(17)+1.45);[ding(B(17)+1.6+i*.06,76+[0,4,7,12,16][i],.22) for i in range(5)];furt(B(17)+1.9,B(18)-.1,1.1,.17)
[(boom(B(18)+.25+k*.22,.9),pop(B(18)+.25+k*.22,500+k*70,.6)) for k in range(4)];cor(B(18)-.05,B(19)-.1,.16,([60,64,67],[65,69,72]));piano((84,86,88,91),B(18)+.9,.2,.25,1)
furt(B(19)-.05,DUR-.7,1.1);pop(B(19)+1.45,560,.5);ding(B(19)+1.5,84,.25);boom(DUR-.5,1.1)
