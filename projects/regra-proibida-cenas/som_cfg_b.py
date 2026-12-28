def tema(a,b,g=1,ch=[[62,65,69,74],[58,62,65,70],[65,69,72,77],[60,64,67,72]],st=.2):
    i=0
    while a+i*st<b:
        t=a+i*st;q=ch[(i//8)%4];pluck(q[[0,3,1,2,3,1,2,1][i%8]]+12,t,.11*g)
        if i%4==0:pluck(q[0]-24,t,.32*g,.6)
        if i%8==4:put(m,ns(.06,2)*np.exp(-T(.06)*70),t,.07*g)
        i+=1
def sumiu(t,g=.2):
    for k in range(14):pop(t+k*.055,1500-k*70,g*.5)
    put(x,sw(900,180,.9),t,g)
tema(0,B(8)-.1);whoosh(1.2);sumiu(1.4,.28);boom(1.5,.5)
for i in range(4):sumiu(B(2)+.95+i*.42,.12)
sumiu(B(3)+.6,.22)
for i in range(3):pop(B(4)+.2+i*.22,420+i*110,.25)
heart(B(5)+.1,.6)
q=T(.7);put(x,sum(S(f,q)*np.exp(-q*(9+i*3)) for i,f in enumerate((2100,3170,4300,5450)))*.3+ns(.7,3)*np.exp(-q*22),B(6)-.1,.4)
boom(B(7)+.42,.7);q=T(.5);put(x,np.sign(S(160,q))*.25*np.exp(-q*6),B(7)+.42,.5)
pad([38,45,50],B(8)-.1,B(10)-B(8),.14,4);sumiu(B(8)+.8,.3);boom(B(8)+.9,.6)
def triste(a,b,g=1):
    t=a;i=0
    while t<b:
        c_=[[50,57,62,65],[46,53,58,62],[53,60,65,69],[48,55,60,64]][i%4];pad(c_,t,min(3.4,b-t+.4),.055*g,2)
        for k in range(6):pluck(c_[[0,2,3,2,1,2][k]]+12,t+k*.5,.1*g,1.4)
        t+=3;i+=1
triste(B(10),B(12)-.1)
ding(B(10)+2,79,.25);pop(B(11),500,.2)
q=T(1.2);put(x,np.sin(6.2832*np.cumsum(330*2**(-q*.5))/SR)*.3*np.exp(-q*1.5),B(12),.3)
triste(B(14)-.1,B(16)-.1,1.1)
creak(B(16)-.1,.6,.14)
for k,n in enumerate((74,77,81,86)):ding(B(16)+.05+k*.09,n,.2)
CL=[[65,69,72,77],[60,64,67,72],[62,65,69,74],[58,62,65,70]]
pad([53,60,65,69],B(16)-.1,B(18)-B(16)+.2,.07,2);tema(B(18)-.05,B(20)-.15,1.1,CL)
for i in range(3):pop(B(18)+i*.2,600+i*120,.18)
pad([50,57,62],B(20)-.1,3.2,.09,3);heart(B(21)+.2,.5);heart(B(21)+1.2,.6)
boom(B(22)-.05,1);stab(B(22)+.42,.2)
for a in np.arange(B(22)+.3,40,.7):heart(a,.6)
horror(B(22),40)
