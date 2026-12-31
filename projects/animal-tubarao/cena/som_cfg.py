exec(open('bicho_som.py').read())

def agua(a,b,g=.05):put(x,ns(b-a,45)*np.minimum(1,np.minimum(T(b-a)*2,(b-a-T(b-a))*2)),a,g)
def valsa(a,b,g=1,st=.27):
    C=[[60,64,67],[57,60,64],[62,65,69],[55,59,62]];i=0
    while a+i*st<b:
        t=a+i*st;q=C[(i//6)%4]
        if i%3==0:pluck(q[0]-12,t,.32*g,.7)
        else:pluck(q[1],t,.09*g,.3);pluck(q[2],t,.09*g,.3)
        if i%6 in(0,2,3,5):pluck(q[(i*2)%3]+12,t,.13*g,.6)
        i+=1
agua(0,DUR-.2,.09);tum(.05,.9)
for k in range(12):tick(.1+k*.12,.35,900+k*90)
sino(1.55,(72,76,79,84),.2);valsa(.2,B(4)-.1);bolhas(B(2),6,.12);pop(B(2)+.03,620,.4);boing(B(3)+.2,.2)
magico(B(4)-.05,B(6)-.1,1.1);tum(B(4)+.3,.7);put(x,sw(420,90,2),B(5)+.3,.12);bolhas(B(5)+.4,8,.1)
alegre(B(6),B(7)-.1,.9);tum(B(6)+.3,.9);sino(B(6)+.7,(67,72,76,79,84),.2);valsa(B(7),B(8)-.1,.9)
d=B(9)-B(8);alegre(B(8),B(9)-.1);[pop(B(8)+d*u,460+u*300,.5) for u in(0,.5,.75)];[put(x,(S(233,T(.6))+S(294,T(.6)))*np.sin(np.pi*T(.6)/.6)*.4,B(8)+d*.52,.4)];[ding(B(8)+d*.78+k*.3,86,.18) for k in range(2)]
curioso(B(9),B(10)-.1);pop(B(9)+.3,520,.45);tum(B(10)+.02,1.1);stab(B(10)+.03,.14);sino(B(10)+.1)
magico(B(11)-.1,B(13)-.1,1.1);[ding(B(11)+.8+k*.5,91,.07) for k in range(4)];whoosh(B(12)+.1,.6,.35);sino(B(12)+.8,(79,83,86),.16)
for k in range(9):tick(B(13)+.05+k*.12,.35,900+k*110)
alegre(B(13)+.2,B(15)-.15);tum(B(13)+1.15,1);sino(B(13)+1.2,(72,76,79,84,88),.22);pop(B(14)+.9,520,.45);tum(B(14)+.9,.7)
valsa(B(15),B(17)-.1,.8,.36);alegre(B(17),B(19)-.1,.9);whoosh(B(17)+.5,.6,.3);boing(B(17)+.7,.25);pop(B(18)+.6,600,.4);sino(B(18)+.65,(84,88),.14)
curioso(B(19),B(20)-.1,.9);valsa(B(20),B(21)-.1);boing(B(20)+.1,.3);curioso(B(21),B(21)+1.1,.9);tum(B(21)+1.2,1);sino(B(21)+1.25,(67,72,76,84),.22)
magico(B(22)-.1,B(23)-.1,1.2);sino(B(22)+.4,(72,76,79,84,88,91),.2);alegre(B(23)-.02,DUR-.3,1)
