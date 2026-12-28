def vento(t,d,g=.16):
    q=T(d);n_=ns(d,45);put(x,n_*(.6+.4*np.sin(q*1.3+1))*np.minimum(1,q*2)*np.minimum(1,(d-q)*2),t,g)
def tema(a,b,ch,st=.2,g=1,o=12):
    i=0
    while a+i*st<b:
        t=a+i*st;q=ch[(i//8)%len(ch)];pluck(q[[0,2,1,2,0,2,1,3][i%8]]+o,t,.12*g,.5)
        if i%4==0:pluck(q[0]-12,t,.32*g,.5)
        if i%4==2:put(m,ns(.05,2)*np.exp(-T(.05)*80),t,.06*g);pluck(q[1],t,.09*g,.3)
        i+=1
AL=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[55,59,62,67]]
FR=[[57,64,69,72],[53,60,65,69],[55,62,67,71],[52,59,64,68]]
def frio(a,b,g=1):
    t=a;i=0
    while t<b:
        q=FR[i%4];pad([q[0]-12,q[1]-12,q[2]],t,min(3,b-t+.5),.07*g,3)
        for k in range(6):pluck(q[[3,2,1,3,2,0][k]]+12,t+k*.43,.09*g,1.6)
        t+=2.6;i+=1
frio(0,B(3)-.1);vento(0,3,.2);heart(.1,.9);boom(.75,.7);ding(B(2)+.1,86,.2)
tema(B(3)-.1,B(8)-.05,AL)
def asas(t,d):
    for k in range(int(d/.12)):put(x,ns(.07,16)*np.sin(np.pi*T(.07)/.07),t+k*.12,.3)
asas(B(3)-.1,2.4);pop(B(3)+.45,700,.3);pop(B(6)+.4,420,.3)
boom(B(7)-.05,.35);asas(B(7),.9)
frio(B(8)-.05,B(10)-.1);vento(B(8),B(10)-B(8),.25)
for k in range(22):tick(B(8)+.15+k*.07,.1,2600+k*130)
for k in range(4):q=T(.4);put(x,ns(.4,8)*np.sin(np.pi*q/.4)**2,B(9)+k*.42,.2*(1-k*.22))
for a in(0,.36,.74):heart(B(10)+a,1)
boom(B(10)+1.0,.9);q=T(.55);put(x,S(880,q)*np.minimum(1,(q[-1]-q)*8),B(10)+1.03,.09)
frio(B(11),B(16)-.05);vento(B(11),B(16)-B(11),.14)
for a in(.75,1.25,1.75,2.25):
    q=T(.09);put(x,(S(1900,q)+.6*S(2870,q))*np.exp(-q*70),B(13)+a,.5)
for k,n in enumerate((79,83,86,91)):ding(B(15)+.45+k*.07,n,.14)
tema(B(16)-.05,B(18)-.05,AL)
for k in range(26):pop(B(16)+k*.075,700+(k*137)%600,.1)
for k in range(9):q=T(.12);put(x,(S(2400+k*90,q)+S(3700,q))*np.exp(-q*40),B(17)+.1+k*.21,.14)
frio(B(18)-.05,B(19)+.2,.9);vento(B(18),2.8,.16)
for k in range(7):tick(B(18)+k*.4,.35,1500);ding(B(18)+k*.4,72+k*2,.08)
pad([60,64,67,72],B(19)-.1,2.7,.07,2)
for k in range(12):pop(B(19)+1.05+k*.1,900+(k*211)%700,.12)
for a in(2.4,3.0,3.45):heart(B(19)+a,.6)
put(x,sw(90,500,1.3,2),B(19)+2.4,.16)
boom(B(20)-.02,1);heart(B(20),1.2);heart(B(20)+.45,1)
for k,n in enumerate((72,76,79,84,88)):ding(B(20)+.02+k*.05,n,.24)
tema(B(20)+.3,39.6,AL,.2,1.1)
pop(B(21),520,.3);pop(B(22),420,.22)
asas(B(23),1.5);put(x,sw(500,1700,.5),B(23)+.95,.22);pop(B(24)-.02,300,.4)
