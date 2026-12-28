def bolhas(t,n=5,g=.09):
    for k in range(n):pop(t+k*.07,500+(k*173)%700,g)
AL=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[55,59,62,67]]
def tema(a,b,ch=AL,st=.2,g=1,o=12):
    i=0
    while a+i*st<b:
        t=a+i*st;q=ch[(i//8)%len(ch)];pluck(q[[0,2,1,2,0,2,1,3][i%8]]+o,t,.12*g,.5)
        if i%4==0:pluck(q[0]-12,t,.32*g,.5)
        if i%4==2:put(m,ns(.05,2)*np.exp(-T(.05)*80),t,.06*g);pluck(q[1],t,.09*g,.3)
        i+=1
def tri(a,b,g=1):
    t=a;i=0
    while t<b:
        q=[[57,64,69,72],[53,60,65,69],[55,62,67,71]][i%3];pad([q[0]-12,q[1]-12,q[2]],t,min(3,b-t+.4),.06*g,2)
        for k in range(6):pluck(q[[3,2,1,3,2,0][k]]+12,t+k*.43,.09*g,1.5)
        t+=2.6;i+=1
tema(0,B(3)-.05);put(x,sw(200,1400,.5),B(2)-.15,.25)
for k,n in enumerate((76,79,83,88)):ding(B(2)+.38+k*.05,n,.2)
tri(B(3)-.05,B(4)-.05);tema(B(4)-.05,B(6)-.05);bolhas(B(5),6)
tri(B(6)-.05,B(9));boom(B(6)+.5,.3)
for k in range(12):put(x,sw(900-k*45,700-k*45,.09),B(7)+.1+k*.09,.14)
put(x,sw(700,150,1.0),B(8)+.0,.2);pop(B(9)+.5,300,.6);boom(B(9)+.55,.35)
for k in range(3):pop(B(9)+.95+k*.25,240-k*20,.3-k*.08)
pad([60,64,67,72],B(11)-.1,B(13)-B(11),.07,2)
for k in range(16):pluck(60+[0,4,7,12,16,19,24,28][k%8]+(k//8)*2,B(11)+.8+k*.14,.1,.5)
for k in range(8):put(x,sw(300+k*20,360+k*24,.06),B(12)+.6+k*.09,.12)
pop(B(13)-.02,420,.6)
for k,n in enumerate((72,76,79,84,88)):ding(B(13)+k*.05,n,.22)
tema(B(13)+.2,B(19)-.05,g=1.1);boom(B(16),.4);pop(B(16),300,.4)
for k in range(3):whoosh(B(17)+k*1.0,.35,.2);ding(B(17)+k*1.0,79+k*3,.16)
zb=[a for a in np.arange(B(19)+.2,B(21),.34)]
for k,a in enumerate(zb):q=T(.3);put(x,np.sign(S(55+(k%2)*4,q))*.25*np.exp(-q*6)+S(55+(k%2)*4,q)*.6*np.exp(-q*5),a,.4+k*.05)
boom(B(20)+.05,.8);stab(B(20)+.1,.18);boom(B(21),.7);whoosh(B(21),.6,.6);tema(B(22)-.05,37.7)
