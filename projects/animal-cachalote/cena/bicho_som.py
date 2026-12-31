def bolhas(t,n=6,g=.08):
    for k in range(n):pop(t+k*.08,420+(k*173)%700,g)
def alegre(a,b,g=1,st=.2):
    C=[[60,64,67,72],[65,69,72,77],[57,60,64,69],[55,59,62,67]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4];pluck(q[[0,2,1,2,0,2,1,3][i%8]]+12,t,.12*g,.5)
        if i%4==0:pluck(q[0]-12,t,.32*g,.5)
        if i%4==2:put(m,ns(.05,2)*np.exp(-T(.05)*80),t,.06*g);pluck(q[1],t,.09*g,.3)
        i+=1

def sino(t,L=(72,76,79,84),g=.16):
    for i,n in enumerate(L):ding(t+i*.06,n,g)
def boing(t,g=.35):q=T(.35);put(x,np.sin(6.2832*np.cumsum(180+260*np.sin(np.pi*q/.35)+30*np.sin(q*90))/SR)*np.exp(-q*5),t,g)
def tum(t,g=.6):boom(t,g)
def curioso(a,b,g=1,st=.24):
    C=[[57,60,64],[56,60,63],[55,59,62],[56,59,64]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4]
        if i%2==0:pluck(q[(i//2)%3]+12,t,.13*g,.35)
        if i%4==0:pluck(q[0]-12,t,.28*g,.5)
        i+=1
def magico(a,b,g=1):
    t=a;i=0;C=[[60,64,67,71],[57,60,64,69],[53,57,60,64],[55,59,62,67]]
    while t<b:
        d=min(2.6,b-t+.3);pad(C[i%4],t,d,.075*g,2)
        for j in range(4):
            if t+j*.55<b:pluck(C[i%4][j]+12,t+j*.55,.1*g,1.2)
        t+=2.3;i+=1
def errado(t,g=.3):
    for o,f in((0,196),(.18,147)):q=T(.2);put(x,np.sign(S(f,q))*.4*np.exp(-q*6),t+o,g)
