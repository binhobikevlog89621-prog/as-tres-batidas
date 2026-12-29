def leve(a,b,g=1,st=.2,C=((60,64,67,72),(57,60,64,69),(65,69,72,77),(55,59,62,67))):
    i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4];pluck(q[[0,2,1,2,0,2,1,3][i%8]]+12,t,.12*g,.45)
        if i%4==0:pluck(q[0]-12,t,.3*g,.5)
        if i%4==2:put(m,ns(.05,2)*np.exp(-T(.05)*80),t,.06*g)
        i+=1
def furt(a,b,g=1,st=.22):
    C=[[57,60,64],[56,59,64],[55,58,63],[56,59,62]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4]
        if i%2==0:pluck(q[(i//2)%3],t,.17*g,.25)
        if i%4==0:pluck(q[0]-12,t,.34*g,.35)
        if i%4==3:tick(t,.12*g,1800)
        i+=1
def tens(a,b,g=1,st=.15):
    n=[45,45,48,45,51,50,48,47];i=0
    while a+i*st<b:
        t=a+i*st;pluck(n[(i//2)%8],t,.24*g,.22)
        if i%4==0:z=T(.25);put(m,np.sin(6.2832*(50*z+4*(1-np.exp(-z*35))))*np.exp(-z*12),t,.5*g)
        i+=1
def terno(a,b,g=.11):
    t=a;i=0;A=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]];M=[[76,72,69],[72,69,65],[79,76,72],[74,71,67]]
    while t<b:
        d=min(4.0,b-t+.5);pad(A[i%4],t,d,g,3)
        for j,n in enumerate(M[i%4]):
            if t+j*1.1+.1<b:pluck(n,t+j*1.1+.1,.15,2.2)
        t+=3.6;i+=1
def chu(a,b,g=.05):put(x,ns(b-a,3)*np.minimum(1,np.minimum(T(b-a)*5,(b-a-T(b-a))*4)),a,g)
def trov(t,g=1):put(x,ns(.12,1)*np.exp(-T(.12)*22),t,.7*g);z=T(1.3);put(m,np.convolve(ns(1.3,2),np.ones(220)/220,'same')[:len(z)]*np.exp(-z*2.8),t+.02,2.6*g);boom(t,1.1*g)
def ploc(t,g=.6):put(x,sw(1500,420,.09),t,g);put(x,sw(500,1300,.07),t+.09,g*.6)
def passos(a,b,st=.22,g=.3):
    i=0
    while a+i*st<b:put(x,sw(190,90,.06),a+i*st,g);i+=1
