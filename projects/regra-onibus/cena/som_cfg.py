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
def nana(t,g=.16):
    for i,n in enumerate((76,72,76,72,69)):ding(t+i*.34,n,g)
def chamado(t,n=1):
    boom(t,1.5);put(x,sw(700,420,.5),t,.16);nana(t+.15,.14);heart(t+.5,1)
def chinela(t):put(x,ns(.12,1)*np.exp(-T(.12)*45),t,1);tick(t,1,900);boom(t,2.5);stab(t+.01,.5);put(x,ns(.9,6)*np.exp(-T(.9)*5),t,.4)

def motor(a,b,g=.1,f=44):
    q=T(b-a);put(m,(np.sign(np.sin(6.2832*f*q))*.5+np.sin(6.2832*f*2.02*q)*.5)*(.75+.25*np.sin(q*38))*np.minimum(1,np.minimum(q*3,(b-a-q)*3)),a,g)
def buzina(t,d=.5,g=.16):
    q=T(d);put(x,(np.sign(S(311,q))+np.sign(S(392,q)))*.4*np.minimum(1,np.minimum(q*40,(d-q)*20)),t,g)
def bipe(t):
    for k in range(3):put(x,S(1760,T(.07))*np.minimum(1,(.07-T(.07))*60),t+k*.11,.2)
boom(.0,2);stab(.01,.4);bipe(.05);bipe(.75);horror(.1,B(2)-.1);heart(1.3,1)
tens(B(2)-.05,B(2)+1.4,.9,.19);pop(B(2)+1.45,600,.6);ding(B(2)+1.47,84,.3);furt(B(2)+1.4,B(3)-.1,1.1,.2)
cor(B(3)-.05,B(4)-.1,.14,([57,60,64],[53,57,60]));nana(B(3)+.2,.13);tick(B(3)+1.5,.9,900);boom(B(3)+2.6,2);stab(B(3)+2.62,.35)
boom(B(4),1.9);stab(B(4)+.01,.35);tens(B(4),B(5)-.1,1.2,.14);buzina(B(4)+1.2,.45,.1)
horror(B(5)-.05,B(6)-.1);[heart(B(5)+.2+k*.55,1.2) for k in range(4)]
tens(B(6)-.05,B(6)+1,.9,.18);motor(B(6)+.9,B(8)+.3,.12);buzina(B(6)+1.1,.6,.15);boom(B(6)+1.02,2)
nana(B(7)+.1,.13);nana(B(7)+1.5,.11);pad([57,60,63],B(7),B(8)-B(7),.14,3);boom(B(7)+1.35,1.8);stab(B(7)+1.37,.3)
horror(B(8)-.05,B(9)-.05);boom(B(8)+1.15,2.3);stab(B(8)+1.16,.5)
tens(B(9)-.05,B(10)-.1,1.1,.15);[passo(B(9)+.15+k*.45,1) for k in range(6)];nana(B(9)+.3,.09)
boom(B(10)+.5,2.4);stab(B(10)+.51,.55);bang(B(10)+.5);tens(B(10)+.5,B(11)-.05,1.6,.1)
boom(B(11),2.3);stab(B(11)+.01,.5);aura(B(11),.14);tens(B(11),B(12)-.05,1.7,.1)
tens(B(12)-.05,B(13)-.1,1.9,.09);rugi(B(12)+.1,1.3,.7);[whoosh(B(12)+k*.33,.25,.6) for k in range(5)]
pad([57,60,64],B(13),1,.15,3);put(x,sw(150,1500,1),B(13)+.05,.2);boom(B(13)+.98,2.5);stab(B(13)+1,.55);[heart(B(13)+1.3+k*.4,1.3) for k in range(3)]
motor(B(14)-.1,B(16),.13);horror(B(14)-.05,B(15)-.05);vento(B(14),B(15),.07);boom(B(14)+1.3,2.2);stab(B(14)+1.32,.45)
boom(B(15),2);rugi(B(15)+.05,1.9,.5);buzina(B(15)+1.7,.4,.12);horror(B(15),B(16)-.1)
fim(B(16),DUR);buzina(B(16)+1.4,.3,.1);motor(B(16)+1,DUR,.05,60)
