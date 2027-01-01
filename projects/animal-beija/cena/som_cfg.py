exec(open('bicho_som.py').read())
def pio(t,g=.2):
    for k in range(3):put(x,sw(2300,3300,.07),t+k*.12,g)
def poe(t,f=420):pop(t,f,.6);tick(t+.03,.7,1500);boom(t,1.1);ding(t+.05,84,.15)
def zum(a,b,g=.1,f=62):
    q=T(b-a);put(m,(np.sign(np.sin(6.2832*f*q))*.35+np.sin(6.2832*f*2*q)*.4)*(.7+.3*np.sin(q*50))*np.minimum(1,np.minimum(q*6,(b-a-q)*6)),a,g)
def aura(t,g=.16):[ding(t+k*.045,76+k*4,g) for k in range(6)];whoosh(t-.05,.4,.7);boom(t,1.2)
poe(.02,500);stab(.04,.25);aura(.06,.14);zum(.05,B(2)-.1,.1,48);alegre(.1,B(2)-.05,1.1)
alegre(B(2)-.02,B(3)-.1,1);poe(B(2)+.9,380);poe(B(2)+1.75,560)
put(x,sw(900,140,.22),B(3)-.08,.4);tum(B(3)+.16,2.3);stab(B(3)+.17,.5);errado(B(3)+.3,.4);[ding(B(3)+.4+k*.12,90-k%2*5,.1) for k in range(5)]
curioso(B(4)-.05,B(5)-.1,1.1);[whoosh(B(4)+k*.604,.3,.4) for k in range(5)];[errado(B(4)+.5+k*1.2,.22) for k in range(2)]
curioso(B(5)-.05,B(5)+1.2,1);[tick(B(5)+.3+k*.09,.7,900+k%2*400) for k in range(9)];aura(B(5)+1.25,.2);alegre(B(5)+1.3,B(6)-.1,1);[whoosh(B(5)+1.4+k*.48,.4,.35) for k in range(5)]
curioso(B(6)-.05,B(7)-.1,1);put(x,sw(700,250,1.5),B(6)+.1,.16);[whoosh(B(6)+k*.3,.25,.35) for k in range(6)]
put(x,sw(160,1500,2.2),B(7)+.1,.22);[tick(B(7)+2.2*(1-.94**k),.45,1200) for k in range(45)];zum(B(7)+.9,B(9),.16,80);tum(B(7)+2,1.6)
aura(B(8),.26);alegre(B(8)-.05,B(9)-.1,1.3);pio(B(8)+.1)
errado(B(9)+.1,.35);put(x,sw(800,160,1.1),B(9)+.1,.2);[tick(B(9)+.3+k*.25,.7,700) for k in range(4)];curioso(B(9),B(10)-.1,.7)
poe(B(10)+.5,300);tum(B(10)+.52,2);rug=[boing(B(10)+.5+k*.5,.3) for k in range(2)];alegre(B(10)+.5,B(11)-.1,1.1);zum(B(10),B(11),.08,80)
[heart(B(11)+.1+k*.25,1.25) for k in range(12)];curioso(B(11)-.05,B(12)-.1,1.1);put(x,sw(300,1400,2),B(11)+.4,.12)
errado(B(12),.5);put(x,sw(700,180,.8),B(12),.3);tum(B(12),1.5)
alegre(B(13)-.05,B(14)-.1,1.05);[(tick(B(13)+.2+k*.2,.6,2400),pop(B(13)+.22+k*.2,600+k%4*90,.28)) for k in range(16)];put(x,ns(.5,1)*np.exp(-T(.5)*6),B(13)+.1,.3)
curioso(B(14)-.05,B(14)+1.4,1);poe(B(14)+.35,700);alegre(B(14)+1.45,B(15)-.1,1.1);[tick(B(14)+1.55+k*.07,.55,1900+k%2*700) for k in range(32)]
curioso(B(15)-.05,B(16)-.1,1);put(x,sw(600,180,1.5),B(15)+.1,.2);errado(B(15)+.3,.3)
[tick(B(16)+.05+k*.17,1,2600) for k in range(4)];put(x,ns(.12,1)*np.exp(-T(.12)*30),B(16)+.74,.9);tum(B(16)+.75,2);stab(B(16)+.76,.45);pop(B(16)+.8,900,.5);curioso(B(16)+.9,B(17)-.1,1)
pio(B(17),.25);[(pop(B(17)+k*.12,300+k%2*120,.35),tick(B(17)+k*.12,.5,900)) for k in range(10)];alegre(B(17)-.05,B(18)-.1,1.1)
aura(B(18)+.1,.26);alegre(B(18),B(19)-.1,1.1);sino(B(18)+.3,(84,88,91,96),.14)
magico(B(19)-.05,B(20)-.1,.9);put(x,sw(900,200,1),B(19)+.6,.2);tum(B(19)+.7,1.6)
horror(B(20)-.05,B(21)-.05);[heart(B(20)+.2+k*.45,1) for k in range(9)];[tick(B(20)+k*.5,.5,900) for k in range(8)];errado(B(20)+2.6,.4)
magico(B(21)-.05,B(22)-.1,.6);[(ding(B(21)+k*.64,72+(k==2)*12,.4),tum(B(21)+k*.64,1.2)) for k in range(3)];[tick(B(21)+k*.16,.6,1700) for k in range(12)]
horror(B(22)-.05,B(22)+2);nhe=creak(B(22)+.8,1.1,.2);put(x,ns(.1,2)*np.exp(-T(.1)*35),B(22)+2.04,1);tum(B(22)+2.05,2.5);put(x,sw(1200,40,1.1),B(22)+2.06,.4)
tt=B(23)+.1;dd=.24
while tt<B(25)+.2:
    heart(tt,1.15);dd=min(1.15,dd*1.14);tt+=dd
pad([57,60,64],B(23),B(25)-B(23),.13,3)
put(x,ns(2.6,20)*np.sin(np.pi*T(2.6)/2.6),B(24),.3);sino(B(24)+.1,(93,91,88,86),.14);tum(B(24)+1.4,1.6);stab(B(24)+1.42,.3)
magico(B(25)-.05,B(25)+2.4,1.3);put(x,sw(120,1300,2.2),B(25)+.2,.2);[tick(B(25)+1.1+k*.04,.4,1300+k%2*300) for k in range(32)];aura(B(25)+2.43,.3);tum(B(25)+2.43,2.3);stab(B(25)+2.44,.4);alegre(B(25)+2.45,B(26)-.05,1.3);zum(B(25)+2.45,B(26),.13,80)
alegre(B(26)-.05,B(27)-.1,1.1);pio(B(26)+.05,.2);tick(B(26)+.8,.9,2600)
magico(B(27)-.05,B(27)+1.3,1.3);put(x,sw(250,1500,1.3),B(27),.2);aura(B(27)+1.33,.32);tum(B(27)+1.33,2.4);stab(B(27)+1.34,.35);alegre(B(27)+1.35,B(28)-.05,1.4)
magico(B(28)-.05,B(29)-.05,1.3);zum(B(28),B(29),.07,80);sino(B(28)+.9,(79,84,88,91),.18)
alegre(B(29)-.05,DUR-.4,1.15);pop(B(29)+1.3,560,.5);sino(B(29)+1.8,(76,79,84),.24);tum(DUR-.6,.9)
