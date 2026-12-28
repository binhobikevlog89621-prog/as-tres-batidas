def agua(t,d,g=.2):q=T(d);e=np.minimum(1,q*3)*np.minimum(1,(d-q)*3);put(x,(ns(d,5)*.35+ns(d,40)*.65)*e,t,g)
def tenso(a,b,ch,st=.22,g=1):
    i=0
    while a+i*st<b:
        t=a+i*st;q=ch[(i//8)%len(ch)];pluck(q[[0,1,2,1][i%4]],t,.13*g,.4)
        if i%4==0:z=T(.25);put(m,np.sin(6.2832*(48*z+4*(1-np.exp(-z*35))))*np.exp(-z*14),t,.55*g)
        if i%8==0:pad([q[0]-12,q[0]-5],t,st*8.4,.07*g,3)
        i+=1
C=[[57,60,64],[53,57,60],[55,59,62],[52,56,59]]
agua(0,B(2)-.05,.32);tenso(0,B(9)-.1,C);boom(.02,.6);[heart(a,.7) for a in(.3,1.0,1.7,2.4)]
whoosh(B(2)-.25);ding(B(2)+.1,81,.15)
for k in range(5):tick(B(3)+1.7+k*.3,.2,300)
for k in range(9):tick(B(7)+k*.14,.35,180)
agua(B(7)+1.2,B(9)-B(7)-1.2,.32);boom(B(7)+1.35,.7)
heart(B(8)+.1,.8);heart(B(8)+.7,.8)
whoosh(B(9)-.1,.95,.8);agua(B(9),1.0,.3);boom(B(10)-.1,1);q=T(1.3);put(x,ns(1.3,9)*np.exp(-q*3.2),B(10)-.1,.55);agua(B(10),B(12)-B(10),.17)
tenso(B(11),B(14)-.1,C,.2)
pop(B(11)+.1,500,.25);pop(B(11)+.95,600,.25)
q=T(B(14)-B(12));put(x,ns(len(q)/SR,30)*(.5+.5*np.sign(np.sin(6.2832*11*q)))*np.minimum(1,q*3)*np.minimum(1,(q[-1]-q)*3),B(12),.3)
pop(B(12)+2.0,500,.3);boom(B(13),.7)
t0=B(14)
while t0<B(15)-.3:pad([45,52,57,60],t0,2.9,.06,2);t0+=2.6
for i in range(16):put(x,sw(3900+rg.random()*300,4100,.05),B(14)+.1+i*.17,.05)
whoosh(B(14)+.3,1.0,.25)
tenso(B(15),B(16)-.1,C,.24,.9)
for k in range(5):pop(B(15)+k*.47,330+k*50,.22)
stab(B(15)+2.45,.17);boom(B(15)+2.4,.5)
F_=[[60,64,67],[65,69,72],[57,60,64],[55,59,62]]
def alegre(a,b,g=1):
    i=0
    while a+i*.2<b:
        t=a+i*.2;q=F_[(i//8)%4];pluck(q[[0,1,2,1][i%4]]+12,t,.12*g)
        if i%4==0:pluck(q[0]-12,t,.3*g,.6)
        if i%8==0:pad([q[0],q[1],q[2]],t,1.7,.035*g,2)
        i+=1
alegre(B(16)-.05,B(22)-.1);ding(B(16)+.1,79,.2);boom(B(18)-.05,.4)
for k,n in enumerate((72,76,79,84)):ding(B(19)+k*.07,n,.2)
pop(B(20)+.1,560,.25);pop(B(21),660,.25)
agua(B(22)-.1,2.5,.28);tenso(B(22),44.2,C)
