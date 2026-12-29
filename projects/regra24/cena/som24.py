src=open('som15.py').read();exec(src[:src.index('MUS={')])
MUS={'chuva':'mist1 triste6 feliz14 triste17','espantalho':'mist1 horror6 feliz15 mist19','chorar':'feliz1 mist2 triste6 horror9 triste11 feliz16','fila':'mist1 triste7 mist9 feliz14','metro':'mist1 horror5 feliz13 mist17 triste19','esconde':'mist1 triste9 mist13 feliz15 triste17','sonhos':'mist1 triste7 mist10 feliz13','tv':'mist1 feliz3 mist5 horror8 feliz16 horror17','parede':'mist1 horror8 triste10 feliz16','irmao':'feliz1 mist5 triste10 horror13 feliz17','neblina':'mist1 horror12 mist20','borracha':'feliz1 mist4 horror6 triste7 mist12 feliz16','lua':'mist1 horror7 triste14 feliz16 horror18','poco':'feliz1 mist5 horror9 triste11 feliz17','dente':'mist1 horror9 feliz14','jaqueta':'feliz1 mist6 horror10 mist13 feliz15 triste17 feliz19','robo':'mist1 horror6 mist9 horror15 triste18','vidas':'mist1 horror6 triste9 mist11 triste14 feliz18','segredo':'feliz1 mist4 horror7 triste12 feliz16','contrario':'feliz1 triste6 feliz10 triste14 feliz17','fio':'feliz1 mist5 triste8 mist12 feliz15','mapa':'mist1 horror5 mist13 horror16','livro':'mist1 feliz2 mist4 triste10 feliz17','nome':'mist1 mist4 horror7 feliz8 triste11 feliz13 triste14'}
EXT={'chuva':[(tick,3,.5,.4,900)],'espantalho':[(creak,6,0,1.2,.3),(boom,12,.1,1)],'chorar':[(ding,8,.7,96)],'metro':[(creak,15,0,1.6,.4),(boom,17,.5,.7)],'esconde':[(creak,14,0,1.8,.35),(brilhos,15,1.2),(brilhos,17)],'sonhos':[(brilhos,2),(brilhos,15),(brilhos,16)],'tv':[(tel,8,0,1),(stab,17,.9)],'parede':[(estouro,8,.3),(estouro,8,.8),(quebra,8,1.2),(brilhos,15)],'irmao':[(brilhos,2),(estouro,3)],'neblina':[(whoosh,3,0,1.8,.4),(tel,17,0,2),(boom,16)],'borracha':[(whoosh,2,.3,.9,.3),(whoosh,6,.2,1.2,.4),(brilhos,14,.4)],'lua':[(ding,1,.7,72),(whoosh,7,0,1.5,.3),(ding,17,.3,79),(stab,19,1.1)],'poco':[(ding,2,0,91),(queda,2,.6),(brilhos,7),(queda,13,.5)],'dente':[(tick,10,.2,.5,160),(tick,10,.7,.5,160),(brilhos,15,.2),(ding,17,.2,91)],'jaqueta':[(brilhos,1,.7),(pop,2),(pop,4),(estouro,5,.5),(pop,7),(prt,12),(prt,13,1.1),(prt,13,1.7),(brilhos,16)],'robo':[(tick,7,0,.4,1200),(tick,7,.5,.4,1200),(ding,17,0,60),(brilhos,19)],'vidas':[(ding,1,.3,76),(ding,1,.6,79),(ding,1,.9,84),(queda,3),(estouro,4,.6),(estouro,7,.2),(queda,7,.5),(brilhos,10,.3)],'segredo':[(pop,1),(boom,7),(boom,8),(whoosh,15,.1,1.2,.4),(ding,16,.4,96)],'contrario':[(brilhos,1),(brilhos,17)],'fio':[(brilhos,2),(ding,10,.1,84),(ding,10,.5,88),(brilhos,15)],'mapa':[(tick,1,.5,.4,700),(tick,5,.3,.5,140),(boom,6),(creak,11,.2,1,.35),(stab,18,.7)],'livro':[(whoosh,2),(whoosh,3),(ding,18,1.4,91)],'nome':[(tick,2,.2,.5),(tick,2,.7,.5),(tick,2,1.2,.5),(creak,7,0,1.8,.35),(brilhos,8),(tick,14,0,.6),(tick,14,.5,.6),(brilhos,15,.8),(creak,17,.2,1.6,.25)]}
pg=open(f'js/{K}.js').read()
for ln in pg.split('\n'):
    mt=re.match(r'(S|regra)\((\d+),',ln)
    if not mt:continue
    n=int(mt[2]);b=B(n)
    if n>1:whoosh(b-.2,.26,.2)
    if mt[1]=='regra':boom(b,.8);tick(b+.05,.3,300);continue
    T_=re.search(r"T:\['([^']*)','[^']*'(?:,\{([^}]*)\})?",ln);sh=re.search(r"[,{]sh:(-?[\d.]+)",ln);med="g:'m'" in ln
    if sh and abs(float(sh[1]))>=2:boom(max(0,b-.03),.8)
    if T_:
        d=re.search(r'd:([\d.]+)',T_[2] or '');u=b+float(d[1] if d else .3)
        (stab(u,.26) if med else pop(u));boom(u,.35) if n==1 else None
        if not med:ding(u+.03,88,.14)
q_=[(re.match('[a-z]+',x)[0],int(re.search(r'\d+',x)[0])) for x in MUS[K].split()]
for i,(k,n) in enumerate(q_):
    a=0 if n==1 else B(n)-.1;b=B(q_[i+1][1])-.15 if i+1<len(q_) else DUR-.35;{'mist':mist,'horror':horror,'triste':triste,'feliz':feliz}[k](a,b)
for f in EXT.get(K,[]):
    o=f[2] if len(f)>2 else 0;f[0](max(0,B(f[1])+o-.03),*f[3:])
if K in('chuva',):
    for a,b in((0,B(12)),(B(15),DUR)):q=T(b-a);put(x,ns(b-a,3)*.05*np.minimum(1,q*2)*np.minimum(1,(b-a-q)*2),a,1)
CO={'espantalho':(9,12),'metro':(9,13),'tv':(8,14),'neblina':(12,17),'dente':(9,12),'lua':(7,11),'mapa':(6,12),'robo':(14,18),'vidas':(7,9),'irmao':(12,16),'esconde':(13,15),'poco':(8,11)}
if K in CO:coracao(B(CO[K][0]),B(CO[K][1]))
PS={'espantalho':(8,9),'metro':(3,4),'fila':(14,15),'jaqueta':(13,14),'borracha':(12,13),'irmao':(15,16),'mapa':(8,11),'nome':(14,16)}
if K in PS:passos(B(PS[K][0]),B(PS[K][1]),.24 if K!='mapa' else .5)
