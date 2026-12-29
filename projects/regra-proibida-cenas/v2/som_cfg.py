def triste(a,b,g=.11):
    t=a;i=0;A=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]];M=[[76,72,69],[72,69,65],[79,76,72],[74,71,67]]
    while t<b:
        d=min(4.4,b-t+.6);pad(A[i%4],t,d,g,3)
        for j,n in enumerate(M[i%4]):
            if t+j*1.2+.2<b:pluck(n,t+j*1.2+.2,.14,2.4)
        t+=4;i+=1
def pano(t,d=.35,g=.22):q=T(d);put(x,ns(d,6)*np.sin(np.pi*q/d)**2*(.6+.4*np.sin(q*90)),t,g)
def toque(t,g=.3):q=T(.09);put(x,(S(180,q)+ns(.09,4)*.7)*np.exp(-q*60),t,g)
def tapa(t,g=.8):q=T(.18);put(x,(ns(.18,3)*np.exp(-q*50)+S(95,q)*np.exp(-q*22)),t,g)
horror(0,B(5)-.1)
for i in range(9):toque(.2+i*.235,.16+.02*i)
pano(.2,2.0,.12);whoosh(B(2)-.1,.3,.4);tapa(B(2)+.2,.9);boom(B(2)+.2,.8);stab(B(2)+.22,.2)
whoosh(B(3)-.1);stab(B(3)+.8,.3);boom(B(3)+.8,.5)
for i in range(4):pano(B(4)+.1+i*.4,.3,.12)
triste(B(5),B(8)-.1);heart(B(6)+.1,.35);heart(B(6)+1.1,.3);tick(B(7)+.3,.25,1500)
pad([45,52],B(8)-.1,B(9)-B(8)+.4,.14)
for i in range(9):q=T(.22);put(x,ns(.22,2)*np.sin(np.pi*q/.22)*(.5+.5*np.sign(np.sin(q*400))),B(8)+.35+i*.3,.09)
triste(B(9),B(11)-.1)
for i in range(18):tick(B(9)+i*.105,.14,1900+i*50)
ding(B(10)+.75,88,.25);horror(B(11)-.1,B(17)-.2)
q=T(1.6);put(x,ns(1.6,30)*np.sin(np.pi*q/1.6),B(12)-.1,.35);[ding(B(12)+.3+i*.22,96-i*3,.07) for i in range(5)]
pano(B(13)+.05,.4,.4);boom(B(13)+.4,.9);heart(B(13)+.1,.6)
for i in range(8):tick(B(14)+.75+i*.13,.22,900 if i%2 else 1400)
q=T(1.3);put(x,np.sign(S(100,q))*.12*(rg.random(len(q))>.3),B(14)+.75,.5)
creak(B(15)+.3,2.0,.32);knock(B(16)+.05,.35)
for i in range(4):toque(B(16)+.25+i*.09,.4)
horror(B(17)-.2,B(23));boom(B(17),.7);boom(B(18),.8);stab(B(19),.34);boom(B(19),1)
for i in range(4):boom(B(20)+.15+i*.42,.55+.13*i)
for i in range(7):heart(B(20)+i*.62,.7)
whoosh(B(23)-.05,.6,.5);tapa(B(24)-.02,1);boom(B(24)-.02,1);stab(B(24),.2);whoosh(B(25)+.02,.9,.7);boom(B(25)+1.15,1)
pad([45,57],B(26)+.2,B(28)-B(26),.07);heart(B(26)+.4,.5);heart(B(26)+1.5,.4);heart(B(27)+.5,.35)
triste(B(28)-.1,B(36)+.6,.13);ding(B(28)+.6,84,.2)
for i in range(3):tick(B(29)+.2+i*.4,.2,2600)
ding(B(30)+.1,79,.2);whoosh(B(31)-.35,.6,.35);[ding(B(31)+i*.12,[76,79,84,88][i],.12) for i in range(4)]
pano(B(33)+.2,.5,.15);toque(B(33)+.9,.25);heart(B(34)+.2,.35);heart(B(34)+1.2,.35);whoosh(B(35)+.3,1.1,.2);ding(B(36)+.05,84,.3);ding(B(36)+.2,91,.2)
