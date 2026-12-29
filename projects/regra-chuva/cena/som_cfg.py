def leve(a,b,g=1,st=.2,C=((60,64,67,72),(57,60,64,69),(65,69,72,77),(55,59,62,67))):
    i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4];pluck(q[[0,2,1,2,0,2,1,3][i%8]]+12,t,.12*g,.45)
        if i%4==0:pluck(q[0]-12,t,.3*g,.5)
        if i%4==2:put(m,ns(.05,2)*np.exp(-T(.05)*80),t,.06*g)
        i+=1
def furt(a,b,g=1,st=.22):
    C=[[57,60,64],[56,59,64],[55,58,63],[56,59,62]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4]
        if i%2==0:pluck(q[(i//2)%3],t,.17*g,.25)
        if i%4==0:pluck(q[0]-12,t,.34*g,.35)
        if i%4==3:tick(t,.12*g,1800)
        i+=1
def tens(a,b,g=1,st=.15):
    n=[45,45,48,45,51,50,48,47];i=0
    while a+i*st<b:
        t=a+i*st;pluck(n[(i//2)%8],t,.24*g,.22)
        if i%4==0:z=T(.25);put(m,np.sin(6.2832*(50*z+4*(1-np.exp(-z*35))))*np.exp(-z*12),t,.5*g)
        i+=1
def terno(a,b,g=.11):
    t=a;i=0;A=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]];M=[[76,72,69],[72,69,65],[79,76,72],[74,71,67]]
    while t<b:
        d=min(4.0,b-t+.5);pad(A[i%4],t,d,g,3)
        for j,n in enumerate(M[i%4]):
            if t+j*1.1+.1<b:pluck(n,t+j*1.1+.1,.15,2.2)
        t+=3.6;i+=1
def chu(a,b,g=.05):put(x,ns(b-a,3)*np.minimum(1,np.minimum(T(b-a)*5,(b-a-T(b-a))*4)),a,g)
def trov(t,g=1):put(x,ns(.12,1)*np.exp(-T(.12)*22),t,.7*g);z=T(1.3);put(m,np.convolve(ns(1.3,2),np.ones(220)/220,'same')[:len(z)]*np.exp(-z*2.8),t+.02,2.6*g);boom(t,1.1*g)
def ploc(t,g=.6):put(x,sw(1500,420,.09),t,g);put(x,sw(500,1300,.07),t+.09,g*.6)
def passos(a,b,st=.22,g=.3):
    i=0
    while a+i*st<b:put(x,sw(190,90,.06),a+i*st,g);i+=1
trov(.32,.7);chu(0,B(2)-.1,.06);terno(.1,B(2)-.2,.1)
leve(B(2)-.05,B(6)-.1);boom(B(2)+.05,.6);boom(B(2)+2.0,.8);stab(B(2)+2.0,.12)
pop(B(3)+.15,500,.4);[ding(B(3)+.2+k*.08,n,.16) for k,n in enumerate((76,79,84))];pop(B(4)+.35,380,.3);passos(B(5),B(6)-.1,.14);whoosh(B(5),.5,.3)
furt(B(6)-.05,B(7)-.05,.9);boom(B(7),.8);put(x,sw(300,900,.4),B(7)-.1,.15);ding(B(7)+.3,72,.2)
for k in range(3):whoosh(B(8+k)-.05,.2,.45);pop(B(8+k)+.05,300+k*60,.5);boom(B(8+k)+.05,.4)
furt(B(8),B(13)-.1,.9);put(x,sw(900,260,.5),B(11)+.1,.12);ploc(B(11)+.5,.2);put(x,sw(700,200,.7),B(12)+.1,.12)
for a in(.12,.36,.6,.84):knock(B(13)+a,.9)
furt(B(13)+1.1,B(15)-.05,1);boom(B(15),1);stab(B(15),.2)
leve(B(16)-.05,B(20)-.05,1.2,.15);ding(B(16)+.1,76,.2)
for k in range(5):knock(B(17)+.06+k*.19,.3)
pad([52,57,60],B(18)-.05,1.2,.1,2);tapa_=None
boom(B(19)+.28,1);stab(B(19)+.3,.25);put(x,sw(300,1400,.35),B(19)+.32,.25)
put(m,sw(330,150,.9),B(20)+.05,.35);pop(B(20),240,.5);tick(B(21)+.4,.3,900)
terno(B(22)-.1,B(28)-.2,.12);pad([69,72,76],B(24)-.1,2.0,.05,2);[ding(B(24)+.1+k*.2,n,.09) for k,n in enumerate((84,88,91,96))]
heart(B(27)-.3,.5);heart(B(27)+.5,.6)
ploc(B(28)+.08,.8);ploc(B(29)+.08,.8);ploc(B(29)+.4,.6);put(x,sw(80,300,.9),B(29)+.2,.25)
trov(B(30)-.04,1.2);trov(B(30)+.25,.7);chu(B(30)-.05,B(32)-.2,.075);leve(B(30)+.3,B(32)-.1,1.5,.13)
for k in range(7):ploc(B(31)+k*.27,.18)
terno(B(32)-.1,B(34)-.1,.13);[ding(B(33)-.1+k*.09,n,.2) for k,n in enumerate((72,76,79,84,88))]
leve(B(34)-.05,B(36)-.1,1);whoosh(B(34)+.25,.4,.35);pop(B(35),420,.5);ding(B(35)+.05,84,.25)
terno(B(36)-.05,57.0,.13);ding(B(36)+.05,79,.25)
