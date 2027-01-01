exec(open('som_kit.py').read())
sopra(0,.8,.25);[tick(.05+k*.07,.4,2200) for k in range(9)];splat(.72,.9);stab(.74,.4);boing(.8,.35);curioso(.75,B(2)-.05,1)
cur(2,1.1);errado(B(2)+.25,.28);ale(3);stab(B(3)+.3,.35);splat(B(3)+.5,.4)
cur(4);[(nhac(B(4)+.9+k*.393,.6),ding(B(4)+.9+k*.393,90,.15)) for k in range(5) if B(4)+.9+k*.393<B(5)-.1]
ale(5);[nhac(B(5)+.02+k*.476,.9) for k in range(6) if B(5)+k*.476<B(6)-.1]
ale(6);[nhac(B(6)+.15+k*.3,.5) for k in range(4) if B(6)+k*.3<B(7)-.2]
cur(7,1.1);[nhac(B(7)+.02+k*.449,1) for k in range(7) if B(7)+k*.449<B(8)-.1];aura(B(7)+(B(8)-B(7))*.55,.2)
cur(8);sobe(B(8)+.3,.8,200,900,.25);splat(B(8)+1.15,1);stab(B(8)+1.17,.35);sopra(B(8)+1.2,1.2,.35)
ale(9);sopra(B(9)+.1,1.4,.25)
cur(10);sobe(B(10)+.2,1.8,180,1300,.25);[tick(B(10)+.2+k*.12,.5,700+k*50) for k in range(15)];aura(B(10)+2,.25)
cur(11,1.1);stab(B(11)+.15,.3)
magico(B(12)-.05,B(13)-.1,1);bolhas(B(12)+.9,10,.15);boing(B(12)+1.3,.5);pop(B(12)+1.32,200,1)
cur(13,1.1);errado(B(13)+.02,.3)
ale(14);rolha(B(14)+.9);aura(B(14)+.95,.2)
ale(15,1.25);sino(B(15)+.75,(76,79,84,88),.2);fim(16)
