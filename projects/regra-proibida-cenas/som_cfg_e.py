def zum(a,b,g=.05):q=T(b-a);put(x,(S(60,q)+.6*S(120,q)+.3*S(181,q))*np.minimum(1,q*3)*np.minimum(1,(q[-1]-q)*3),a,g)
zum(0,B(15),.09);horror(0,B(13)-.05)
for a in(.0,.3,.6):ding(a,76,.22)
boom(.62,.9);stab(.62,.2);whoosh(B(2)-.15);boom(B(2)+.6,.6);whoosh(B(3)-.15);boom(B(3),.4)
q=T(1.1);put(x,ns(1.1,24)*np.sin(np.pi*q/1.1),B(4)+.05,.35);ding(B(4),72,.3)
for k in range(4):tick(B(5)+.15+k*.48,.6,140);boom(B(5)+.15+k*.48,.18)
for k in range(9):tick(B(6)+.2+k*.4,.2,1800)
for a in np.arange(B(8),B(13)-.1,.62):heart(a,.7)
whoosh(B(9)-.2);stab(B(10)-.05,.22);boom(B(12)+.2,.8)
stab(B(13)-.05,.3);boom(B(13)-.05,1)
for k in range(24):tick(B(14)+k*.066,.22,1200+k*50)
i=0
while B(15)+i*.15<B(17)-.15:
    z=T(.2);put(m,np.sin(6.2832*(56*z+4*(1-np.exp(-z*35))))*np.exp(-z*17),B(15)+i*.15,.4);pluck([57,60,64,69,72,76,81,84][min(7,i//3)],B(15)+i*.15,.12,.3);i+=1
q=T(.8);put(x,ns(.8,24)*np.sin(np.pi*q/.8),B(17)+.05,.4);boom(B(17)+.85,1);horror(B(17),38.6)
for a in(.1,.75,1.2):heart(B(18)+a,.8)
put(x,sw(300,90,1.0),B(18)+.5,.3)
zum(B(19),38.6,.09);ding(B(20)+.3,76,.3);q=T(1);put(x,ns(1,24)*np.sin(np.pi*q),B(20)+.35,.25);stab(B(22)-.05,.2);boom(B(21),.8)
