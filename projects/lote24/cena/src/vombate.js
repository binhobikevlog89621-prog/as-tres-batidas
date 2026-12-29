const A=bicho({cor:'#9a6b4a',bar:'#d8b088',mem:'#7d5438',or:{t:'red',k:.26,x:.6,y:.9},foc:{c:'#c89a74',n:.2,w:1.2},sc:[1.08,1.02,1]});
const V=bicho({cor:'#b08a6a',bar:'#ecd0ac',mem:'#8d6a4c',or:{t:'red',k:.26,x:.6,y:.9},foc:{c:'#dcb894',n:.2,w:1.2},sc:[1.05,1,1],iris:'#3a2a6a'});
const cubo=()=>feito(g=>{caixa(.62,.62,.62,'#8a5a30',[0,0,0],g,.045);for(const q of[[.12,.1],[-.14,-.08],[.05,-.17]])add(SP(.05,8,6),mat('#6a4220'),[q[0],q[1],.31],0,g)});const Q=[...Array(16)].map(cubo);
const PE=feito(g=>{const o=add(RO[1],mat('#9aa0b0'),[0,0,0],.05,g);o.scale.set(1.5,.75,1.1)});
const IN=feito(g=>{const m=mat('#ff9ab0');garg([[-3.4,1.9,0],[-1.2,1.5,0],[1.6,2,0],[2.2,.9,0],[-.6,.5,0],[-2.2,-.2,0],[-.6,-1,0],[3.4,-.9,0]],.42,.46,m,g,.06,70)});
const pil=(n,x,y,z,k=1)=>{for(let i=0;i<n;i++){const l=i<4?0:i<7?1:i<9?2:3,j=[i,i-4,i-7,i-9][l];pov(Q[i],x+(j-(3-l)/2)*.72*k,y+.31*k+l*.64*k,z,k,(i%3-1)*.08)}};
K.filme({id:'vombate',cores:{a:'#ffd23c',b:'#a8e8ff'},capa:{e:'mato',m:'ver',t:['COCÔ','QUADRADO!'],c:[0,.7,9.4,0,-.2,0],d:t=>{at(A,t,{x:-.5,k:1.6,r:.12,z:-.4},fac('susto',.5,{px:.6,py:-.5}),{b:.7});pil(9,1.5,GR+.1,1.2,.95)}},cenas:[
{a:1,e:'mato',m:'dia',s:'pop@.2 boom@.9 pop@1.15 pop@1.4',tx:'COCÔ/QUADRADO?!|r@.7',c:'p',d:(f,u,t,b)=>{at(A,t,{x:-.4,r:.5+.1*sin(t*20)*(f<.9),k:1.35,sq:f>.8?1-.12*Math.exp(-(f-.8)*6):1},fac(f<.8?{olho:.3,sob:.6,sobY:-.2}:'ri',.1),{b:.4});for(let i=0;i<3;i++){const g=f-.85-i*.25;if(g>0)pov(Q[i],1.2+i*.35,GR+.35+K.max(0,sin(g*9)*.5*Math.exp(-g*3))+(i===2?.62:0)-(0),1.1,1,g*2*Math.exp(-g*2))}}},
{a:2,e:'mato',m:'ver',c:'c',s:'ding@.8',d:(f,u,t,b)=>{at(A,t,{k:1.3,x:-.3},fac(f>.9?'esperto':'susto',b('a')),{b:.9});pil(4,1.2,GR,1,.8)}},
{a:3,e:'mato',c:'l',tx:'VOMBATE|b/AUSTRÁLIA',d:(f,u,t)=>{at(A,t,{x:L(-2.6,.2,u),r:.7*(1-u),k:1.25,pul:.1},fac('feliz'),{an:9})}},
{a:4,e:'mato',m:'noi',tx:'ATÉ 100/POR NOITE!|b@.5',s:'pop@.4 pop@.6 pop@.8 pop@1 pop@1.2',d:(f,u,t)=>{at(A,t,{x:-1.3,k:1.1,r:.6},fac('feliz'));pil(Math.min(10,Math.floor(f*5)),1,GR,.4,.72)}},
{a:5,e:'mato',m:'noi',c:'c',s:'tick@.2 tick@.7 ding@1.6 ding@1.75',d:(f,u,t,b)=>{at(A,t,{x:-.7,k:1.2,r:.3},fac(u>.7?'ri':'normal',b('a'),{px:.8,py:-.5}),{bd:1.2+sin(t*9)*.3});pil(10,1.3,GR,.8,.62)}},
{a:6,e:'mato',s:'whoosh@.3 stab@1.2',tx:'NÃO É QUADRADO|r@1',d:(f,u,t)=>{at(A,t,{r:L(0,PI*.86,ss(u,.05,.4)),k:1.35},fac('susto'));if(u>.55)brilha(0,-.3,1,(u-.55)*2,.6)}},
{a:7,e:'mato',m:'ver',c:'c',s:'boom@.1',tr:.08,d:(f,u,t,b)=>{at(A,t,{r:L(PI*.8,.1,ss(u,0,.2)),k:1.3},fac('bravo',b('a')),{b:.5})}},
{a:8,e:'mato',m:'som',c:'c',tx:'NO INTESTINO|p',s:'whoosh@.1',z:.3,d:(f,u,t)=>{at(A,t,{k:1.4},fac('normal',0,{py:-1}),{fr:.6,b:-.1})}},
{a:9,e:'mato',m:'ver',tx:'DURA... ESTICA!|b@1',s:'tick@.4 pop@1.4 tick@1.9 pop@2.4',d:(f,u,t)=>{pov(IN,0,.5,0,[1,1+.05*sin(t*6),1+.1*sin(t*5)]);for(let i=0;i<4;i++){const p=((f*.28+i/4)%1);const x=p<.35?L(-3.2,1.8,p/.35):p<.6?L(2,-2,(p-.35)/.25):L(-2,3.2,(p-.6)/.4),y=p<.35?2.2:p<.6?1.15:-.4;const q=Q[i];pov(q,x,y,.75,.5+p*.4,t*2*(1-p),t*2*(1-p))}}},
{a:10,e:'mato',c:'p',s:'crack@.5 ding@1',tx:'QUINA!|b@.9',tr:.03,d:(f,u,t)=>{pov(Q[0],0,.2,1,1.4+1.6*pop(u*1.6),t*.9,.3,.4);brilha(0,.3,1.4,(f-.7)/1.2)}},
{a:11,e:'mato',s:'pop@.6 pop@1.1 pop@1.6',d:(f,u,t)=>{pov(PE,1.1,GR+.5,.3,1);const n=Math.min(3,Math.floor(f/.55));for(let i=0;i<n;i++)pov(Q[i],.7+i*.62,GR+1.5,.4,.8);at(A,t,{x:-1.3,r:.6,k:1.15,sq:1-.06*K.abs(sin(f*5.7))},fac('esperto',.1,{px:.7}),{bd:1.4})}},
{a:12,e:'mato',tx:'NÃO ROLA!|g@1.7',s:'whoosh@.6 pop@1.8 ding@1.9',d:(f,u,t)=>{pov(PE,0,GR+.4,0,[1.5,1,1]);const r_=S_(f);r_.o.visible=true;r_.o.position.set(-.8-r_.u*4,GR+1.55-r_.u*r_.u*2.2,.4);r_.o.rotation.z=r_.u*12;pov(Q[0],1,GR+1.5,.4,1.1,0,f>1.6?.12*sin(f*20)*Math.exp(-(f-1.6)*4):0);at(A,t,{x:0,z:-2.4,k:1.3},fac(f>1.7?'ri':'normal',.1,{px:f>1.7?.5:-.6}),{b:f>1.7?1.3:.2})}},
{a:13,e:'mato',m:'por',tx:'RECADO!|b@.6',s:'pop@.5',d:(f,u,t)=>{pov(PE,1.2,GR+.45,.3,1);pil(3,1.2,GR+1,.4,.7);at(A,t,{x:-1.2-u*1.6,r:-.6,k:1.1,pul:.08},fac('feliz',0,{px:1}),{an:9});for(let i=0;i<3;i++)K.jorra(1.2,GR+1.8,.4,t,{c:['#b8d84a','#d8f06a'],n:12,h:2})}},
{a:14,e:'mato',c:'c',s:'stab@.1',d:(f,u,t,b)=>{pov(PE,1.4,GR+.4,.5,.9);pil(3,1.4,GR+.9,.6,.6);at(V,t,{x:-.6,r:.3,k:1.25},fac('pavor',b('b'),{px:.7}),{b:1})}},
{a:15,e:'mato',tx:'SÓ ELE!|b@.8',s:'ding@.8 ding@.95',c:'p',d:(f,u,t)=>{at(A,t,{k:1.35,pul:.15},fac('ri',.4),{b:1.9});brilha(0,.4,0,(f-.6)/1.4)}},
{a:16,e:'sala',tx:'PRÊMIO!|b@1.3',s:'ding@1.3 ding@1.4 ding@1.5',d:(f,u,t)=>{at(A,t,{k:1.3,x:-.2},fac('feliz',.4),{b:.4,bd:1.9});pov(TR,1.55,1.0+sin(t*5)*.06,.6,1.1,t*2);K.explode(1.5,1.6,.4,f-1.2,{c:['#ffe14a','#ff7ab0','#8fe4ff'],n:40})}},
{a:17,e:'mato',tx:'VOCÊ JÁ/CONHECIA?|b',c:'p',s:'pop@.1',d:(f,u,t)=>{at(A,t,{x:-.5,k:1.35},fac('feliz',.1),{b:.3,bd:1.6+sin(t*8)*.3});pil(6,1.6,GR,.8,.66)}}]});
const BO=feito(g=>{add(SP(.38),mat('#8a5a30'),null,.045,g)});const S_=f=>({o:BO,u:cl((f-.6)/1)});
const TR=feito(g=>{const m=mat('#ffcf3a');K.cil(.42,.2,.6,m,[0,.3,0],g);K.cil(.08,.08,.3,m,[0,-.12,0],g,.03);K.cil(.3,.34,.16,'#7a4a2a',[0,-.32,0],g);for(const q of[-1,1])add(new T.TorusGeometry(.2,.05,8,20),m,[q*.42,.35,0],.025,g)});
