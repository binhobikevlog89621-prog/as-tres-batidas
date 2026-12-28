def mata(t,d,g=.1):
    q=T(d);put(x,ns(d,7)*(.6+.4*np.sin(q*1.3))*np.minimum(1,q*3)*np.minimum(1,(d-q)*3),t,g*.35);k=t+.2
    while k<t+d-.3:
        f=2600+rg.random()*1500
        for z in range(3):put(x,sw(f,f*1.25,.07),k+z*.1,g*.35)
        k+=.9+rg.random()*.8
def grilo(t,d,g=.05):q=T(d);put(x,S(4300,q)*(np.sin(6.2832*14*q)>.2)*(np.sin(6.2832*1.1*q)>-.2)*np.minimum(1,q*4)*np.minimum(1,(d-q)*4),t,g)
def motor(t,d,g=.3):q=T(d);put(x,(np.sign(S(74,q))*.3+S(37,q)*.6+ns(d,20)*.4)*np.sin(np.pi*q/d)*(.8+.2*S(11,q)),t,g)
def chuva_(t,d,g=.2):q=T(d);put(x,ns(d,3)*np.minimum(1,q*4)*np.minimum(1,(d-q)*4),t,g*.5)
def caixa(t,g=.25):q=T(.12);put(m,ns(.12,2)*np.exp(-q*38)+S(190,q)*.5*np.exp(-q*40),t,g)
def marcha(a,b,ch,g=1,st=.23):
    i=0
    while a+i*st<b:
        t=a+i*st;q=ch[(i//8)%len(ch)]
        if i%8 in(0,3,4,6,7):caixa(t,(.2 if i%4 else .32)*g)
        if i%4==0:z=T(.3);put(m,np.sin(6.2832*(50*z+4*(1-np.exp(-z*35))))*np.exp(-z*11),t,.55*g)
        pluck(q[[0,1,2,1][i%4]],t,.11*g,.4)
        if i%8==0:pad([q[0]-12,q[0]-5],t,st*8.4,.07*g,3)
        i+=1
def triste(a,b,g=1):
    t=a;i=0
    while t<b:
        q=[[57,64,69,72],[53,60,65,69],[55,62,67,71],[52,59,64,68]][i%4];d=min(3,b-t+.4);pad([q[0]-12,q[1]-12,q[2]],t,d,.07*g,2)
        for k in range(6):
            if t+k*.42<b:pluck(q[[3,2,1,3,2,0][k]]+12,t+k*.42,.09*g,1.5)
        t+=2.55;i+=1
C=[[57,60,64],[53,57,60],[55,59,62],[52,56,59]]
motor(0,1.4,.35);whoosh(.3,.7,.25);ding(.12,79,.14);boom(B(2)-.05,1);stab(B(2),.18);marcha(B(2),B(4)-.15,C);mata(B(2),2,.1)
pop(B(3)+.25,420,.3);put(x,sw(900,300,.25),B(3)+.2,.12)
for k,n in enumerate((67,72,76)):pluck(n,B(4)+k*.09,.2,1)
motor(B(4)-.05,2.1,.32);marcha(B(4)-.05,B(6)-.1,[[60,64,67],[65,69,72]],.7)
for k in range(6):whoosh(B(5)+k*.24,.22,.12)
boom(B(6)-.03,.7);stab(B(6)-.03,.14);put(x,ns(.25,2)*np.exp(-T(.25)*14),B(6)+.05,.2);marcha(B(6)+.2,B(8),C,.9,.2);grilo(B(7),1.4)
for k in range(8):tick(B(7)+k*.14,.2,170)
for k in range(4):put(x,ns(.07,2)*np.exp(-T(.07)*50),B(8)+.1+k*.21,.22)
pop(B(8),560,.2);pop(B(8)+.46,460,.2);pluck(60,B(8),.2,.6);pluck(64,B(8)+.46,.2,.6);chuva_(B(8)+.9,1.9,.3);triste(B(8)+.9,B(9)-.1,.8)
for k,z in enumerate((9,10,11)):boom(B(z)-.02,.7+k*.12);ding(B(z),64+k*4,.2);tick(B(z)-.2,.3,1500);tick(B(z)-.1,.3,1500)
triste(B(12)-.05,B(13)-.05);put(x,S(262,T(2.4))*np.exp(-T(2.4)*1.6),B(12)+.75,.18)
mata(B(13),2.8,.1);marcha(B(13)-.05,B(14)-.2,C,.6,.27)
pad([45,52,57,60],B(14)-.15,2.0,.12,2);chuva_(B(14)-.1,1.9,.26);pluck(69,B(14),.1,2);pluck(64,B(14)+.8,.09,2)
mata(B(15),3.4,.12);marcha(B(15)-.05,B(15)+1.8,[[57,60,64],[60,64,67]],.6,.24)
for k in range(6):tick(B(15)+.1+k*.3,.18,200)
stab(B(15)+1.92,.24);boom(B(15)+1.95,.9);[heart(B(15)+2.3+k*.55,.6) for k in range(4)]
pad([57,60,64],B(16)-.1,2.1,.06,2);mata(B(16),4,.06);marcha(B(17)-.05,B(18)-.1,C,.8);boom(B(17)+1.0,.5)
F_=[[60,64,67],[65,69,72],[57,60,64],[55,59,62]]
i=0
while B(18)-.05+i*.2<B(20)-.15:
    t=B(18)-.05+i*.2;q=F_[(i//8)%4];pluck(q[[0,1,2,1][i%4]]+12,t,.12)
    if i%4==0:pluck(q[0]-12,t,.3,.6)
    if i%8==0:pad(q,t,1.6,.035,2)
    i+=1
ding(B(19)+.8,84,.18);pop(B(19)+.75,560,.25)
pad([48,55,60,64],B(20)-.1,2.5,.1,2);[heart(B(20)+k*.7,.45) for k in range(3)]
boom(B(21)-.02,.9);triste(B(21),B(22)-.05,1.1);boom(B(21)+2.25,.5);tick(B(21)+2.25,.35,240)
marcha(B(22)-.05,46.9,F_,.8);ding(B(22)+.1,76,.18)
