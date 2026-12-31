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

def toc(t,g=.8):
    for k in range(3):
        q=T(.12);put(x,(np.sin(6.2832*150*q)+.6*np.sin(6.2832*310*q)+ns(.12,3)*.4)*np.exp(-q*34),t+k*.26,g)
def risa(t,g=.2):
    for k in range(4):ding(t+k*.13,76-k*2,g)
boom(.02,1.2);stab(.03,.25);furt(.1,B(2)-.05,1);ding(.25,83,.2);risa(1.7,.16);ch(0,B(2),.03)
stab(B(2)+.95,.3);boom(B(2)+1.0,1.3);pad([45,51],B(2),2.5,.14,3);creak(B(2)+1.3,.8,.15)
furt(B(3)-.05,B(4)-.1,.85);pop(B(3)+1.9,420,.4);pop(B(3)+2.4,560,.4);boom(B(3)+1.9,.7)
furt(B(4)-.05,B(5)-.1,1.1,.18);whoosh(B(4)+1.1,.35,.35);pop(B(4)+1.35,600,.5)
stab(B(5)+.3,.35);boom(B(5)+.3,1.2);heart(B(5)+.8,1);horror(B(6)-.05,B(7)-.1);risa(B(6)+.3,.16);whoosh(B(6)+1.15,.4,.6);boom(B(6)+1.3,1.2)
for i,n in enumerate((7,8,9)):put(x,ns(.02,3)*np.exp(-T(.02)*120),B(n)+.1,.9);ding(B(n)+.12,69+i*3,.3);boom(B(n)+.12,.9+i*.2)
tens(B(7),B(10)-.05,1.1,.15)
boom(B(10)+.25,1.5);stab(B(10)+.28,.42);heart(B(10)+.8,1.1)
pad([41,47],B(11)-.05,B(13)-B(11),.17,3);toc(B(11)+.3,.9);heart(B(11)+1.15,.8);creak(B(12)-.1,.9,.35);horror(B(12),B(13)-.05)
whoosh(B(13)+.1,.4,.6);boom(B(13)+.35,1.4);pad([38,44],B(14)-.05,B(15)-B(14),.2,3);ch(B(14),B(16),.04);creak(B(14)+.8,.7,.15)
whoosh(B(15)-.05,1.1,.5);boom(B(15)+.5,1.5);stab(B(15)+.52,.38);heart(B(15)+1.0,1)
pad([44,50,56],B(16)-.05,B(17)-B(16),.15,3);risa(B(16)+.25,.22);boom(B(16)+.7,1.4);stab(B(16)+.72,.34)
furt(B(17)-.05,34.0,1);ding(B(17),79,.25);boom(34.3,1)
