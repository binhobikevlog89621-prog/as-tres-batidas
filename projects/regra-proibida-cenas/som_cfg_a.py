def tema(a,b,al=0,g=1):
    ch=[[57,60,64,69],[53,57,60,65],[60,64,67,72],[55,59,62,67]];st=.2143;i=0
    while a+i*st<b:
        t=a+i*st;q=ch[(i//8)%4];pluck(q[[0,2,3,2,1,2,3,1][i%8]]+12,t,.11*g)
        if i%4==0:
            z=T(.28);put(m,np.sin(6.2832*(50*z+4*(1-np.exp(-z*35))))*np.exp(-z*13),t,.5*g);pluck(q[0]-24,t,.3*g,.6)
        if i%4==2:put(m,ns(.06,2)*np.exp(-T(.06)*70),t,.06*g)
        i+=1
tema(0,B(10)-.1)
for a in(.1,.72):heart(a,.7)
whoosh(B(2)-.25);boom(B(2)-.08,.7)
for k in range(4):pop(B(3)+.25+k*.55,420+k*90,.22)
whoosh(B(4)-.2);ding(B(4)+.1,79,.2);whoosh(B(5)-.2);boom(B(5)-.05,.6)
for k in range(9):tick(B(5)+.1+k*.19)
for a in(1.55,2.1,2.7):pop(B(8)+a,560,.3)
for k in range(10):tick(B(10)+k*.2,.25)
pad([33,40,45],B(10)-.1,B(17)-B(10),.16,4)
for a in(1.1,1.35,1.6,2.0):knock(B(10)+a)
fire(B(11)-.1,B(15)-B(11),.2);whoosh(B(14)-.2);boom(B(14)-.08,.7)
for a in np.arange(B(15),B(17)-.2,.6):heart(a,.8)
whoosh(B(16)-.25);boom(B(16)-.1,.6);boom(B(17),1);whoosh(B(17)-.1,.6,.5)
fire(B(17),B(20)-B(17)-.2,.24)
i=0
while B(17)+i*.161<B(19)-.1:
    z=T(.2);put(m,np.sin(6.2832*(56*z+4*(1-np.exp(-z*35))))*np.exp(-z*17),B(17)+i*.161,.45);pluck([57,57,60,57,62,57,64,65][i%8],B(17)+i*.161,.12,.3);i+=1
for a in(.8,1.25):ding(B(19)+a,60,.5);ding(B(19)+a,67,.3)
pad([60,64,67,71],B(20)-.3,3.6,.05,2);pad([57,64,69,72],B(22)-.1,3.7,.06,2)
for k in range(8):pop(B(22)+.2+k*.09,900+k*60,.08)
for k,n in enumerate((72,76,79,84)):ding(B(23)+1.75+k*.08,n,.22)
pad([53,60,65,69],B(24)-.1,3.2,.07,2);tema(B(24),B(26)-.1,g=.7);tema(B(26),43.4)
for a in(.15,.4,1.2):knock(B(26)+a,.5)
