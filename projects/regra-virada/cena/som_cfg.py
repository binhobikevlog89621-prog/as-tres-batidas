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

def fogo(t,g=.3,ass=1):
    if ass:
        q=T(.55);put(x,np.sin(6.2832*np.cumsum(700+1500*q/.55)/SR)*.25*np.sin(np.pi*q/.55),t,g*.5)
        t+=.55
    q=T(.9);put(x,ns(.9,14)*np.exp(-q*6)*1.2+np.sin(6.2832*55*q)*np.exp(-q*9),t,g)
    r=np.random.default_rng(int(t*100)%999)
    for k in range(9):put(x,ns(.02,2)*np.exp(-T(.02)*130),t+.25+r.random()*.6,g*.45)
def fogs(a,b,g=.16,st=1.25):
    t=a;k=0
    while t<b-.8:fogo(t,g,k%2==0);t+=st+(k*7%4)*.17;k+=1
def tema(a,b,g=.22,st=.42,tr=0):
    N=[76,72,79,76,77,74,72,71, 72,69,76,72,74,71,67,0];i=0;t=a;H=[48,53,45,43]
    while t<b-.1:
        n=N[i%16]
        if n:pluck(n+tr,t,g,1.2)
        if i%4==0:pluck(H[(i//4)%4]+tr,t,g*.8,1.6);
        t+=st;i+=1
def cor(a,b,g=.12):
    C=[[60,64,67],[65,69,72],[57,60,64],[55,59,62]];t=a;i=0
    while t<b:d=min(1.75,b-t+.1);pad(C[i%4],t,d,g,3);t+=1.68;i+=1
def toc(t,g=.9):
    for k in range(3):
        q=T(.12);put(x,(np.sin(6.2832*150*q)+.6*np.sin(6.2832*310*q)+ns(.12,3)*.4)*np.exp(-q*34),t+k*.28,g)
def lat(t,g=.4):
    for o in(0,.24):
        q=T(.16);f=420-900*q;put(x,(np.sign(np.sin(6.2832*np.cumsum(f)/SR))*.4+ns(.16,3)*.4)*np.sin(np.pi*q/.16),t+o,g)
def passos(a,b,g=.35,st=.36):
    t=a
    while t<b:put(x,ns(.09,7)*np.exp(-T(.09)*45),t,g);t+=st
boom(.02,1.2);ding(.03,57,.3);ding(.03,69,.18);fogs(.3,B(2),.2);stab(.06,.2);furt(.15,B(2)-.05,.75);toc(1.9,.4)
cor(B(2)-.05,B(3)-.1,.12);tema(B(2),B(3)-.1,.2)
furt(B(3)-.05,B(4)-.1,.8);boom(B(3)+1.4,1);pop(B(3)+1.4,460,.45)
for n,k in((4,60),(6,64),(10,67),(17,72)):boom(B(n)+.05,1);ding(B(n)+.06,k,.25);ding(B(n)+.18,k+7,.2);fogo(B(n)+.1,.18,0)
tema(B(4),B(6)-.15,.2);cor(B(5)-.05,B(6)-.1,.11)
furt(B(6)+.1,B(8)-.1,.7,.18);whoosh(B(7)+.1,.35,.3);pop(B(7)+.3,620,.4)
tema(B(8),B(9)-.1,.2);pop(B(8)+1.4,520,.5);ding(B(8)+1.42,88,.12)
stab(B(9)+.1,.24);boom(B(9)+.1,.8);furt(B(9)+.2,B(10)-.1,.7)
furt(B(10)+.1,B(12)-.1,.75);lat(B(11)+.5,.45);lat(B(11)+1.2,.4)
pad([45,51],B(12)-.05,B(15)-B(12),.13,3);passos(B(12)+.1,B(13)+.85,.4);heart(B(12)+.8,.7);fogs(B(12),B(13),.08)
whoosh(B(13)+.7,.35,.6);boom(B(13)+.95,1.5);stab(B(13)+.97,.36);[ding(B(13)+1.0+i*.06,84+i*3,.08) for i in range(5)]
heart(B(14)+.1,.9);heart(B(14)+.8,.9);stab(B(14)+.7,.18)
pluck(69,B(15)+.1,.2,1);pluck(65,B(15)+.7,.2,1);cor(B(16)-.05,B(17)-.1,.12);tema(B(16),B(17)-.1,.18)
furt(B(17)+.1,B(18)-.1,.7);whoosh(B(18)+.5,.35,.5);boom(B(18)+.75,1.6);stab(B(18)+.77,.42);heart(B(18)+1.2,1)
[tick(B(19)+k*.15,.35,900) for k in range(int((B(20)-B(19))/.15))];pad([44,50],B(19)-.05,B(20)-B(19),.12,3)
tema(B(20),B(21)-.1,.2,.21);fogs(B(20),B(21),.1)
for k,o in enumerate((0,.5,.95)):boom(B(21)+o,1.1);ding(B(21)+o,72+k*4,.3);tick(B(21)+o,.6,1200)
toc(B(22)+.02,1);boom(B(22)+.02,.8);fogs(B(22)-.1,B(23),.16,.9)
tens(B(23)-.05,B(24)-.05,1.5,.11);passos(B(23),B(24)-.3,.4,.2);creak(B(24)-.3,.5,.4)
whoosh(B(24)+.7,.35,.6);boom(B(24)+1.0,1.7);stab(B(24)+1.02,.46);heart(B(24)+1.5,1)
pad([41,47],B(25)-.05,B(26)-B(25),.14,3);heart(B(25)+.1,1)
pad([57,60,64],B(26)-.05,B(28)-B(26),.13,3);boom(B(26)+.1,1);pluck(69,B(26)+.3,.2,1.5);pluck(72,B(27)+.2,.2,1.5)
pad([53,57,60],B(28)-.05,B(29)-B(28),.15,3)
for o,n in((0,69),(.6,67),(1.2,65),(1.8,64),(2.4,60)):pluck(n,B(28)+o,.24,1.8)
boom(B(29)+.02,1.5);whoosh(B(29)-.2,.3,.4);ding(B(29)+.05,81,.2)
cor(B(30)-.05,B(34)-.1,.15);tema(B(30),B(34)-.1,.27);boom(B(30),.8);boom(B(31),.8)
for k in range(4):ding(B(34)+.15+k*.38,72-k*3,.22);boom(B(34)+.15+k*.38,.6)
pad([45,52],B(34)-.05,B(36)-B(34),.13,3);stab(B(35)+.5,.26);boom(B(35)+.5,1.2)
heart(B(36)+.1,1);heart(B(36)+.75,1);heart(B(37)+.1,.9);pad([53,57,60],B(36)-.05,B(39)-B(36),.13,3)
for o,n in((0,72),(.5,69),(1.0,65)):pluck(n,B(37)+o,.2,1.6);pluck(n-5,B(38)+o,.2,1.6)
cor(B(39)-.05,B(47-1)-.1,.16);tema(B(39),B(43)-.1,.3,.36);fogs(B(39),B(41),.12);whoosh(B(40)+.4,.4,.4);boom(B(40)+.76,1.3)
tema(B(43),B(45)-.1,.26);ding(B(43)+.4,84,.18);boom(B(44)+.3,1);ding(B(44)+.9,88,.14)
[ding(B(45)+.3+i*.13,96-i*2,.07) for i in range(9)]
cor(B(46)-.1,DUR,.17);tema(B(46),DUR-.3,.32,.36);fogs(B(46)-.1,DUR-.3,.2,.8)
