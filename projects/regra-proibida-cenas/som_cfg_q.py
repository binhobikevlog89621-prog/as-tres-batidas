def prt(t,g=.3):q=T(.5);put(x,(S(1870,q)+.7*S(2960,q)+.4*S(4210,q))*np.exp(-q*14),t,g)
def triste(a,b,g=.13):
    t=a;i=0
    while t<b:
        ac=((57,60,64),(53,57,60),(55,59,62),(52,56,59))[i%4];d=min(3.2,b-t+.4);pad(ac,t,d,.08,2)
        for k,nn in enumerate((ac[0]+12,ac[2]+12,ac[1]+24,ac[2]+12)):
            if t+k*.7<b:pluck(nn,t+k*.7,g,1.5)
        t+=2.8;i+=1
def feliz(a,b,st=.22,g=.12):
    i=0;ac=((60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79))
    while a+i*st<b:pluck(ac[(i//8)%4][i%4]+(12 if i%8>3 else 0),a+i*st,g,.7);i+=1
    pad([60,64,67],a,min(6,b-a),.06,2)
prt(.42,.4);whoosh(.1,.3,.3);triste(0,B(7)-.1);boom(B(2)-.1,.6);stab(B(2)-.1,.14)
for k in range(3):prt(B(3)+.1+k*.3,.25)
ding(B(3)+2,76,.25);prt(B(4)+.1,.12)
heart(B(6)+.4,.6);heart(B(6)+1.1,.6)
horror(B(7)-.05,B(18)-.2);boom(B(8)-.08,.8)
for k in range(4):whoosh(B(8)+k*.21,.2,.2)
for a in np.arange(B(9),B(13),.75):heart(a,.65)
for k in range(5):tick(B(11)+.1+k*.17,.4,170)
stab(B(12)+.3,.3);boom(B(12)+.3,1);whoosh(B(13)-.2);boom(B(13),.5)
stab(B(14)+.8,.2);whoosh(B(14)+.1,.7,.4);whoosh(B(15)+.6,.5,.5);boom(B(15)+1.0,.7)
pop(B(16),600,.2);ding(B(17),84,.3);prt(B(17)+.05,.2)
triste(B(18)-.1,B(21)-.15);ding(B(19)+.1,91,.25)
q=T(.5);put(x,ns(.5,20)*(q/.5)**2,B(21)-.5,.4);boom(B(21)-.03,.8)
for k,nn in enumerate((72,76,79,84,88,91)):ding(B(21)+k*.07,nn,.17);ding(B(22)-.05+k*.07,nn,.17)
feliz(B(22)-.1,B(26)-.1);prt(B(22)+.9,.3);boom(B(25)-.05,.6);ding(B(25),88,.25)
triste(B(26)-.1,DUR-.2);boom(B(26)+.1,.6);prt(B(26)+.2,.25)
