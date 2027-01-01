exec(open('bicho_som.py').read())
def aura(t,g=.16):[ding(t+k*.045,76+k*4,g) for k in range(6)];whoosh(t-.05,.4,.7);boom(t,1.2)
def rolha(t):put(x,ns(.05,1)*np.exp(-T(.05)*90),t,1);pop(t,260,1);pop(t+.03,520,.7);tum(t,2.2);bolhas(t+.05,8,.14)
def rach(t,g=.6):[put(x,ns(.03,1)*np.exp(-T(.03)*130),t+k*.035,g) for k in range(4)]
def snip(t):[tick(t+k*.09,1,1500) for k in range(2)]
put(x,sw(220,800,.62),.0,.3);rach(.08);rach(.34);rach(.5);rolha(.68);stab(.7,.45);whoosh(.66,.5,.9);aura(.72,.25);curioso(.75,B(2)-.05,1);snip(1.5)
curioso(B(2)-.05,B(3)-.1,1.1);rach(B(2)+.35);rach(B(2)+.8);errado(B(2)+.3,.2)
alegre(B(3)-.05,B(4)-.1,1);rach(B(3)+1.05);boing(B(3)+1.1,.25)
magico(B(4)-.05,B(5)-.1,1.05);rach(B(4)+1.3,.8);rach(B(4)+1.42,.8);put(x,sw(240,900,1.0),B(4)+1.7,.22);rolha(B(5)-.3)
D5=B(6)-B(5);[(pop(B(5)+a/3.1*D5,420+k*160,1),tum(B(5)+a/3.1*D5,1.8),stab(B(5)+a/3.1*D5+.02,.2)) for k,a in enumerate((.18,1.0,1.9))];curioso(B(5)-.05,B(6)-.1,1.1)
stab(B(6),.4);curioso(B(6)-.05,B(7)-.1,1.1);boing(B(6)+.3,.4)
alegre(B(7)-.05,B(8)-.1,1.15);pop(B(7)+.6,560,.6)
curioso(B(8)-.05,B(9)-.1,1);[boing(B(8)+.75+k*.35,.35) for k in range(4) if B(8)+.75+k*.35<B(9)-.1]
pad([45,48,52],B(9),B(10)-B(9),.2,3);[tum(B(9)+k*.32,1.6) for k in range(6)];stab(B(9)+.1,.4)
stab(B(10),.35);alegre(B(10)-.05,B(11)-.1,1.2);whoosh(B(10)+.25,.5,.7);tum(B(10)+.75,1.3)
put(x,sw(180,1300,1.15),B(11)+.05,.28);bolhas(B(11)+.1,16,.14);rolha(B(11)+1.2);aura(B(11)+1.21,.3);boom(B(11)+1.2,1.1)
curioso(B(12)-.05,B(12)+1.2,1);rolha(B(12)+1.25);aura(B(12)+1.27,.28);magico(B(12)+1.25,B(13)-.1,1.1)
alegre(B(13)-.05,B(14)-.1,1.25);[snip(B(13)+.2+k*.3) for k in range(3)]
curioso(B(14)-.05,B(15)-.1,1.1);ding(B(14)+.2,84,.2)
stab(B(15),.55);errado(B(15)+.05,.25);alegre(B(15),B(16)-.05,1.2);[tum(B(15)+k*.35,1.5) for k in range(4)];boing(B(15)+.15,.4)
alegre(B(16)-.05,DUR-.35,1.2);pop(B(16)+1.3,560,.6);tum(B(16)+1.31,1.6);sino(B(16)+1.7,(76,79,84),.22);tum(DUR-.5,.9)
