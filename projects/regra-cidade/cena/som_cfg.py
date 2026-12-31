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

balao(0);stab(.02,.35);whoosh(.3,.25,.6);pedra(.42,.42,1.15);stab(.85,.46);heart(1.3,1)
pedra(B(2)+.35,1.0,1);horror(B(2)-.05,B(3)-.1)
pad([33,45,51],B(3)-.05,B(4)-B(3),.2,3);vento(B(3),B(4),.09);boom(B(3)+1.1,1.4);stab(B(3)+1.12,.3)
furt(B(4)-.05,B(10)-.1,1.05,.17);cor(B(4)-.05,B(10)-.15,.11,([60,64,67],[57,60,64],[53,57,60],[55,59,62]))
ding(B(6),84,.25);[pop(B(6)+k*.07,440+k*70,.4) for k in range(5)];pop(B(7)+1.1,520,.4);ding(B(8)+.05,79,.22);[ding(B(9)+i*.08,72+[0,4,7,12,16,19][i],.2) for i in range(6)]
heart(B(10)+.9,1.1);boom(B(10)+1.1,1.2);horror(B(10)+.8,B(11));stab(B(11)+.8,.25);furt(B(11)-.05,B(12)-.1,.9)
tens(B(12)-.05,B(13)-.1,1.2,.13);boom(B(12)+.6,1.2);furt(B(13)-.05,B(14)-.1,1.1,.15);ding(B(13)+.1,84,.2);ding(B(13)+.25,84,.2)
[whoosh(B(14)+k*.28,.35,.5) for k in range(6)];piano((69,67,64,60),B(14)+.1,.42,.22);boom(B(14)+1.0,1.2)
boom(B(15),1.9);boom(B(15)+.45,1.6);stab(B(15)+.5,.35);pad([38,44,50],B(15)-.05,B(17)-B(15),.17,3);heart(B(15)+1.5,1);heart(B(16)+.5,1);stab(B(16)+1.0,.3);tens(B(16)+1.0,B(17)-.1,1,.15)
balao(B(17)+.3);pedra(B(17)+1.2,.9,1.1);stab(B(17)+1.6,.35)
tens(B(18)-.05,B(19)-.1,1.8,.11);[pedra(B(18)+.75+k*.8,.3,.8) for k in range(3)]
ding(B(19)+.75,88,.35);ding(B(19)+.87,91,.3);pop(B(19)+.74,700,.6);furt(B(19)+.7,B(21)-.1,1);boom(B(20)+.9,1.2)
heart(B(21)+.2,1.2);heart(B(21)+.9,1.2);vento(B(21),B(22),.06)
tens(B(22)-.05,B(23)-.1,1.8,.11);balao(B(22)+.9);balao(B(22)+1.5);[tick(B(22)+k*.25,.5,1300) for k in range(9)]
boom(B(23),1.8);stab(B(23)+.01,.4);whoosh(B(23)+.05,.8,.5)
cor(B(24)-.05,B(28)-.1,.17,([60,64,67],[65,69,72],[57,60,64],[55,59,62]));piano((72,76,79,84,79,76,79,84,86,84),B(24)+.05,.33,.26,1.2);boom(B(24)+1.4,1.2)
[(put(x,ns(.16,4)*np.exp(-T(.16)*20),B(25)+.25+k*.11,.4),boom(B(25)+.25+k*.11,.5)) for k in range(15)];put(x,sw(200,1100,1.8),B(25)+.1,.14)
boom(B(26)+1.45,1.9);stab(B(26)+1.46,.35);[put(x,sw(500+k*90,280+k*60,.5),B(26)+1.45+k*.03,.12) for k in range(5)]
[ding(B(27)+i*.06,72+[0,4,7,12,16,19,24][i],.22) for i in range(7)];furt(B(27),B(29)-.12,1.1,.17)
boom(B(29),2);stab(B(29)+.01,.5);furt(B(30)-.05,DUR-.7,1.1);pop(B(30)+1.45,560,.5);ding(B(30)+1.5,84,.25);boom(DUR-.5,1.1)
