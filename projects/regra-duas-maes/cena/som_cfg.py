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
def tictac(a,b,g=.5,st=.5):
    i=0
    while a+i*st<b:tick(a+i*st,g,2100 if i%2 else 1500);i+=1
boom(.04,1.1);stab(.05,.25);horror(.05,B(3)-.1);heart(1.0,.5)
furt(B(3)-.05,B(6)-.1,.9);pop(B(3),420,.4);pop(B(4),340,.4)
tens(B(6)-.05,B(9)-.1,.7,.2);put(x,ns(.3,4)*np.exp(-T(.3)*9),B(6)+.1,.3);boom(B(8)-.05,1);stab(B(8)-.05,.15)
tictac(B(9)-.1,B(10)-.1,.7,.25);boom(B(9),.7)
furt(B(10)-.05,B(16)-.1,1.05);ding(B(11)-.03,76,.25);ding(B(12)-.03,76,.25);ding(B(14)-.03,64,.25);ding(B(15)-.03,64,.25);tictac(B(10),B(16),.18)
horror(B(16)-.1,B(17));boom(B(16),.8);tictac(B(17)-.1,B(18)-.1,.8,.22)
terno(B(18)-.05,B(19)-.15,.13);boom(B(19)-.05,1.2);stab(B(19)-.03,.28);heart(B(19)+.6,.7)
terno(B(20)-.1,B(23)-.1,.14)
[ding(B(23)-.02+k*.07,n,.2) for k,n in enumerate((72,76,79,84))];leve(B(23)+.1,B(26)-.1,.9);whoosh(B(25),.4,.3)
put(x,ns(.9,5)*np.exp(-T(.9)*4),B(26)+.05,.6);whoosh(B(26),.8,.7);boom(B(26)+.02,.7)
leve(B(27)-.05,B(29)-.15,1.3,.14);[ding(B(28)+k*.08,n,.22) for k,n in enumerate((76,79,84,88))]
for r in range(4):
    for k in range(6):put(x,sw(1180 if k%2 else 1480,1180 if k%2 else 1480,.05),B(29)+.02+r*.85+k*.06,.13)
    put(m,np.sin(2*np.pi*70*T(.4))*np.sin(np.pi*T(.4)/.4),B(29)+r*.85,.3)
pad([45,51,56],B(31)-.1,B(34)-B(31),.13);heart(B(32),.5);heart(B(32)+.8,.6);boom(B(33)-.03,1);stab(B(33)+.45,.22);heart(B(33)+.8,.8)
horror(B(34)-.1,B(36)-.05);creak(B(34)+.1,.8,.3);creak(B(35),1.0,.4);heart(B(34)+.4,.8);heart(B(34)+1.0,.9);heart(B(34)+1.6,1);boom(B(35)+.35,1.1)
furt(B(36)-.05,51.6,1.1);ding(B(36)+.1,72,.25);ding(B(36)+.3,79,.25);boom(51.3,.8)
