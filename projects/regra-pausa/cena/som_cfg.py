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
def congela(t,g=1):put(x,sw(1400,60,.55),t,.3*g);boom(t+.02,1.1*g);[pluck(n,t+.05+k*.05,.12*g,1.8) for k,n in enumerate((96,91,88,84))]
def solta(t,g=1):put(x,sw(80,1500,.5),t-.3,.25*g);boom(t+.15,.9*g);[ding(t+.15+k*.06,n,.18*g) for k,n in enumerate((72,76,79,84))]
def gelo(a,b,g=.09):pad([57,64,71,76],a,b-a,g,3)
def rel(a,b,g=.45,st=.5):
    i=0
    while a+i*st<b:tick(a+i*st,g,2100 if i%2 else 1500);i+=1
congela(.02);gelo(.1,B(2)+.2);stab(B(2)+.25,.22);boom(B(2)+.2,.9);heart(B(2)+.7,.6)
leve(B(3)-.05,B(5)-.1,.9);pop(B(3)+.35,560,.4);furt(B(5)-.05,B(6)-.1,1);boom(B(5)+1.2,.8)
put(x,ns(.03,1)*np.exp(-T(.03)*160),B(6)+.17,.9);pop(B(6)+.18,900,.5);congela(B(7)-.05);gelo(B(7),B(8))
leve(B(8)-.05,B(10)-.1,1,.17);rel(B(8),B(12)-.1,.3);pop(B(9)+.1,300,.5);pop(B(9)+.5,240,.4)
solta(B(10));leve(B(11)-.05,B(12)-.1,1.1);ding(B(11),84,.25)
furt(B(12)-.05,B(13)+.15,.8);rel(B(12),B(13)+.2,.5,.3);boom(B(13)+.25,1.2);stab(B(13)+.27,.25)
horror(B(14)-.15,B(15)-.05);creak(B(14)+1.4,.6,.35);stab(B(14)+1.65,.25);boom(B(14)+1.6,1);heart(B(14)+2.1,.8)
horror(B(15)-.05,B(17)-.05);heart(B(15)+.2,.7);boom(B(16)-.02,1.1);passos(B(16)+.2,B(17)-.05,.35,.5)
tens(B(17)-.05,B(20)-.1,1.4,.11);[put(x,ns(.03,1)*np.exp(-T(.03)*160),B(17)+.1+k*.17,.5) for k in range(16)];put(x,sw(500,140,.5),B(18),.3)
for k in range(3):boom(B(20)-.05+k*.62,.9+.2*k);stab(B(20)-.03+k*.62,.1+.07*k)
tens(B(20)-.05,B(22)-.15,1.3,.12);passos(B(20),B(22)-.2,.31,.6);heart(B(21)+.6,.9)
pad([52,57,60],B(22)-.1,B(24)-B(22)+.1,.12,2);ding(B(23)+.05,72,.2);whoosh(B(22)+.15,.4,.3)
terno(B(24)-.1,B(33)-.4,.14)
whoosh(B(29)+.45,1.6,.25);[ding(B(29)+.5+k*.22,n,.09) for k,n in enumerate((79,81,84,86,88,91))];pop(B(30)+.6,700,.5);[ding(B(30)+.62+k*.06,n,.18) for k,n in enumerate((76,79,84))]
solta(B(33),1.1);leve(B(33)+.1,B(34)-.05,1.3,.14);terno(B(34)-.05,B(35)-.1,.13)
leve(B(35)-.05,B(35)+.75,.7);congela(B(35)+.75,.6);terno(B(35)+.8,B(37)-.1,.13);[ding(B(36)+k*.09,n,.16) for k,n in enumerate((72,76,79))]
leve(B(37)-.05,58.0,1.1);ding(B(37),79,.25);put(x,ns(.03,1)*np.exp(-T(.03)*160),57.75,.8);boom(57.78,1)
