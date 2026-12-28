def agua(t,d,g=.2):q=T(d);e=np.minimum(1,q*3)*np.minimum(1,(d-q)*3);put(x,(ns(d,60)*.8+ns(d,24)*.25)*e,t,g)
def bolhas(t,n=8,g=.07):
    for k in range(n):pop(t+k*.09,260+(k*173)%420,g)
def tenso(a,b,ch,st=.22,g=1):
    i=0
    while a+i*st<b:
        t=a+i*st;q=ch[(i//8)%len(ch)];pluck(q[[0,1,2,1][i%4]],t,.12*g,.4)
        if i%4==0:z=T(.25);put(m,np.sin(6.2832*(48*z+4*(1-np.exp(-z*35))))*np.exp(-z*14),t,.5*g)
        if i%8==0:pad([q[0]-12,q[0]-5],t,st*8.4,.07*g,3)
        i+=1
def sonar(t,g=.12):q=T(1.8);put(x,S(1180,q)*np.exp(-q*2.6)*np.minimum(1,q*60),t,g)
def gemido(t,d=1.6,g=.25):q=T(d);f=62+14*np.sin(q*3.1);put(x,np.sin(6.2832*np.cumsum(f)/SR+1.6*np.sin(6.2832*np.cumsum(f*1.5)/SR))*np.sin(np.pi*q/d),t,g)
C=[[57,60,64],[53,57,60],[55,59,62],[52,56,59]]
agua(0,B(4)-.1,.3);tenso(0,1.55,C,.2);[heart(a,.75) for a in(.1,.75,1.3)];boom(1.62,1);stab(1.62,.26);whoosh(1.45,.35,.5);bolhas(1.7,12)
tenso(1.9,B(4)-.15,C,.22,.9);sonar(B(2)+.1)
for k in range(8):tick(B(3)+k*.1,.25,1400+k*90)
ding(B(3)+.85,76,.2)
F_=[[60,64,67],[65,69,72]]
i=0
while B(4)-.05+i*.2<B(5)-.1:
    t=B(4)-.05+i*.2;q=F_[(i//8)%2];pluck(q[[0,1,2,1][i%4]]+12,t,.12)
    if i%4==0:pluck(q[0]-12,t,.3,.6)
    i+=1
put(x,ns(B(7)-B(5)+.2,6)*.35,B(5)-.1,.25);boom(B(5),.8);boom(B(5)+.8,.7);whoosh(B(5)+.5,1.7,.9);tenso(B(5),B(7),C,.18,1.1);boom(B(5)+1.75,1);stab(B(6)-.02,.16);agua(B(6)-.1,1.1,.5)
agua(B(7)-.1,B(12)-B(7),.32);gemido(B(7)+.2,2.2);bolhas(B(7)+.1,22,.08);boom(B(7)+2.65,1);pad([33,40],B(7),3.4,.14,4)
put(m,ns(.1,3)*0,0);heart(B(8)+.05);heart(B(8)+.6);whoosh(B(8)+.62,.4,.6);agua(B(8)+.7,.8,.5);bolhas(B(8)+.8,8);ding(B(8)+1.1,72,.16)
horror(B(8)+.9,B(12)-.2);[heart(B(9)+k*.75,.5) for k in range(9)];gemido(B(10)+2.4,1.8,.2);sonar(B(9)+.3,.1)
for k in range(9):tick(B(10)+2.2+k*.28,.16,900)
boom(B(11),.4);boom(B(11)+.6,.5)
agua(B(12)-.05,2.6,.22);pad([57,60,64,69],B(12)-.05,2.7,.06,2);whoosh(B(12)+.7,.5,.3);agua(B(12)+1.45,.8,.55);bolhas(B(12)+1.6,8)
agua(B(13)-.1,B(20)-B(13),.28);pad([60,67,72],B(13),1.7,.06,2);ding(B(13)+.35,79,.18);tenso(B(14)-.1,B(16)-.1,C,.17,1.1);boom(B(16)+.2,.6);pad([45,52,57,60],B(16),1.6,.09,2);ding(B(17)+.1,79,.18);tenso(B(17)+.1,B(19)-.1,C,.2);[heart(B(18)+k*.5,.7) for k in range(3)]
boom(B(18)+1.5,.9)
A=[[60,64,67,72],[65,69,72,77],[57,60,64,69],[55,59,62,67]]
def feliz(a,b,g=1,st=.2):
    i=0
    while a+i*st<b:
        t=a+i*st;q=A[(i//8)%4];pluck(q[[0,1,2,3][i%4]]+12,t,.12*g)
        if i%4==0:pluck(q[0]-12,t,.32*g,.6)
        if i%8==0:pad(q[:3],t,1.7,.045*g,2)
        i+=1
stab(B(19),.1);feliz(B(19),B(21)-.15,1.15)
for k,n in enumerate((72,76,79,84)):ding(B(19)+.05+k*.06,n,.2);ding(B(20)+k*.05,n+3*(k%2),.16)
pad([45,52,57,60],B(21)-.1,2.5,.11,2);pluck(69,B(21),.12,2);pluck(64,B(21)+.7,.1,2);boom(B(22),.35);pluck(60,B(22)+.1,.12,2)
feliz(B(23)-.05,46.6);agua(B(23),B(24)-B(23),.18);bolhas(B(23)+.2,10);whoosh(B(23)+1.5,.4,.35)
for k,n in enumerate((72,76,79,84)):ding(B(23)+1.8+k*.06,n,.2)
pop(B(24)+.05,560,.3)
