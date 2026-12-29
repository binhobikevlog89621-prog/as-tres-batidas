META=json.load(open(f'{K}/meta.json'))
def leve(a,b,g=1,st=.2):
    C=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[55,59,62,67]];i=0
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
def piu(t,g=.1,f=2600):put(x,sw(f,f*1.5,.07),t,g);put(x,sw(f*1.4,f*.9,.06),t+.08,g*.8)
def asas(t,d,g=.16):
    k=0
    while k*.075<d:put(x,ns(.05,10)*np.sin(np.pi*T(.05)/.05),t+k*.075,g);k+=1
def crack(t,g=.5):
    for k in range(5):put(x,ns(.04,1)*np.exp(-T(.04)*120),t+k*.03,g*(1-k*.15))

def tensa(a,b,g=1,st=.16):
    zz=[45,48,52,51];i=0
    while a+i*st<b:
        t=a+i*st;pluck(zz[(i//2)%4],t,.24*g,.25)
        if i%4==0:z=T(.3);put(m,np.sin(6.2832*(48*z+4*(1-np.exp(-z*35))))*np.exp(-z*11),t,.5*g)
        if i%4==2:tick(t,.08*g,2200)
        i+=1
def doce(a,b,g=1,st=.3):
    C=[[60,64,67,71],[57,60,64,67],[62,65,69,72],[55,59,62,67]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//6)%4];pluck(q[[0,2,3,1,2,3][i%6]]+12,t,.13*g,.9)
        if i%6==0:pad([q[0]-12,q[1],q[2]],t,min(st*6+.4,b-t+.4),.05*g,2)
        i+=1
def calma(a,b,g=1):
    C=[[57,60,64],[53,57,60],[55,59,62],[52,57,60]];t=a;i=0
    while t<b:
        d=min(2.6,b-t+.5);pad(C[i%4],t,d,.075*g,2);pluck(C[i%4][2]+12,t+.1,.11*g,1.5);pluck(C[i%4][1]+12,t+1.1,.09*g,1.5);t+=2.2;i+=1
def baile(a,b,g=1,st=.17):
    ML=[69,71,72,74,76,74,72,71,69,67,65,67,69,69,69,69];i=0
    while a+i*st<b:
        t=a+i*st;pluck(ML[i%16]+(12 if (i//16)%2 else 0),t,.2*g,.35)
        if i%4==0:pluck(45 if (i//8)%2 else 41,t,.34*g,.4);put(m,ns(.06,30)*np.exp(-T(.06)*50),t,.3*g)
        if i%4==2:put(m,ns(.05,2)*np.exp(-T(.05)*80),t,.1*g)
        i+=1
MU=dict(dia=leve,som=furt,ver=tensa,por=doce,noi=calma,calma=calma,baile=baile)
def heart1(t):heart(t,.7)
SF=dict(pop=lambda t:pop(t,430+int(t*977)%240,.3),boom=lambda t:boom(t,.65),ding=lambda t:ding(t,[76,79,84,88][int(t*7)%4],.2),whoosh=lambda t:whoosh(t,.4,.32),stab=lambda t:(stab(t,.13),boom(t,.35)),tick=lambda t:tick(t,.38,1500 if int(t*10)%2 else 1150),crack=lambda t:crack(t,.6),sw=lambda t:put(x,sw(180,620,.7),t,.16),heart=heart1,pluck=lambda t:(pluck(76,t,.12,1.4),pluck(69,t+.18,.1,1.4)),fire=lambda t:fire(t,1.6,.35),piu=lambda t:piu(t,.1),asas=lambda t:asas(t,1.1,.2),tiro=lambda t:(put(x,ns(.18,3)*np.exp(-T(.18)*35),t,.8),boom(t,.6)))
CC=META['cenas'];i=0
while i<len(CC):
    j=i;mu=CC[i].get('mu') or CC[i]['m']
    while j+1<len(CC) and (CC[j+1].get('mu') or CC[j+1]['m'])==mu:j+=1
    if mu!='nada':MU[mu](max(0,CC[i]['t0']),CC[j]['t1']-.08)
    i=j+1
for c in CC:
    fala=False
    for s_ in c['s'].split():
        k,_,o=s_.partition('@');SF[k](c['t0']+float(o or 0))
    if c['tx'] is not None and '@' not in str(c['s'])[:0]:whoosh(c['t0']+max(0,c['tx']-.1),.16,.14)
