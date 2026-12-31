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
boom(0,1.4);ding(.02,84,.25);[pop(.1+k*.08,480+k*70,.5) for k in range(4)];ding(.5,88,.25);whoosh(.75,.25,.5);boom(.96,2);stab(.97,.5);heart(1.5,1)
whoosh(B(2),1.2,.4);tens(B(2),B(2)+1.1,1,.13);[pop(B(2)+1.2+k*.1,420+k*18,.35) for k in range(12)];boom(B(2)+1.15,1.4);horror(B(2)+1.9,B(3)-.05)
heart(B(3)+.1,1.1);heart(B(3)+.75,1.1);heart(B(3)+1.4,1.1);nhe(B(3)+.3,1,.35);pad([38,45,50],B(3)-.05,B(4)-B(3),.17,3)
furt(B(4)-.05,B(5)-.1,1);boom(B(4)+1.75,1.3);stab(B(4)+1.77,.25)
pad([33,45,51],B(5)-.05,B(6)-B(5),.18,3);heart(B(5)+1.0,1.1);stab(B(5)+.9,.2)
tens(B(6)-.05,B(7)-.12,1.4,.12);whoosh(B(6),2,.4);[pop(B(6)+.1+k*.12,400+(k*53)%260,.22) for k in range(14)]
boom(B(7),1.8);stab(B(7)+.01,.5)
furt(B(8)-.05,B(10)-.1,1.1,.17);whoosh(B(8)+.3,.7,.4);pop(B(8)+1.15,260,.8);boom(B(8)+1.15,1.2);whoosh(B(9)+.1,.6,.4);pop(B(9)+.8,230,.8);boom(B(9)+.8,1.3)
tens(B(10)-.05,B(11)-.1,1.8,.11);put(x,sw(90,420,1.8),B(10),.3);boom(B(10)+.6,1.4);boom(B(10)+1.2,1.6)
tens(B(11)-.05,B(12)-.1,1.8,.1);boom(B(11)+.9,1.7);stab(B(11)+.92,.4);whoosh(B(11)+.8,.5,.6)
tens(B(12)-.05,B(13)-.1,1.6,.12);stab(B(12)+.4,.26)
furt(B(13)-.05,B(14)-.1,1.3,.15);[pop(B(13)+1.1+k*.22,300-(k%2)*50,.65) for k in range(6)]
cor(B(14)-.05,B(15)-.1,.16,([60,64,67],[65,69,72]));[ding(B(14)+i*.07,72+[0,4,7,12,16][i],.22) for i in range(5)]
pad([33,45,51],B(15)-.05,B(16)-B(15),.2,3);z=T(.9);put(m,np.sign(np.sin(6.2832*(62*z+3*np.sin(z*20))))*np.sin(np.pi*z/.9)*(.6+.4*np.sin(z*70)),B(15)+.6,.4)
boom(B(16)-.02,1.9);stab(B(16),.48);horror(B(16)+.2,B(17)-.05)
tens(B(17)-.05,B(18)-.05,1.6,.12);[tick(B(17)+k*.14,.5,900) for k in range(13)]
heart(B(18)+.2,1.2);heart(B(18)+.85,1.2);heart(B(18)+1.4,1.2);[pop(B(18)+1.75+k*.08,440+k*20,.35) for k in range(11)];boom(B(18)+1.75,1.6);stab(B(18)+1.77,.42)
furt(B(19)-.05,B(20)-.1,1.2,.18);boom(B(19)+.2,1.1);pop(B(19)+1.9,520,.4)
furt(B(20)-.05,DUR-.7,1.1);pop(B(20)+1.45,560,.5);ding(B(20)+1.5,84,.25);boom(DUR-.5,1.1)
