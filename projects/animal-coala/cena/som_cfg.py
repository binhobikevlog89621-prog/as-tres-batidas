exec(open('bicho_som.py').read())

def det(a,b,g=1,st=.25):
    W=[45,48,50,51,52,51,50,48];M=[None,69,None,72,None,None,68,None,None,69,None,64,None,None,None,None];i=0
    while a+i*st<b:
        t=a+i*st;pluck(W[i%8]-0,t,.3*g,.45)
        if M[i%16]:pluck(M[i%16],t,.12*g,.5)
        if i%2:put(m,ns(.04,2)*np.exp(-T(.04)*90),t,.05*g)
        i+=1
def sir(t,d=1.2,g=.12):q=T(d);f=620+240*np.sin(q*7);put(x,np.sin(6.2832*np.cumsum(f)/SR)*np.sin(np.pi*q/d)**.5,t,g)
def nhac(t,g=.35):
    for k in range(2):put(x,ns(.07,2)*np.exp(-T(.07)*45),t+k*.09,g)
def ronco(t,g=.28):
    for o,d,f in((0,.8,90),(1.0,.6,130)):q=T(d);p=np.cumsum(f+6*np.sin(q*6))/SR;put(x,((np.sin(6.2832*p)>.6)*.6+ns(d,10)*.6)*np.sin(np.pi*q/d),t+o,g*(1 if o==0 else .5))
tum(.03,.9);sino(.12,(72,76,79),.18);det(.1,B(2)-.1);stab(B(2),.28);tum(B(2),1.1);sir(B(2),1.4);tick(B(2)+.05,.6,1500);boing(B(3)+.05,.25);det(B(3)+.2,B(5)-.1,.8)
pop(B(4),480,.45);pop(B(4)+.35,600,.45);tum(B(4)+.8,.9);curioso(B(5)-.05,B(6)-.1);[whoosh(B(5)+k*.59,.25,.22) for k in range(5)]
det(B(6),B(7)-.1);tum(B(6)+.5,.8);knock(B(6)+.5,.6);alegre(B(7),B(8)-.1,.9);tum(B(7)+.7,1.2);put(x,ns(.08,3)*np.exp(-T(.08)*40),B(7)+.7,.9)
curioso(B(8),B(10)-.1);pop(B(8)+.4,420,.45);pop(B(9)+.3,520,.45);alegre(B(10),B(13)-.15);d=B(11)-B(10);creak(B(10)+.2,.7,.15);whoosh(B(10)+d*.5,.4,.3);ding(B(10)+d*.55,84,.15)
errado(B(11)+.4,.3);sino(B(11)+(B(12)-B(11))*.6,(76,84),.18);[nhac(B(12)+.1+k*.31) for k in range(8)]
horror(B(13)-.1,B(14)-.1);tum(B(13)+.3,1);bolhas(B(13)+.4,9,.12);stab(B(14),.24);tum(B(14),.9);det(B(14)+.3,B(15)-.1);boing(B(15),.25);nhac(B(15)+.9)
magico(B(16)-.1,B(17)-.1,1.1);bolhas(B(16)+.2,9,.12);sino(B(16)+.9,(79,83,86),.15);d=B(18)-B(17);put(x,sw(600,110,d*.7),B(17)+.2,.16);errado(B(17)+d*.75,.25);curioso(B(17),B(18)-.1,.6)
magico(B(18)-.1,B(19)-.1);ronco(B(18)+.8);[tick(B(18)+.2+k*.13,.3,1500) for k in range(12)]
[knock(B(19)+k*.3,.7) for k in range(6)];tum(B(19),.9);det(B(19),B(20)-.1);ronco(B(20)+.8,.2);magico(B(20)-.05,B(21)-.1,.8)
alegre(B(21),B(21)+(B(22)-B(21))*.6);tum(B(21)+(B(22)-B(21))*.62,1.1);errado(B(21)+(B(22)-B(21))*.64,.4);stab(B(22),.25);boing(B(22)+.1,.35);det(B(22)+.3,B(23)-.1,.8)
magico(B(23)-.05,B(24)-.1,1.2);sino(B(23)+.4,(72,76,79,84,88),.2);det(B(24)-.02,DUR-.4,1.1);[ding(B(24)+.05+k*.12,52+k*3,.16) for k in range(4)];tum(DUR-.6,.8)
