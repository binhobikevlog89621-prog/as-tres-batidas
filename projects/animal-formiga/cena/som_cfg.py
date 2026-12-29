def mato(t,d,g=.07):
    q=T(d);put(x,ns(d,8)*np.minimum(1,q*3)*np.minimum(1,(d-q)*3),t,g*.4);k=t+.2
    while k<t+d-.3:
        f=3200+rg.random()*1500
        for z in range(3):put(x,sw(f,f*1.2,.05),k+z*.08,g*.3)
        k+=.7+rg.random()*.8
def passinhos(a,b,st=.1,g=.12):
    k=0
    while a+k*st<b:tick(a+k*st,g*(1 if k%2 else .7),900+300*(k%3));k+=1
def leve(a,b,g=1,st=.2):
    C=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[55,59,62,67]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4];pluck(q[[0,2,1,3][i%4]]+12,t,.12*g,.4)
        if i%4==0:pluck(q[0]-12,t,.3*g,.5)
        i+=1
def zumbi(a,b,g=1,st=.24):
    C=[[45,48,52],[44,47,51],[43,46,50],[44,47,52]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4];pluck(q[[0,1,2,1][i%4]]+12,t,.13*g,.4)
        if i%4==0:z=T(.35);put(m,np.sin(6.2832*(46*z+4*(1-np.exp(-z*30))))*np.exp(-z*9),t,.6*g)
        if i%4==2:put(m,ns(.07,2)*np.exp(-T(.07)*50),t,.1*g)
        if i%8==0:pad([q[0]-12,q[1]-12,q[2]-12],t,st*8.4,.1*g,3)
        i+=1
def gosma(t,g=.2):
    for k in range(6):put(x,sw(260-k*22,140-k*8,.12),t+k*.09,g*.5)
def riso(t,g=.12):
    for k in range(5):q=T(.13);f=150-k*9;put(x,np.sign(np.sin(6.2832*f*q))*.3*np.sin(np.pi*q/.13)+S(f*2,q)*.3*np.sin(np.pi*q/.13),t+k*.16,g)
leve(0,.72);boom(.78,1);stab(.78,.22);gosma(.8,.3);zumbi(1.0,B(3)-.1);whoosh(B(2)+.05,.4,.4);boom(B(2)+.4,.5);riso(B(2)+.8)
mato(B(3),3.6);leve(B(3)-.05,B(5)-.1,.9);passinhos(B(3),B(4)-.3)
for k in range(12):ding(B(3)+.4+k*.15,90+(k*5)%9,.05)
for k in range(8):tick(B(4)+k*.11,.2,1500)
zumbi(B(5)-.05,B(6)-.1,1.1);[heart(B(5)+k*.72,.7) for k in range(3)]
for k in range(9):gosma(B(5)+.1+k*.22,.1)
pad([57,60,64],B(6)-.1,1.6,.06,2);pluck(69,B(6)+.1,.12,1);pluck(68,B(6)+.6,.12,1.2);leve(B(7)-.05,B(8)-.1,.9);put(x,sw(500,320,.5),B(7)+.3,.08)
zumbi(B(8)-.05,B(11)-.1,1);passinhos(B(8),B(9)-.2,.13,.2);mato(B(8),3,.05);boom(B(9),.6);riso(B(9)+.65,.14)
passinhos(B(10)+.1,B(10)+1.5,.09,.16);ding(B(10)+1.0,79,.16)
d=json.load(open('z/frases.json'))[10]['fim']-.45
ding(B(11)+.2,72,.16);ding(B(11)+.2,60,.16);zumbi(B(11)-.05,d-.1,.8);put(x,sw(200,900,d-B(11)-.3),B(11)+.3,.12)
put(x,ns(.12,1)*np.exp(-T(.12)*40),d,.55);knock(d,1);boom(d,.9);tick(d+.02,.8,700)
for k in range(9):put(x,ns(.06,3)*np.exp(-T(.06)*50),B(12)+.1+k*.16,.22)
zumbi(B(12),B(13)-.1,1,.2)
pad([45,52,57,60],B(13)-.1,3.2,.1,2);[heart(B(13)+k*.8,.55) for k in range(4)];ding(B(13)+1.6,86,.16);whoosh(B(13)+1.55,.3,.3)
i=0
while B(14)-.05+i*.19<B(16)-.15:
    t=B(14)-.05+i*.19;n=[57,60,63,60,56,60,63,60][i%8];pluck(n+12,t,.15,.35)
    if i%4==0:pluck(n-12,t,.3,.4);knock(t,.16)
    i+=1
creak(B(14),2.8,.07);riso(B(15)+.5,.12)
dd=B(17)-B(16);pad([45,51,57],B(16)-.1,dd+.2,.1,3);creak(B(16)+dd*.3,dd*.42,.2);put(x,sw(120,700,dd*.42),B(16)+dd*.3,.2);pop(B(16)+dd*.74,300,.6);boom(B(16)+dd*.74,.6)
leve(B(17)-.05,B(18)-.1,.6);passinhos(B(17),B(18)-.2)
for k in range(16):ding(B(17)+.1+k*.14,88+(k*5)%9,.05)
stab(B(18)+.32,.14);boom(B(18)+.32,.6);[tick(B(18)+k*.1,.2,1500) for k in range(8)]
leve(B(19)-.05,B(21)-.1,1);mato(B(19),4,.08);[ding(B(19)+.5+k*.06,n,.18) for k,n in enumerate((72,76,79,84))];pop(B(20)+.4,560,.3)
zumbi(B(21)-.05,45.4,1);riso(B(21)+1.2,.14);boom(B(21),.5)
