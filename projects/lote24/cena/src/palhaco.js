const pal=(x={})=>peixe({cor:'#ff8a2a',nad:'#ff9a3a',pt:'#2a1a20',iris:x.iris||'#1c1220',fx:[[.92,.34,'#fff'],[1.62,.3,'#fff'],[2.42,.26,'#fff'],[.88,.04,'#2a1a20'],[1.26,.04,'#2a1a20'],[1.58,.04,'#2a1a20'],[1.92,.04,'#2a1a20']],extra:x.extra});
const FE=pal({iris:'#3a2a8a',extra:(g,C)=>{cilios(C,.24,1.12,.36);laco(C,.5,.95,.4)}}),A=pal(),P1=pal(),P2=pal(),P3=pal();const LC=feito(g=>laco(g,.01,0,0));
const AN=feito(g=>{for(let i=0;i<46;i++){const a=rnd()*6.28,r=Math.sqrt(rnd())*2.4,x=cos(a)*r,z=sin(a)*r*.6,h=1+rnd()*.9;garg([[x,0,z],[x*1.06,h*.5,z],[x*1.2+rnd()*.2,h,z]],.15,.13,mat(['#c88aff','#e0a8ff','#a86ae8'][i%3]),g,.03,8);add(SP(.18,14,10),mat('#ffb0f0'),[x*1.2+.1,h,z],.028,g)}});
const an=(t,x=0,z=-1,k=1)=>{pov(AN,x,GR-.1,z,k,0,sin(t*1.6)*.05)};
filme({id:'palhaco',cores:{a:'#ffd23c',b:'#ff9ad0',c:'#8fe4ff'},capa:{e:'mar',m:'dia',t:['ELE VIROU','ELA!'],c:[0,.6,9.2,0,-.2,0],d:t=>{an(t,0,-1.6,1.2);at(FE,t,{x:.75,k:1.5,y:.35,r:-.25},fac('esperto',.3));at(A,t,{x:-1.45,k:.85,y:.1,r:.5,z:1.2},fac('pavor',.6,{px:.8}))}},cenas:[
{a:1,e:'mar',s:'whoosh@.6 ding@1.5',tx:'MACHO...|c/VIRA FÊMEA?!|r@1.3',c:'p',d:(f,u,t)=>{an(t);at(u<.55?A:FE,t,{k:1.35,y:.5,r:u<.55?-.2+u*8:0},fac(u<.55?'normal':'esperto',.2));if(u>.5)brilha(0,.2,1,(u-.5)*2)}},
{a:2,e:'mar',tx:'PEIXE-/PALHAÇO|b',c:'l',s:'pop@.1',d:(f,u,t)=>{an(t);at(A,t,{x:L(-2.4,.4,u),k:1.2,y:.6+sin(t*4)*.12,r:.7},fac('feliz'),{vn:14})}},
{a:3,e:'mar',m:'por',tx:'VENENO!|r@2',s:'pop@.3 stab@2.1',d:(f,u,t)=>{an(t,0,0,1.15);[A,P1,P2,P3].forEach((p,i)=>at(p,t,{x:[-1.5,-.3,1,2][i],k:[1,.75,.65,.5][i],y:.9+sin(t*3+i)*.15,r:sin(t+i)*.5,z:-.4},fac('feliz')))}},
{a:4,e:'mar',c:'c',s:'boom@.1',d:(f,u,t,b)=>{an(t,0,-1.4);at(A,t,{k:1.25,y:.4},fac('bravo',b('a')),{b:.5})}},
{a:5,e:'mar',tx:'A CHEFE|p@1',s:'boom@1 ding@1.1',d:(f,u,t)=>{an(t,0,-1.6);at(FE,t,{k:L(.6,1.55,ss(u,.2,.5)),y:.5,x:0,z:-.3},fac('esperto'),{b:.3});at(P1,t,{x:-1.8,k:.55,y:.1,z:1,r:.5},fac('pavor'));at(P2,t,{x:1.8,k:.5,y:.1,z:1,r:-.5},fac('pavor'))}},
{a:6,e:'mar',m:'ver',c:'c',s:'stab@.05',tr:.06,d:(f,u,t,b)=>{at(FE,t,{k:1.4,y:.35},fac('bravo',b('b')),{b:.5})}},
{a:7,e:'mar',tx:'O MARIDO|c@.8',s:'pop@.6',d:(f,u,t)=>{an(t,0,-1.6);at(FE,t,{x:1,k:1.35,y:.5,r:-.4},fac('esperto'));at(A,t,{x:-1.3,k:.95,y:.3,r:.4,z:.6},fac('normal',0,{px:.8}))}},
{a:8,e:'mar',c:'c',s:'tick@.1',d:(f,u,t,b)=>at(A,t,{k:1.3,y:.4,rx:.15*sin(t*12)},fac('pavor',b('a')),{b:1})},
{a:9,e:'mar',m:'som',tx:'SUMIU...|w@1.1',s:'whoosh@.7 boom@1.1',c:'l',d:(f,u,t)=>{an(t);at(A,t,{x:-1.1,k:.95,y:.5,r:.4},fac('normal',0,{px:1}));if(u<.75)at(FE,t,{x:1+u*u*8,k:1.3*(1-u*.4),y:.6,z:-u*6,r:1.3},fac('normal'),{vn:18})}},
{a:10,e:'mar',m:'noi',c:'p',s:'pluck@.2',d:(f,u,t,b)=>{an(t,0,-1.4);at(A,t,{k:1.15,y:.4,r:sin(t*3)*.5},fac('triste',b('a')))}},
{a:11,e:'mar',m:'ver',c:'c',tx:'PERA AÍ...|b@.4',s:'sw@.3 boom@1',d:(f,u,t)=>{at(A,t,{k:1.2+.05*sin(t*22),y:.4,tre:.02},fac('pavor'));brilha(0,.2,1,(f%1),.7)}},
{a:12,e:'mar',m:'por',s:'sw@.2 boom@.9 boom@1.6 ding@2.6 ding@2.75',tx:'NOVA FÊMEA!|p@2.6',c:'l',d:(f,u,t)=>{an(t,0,-1.8);const k=L(.95,1.6,ss(u,.08,.65))+sin(t*20)*.03*(u<.65);if(u<.7)at(A,t,{k,y:.5,r:u*14},fac('pavor'));else at(FE,t,{k,y:.5,r:0},fac('ri',.4));brilha(0,.4,.8,(u-.68)*3.2,1.2)}},
{a:13,e:'mar',m:'ver',c:'c',s:'stab@.05 boom@.1',tr:.05,d:(f,u,t,b)=>at(FE,t,{k:1.4,y:.35},fac('esperto',b('a')),{b:.7})},
{a:14,e:'mar',tx:'PROMOVIDO!|g@1.4',s:'pop@.6 pop@1 ding@1.5',d:(f,u,t)=>{an(t,0,-1.6);at(FE,t,{x:1.1,k:1.35,y:.5,r:-.4},fac('feliz'));at(P1,t,{x:-1.1,y:.2+u*.4,k:L(.5,.95,ss(u,.3,.7)),r:.4,z:.5},fac('susto',.2,{px:.7}));explode(-1.1,.8,.6,f-1.5,{})}},
{a:15,e:'mar',c:'c',s:'ding@.1 ding@.25',d:(f,u,t,b)=>{at(P1,t,{k:1.25,y:.45,pul:.2},fac('ri',b('c')),{b:.8});explode(0,.6,0,f,{n:40,v:1.4})}},
{a:16,e:'mar',m:'som',tx:'SEM VOLTA|r@.4',s:'boom@.4',d:(f,u,t)=>{an(t,0,-1.6);at(FE,t,{k:1.4,y:.5,r:sin(t)*.2},fac('esperto'))}},
{a:17,e:'mar',tx:'JÁ SABIA/DESSA?|b',s:'pop@.1',d:(f,u,t)=>{an(t,0,-1.6);at(FE,t,{x:.7,k:1.25,y:.5,r:-.2},fac('feliz',.1));at(P1,t,{x:-1.2,k:.9,y:.3,r:.3,z:.6},fac('feliz',.1))}}]});
