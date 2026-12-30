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
def toc(t,g=1):knock(t,g);boom(t,.35*g)
def urro(t,g=1):
    z=T(1.2);put(m,(np.sin(2*np.pi*70*z)+.7*np.sin(2*np.pi*105*z+4*np.sin(2*np.pi*21*z)))*np.sin(np.pi*z/1.2)**.6,t,.55*g);put(x,ns(1.2,6)*np.sin(np.pi*z/1.2),t,.3*g)
creak(.0,.6,.4);boom(.05,1);stab(.08,.2);horror(.1,B(2)-.1);heart(1.2,.6)
furt(B(2)-.05,B(5)-.15,.8,.25);[put(x,ns(.35,2)*np.sin(np.pi*T(.35)/.35),B(2)+.3+k*.42,.28) for k in range(4)];boom(B(4)-.05,1);stab(B(4)-.04,.16)
[toc(B(5)-.1+q,1) for q in(.55,.85,1.15)];heart(B(5)+1.7,.7)
horror(B(6)-.05,B(9)-.1);creak(B(6)+.1,.9,.3);heart(B(7),.6);heart(B(8),.7)
pad([52,57,60,64],B(9)-.1,B(11)-B(9),.13,2);ding(B(10),76,.12);pluck(69,B(10)+.5,.14,1.4)
furt(B(11)-.05,B(13)-.05,1);boom(B(12),.7)
pad([45,51,56],B(13)-.1,B(14)-B(13)+.1,.15);heart(B(13)+.5,.7)
[pluck(n,B(14)+k*.32,.16,1.3) for k,n in enumerate((84,79,76,79,84,88,84,79,76,72))]
furt(B(16)-.05,B(18)-.1,1.1,.2);pop(B(16)+.5,500,.3);pop(B(17)+.5,400,.3)
horror(B(18)-.1,B(21));boom(B(18)+.1,1.1);stab(B(18)+.15,.2);creak(B(19)+.15,1.3,.5);[tick(B(19)+.2+k*.11,.4,700+k*50) for k in range(11)];boom(B(20),1.1);stab(B(20),.28)
pad([44,45,51],B(21)-.1,2.0,.18);heart(B(21)+.2,.9);heart(B(21)+.9,1)
boom(B(22)-.05,1.3);trov(B(22)-.05,.7);creak(B(22),.4,.4);tens(B(22)+.1,B(25)-.4,1.5,.11);urro(B(23)-.1,1.1)
for k in range(9):pop(B(24)+k*.17,150+(k*97)%200,.7);put(x,ns(.06,2)*np.exp(-T(.06)*50),B(24)+k*.17,.45)
leve(B(25)-.05,B(26)-.15,.8);[piu_ for piu_ in ()];ding(B(25)+1.4,79,.2);tick(B(25)+1.5,.5,1200)
terno(B(26)-.1,B(29)-.15,.15);[ding(B(27)+k*.12,n,.1) for k,n in enumerate((76,79,84))]
furt(B(29)-.05,51.3,1);boom(B(30),.5);stab(B(30)+1.0,.18);boom(B(30)+1.0,1)
