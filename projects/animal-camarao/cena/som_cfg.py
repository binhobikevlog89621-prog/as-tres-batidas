def bolhas(t,n=6,g=.08):
    for k in range(n):pop(t+k*.08,420+(k*173)%700,g)
def tiro(t,g=1):
    boom(t,1.0*g);q=T(.5);put(x,ns(.5,1)*np.exp(-q*16)*np.minimum(1,q*900),t,.75*g);put(x,sw(2600,120,.18)*np.exp(-T(.18)*12),t,.4*g);put(x,ns(1.1,14)*np.exp(-T(1.1)*3.5),t+.05,.45*g)
def oeste(a,b,g=1,st=.2):
    C=[[57,60,64,69],[55,59,62,67],[53,57,60,65],[52,56,59,64]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4];pluck(q[[0,2,3,2,1,2,3,2][i%8]]+12,t,.13*g,.6)
        if i%4==0:pluck(q[0]-12,t,.33*g,.6)
        if i%4 in(2,3):put(m,ns(.05,2)*np.exp(-T(.05)*80),t,.07*g)
        i+=1
def alegre(a,b,g=1,st=.2):
    C=[[60,64,67,72],[65,69,72,77],[57,60,64,69],[55,59,62,67]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//8)%4];pluck(q[[0,2,1,2,0,2,1,3][i%8]]+12,t,.12*g,.5)
        if i%4==0:pluck(q[0]-12,t,.32*g,.5)
        if i%4==2:put(m,ns(.05,2)*np.exp(-T(.05)*80),t,.06*g);pluck(q[1],t,.09*g,.3)
        i+=1
def assobio(t,g=.13):
    for k,(n,d) in enumerate(((81,.13),(86,.13),(81,.13),(86,.13),(81,.5))):
        q=T(d);f=440*2**((n-69)/12);put(x,S(f,q+.004*np.sin(q*34))*np.sin(np.pi*q/d)**.5,t+k*.14,g)
put(x,sw(180,900,.55),.05,.18);tiro(.62,.85);oeste(.9,B(4)-.15);ding(B(1)+1.8,79,.16);ding(B(1)+1.95,84,.16)
boom(B(2),.5);boom(B(2)+.5,.35);tick(B(3)+.1,.4,1700);tick(B(3)+.22,.4,1300)
d=B(5)-B(4);pad([45,52,57],B(4)-.1,d+1.2,.09,3);put(x,sw(160,620,d*.4),B(4)+d*.05,.2);tick(B(4)+d*.52,.9,1900);put(x,ns(.12,1)*np.exp(-T(.12)*40),B(4)+d*.52,.4);put(x,sw(240,700,d*.42),B(4)+d*.56,.14)
import json;fim5=json.load(open('k/frases.json'))[4]['fim']-.32
put(x,sw(700,1500,max(.2,fim5-B(5))),B(5),.13);tiro(fim5,1.15)
for k in range(6):put(x,ns(.2,5)*np.exp(-T(.2)*14),B(6)+.1+k*.27,.25-k*.02)
oeste(B(6)+.1,B(7)-.1,.7);boom(B(7),.6);put(x,sw(900,180,.7),B(7)+.3,.2);boom(B(7)+.85,.7)
for k in range(5):ding(B(7)+.7+k*.17,84+[0,4,2,5,3][k],.08)
bolhas(B(8),5);oeste(B(8),B(9)-.1,.9);assobio(B(8)+.02,.05)
pad([45,52,57,60],B(9)-.1,1.6,.09,2);pluck(64,B(9)+.1,.14,1.2);pluck(60,B(9)+.5,.14,1.2);pluck(57,B(9)+.9,.14,1.4)
pad([53,56,59],B(10)-.1,2.7,.07,3)
for k in range(3):tick(B(11)+k*.2,.2,500)
pop(B(12)+.02,560,.35);alegre(B(12),B(15)-.15);ding(B(13)+.45,84,.2);ding(B(13)+.55,88,.2)
for k in range(7):put(x,ns(.1,3)*np.exp(-T(.1)*30),B(14)+k*.18,.2)
zb=[a for a in np.arange(B(15),B(17)-.1,.17)]
for k,a in enumerate(zb):q=T(.17);put(x,np.sign(S(55+(k%2)*4,q))*.22*np.exp(-q*8)+S(55+(k%2)*4,q)*.6*np.exp(-q*6),a,.5)
boom(B(15),.8);stab(B(15),.18);whoosh(B(16)+.15,.5,.45);pop(B(16)+.7,260,.4)
pad([57,60,64,69],B(17)-.1,1.9,.08,2);put(x,sw(600,150,.35),B(17)+.55,.22)
pad([60,64,67],B(18)-.1,1.7,.08,2)
for k in range(8):tick(B(18)+k*.18,.15+.03*k,900+k*90)
d=B(20)-B(19)
for k in range(18):pluck(60+[0,4,7,12,16,19][k%6]+(k//6)*3,B(19)+.2+k*d*.6/18,.12,.4)
put(x,sw(150,900,d*.55),B(19)+.2,.2);pad([60,64,67,72],B(19),d,.07,2)
for k,n in enumerate((72,76,79,84,88)):ding(B(19)+d*.62+k*.05,n,.2)
f20=json.load(open('k/frases.json'))[19]['fim']+.02
oeste(B(20),f20,.8);tick(B(20)+.15,.5,1700);tiro(f20,.9);alegre(f20+.25,39.1);ding(B(21)+.1,79,.15)
