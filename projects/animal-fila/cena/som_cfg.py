exec(open('som_kit.py').read())
sobe(0,.55);rolha(.6);stab(.62,.45);whoosh(.58,.5,.9);splat(1.05,.6);curioso(.7,B(2)-.05,1)
cur(2,1.1);errado(B(2)+.25,.25);ale(3);pop(B(3)+.55,600,.5)
cur(4);D=(B(5)-B(4))*.55;rolha(B(4)+D);aura(B(4)+D+.02,.18)
cur(5);sobe(B(5)+.15,1.4,140,700,.25);stab(B(5)+(B(6)-B(5))*.5,.35)
cur(6,1.1);[boing(B(6)+.1+k*.5,.3) for k in range(5) if B(6)+k*.5<B(7)-.3]
sobe(B(7),.5,900,200,.3);boom(B(7)+.55,1.1);aura(B(7)+.6,.3);magico(B(7)+.6,B(8)-.1,1)
ale(8);[pop(B(8)+k*.3,420+k*130,.8) for k in range(4)]
stab(B(9),.45);errado(B(9)+.05,.3);cur(9,1.1)
ale(10,1.25);[(sobe(B(10)+1+k*.52,.3,300,900,.2),rolha(B(10)+1.42+k*.52)) for k in range(4)]
medo(B(11),B(13)-.1);stab(B(12),.5);[splat(B(12)+k*.2,.4) for k in range(5)]
cur(13,.9);errado(B(13)+.95,.3)
cur(14);rolha(B(14)+.4);stab(B(14)+.45,.3)
ale(15,1.25);aura(B(15)+.45,.3);fim(16)
