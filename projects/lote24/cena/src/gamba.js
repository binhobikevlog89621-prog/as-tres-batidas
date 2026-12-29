const A=bicho({cor:'#b8bcc8',bar:'#f4f0ea',mem:'#6a6a78',masc:'#fbf8f4',or:{t:'red',k:.3,x:.68,y:.86,c:'#3a3440'},foc:{c:'#fbf8f4',n:.17,nc:'#ff8aa0',w:.8,h:.6,d:1.1},extra:(g,C)=>{g.rb=rabo(C,[[0,-.6,-.8],[.9,-.8,-1],[1.5,-.2,-.9],[1.3,.5,-.8]],.13,.06,mat('#ffb0b8'));g.lg=add(SP(.16).scale(.8,1.6,.35),mat('#ff6a8a'),[.12,-.72,1.32],.02,C);g.lg.visible=false}});
const O=coiote();const X_=[-1,1].map(q=>feito(g=>{for(const r of[-1,1]){const b=ns_(add(CP(.05,.36),bas('#1c1220'),[0,0,0],0,g));b.rotation.z=r*.785}}));function ns_(o){o.castShadow=false;return o}
const morto=(t,x=0,y=0,k=1.25,o={})=>{at(A,t,{x,y:y-.35*k,rz:1.35,k,...o},{olho:.05,boca:.55});A.lg.visible=true;A.f.visible=true;};
const viv=(...a)=>{A.lg.visible=false;at(A,...a)};
filme({id:'gamba',cores:{a:'#8fe4ff',b:'#ffb04a'},capa:{e:'mato',m:'ver',t:['ELE NÃO','MORREU!'],c:[0,1.1,9.6,0,-.1,0],d:t=>{at(O,t,{x:1.3,y:.3,k:1.75,r:-.25,z:-1},fac('susto',.4,{px:-.7,py:-.7}),{b:.5});morto(t,-.5,.1,1.25,{z:1.4})}},cenas:[
{a:1,e:'mato',s:'pop@.2 boom@.9',tx:'MORRE DE/MENTIRA!|r@.7',c:'p',tr:.05,d:(f,u,t)=>{f<.75?viv(t,{k:1.35,x:-.2},fac('susto',.6),{b:1.2}):morto(t,0,0,1.35,{rz:L(0,1.35,ss(f,.75,1))})}},
{a:2,e:'mato',m:'ver',c:'c',s:'stab@.1',tr:.04,d:(f,u,t,b)=>at(O,t,{x:.1,k:1.4},fac('bravo',b('b')),{b:1+.2*sin(t*8)})},
{a:3,e:'mato',c:'c',s:'heart@.2 heart@.8',d:(f,u,t,b)=>viv(t,{k:1.35,tre:.02,rz:u>.7?.3*(u-.7):0},fac('pavor',b('a')),{bd:.2,be:.3,fr:.9})},
{a:4,e:'mato',m:'som',tx:'APAGOU!|b@3',s:'whoosh@2.9 boom@3.1',tr:.02,d:(f,u,t)=>{const k=ss(u,.7,.8);at(O,t,{x:1.7,r:-.5,k:1.3,z:-.6},fac(k>.5?'susto':'bravo',.2,{px:-1}),{b:.6});if(k>0)morto(t,-1,0,1.05,{rz:1.35*k,z:.6});else viv(t,{x:-1,k:1.05,z:.6,tre:.015},fac('pavor'),{b:.9})}},
{a:5,e:'mato',c:[0,3.4,7,0,-.9,0],s:'pop@1 pop@2 ding@2.6',tx:'CAI... BOCA.../LÍNGUA!|p@2.2',d:(f,u,t)=>morto(t,0,0,1.45)},
{a:6,e:'mato',m:'ver',c:'c',tx:'NÃO É TEATRO|r',s:'stab@.2',d:(f,u,t)=>{morto(t,0,.2,1.4)}},
{a:7,e:'mato',m:'noi',tx:'DESMAIO!|c@1',s:'pop@.3 tick@1.2 tick@1.6',d:(f,u,t)=>{morto(t,0,0,1.35);for(let i=0;i<3;i++){const a=t*3+i*2.1;pov(ES[i],-1.4+cos(a)*.7,GR+2.4+sin(a)*.2,.8+sin(a)*.6,.7,a)}}},
{a:8,e:'mato',m:'som',c:'d',tx:'E TEM MAIS...|w',s:'boom@.3',d:(f,u,t)=>{morto(t,-.4,0,1.3);at(O,t,{x:1.5,k:1.35,r:-.5,rx:.25,z:-.7},fac('esperto',0,{px:-1,py:-.6}))}},
{a:9,e:'mato',m:'ver',tx:'CHEIRO DE/CARNIÇA!|g@1.6',s:'sw@.5 pop@.8 pop@1.2 pop@1.6',d:(f,u,t)=>{morto(t,-.2,0,1.3);jorra(1.0,GR+.3,.7,t,{c:['#8ad84a','#b8f06a','#6ab83a'],n:44,k:1.7,h:4,w:1.6});}},
{a:10,e:'mato',c:'c',s:'stab@.1',tr:.05,d:(f,u,t,b)=>{at(O,t,{k:1.4,tre:.02},{olho:f>.5?.05:1.3,sob:-.5,sobY:.8,boca:b('b')},{fr:1.6,b:-.2});jorra(-1.4,GR,1.3,t,{c:['#8ad84a','#b8f06a'],n:24,k:1.2,h:4,w:1})}},
{a:11,e:'mato',m:'por',s:'whoosh@.6',d:(f,u,t)=>{morto(t,-.7,0,1.1,{z:.9});at(O,t,{x:L(1,4.6,u),z:-1-u*2,r:1.3,k:1.2,pul:.12},fac('triste'),{an:13})}},
{a:12,e:'mato',m:'noi',tx:'ATÉ 4 HORAS!|b@1.6',s:'tick@.4 tick@.8 tick@1.2 tick@1.6 ding@2',d:(f,u,t)=>{morto(t,-.2,0,1.25);pov(RL,1.2,1.7,-.2,1);RL.p.rotation.z=-f*7}},
{a:13,e:'mato',c:'c',s:'pop@.9 pop@1.4',d:(f,u,t)=>{morto(t,0,.1,1.4);A.or[0].rotation.z=u>.4?.5*sin(t*22):0}},
{a:14,e:'mato',c:'c',d:(f,u,t,b)=>{viv(t,{k:1.3,y:-.4,rz:.5},{olho:.65,px:sin(t*5),boca:b('a')},{b:.2})}},
{a:15,e:'mato',tx:'TÁ TUDO BEM!|g@.8',s:'pop@.2 ding@.9',d:(f,u,t)=>viv(t,{x:L(-1.8,1.8,u),r:.9,k:1.25,pul:.12},fac('feliz',0),{an:10,b:.3})},
{a:16,e:'sala',c:'p',s:'ding@.2 ding@.35 ding@.5',d:(f,u,t,b)=>{viv(t,{k:1.3},fac('ri',b('a')),{b:1.7});explode(0,1.2,-.3,f-.1,{n:50,v:1.4,d:1.6});}},
{a:17,e:'mato',tx:'E VOCÊ?|b/JÁ FEZ ISSO?',s:'pop@.1',d:(f,u,t)=>{u>.55?morto(t,0,0,1.3,{rz:1.35*ss(u,.55,.62)}):viv(t,{k:1.3},fac('esperto'),{bd:1.6+sin(t*8)*.3})}}]});
const ES=[0,1,2].map(()=>feito(g=>{const h=new T.Shape();for(let i=0;i<10;i++){const r=i%2?.16:.36,a=i*PI/5+PI/2;h[i?'lineTo':'moveTo'](cos(a)*r,sin(a)*r)}add(new T.ExtrudeGeometry(h,{depth:.1,bevelEnabled:false}),mat('#ffe14a'),null,.03,g)}));
const RL=feito(g=>{add(new T.CylinderGeometry(.8,.8,.2,36).rotateX(PI/2),mat('#fff'),null,.05,g);add(new T.TorusGeometry(.8,.09,10,40),mat('#ff5a5a'),[0,0,.08],.03,g);g.p=new T.Group();g.p.position.z=.16;g.add(g.p);caixa(.08,.62,.05,'#222',[0,.28,0],g.p,0);caixa(.09,.38,.05,'#222',[0,.16,.01],g,0).rotation.z=.9});
