import re
IM="import*as Q from'./ck.js';"
C={
'maes':"""Q.base(()=>{lz('noite');cam(1,540,960);cozinha(2)},{cor:['#ffd0e0','#6a1aa8'],f:[540,1150]});Q.fig(()=>{for(const[o,x,s]of[[MA,225,1],[MB,855,-1]])g(o,x,2060,1.5,'ok',{semP:1,fixo:1,f:{px:s*.5,py:.3,sorri:1.7,arreg:.45},hr:s*.08})});Q.fig(()=>g(CAIO,540,2660,1.45,'susto',{semP:1,fixo:1,f:{suor:.9,boca:1,py:-.1}}));tela();selo(135,1420,1.25,'1','#ff2a4a');selo(945,1420,1.25,'2','#1f7aff');Q.fecha('QUAL É A','MINHA MÃE?')""",
'pausa':"""Q.base(()=>{lz('dia');cam(1,540,960);cidade(CD);frio(.8)},{cor:['#d0f0ff','#2a3ac0'],f:[620,1100],ca:.5});Q.fig(()=>{gel(HOM,60,1900,.95,'ok');gel(MUL,1030,1900,.95,'ok');frio(1)},{w:8,sat:.4});Q.fig(()=>vel(815,2020,1.4,{fixo:1,f:{px:-.5,arreg:1,olho:1,sorri:1.4,sob:.2}}),{ln:'#ff2a4a',w:18});Q.fig(()=>{g(CAIO,360,2480,1.75,'susto',{semP:1,fixo:1,f:{px:.9,py:-.1,suor:.9,boca:.95},be:[-150,-110,1],t1:'pega',a1:-.1});controle(125,1265,.95,-.14,{n:'11',cn:'#ff4d5e'})});Q.fecha('PAREI O TEMPO','E ELE SE MEXEU!')""",
'chuva':"""Q.base(()=>{lz('noite');cam(1,540,960);cidade(CD.chu);nuvs(70)},{cor:['#8fe0ff','#1a2ac0'],f:[540,1150],ca:.5});tela();chuva(1.1,130);Q.fig(()=>g(CAIO,540,2590,2.0,'triste',{semP:1,fixo:1,f:{olho:.95,boca:1,larg:1.3,choro:1.3,py:-.1,arreg:.5,sob:-1,sobY:.9},sem:3}));Q.fig(()=>{for(const[x,y,k]of[[110,850,1.5],[980,820,1.7],[95,1290,1.3],[990,1330,1.4],[130,1690,1.6],[950,1720,1.7]])gota(x,y,k)},{w:10});Q.fecha('SE EU CHORO','CHOVE!',{s2:280})""",
'cima':"""Q.base(()=>{lz('medo');cam(1,540,960);cidade(CE.mor)},{cor:['#ff8ad0','#4a0f8a'],f:[540,900],ca:.55});Q.fig(()=>{for(const[o,x]of[[HOM,120],[PAD,960]]){fio0(x,790,-300,{w:1.6});g({...o,iris:'#ff2a3d'},x,1520,.8,'n',{semP:1,fixo:1,f:{sorri:1.5,olho:1,arreg:.7}})}},{w:9});Q.fig(()=>g(CAIO,540,2170,1.6,'susto',{f:{py:-1.1,suor:.7,boca:1},semP:1,be:[-225,-40,1],bd:[225,-40,-1],t1:'aberta',t2:'aberta',a1:-.4,a2:.4}));Q.fig(()=>gig(590,10,5.0,mist('garra','estica',.6),{a:-.05}));Q.fecha('NÃO OLHE','PRA CIMA!',{ty:1310,s1:200,s2:215})""",
}
for k,cp in C.items():
    s=open(k+'.js').read();i=s.index('const CAPA=');s=IM+s[:i]
    s=re.sub(r"^S\(\d+.*?(?=^(?:const|S\(|//))","",s,flags=re.S|re.M) if 0 else s
    s+="const CAPA=()=>{"+cp+"};\nawait Q.roda2(CAPA);\n"
    open('nc_'+k+'.js','w').write(s)
s=open('mao.js').read();i=s.index('const CAPA=')
s=IM+s[:i]+"""const CAPA=()=>{t=1.1;D={boca:()=>0,leg:()=>0};I=()=>0;Q.base(()=>{cam(1,540,960);lz('noite');quartoN({jx:760})},{cor:['#ff9a6a','#3a0f8a'],f:[600,1200],ca:.55});Q.fig(()=>{c.save();c.beginPath();c.rect(-300,-300,1700,1500);c.clip();eu(350,2010,1.6,'medo',{f:{px:.6,py:.9,boca:.9,arreg:1},hr:.08,sem:2,be:[-40,190,1]});c.restore();F(B(-400,1140,1900,90,12),'#a8603f',{k:18,w:12});colcha(-300,1400,1060,1230)});c.save();tela();c.fillStyle='#0a0220ee';c.fillRect(0,1250,1080,900);c.restore();Q.fig(()=>dadas(720,1590,2.1,1,{t,auto:1,Af:[505,1050],Bf:[900,2100]}));Q.aro(700,1600,250,225);Q.fecha('NÃO SOLTE','A MÃO!',{s2:280})};\nawait Q.roda2(CAPA);\n"""
open('nc_mao.js','w').write(s)
H="""import*as Q from'./ck.js';import*as K from'./comum.js';import{c}from'./eng.js';import{espelho}from'./cen2.js';
const{X,T,g,W,H,F,E,B,G,RG,P,L,mix,lz,cam,tela,brilho,txt,LN,mao3,mist,cozinha,mesa,papel,prato,quarto,rua,cidade,CAIO,MAE,IRM}=K;const{sin,cos,PI}=Math;
"""
N={
'prato':"""Q.base(()=>{lz('noite');cam(1,540,960);cozinha(2)},{cor:['#ffe08a','#8a1a6a'],f:[540,1100],ca:.5});Q.fig(()=>{g(MAE,180,2010,1.35,'triste',{semP:1,fixo:1,f:{py:.9,px:.2,olho:.7}});g(IRM,915,2010,1.35,'triste',{semP:1,fixo:1,f:{py:.9,px:-.2,olho:.7}})});Q.fig(()=>g(CAIO,540,2230,1.5,'susto',{semP:1,fixo:1,f:{boca:1,suor:.5,choro:.8},be:[-190,-230,1],bd:[190,-230,-1],t1:'aberta',t2:'aberta'}),{a:.78,ln:'#8ff0ff'});Q.fig(()=>mesa(1640),{w:0});Q.fig(()=>prato(540,1750,1.7,{a:.36}));Q.fecha('NINGUÉM','ME VÊ!',{s2:290})""",
'bilhete':"""Q.base(()=>{lz('dia');cam(1,540,960);cidade({p:['#5ab4ff','#fff0c8']})},{cor:['#fff08a','#e0401a'],f:[540,1200],ca:.6});Q.fig(()=>g(CAIO,400,2230,1.75,'susto',{semP:1,fixo:1,f:{boca:1,suor:.9,px:.6,py:.4}}));Q.fig(()=>{papel(700,1600,.95,.1,[]);c.save();c.translate(700,1590);c.rotate(.1);[['NÃO ENTRA','#1c1450',118],['NO ÔNIBUS','#1c1450',118],['DAS 7!','#ff2a3c',165]].forEach(([s,cr,z],i)=>{c.font=`900 ${z*.72}px M`;c.fillStyle=cr;c.textAlign='center';c.textBaseline='middle';c.fillText(s,0,-160+i*140)});c.restore()});Q.fecha('EU NUNCA','ESCREVI ISSO!')""",
'espelho':"""Q.base(()=>{lz('medo');cam(1,540,960);quarto(2)},{cor:['#8ab0ff','#2a0a6a'],f:[700,1100],ca:.6});Q.fig(()=>espelho(430,690,580,1080,2,()=>{g(CAIO,715,2080,1.5,'n',{semP:1,fixo:1,f:{olho:.05,sorri:1.9,boca:0,sob:.5}})}),{ln:'#ff2a4a',w:16});Q.fig(()=>g(CAIO,235,2330,1.45,'susto',{semP:1,fixo:1,f:{boca:1,suor:.9,px:.9}}));Q.fecha('MEU REFLEXO','PISCOU SOZINHO!',{s2:255})""",
}
for k,cp in N.items(): open(f'nc_{k}.js','w').write(H+"const CAPA=()=>{"+cp+"};\nawait Q.roda2(CAPA);\n")
for k in [*C,'mao',*N]: open(f'nc_{k}.html','w').write(open('maes.html').read().replace('maes.js',f'nc_{k}.js'))
