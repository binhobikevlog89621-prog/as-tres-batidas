exec(open('bicho_som.py').read())
def aura(t,g=.16):[ding(t+k*.045,76+k*4,g) for k in range(6)];whoosh(t-.05,.4,.7);boom(t,1.2)
def rolha(t):put(x,ns(.05,1)*np.exp(-T(.05)*90),t,1);pop(t,260,1);pop(t+.03,520,.7);tum(t,2.3);bolhas(t+.05,8,.14)
def splat(t,g=.5):put(x,ns(.3,3)*np.exp(-T(.3)*12),t,.5*g);pop(t,170,.8*g);boing(t+.02,.25)
put(x,sw(260,620,.6),.0,.25);[tick(.05+k*.06,.5,500+k*40) for k in range(9)];tum(.02,1.5);rolha(.62);stab(.64,.45);whoosh(.65,.5,.7);boing(.7,.35);splat(1.18,.7);curioso(.7,B(2)-.05,.9)
bolhas(B(2),6,.12);put(x,sw(200,1500,.55),B(2),.25);aura(B(2)+.63,.32);tum(B(2)+.63,2.2);alegre(B(2)+.63,B(3)-.1,1.3)
stab(B(3),.35);curioso(B(3)-.05,B(4)-.1,1);errado(B(3)+.25,.28)
alegre(B(4)-.05,B(5)-.1,1.1);pop(B(4)+.05,700,.4);[pop(B(4)+1.05+k*.1,900+(k*211)%600,.25) for k in range(8)]
curioso(B(5)-.05,B(6)-.1,1.1);[pop(B(5)+.15+k*.15,800+(k*277)%900,.22) for k in range(14)];tum(B(5)+1.4,1.8);stab(B(5)+1.42,.3)
curioso(B(6)-.05,B(6)+1.1,1);put(x,sw(260,620,1),B(6)+.1,.16);rolha(B(6)+1.15);alegre(B(6)+1.2,B(7)-.1,1.1);[splat(B(6)+1.45+k*.3,.3) for k in range(3)]
[heart(B(7)+.1+k*.5,1.3) for k in range(5)];curioso(B(7)-.05,B(8)-.1,1);errado(B(7)+.45,.3)
magico(B(8)-.05,B(9)-.1,1.2);pop(B(8)+.02,650,.5);sino(B(8)+.75,(76,79,84),.18)
alegre(B(9)-.05,B(10)-.1,1.05);[put(x,ns(.09,2)*np.exp(-T(.09)*35),B(9)+.3+k*.24,.55) for k in range(10)];bolhas(B(9)+.5,10,.1)
magico(B(10)-.05,B(10)+1.3,1);[tick(B(10)+.2+k*.25,.6,900) for k in range(5)];aura(B(10)+1.36,.3);tum(B(10)+1.36,1.8);[heart(B(10)+1.5+k*.45,1.2) for k in range(3)]
alegre(B(11)-.05,B(12)-.1,1.15);put(x,sw(200,1400,1.9),B(11)+.3,.2);[tick(B(11)+.3+k*.14,.5,900+k*60) for k in range(13)];sino(B(11)+2.05,(76,79,84,88),.2)
aura(B(12),.28);alegre(B(12)-.05,B(13)-.1,1.25)
curioso(B(13)-.05,B(14)-.1,1);[heart(B(13)+.2+k*.55,1) for k in range(3)]
pad([57,60,63],B(14),B(15)-B(14),.16,3);magico(B(14)-.05,B(14)+1.45,.6);[heart(B(14)+.2+k*.5,1.3) for k in range(7)];tum(B(14)+1.5,2.2);stab(B(14)+1.52,.4);[splat(B(14)+1.6+k*.4,.35) for k in range(4)]
curioso(B(15)-.05,B(16)-.05,1.2,.17);[tum(B(15)+.05+k*.38,1.4) for k in range(5)];stab(B(15)+.2,.4);[splat(B(15)+.2+k*.38,.35) for k in range(4)]
stab(B(16),.45);alegre(B(16),B(17)-.05,1.3,.13);[pop(B(16)+k*.1,350+k%2*150,.35) for k in range(12)]
alegre(B(17)-.05,DUR-.35,1.2);pop(B(17)+1.35,560,.6);tum(B(17)+1.36,1.6);sino(B(17)+1.75,(76,79,84),.22);tum(DUR-.5,.9)
