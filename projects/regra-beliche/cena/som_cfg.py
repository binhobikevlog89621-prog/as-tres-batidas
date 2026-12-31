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

def ronco(t,g=.4):
    for o,d,f in((0,.75,70),(.95,.6,115)):
        q=T(d);p=np.cumsum(f+8*np.sin(q*7))/SR;put(x,((np.sin(6.2832*p)>.6)*.7+ns(d,9)*.9)*(.55+.45*np.sign(np.sin(6.2832*24*q)))*np.sin(np.pi*q/d),t+o,g*(1 if o==0 else .5))
def nheec(t,d=.9,g=.4):creak(t,d,g)
def fant(a,b,g=.05):put(x,(ns(b-a,14)*.8+np.sin(6.2832*(620+14*np.sin(T(b-a)*9))*T(b-a))*.12)*np.sin(np.pi*T(b-a)/(b-a)),a,g*3)
boom(.02,1.1);ronco(.05,.5);ronco(1.75,.45);furt(.1,B(2)-.05,1);ding(.2,83,.16)
stab(B(2)+.9,.25);boom(B(2)+.95,1.1);furt(B(2)-.05,B(3)-.1,.7);ronco(B(3)-.9,.25)
furt(B(3)-.05,B(4)-.15,.8);pop(B(3)+2.0,420,.4);pop(B(3)+2.7,560,.5);boom(B(3)+2.7,.9)
pad([41,47],B(4)-.1,B(6)-B(4)+.1,.17,3);fant(B(4)-.1,B(6)-.05,.05);heart(B(5)+.1,.9)
stab(B(6)+.05,.4);boom(B(6)+.05,1.4);nheec(B(7)+.02,1,.45);boom(B(7)+.1,.8)
horror(B(8)-.05,B(9)-.05);nheec(B(8)+.2,1.2,.18);stab(B(8)+.7,.32);boom(B(8)+.7,1.2);heart(B(8)+1.2,1)
pad([38,44],B(9)-.1,B(11)-B(9)+.1,.19,3);fant(B(9)-.1,B(11)-.1,.06);heart(B(10)-.1,1);heart(B(10)+.55,1)
heart(B(11)+.3,1);heart(B(11)+1.0,1);heart(B(11)+1.6,1);whoosh(B(12)+.2,.9,.3);nheec(B(12)+.5,.6,.25)
tens(B(13)-.05,B(15)-.1,1.5,.12);whoosh(B(13)-.1,.3,.5);[tick(B(13)+k*.13,.3,900) for k in range(11)];creak(B(14)-.1,.4,.25)
furt(B(15)-.05,B(17)-.1,.6);pop(B(16)+.05,520,.4);boom(B(17)+.5,1.5);stab(B(17)+.55,.42);horror(B(17)+.6,B(18))
tens(B(18)-.05,B(19)-.05,1.4,.12);[tick(B(18)+k*.13,.3,900) for k in range(8)]
pad([44,50],B(19)-.05,B(20)-B(19),.15,3);heart(B(19)+.4,.9)
whoosh(B(20)+.1,.5,.45);boom(B(20)+.58,1.6);stab(B(20)+.6,.44);horror(B(20)+.7,B(21)-.05)
furt(B(21)-.05,36.3,1);ding(B(21),79,.25);fant(B(21)+1.0,36.9,.05);boom(36.65,1)
