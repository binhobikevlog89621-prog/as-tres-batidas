exec(open('bicho_som.py').read())
def aura(t,g=.16):[ding(t+k*.045,76+k*4,g) for k in range(6)];whoosh(t-.05,.4,.7);boom(t,1.2)
def splash(t,g=.6):put(x,ns(.45,3)*np.exp(-T(.45)*9),t,.5*g);pop(t,180,.8*g);pop(t+.07,130,.7*g);bolhas(t+.1,7,.16*g);tum(t,1.8*g)
pop(.02,500,.6);stab(.03,.25);alegre(.05,B(2)-.05,1.1);boing(B(1)+.3,.3);splash(.66,1.2);stab(.68,.35)
bolhas(B(2),6,.14);put(x,sw(200,1500,.6),B(2),.25);aura(B(2)+.63,.32);tum(B(2)+.63,2.3);alegre(B(2)+.63,B(3)-.1,1.3);[whoosh(B(2)+.7+k*.28,.2,.3) for k in range(4)]
curioso(B(3)-.05,B(4)-.1,.9);piano_=[pluck(n,B(3)+.1+i*.3,.16,1) for i,n in enumerate((69,65,62))]
alegre(B(4)-.05,B(5)-.1,1.1);pop(B(4)+.05,700,.4);boing(B(4)+1.0,.35)
curioso(B(5)-.05,B(6)-.1,1);put(x,sw(900,250,.45),B(5),.3);boing(B(5)+.4,.35);tum(B(5)+1.75,2);put(x,ns(.12,2)*np.exp(-T(.12)*30),B(5)+1.75,.8);stab(B(5)+1.76,.3)
magico(B(6)-.05,B(7)-.1,.9);splash(B(6)+.85,1.2);bolhas(B(6)+.2,20,.18);bolhas(B(6)+1.1,14,.18);put(x,sw(700,120,1.4),B(6)+.6,.2)
stab(B(7),.4);tum(B(7),1.7);errado(B(7)+.02,.3)
curioso(B(8)-.05,B(8)+1.4,1);[(pop(B(8)+.3+k*.14,420+k*90,.5),ding(B(8)+.32+k*.14,72+k*3,.14)) for k in range(6)];[tick(B(8)+1.4+k*.07,.55,1000+k%3*400) for k in range(16)];put(x,sw(200,1300,1.3),B(8)+1.3,.18);bolhas(B(8)+.5,14,.12)
for q,f in((.03,500),(.85,650)):pop(B(9)+q,f,.7);ding(B(9)+q+.02,84,.25);tum(B(9)+q,1.3)
aura(B(9)+1.55,.32);tum(B(9)+1.55,2.2);alegre(B(9)+.1,B(10)-.1,1.15)
magico(B(10)-.05,B(10)+1.1,1);[tick(B(10)+.4+k*.07,.3+k*.05,700+k%2*300) for k in range(11)];put(x,ns(.2,1)*np.exp(-T(.2)*18),B(10)+1.14,1);tum(B(10)+1.15,2.3);stab(B(10)+1.16,.4);sino(B(10)+1.3,(79,84,88),.2)
curioso(B(11)-.05,B(12)-.1,1);[whoosh(B(11)+.1+k*.35,.2,.3) for k in range(3)];errado(B(11)+.1,.2)
aura(B(12),.28);alegre(B(12)-.05,B(13)-.1,1.2);[whoosh(B(12)+k*.28,.2,.3) for k in range(4)]
pad([60,64,67,71],B(13),B(14)-B(13)+.4,.16,3);[pluck(n,B(13)+.1+i*.28,.2,1.5) for i,n in enumerate((76,79,83,84))]
magico(B(14)-.05,B(14)+2.3,1.2);[tick(B(14)+.5+k*.16,.35,2200) for k in range(8)];aura(B(14)+2.36,.24);[ding(B(14)+2.5+k*.25,(84,88,91,96,91,96,100)[k],.2) for k in range(7)];alegre(B(14)+2.35,B(15)-.1,1)
curioso(B(15)-.05,B(16)-.05,1.2);tum(B(15),1.3);boing(B(15)+.7,.35)
stab(B(16),.45);tum(B(16),1.6);[pop(B(16)+k*.1,350+k%2*150,.35) for k in range(6)]
alegre(B(17)-.05,DUR-.35,1.2);splash(B(17)+1.45,1);ding(B(17)+1.5,84,.3);sino(B(17)+1.9,(76,79,84),.22);tum(DUR-.5,.9)
