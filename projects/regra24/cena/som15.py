import re
def triste(a,b,g=.13):
    t=a;i=0
    while t<b-.3:
        ac=((57,60,64),(53,57,60),(55,59,62),(52,56,59))[i%4];d=min(3.2,b-t+.4);pad(ac,t,d,.08,2)
        for k,nn in enumerate((ac[0]+12,ac[2]+12,ac[1]+24,ac[2]+12)):
            if t+k*.7<b:pluck(nn,t+k*.7,g,1.5)
        t+=2.8;i+=1
def feliz(a,b,st=.22,g=.12,ac=((60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79))):
    i=0
    while a+i*st<b:pluck(ac[(i//8)%4][i%4]+(12 if i%8>3 else 0),a+i*st,g,.7);i+=1
    if b-a>1.3:pad([60,64,67],a,min(7,b-a),.05,2)
def mist(a,b,st=.23,g=.11):
    ac=((57,64,69,72),(53,60,65,69),(55,62,67,71),(52,59,64,68));i=0
    while a+i*st<b:
        pluck(ac[(i//8)%4][i%4]+(12 if i%8>3 else 0),a+i*st,g,.6)
        if i%4==0:z=T(.2);put(m,np.sin(6.2832*(52*z+4*(1-np.exp(-z*35))))*np.exp(-z*15),a+i*st,.25)
        i+=1
def prt(t,g=.3):q=T(.5);put(x,(S(1870,q)+.7*S(2960,q)+.4*S(4210,q))*np.exp(-q*14),t,g)
def tel(t,n=2):
    for k in range(n):
        q=T(.5);put(x,(S(1320,q)+S(1660,q))*.5*(.5+.5*np.sign(S(22,q)))*np.minimum(1,q*60)*np.minimum(1,(.5-q)*20),t+k*.85,.16)
def coracao(a,b,s=.7):
    for u in np.arange(a,b,s):heart(u,.65)
def brilhos(t):
    for k,nn in enumerate((72,76,79,84,88)):ding(t+k*.07,nn,.17)
def passos(a,b,s=.5):
    for u in np.arange(a,b,s):tick(u,.55,130)
def estouro(t):put(x,ns(.18,2)*np.exp(-T(.18)*30),t,.5)
def queda(t):put(x,sw(700,90,.7,.7),t,.3);boom(t+.65,.7)
def quebra(t):
    for k in range(7):tick(t+k*.06+rg.random()*.03,.3,900+rg.random()*1500)
    boom(t,.8)
MUS={'sombra':[('mist',1),('horror',5)],'foto':[('mist',1),('horror',6)],'ligacao':[('mist',1),('horror',5),('mist',19)],'amigo':[('feliz',1),('triste',5),('feliz',17)],'relogio':[('mist',1),('horror',4),('feliz',15),('horror',17)],'numero':[('mist',1),('triste',7),('feliz',13)],'palavras':[('mist',1),('triste',5),('horror',9),('triste',13),('feliz',17)],'sono':[('mist',1),('feliz',5),('triste',10),('feliz',17)],'loja':[('mist',1),('triste',8),('horror',16),('triste',21)],'desenho':[('feliz',1),('mist',6),('horror',12),('triste',19),('horror',21)],'gato':[('mist',1),('horror',8),('feliz',14)],'desejo':[('mist',1),('horror',11),('mist',20)],'escada':[('mist',1),('horror',7),('feliz',18),('horror',24)],'chamada':[('feliz',1),('mist',3),('horror',9),('triste',22),('horror',25)],'vela':[('feliz',1),('mist',6),('triste',13),('feliz',19)]}
FX={'sombra':[(stab,3),(boom,7),(stab,8,.5),(whoosh,13,.3,1.2,.4),(boom,15),(boom,17,.9)],'foto':[(stab,2),(tick,5,.2,.4),(tick,5,.7,.4),(tick,5,1.2,.4),(boom,6),(stab,7),(stab,8,1),(whoosh,9),(boom,14),(stab,17,.8)],'ligacao':[(tel,1),(stab,3),(boom,6),(boom,12),(creak,13,.2,1.5,.35),(queda,14),(boom,17),(stab,17,.6),(ding,20),(tel,21)],'amigo':[(brilhos,1),(pop,3,.4),(prt,7,.6),(boom,10),(whoosh,11),(brilhos,15,.6),(ding,17,.5,91),(brilhos,19)],'relogio':[(boom,2),(boom,3),(stab,8),(estouro,9),(boom,10),(tick,12,0,.7),(tick,13,0,.7),(tick,14,0,.7),(brilhos,15),(boom,17,.6),(stab,21),(boom,21)],'numero':[(queda,2,.4),(ding,5),(ding,6),(boom,8),(whoosh,11,.8),(ding,14,0,84),(ding,15,0,88),(ding,16,0,91),(brilhos,16,.2),(boom,18)],'palavras':[(tick,2,.5,.5),(boom,4),(creak,10,-.3,1.4,.35),(boom,12),(stab,12),(quebra,13,.1),(ding,17,.2),(brilhos,18)],'sono':[(whoosh,1,1.4),(whoosh,4,.6),(estouro,5),(stab,8),(prt,14,.3),(prt,14,.8),(boom,12),(whoosh,16,.5),(brilhos,17),(ding,20)],'loja':[(prt,1,.4),(ding,4),(pop,6,.4),(pop,6,.7),(boom,11),(stab,12),(knock,17,.1),(knock,17,.5),(knock,17,.9),(knock,17,1.3),(boom,22,.4),(ding,24)],'desenho':[(brilhos,1,.5),(pop,3),(pop,3,.8),(ding,5),(boom,6),(stab,9),(creak,12,.4,1.2,.3),(whoosh,14),(boom,18),(ding,19,.5),(stab,21,.6)],'gato':[(ding,1),(boom,2,.5),(ding,8,0,60),(creak,10,.1,1.4,.35),(stab,11),(boom,12,.2),(boom,13),(brilhos,15),(ding,18),(ding,20)],'desejo':[(brilhos,1),(boom,2),(whoosh,5),(whoosh,7),(ding,10),(whoosh,12,.8),(boom,14),(stab,16),(boom,19),(tick,20,.4,.6)],'escada':[(stab,2,.6),(boom,4),(tick,9,0,.6,160),(tick,10,0,.6,150),(tick,11,0,.6,140),(tick,12,0,.6,130),(boom,13),(boom,16),(stab,17),(queda,18),(tick,19,0,.6),(boom,24),(stab,25)],'chamada':[(ding,1,0,72),(boom,4),(ding,5),(boom,9),(stab,10,.3),(boom,11),(boom,16),(boom,17),(stab,18,.6),(boom,20),(boom,25)],'vela':[(brilhos,1),(whoosh,3,1.1,.7),(estouro,5,.75),(whoosh,8),(quebra,9,1),(estouro,11,.3),(stab,12),(whoosh,20,.6,.5),(brilhos,22),(ding,23)]}
CO={'sombra':(8,16),'foto':(13,18),'ligacao':(10,14),'relogio':(10,15),'palavras':(9,13),'gato':(10,12),'escada':(13,18),'chamada':(18,21),'desejo':(16,19)}
pg=open(f'js/{K}.js').read();N_=len(I)
whoosh(0,.3,.3)
for a in sorted({float(v) for v in re.findall(r'(?m)^(?:S|regra)\(([\d.]+),',pg)}):
    if a>1 and a==int(a):whoosh(B(int(a))-.2,.26,.2)
q_=MUS[K]
for i,(k,n) in enumerate(q_):
    a=0 if n==1 else B(n)-.1;b=B(q_[i+1][1])-.15 if i+1<len(q_) else DUR-.35;{'mist':mist,'horror':horror,'triste':triste,'feliz':feliz}[k](a,b)
for f in FX[K]:
    o=f[2] if len(f)>2 else 0;f[0](max(0,B(f[1])+o-.03),*f[3:])
if K=='relogio':passos(B(4),B(6),.55);passos(B(7),B(8),.6)
if K=='sombra':passos(B(5),B(6),.24)
if K in('ligacao','loja'):n=15 if K=='ligacao' else 16;passos(B(n),B(n+1),.22)
if K=='escada':passos(B(7),B(9),.26)
if K in CO:coracao(B(CO[K][0]),B(CO[K][1]))
