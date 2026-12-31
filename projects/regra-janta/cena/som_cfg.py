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

def risos(a,b,g=.09):
    t=a;k=0
    while t<b:
        for j,(f,d) in enumerate(((210,.0),(330,.07),(420,.03))):
            q=T(.13);v=np.sign(np.sin(6.2832*f*(1-.25*q/.13)*q))*.3+np.sin(6.2832*f*2.5*q)*.4+ns(.13,5)*.3
            put(x,v*np.sin(np.pi*q/.13),t+d+((k*7+j*3)%5)*.012,g)
        t+=.21;k+=1
def talher(a,b,g=.09):
    t=a;k=0
    while t<b:ding(t,[93,96,91,98][k%4],g);t+=.37+(k*5%3)*.13;k+=1
def sino(t,g=.22):ding(t,57,g);ding(t,69,g*.5)
boom(.02,1.2);stab(.04,.22);talher(.2,B(2)-.2,.08);risos(1.5,2.6,.05);furt(.1,B(2)-.05,1);sino(.05,.25)
stab(B(2)+.5,.25);boom(B(2)+.5,1);furt(B(2)-.05,B(3)-.1,.8)
furt(B(3)-.05,B(4)-.15,.75);pop(B(3)+2.3,460,.45);boom(B(3)+2.3,.9)
for k,o in enumerate((.02,.76,1.46)):pop(B(4)-.1+o,420+k*120,.5);boom(B(4)-.1+o,.7);ding(B(4)-.05+o,72+k*4,.2)
risos(B(5)-.05,B(6)-.15,.13);talher(B(5),B(6)-.2,.08);boom(B(5)+.6,.9)
pad([45,51],B(6)-.1,B(8)-B(6),.15,3);[creak(B(6)+.1+k*.62,.35,.14) for k in range(2)];heart(B(6)+.8,.8)
creak(B(7)+.2,.95,.55);stab(B(7)+.25,.3);boom(B(7)+.28,1.2)
talher(B(8)-.05,B(8)+.7,.08);whoosh(B(8)+.75,.35,.6);boom(B(8)+.95,1.6);stab(B(8)+.97,.45);horror(B(8)+1.0,B(9)-.05)
pad([41,47],B(9)-.05,B(10)-B(9),.18,3);heart(B(9)+.1,1);heart(B(9)+.7,1)
pop(B(10)+.02,400,.4);pad([44,50],B(10),B(11)-B(10),.12,3)
stab(B(11),.32);boom(B(11)+.3,1.3)
tens(B(12)-.05,B(12)+.95,1,.13);boom(B(12)+.95,1.5);horror(B(12)+1.0,B(13)-.05);whoosh(B(12)+.8,.3,.4)
tens(B(13)-.05,B(14)-.1,1.6,.11);[tick(B(13)+k*.12,.3,900) for k in range(9)]
boom(B(14)+.1,1.6);stab(B(14)+.12,.44);heart(B(14)+.6,1)
pad([44,50,56],B(15)-.1,B(16)-B(15)+.1,.15,3);sino(B(15)+.2,.18);heart(B(15)+.9,.9)
whoosh(B(16)+.15,.5,.5);boom(B(16)+.5,1.6);stab(B(16)+.52,.42);sino(B(16)+.6,.25)
pad([57,60,64],B(17)-.1,B(18)-B(17)+.1,.13,3);pad([53,57,60],B(18)-.05,B(19)-B(18),.13,3)
for o,n in((0,69),(.4,72),(.8,76),(1.25,74),(1.7,72),(2.1,69),(2.6,65),(3.0,67)):pluck(n,B(17)+o,.3,1.3)
furt(B(19)-.05,38.3,1);ding(B(19),79,.25);boom(38.75,1)
