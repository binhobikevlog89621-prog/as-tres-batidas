def bark(t,g=1,f=330):
    for o,k,ff in((0,1,f),(.17,.8,f*.93)):
        q=T(.15);fr=ff*(1+.5*np.exp(-q*30))*(1-1.6*q);p=np.cumsum(fr)/SR;s=sum(np.sin(6.2832*p*h)*a for h,a in((1,.6),(2,1),(3,.8),(4,.5),(5,.3),(7,.15)))
        put(x,(s*.5+ns(.15,3)*.35)*np.minimum(1,q*150)*np.exp(-q*17),t+o,.75*g*k)
def ganido(t,g=.3):put(x,sw(900,1500,.22)+.3*sw(1800,3000,.22),t,g)
def rosna(a,d,g=.4):q=T(d);put(x,(np.sign(np.sin(6.2832*48*q+2*np.sin(q*9)))*.4+ns(d,30)*.8)*(.6+.4*np.sin(6.2832*24*q))*np.minimum(1,q*5)*np.minimum(1,(d-q)*5),a,g)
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
bark(.0,1.2);boom(.03,.9);ch(0,B(2),.04);[bark(t,.5) for t in(1.0,2.1)];furt(.1,B(2)-.05,1);trov(1.7,.5)
stab(B(2)+1.05,.2);boom(B(2)+1.05,1.1);pad([45,51],B(2),2.9,.13,3);bark(B(2)+1.9,.16);heart(B(2)+1.7,.7)
furt(B(3)-.05,B(4)-.1,.8);pop(B(3)+1.95,420,.4);pop(B(3)+2.9,560,.5);boom(B(3)+2.9,.8)
horror(B(4)-.05,B(5)+.1);ch(B(4),B(7)-.1,.05);trov(B(4)+1.25,.5);bark(B(5)-.12,.9);boom(B(5),1);bark(B(6)+.5,.45);tens(B(5),B(7)-.1,.7,.2);ding(B(6)+.97,79,.25);pop(B(6)+.95,500,.4)
furt(B(7)-.05,B(10)-.1,1.1,.18);boom(B(7),.8);bark(B(7)+.9,.2);pop(B(9)+.35,420,.4)
heart(B(10)+.1,.9);heart(B(10)+.75,.9);pad([41,47],B(10)-.05,B(12)-B(10),.17,3);creak(B(11)+.2,1.2,.2);boom(B(11)+1.15,1.1);stab(B(11)+1.2,.18)
whoosh(B(12)-.2,.3,.45);boom(B(12)-.03,1.4);stab(B(12),.42);stab(B(12)+.35,.2);rosna(B(12)+.5,.9,.35)
horror(B(13)-.05,B(15)-.05);rosna(B(13)-.05,B(15)-B(13),.22);heart(B(13)+.7,1);heart(B(14)+.7,1)
tens(B(15)-.05,B(16)-.05,1.5,.11);[put(x,ns(.03,3)*np.exp(-T(.03)*90),B(15)+k*.14,.5) for k in range(6)];creak(B(15)+.9,.45,.3);trov(B(15)+1.1,.6);ch(B(15)+.95,B(17),.07)
whoosh(B(16)-.12,.4,.5);boom(B(16)+.3,1.2);bark(B(16)+.35,1.1,350);bark(B(16)+.85,.7,350);tens(B(16),B(17)-.05,1.3,.12)
rosna(B(17)-.05,.7,.4);whoosh(B(17)+.2,.6,.5);stab(B(17)+.4,.25);trov(B(17)+.45,.9);bark(B(17)+.9,.6)
pad([44,50,56],B(18)-.05,B(21)-B(18),.13,3);heart(B(18)+.3,.7);heart(B(18)+1.1,.8);boom(B(19)-.02,1);boom(B(20)+.42,1.4);stab(B(20)+.45,.36)
furt(B(21)-.05,41.2,1);ding(B(21),79,.25);bark(B(21)+.2,.25,380);boom(41.15,1)
