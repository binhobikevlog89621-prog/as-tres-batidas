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

def cava(t,g=.5):
    q=T(.22);put(x,ns(.22,2)*np.exp(-q*16)*np.minimum(1,q*90)+.5*np.sin(6.2832*1250*q)*np.exp(-q*50),t,g);put(x,ns(.35,12)*np.exp(-T(.35)*9),t+.33,g*.7)
def cavar(a,b,g=.5):
    t=a
    while t<b:cava(t,g);t+=.92
def grilo(a,b,g=.03):
    t=a
    while t<b:
        for k in range(3):q=T(.035);put(x,np.sin(6.2832*4300*q)*np.sin(np.pi*q/.035),t+k*.055,g)
        t+=.75
boom(.02,1.2);cavar(.05,B(2)-.3,.5);stab(.05,.2);grilo(0,B(2),.03);furt(.1,B(2)-.05,.9);ding(.2,83,.14)
furt(B(2)-.05,B(3)-.1,.8);cavar(B(2)+.2,B(3)-.3,.14);stab(B(2)+.6,.25);boom(B(2)+.6,1)
furt(B(3)-.05,B(4)-.1,.8);pop(B(3)+2.0,440,.45);boom(B(3)+2.0,1)
grilo(B(4)-.05,B(8),.03);tick(B(4)+.1,.6,1700);heart(B(4)+.4,.8);heart(B(4)+1.1,.8);pad([45,51],B(4)-.05,B(6)-B(4),.14,3);cavar(B(4)+.3,B(6)-.3,.22)
whoosh(B(5)-.05,.5,.35);boom(B(5)+.3,1.3);stab(B(5)+.32,.28)
cavar(B(6)-.02,B(7)-.2,.6);pad([41,47],B(6)-.05,B(8)-B(6),.17,3);heart(B(7)+.5,.9)
horror(B(8)+.3,B(9)-.02);heart(B(8)+.1,1);heart(B(8)+.7,1.1);creak(B(8)+.9,.9,.16)
whoosh(B(9)-.2,.3,.6);boom(B(9),1.6);stab(B(9)+.02,.46)
tens(B(10)-.05,B(11)-.1,1.4,.13);boom(B(10),1);heart(B(10)+.6,1)
put(x,ns(.03,3)*np.exp(-T(.03)*110),B(11)+.74,1);boom(B(11)+.76,1.2);ding(B(11)+.78,69,.2);pad([44,50],B(11)-.05,B(12)-B(11),.15,3)
whoosh(B(12)+.4,.5,.4);boom(B(12)+.95,1.6);stab(B(12)+.97,.44);horror(B(12)+1.05,B(13)-.05)
pad([38,44],B(13)-.05,B(14)-B(13),.2,3);boom(B(13),1.3);heart(B(13)+.6,1)
stab(B(14)+.02,.4);boom(B(14)+.02,1.4);tens(B(14)+.1,B(17)-.1,1.5,.12)
pad([57,60,64],B(15)-.05,B(16)-B(15),.1,3);horror(B(16)-.05,B(17)-.1);boom(B(16),1.1);creak(B(16)+.4,.8,.2)
heart(B(17)+.1,1.1);heart(B(17)+.65,1.1);pad([41,47],B(17)-.05,B(18)-B(17),.16,3)
whoosh(B(18)+.0,.4,.5);boom(B(18)+.38,1.7);stab(B(18)+.4,.46);horror(B(18)+.5,B(19)-.05)
D=B(19);furt(D-.05,D+2.4,1);ding(D,79,.25);boom(D+2.55,1)
