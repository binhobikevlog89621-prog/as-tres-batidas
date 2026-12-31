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

def motor(a,b,g=.16):
    q=T(b-a);f=62+6*np.sin(q*2.3);p=np.cumsum(f)/SR;put(x,(np.sin(6.2832*p)+.5*np.sin(12.566*p)+.25*np.sign(np.sin(6.2832*p))+ns(b-a,40)*.5)*np.minimum(1,np.minimum(q*6,(b-a-q)*6)),a,g)
def pneu(t,d=.8,g=.4):
    q=T(d);p=np.cumsum(980+140*np.sin(q*31)-260*q)/SR;put(x,(np.sign(np.sin(6.2832*p))*.35+np.sin(6.2832*p*1.51)*.4+ns(d,3)*.5)*np.minimum(1,q*40)*(1-q/d)**.6,t,g)
boom(.02,1.2);stab(.04,.24);motor(0,B(10),.13);furt(.1,B(2)-.05,1);ding(.3,83,.16)
for k in range(3):whoosh(B(2)+.35+k*.74,.4,.55);boom(B(2)+k*.74+.02,.8);pop(B(2)+k*.74+.05,420+k*90,.5)
furt(B(3)-.05,B(4)-.1,.85);boom(B(3)+2.2,.9);pop(B(3)+2.2,460,.4)
tens(B(4)-.05,B(6)-.1,1,.17);stab(B(4)+.2,.2);boom(B(5),.9)
heart(B(6)+.05,1);pad([41,47],B(6)-.05,1.1,.18,3);whoosh(B(7)-.25,.35,.6);boom(B(7),1.6);stab(B(7)+.02,.45);stab(B(7)+.4,.2);horror(B(7)+.5,B(8));heart(B(7)+1.3,1)
horror(B(8)-.05,B(9)-.1);tens(B(9)-.1,B(10)-.02,1.5,.11);stab(B(9),.25)
pneu(B(10)-.08,1.05,.42);boom(B(10)+.85,1.3)
whoosh(B(11)-.05,.9,.4);boom(B(11)+.7,1.6);stab(B(11)+.75,.42);creak(B(11)+1.2,1,.28);pad([38,44],B(11),B(12)-B(11),.17,3)
heart(B(12)+.2,.8);heart(B(12)+1.1,.8);pad([44,50],B(12)-.05,B(13)-B(12),.13,3);stab(B(12)+.6,.16)
for k in range(5):ding(B(13)+.1+k*.36,88-k%3*4,.08)
pad([57,60,64],B(13)-.05,B(15)-B(13),.12,3)
for i,(o,n) in enumerate(((0,69),(.45,72),(.9,76),(1.4,74),(1.9,72),(2.5,69),(3.1,65),(3.7,67),(4.3,69))):pluck(n,B(14)+o,.3,1.3)
pad([53,57,60],B(15)-.05,B(16)-B(15),.13,3);pad([57,60,64],B(16)-.05,B(17)-B(16),.14,3);boom(B(16)+1.5,.8);ding(B(16)+1.5,81,.25)
furt(B(17)-.05,35.1,1);ding(B(17),79,.25);boom(35.4,1)
