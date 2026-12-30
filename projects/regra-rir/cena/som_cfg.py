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
def pufs(t,g=1):put(x,ns(.35,4)*np.exp(-T(.35)*9),t,.6*g);pop(t,620,.8*g);put(x,sw(500,1700,.12),t,.2*g);[ding(t+.05+k*.05,n,.13*g) for k,n in enumerate((84,88,91))]
def pum(t,g=1):
    z=T(1.0);f=95+22*np.sin(2*np.pi*7*z)-30*z;ph=np.cumsum(f)/SR_;put(m,np.sign(np.sin(2*np.pi*ph))*np.exp(-z*1.3)*(.55+.45*np.sin(2*np.pi*24*z))*np.minimum(1,(1.0-z)*12),t,.26*g)
SR_=len(T(1.0))
def haha(a,b,g=.12):
    i=0
    while a+i*.17<b:put(x,sw(620+(i%5)*40,420,.09),a+i*.17,g);i+=1
def disco(a,b,g=1):
    i=0;st=.125;q=[45,45,48,43]
    while a+i*st<b:
        t=a+i*st;n=q[(i//16)%4]
        if i%4==0:z=T(.25);put(m,np.sin(6.2832*(50*z+5*(1-np.exp(-z*35))))*np.exp(-z*12),t,.85*g)
        if i%4==2:put(x,ns(.05,1)*np.exp(-T(.05)*70),t,.11*g);pluck(n,t,.36*g,.22)
        if i%8==4:put(x,ns(.12,3)*np.exp(-T(.12)*28),t,.3*g)
        if i%8 in(0,3,6):[pluck(n+k,t,.11*g,.25) for k in(24,27 if n==45 else 28,31)]
        i+=1
boom(.03,1);stab(.05,.2);furt(.05,B(3)-.05,1);pufs(B(3)-.02,1.1)
leve(B(4)-.05,B(5)-.05,.9);haha(B(4),B(5)-.1);pufs(B(5)-.02,1.1);pop(B(6)+.3,300,.4)
furt(B(7)-.05,B(8)-.05,.9);put(x,ns(1.2,6)*np.sin(np.pi*T(1.2)/1.2),B(8)+.3,.3)
for k in range(8):whoosh(B(8)+.6+k*.24,.2,.3)
pop(B(8)+.45,900,.5);leve(B(8),B(9)-.15,1)
boom(B(9)-.05,1);pad([44,45,51],B(9)-.1,1.6,.15);boom(B(10)-.03,1.2);stab(B(10)-.02,.2)
tens(B(11)-.05,B(13)-.1,1.1,.12);put(x,sw(300,1500,1.6),B(11)+.3,.1);heart(B(12)+.2,.8);heart(B(12)+.7,.9)
furt(B(13)-.05,B(14)+.4,.8);pum(B(14)+.5,1.2)
put(x,sw(400,1300,1.1),B(15)+.1,.12);tens(B(15),B(16)-.05,.9,.12);pufs(B(16)-.02,1.1)
furt(B(17)-.05,B(18)-.05,.9);[pufs(B(n)-.02,1) for n in(18,19,20)]
horror(B(21)-.05,B(22)-.1);[put(x,sw(420,330,.16),B(22)+.55+k*.42,.3) or put(x,sw(330,420,.12),B(22)+.72+k*.42,.2) for k in range(4)];furt(B(22)-.05,B(23)-.05,.9)
leve(B(23)-.05,B(25)-.1,1.4,.13);haha(B(23),B(25)-.05,.14);put(x,sw(300,2400,.9),B(24),.14);pufs(B(25)-.05,.9)
pad([72,76,79,83],B(25),B(27)-B(25)-.1,.08,3);[ding(B(26)+k*.13,n,.12) for k,n in enumerate((84,86,88,91,96))]
boom(B(27)-.03,1.2);disco(B(27)-.02,B(30)-.05,1);disco(B(30)-.02,B(33)-.1,.55);haha(B(29),B(30)-.1,.06)
terno(B(33)-.05,B(36)-.15,.12)
furt(B(36)-.05,B(37)-.05,1.1);put(x,sw(700,250,.6),B(36)+.25,.3);pop(B(36)+.2,300,.5)
put(x,sw(300,1300,1.2),B(37)+.1,.13);tens(B(37),B(38)-.05,.9,.12);pufs(B(38)-.02,1.3)
disco(B(39)-.05,53.6,.8);ding(B(40)+.7,88,.3);pop(B(40)+.7,600,.6)
