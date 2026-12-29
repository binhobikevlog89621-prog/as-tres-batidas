document.head.insertAdjacentHTML('beforeend',`<style>@font-face{font-family:M;src:url(m.ttf);font-weight:100 900}*{margin:0}body{background:#000;overflow:hidden}canvas{display:block}@font-face{font-family:C;src:url(c.woff2);font-weight:700}</style>`);
export const W=+(window.LW||1080),H=+(window.LH||1920);const cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.append(cv);export const c=cv.getContext('2d');
export const LN='#1b0f2e';let AL=1;export const alfa=a=>AL=a;export const L=(a,b,t)=>a+(b-a)*t,cl=x=>Math.min(1,Math.max(0,x)),ss=(x,a,b)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},pop=x=>{x=cl(x);return x<=0?0:1+2.3*(x-1)**3+1.3*(x-1)**2};
export const seed=i=>()=>{i=(i*16807)%2147483647;return i/2147483647};
const hx=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));export const mix=(a,b,t)=>{const A=hx(a),B=hx(b);return'#'+A.map((v,i)=>Math.round(L(v,B[i],t)).toString(16).padStart(2,'0')).join('')};
// luz da cena: sombra (cor+força), contraluz
export const luz={s:'#2a1650',f:.42,r:'#ffd9a0',rf:.55,dx:-1,dy:-.7};
export const P=d=>typeof d==='string'?new Path2D(d):d;
// forma com contorno + sombra chapada + contraluz automáticos
export function F(p,cor,o={}){p=P(p);const w=o.w??9,k=o.k??16;c.fillStyle=cor;c.fill(p);if(o.s!==0||o.tex){c.save();c.clip(p);if(o.tex)o.tex();if(o.s!==0){const inv=(dx,dy)=>{const q=new Path2D();q.rect(-3000,-3000,6000,6000);q.addPath(p,new DOMMatrix([1,0,0,1,dx,dy]));return q};
 c.globalAlpha=AL*(luz.f*(o.sf??1));c.fillStyle=luz.s;c.fill(inv(luz.dx*k,luz.dy*k),'evenodd');if(luz.rf&&o.r!==0){c.globalAlpha=AL*(luz.rf*(o.rf??1));c.globalCompositeOperation='screen';c.fillStyle=luz.r;c.fill(inv(-luz.dx*k*.42,-luz.dy*k*.42),'evenodd')}}c.restore()}
 if(w){c.lineJoin=c.lineCap='round';c.lineWidth=w;c.strokeStyle=o.ln||LN;c.stroke(p)}}
export const E=(x,y,rx,ry=rx,a=0)=>{const p=new Path2D();p.ellipse(x,y,rx,ry,a,0,7);return p};
export const B=(x,y,w,h,r=0)=>{const p=new Path2D();p.roundRect(x,y,w,h,r);return p};
export const G=(x0,y0,x1,y1,...s)=>{const g=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([a,b])=>g.addColorStop(a,b));return g};
export const RG=(x,y,r,...s)=>{const g=c.createRadialGradient(x,y,0,x,y,r);s.forEach(([a,b])=>g.addColorStop(a,b));return g};
export const brilho=(x,y,r,cor,a=1,m='screen')=>{if(cor.length===4)cor='#'+[...cor.slice(1)].map(k=>k+k).join('');c.save();c.globalAlpha*=a;c.globalCompositeOperation=m;c.fillStyle=RG(x,y,r,[0,cor],[.35,cor+'88'],[1,cor+'00']);c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
// membro grosso (com dobra), linha + preenchimento
function memb(pts,w0,w1,cor,o={}){const[a,b,d]=pts,w=(w0+w1)/2;const path=(dx,dy)=>{c.beginPath();c.moveTo(a[0]+dx,a[1]+dy);const m1=[L(a[0],b[0],.62)+dx,L(a[1],b[1],.62)+dy],m2=[L(b[0],d[0],.38)+dx,L(b[1],d[1],.38)+dy];c.lineTo(...m1);c.quadraticCurveTo(b[0]+dx,b[1]+dy,...m2);c.lineTo(d[0]+dx,d[1]+dy)};c.save();c.lineCap=o.cap||'round';c.lineJoin='round';path(0,0);c.lineWidth=w+18;c.strokeStyle=LN;c.stroke();c.lineWidth=w;c.strokeStyle=mix(cor,luz.s,luz.f*1.05);c.stroke();path(luz.dx*w*.11,luz.dy*w*.09);c.lineWidth=w*.78;c.strokeStyle=cor;c.stroke();c.restore()}
const ik=(a,t,l1,l2,s)=>{let x=t[0]-a[0],y=t[1]-a[1],d=Math.hypot(x,y),m=(l1+l2)*.995;if(d>m){x*=m/d;y*=m/d;d=m}const g=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d)*.5+.5)*2-1)*s+Math.atan2(y,x);return[a,[a[0]+Math.cos(g)*l1,a[1]+Math.sin(g)*l1],[a[0]+x,a[1]+y]]};
function mao(x,y,a,cor,t='punho',k=1){c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);if(t==='aberta'){for(let i=0;i<4;i++){const g=(i-1.5)*.24;const p=new Path2D();c.save();c.rotate(g);p.roundRect(-9.5,-86+Math.abs(i-1.4)*7,19,62,10);F(p,cor,{k:5,w:7});c.restore()}c.save();c.rotate(-1.05);F(B(-11,-66,21,52,11),cor,{k:5,w:7});c.restore();F(E(0,-6,33,35),cor,{k:10,w:7});c.fillStyle=cor;c.fill(E(0,-20,26,20))}
 else if(t==='aponta'||t==='shh'){F(B(-9,-90,19,74,10),cor,{k:5,w:7});F(B(-30,-34,60,56,24),cor,{k:9,w:7});c.lineWidth=5;c.strokeStyle=LN;for(const i of[2,16]){c.beginPath();c.moveTo(i,-32);c.lineTo(i+1,-8);c.stroke()}}
 else{F(B(-31,-36,62,62,25),cor,{k:9,w:7});c.lineWidth=5;c.strokeStyle=LN;for(const i of[-14,1,16]){c.beginPath();c.moveTo(i,-34);c.lineTo(i,-12);c.stroke()}}c.restore()}
// ---------- cabeça ----------  v: -1..1 (vira), f: face
export function cabeca(o,f={}){const v=f.v||0,sx=v*44,pel=o.pele,cab=o.cab;const fem=o.fem,kid=o.kid;
 // cabelo de trás
 if(o.estilo==='coque'){F(E(-v*30,-300,78,72),cab);F('M-176 -110C-200 40 -160 110 -120 120L120 120C160 110 200 40 176 -110Z',cab)}
 if(o.estilo==='longo')F('M-182 -120C-230 60 -210 250 -150 290C-60 330 60 330 150 290C210 250 230 60 182 -120Z',cab,{k:22});
 if(o.estilo==='tranca'){for(const s of[-1,1])for(let i=0;i<4;i++)F(E(s*(186+i*7)-v*18,20+i*54,36-i*3,34),cab,{k:9});F(E(-193-v*18,214,24,16),'#ff5a7a',{k:5});F(E(214-v*18,214,24,16),'#ff5a7a',{k:5})}
 // orelhas
 for(const s of[-1,1])if(s*v<.75){F(E(s*166-v*24,18,34,43),pel,{k:9});c.strokeStyle=LN;c.lineWidth=5;c.beginPath();c.arc(s*169-v*24,18,16,s>0?-1.4:1.7,s>0?1.4:4.6);c.stroke()}
 // rosto
 const q=kid?1.05:1;F(`M${-164*q} -60C${-172*q} 60 ${-128*q} 138 ${-52+v*20} 170C${-20+v*22} 182 ${20+v*22} 182 ${52+v*20} 170C${128*q} 138 ${172*q} 60 ${164*q} -60C${150} -190 ${-150} -190 ${-164*q} -60Z`,pel,{k:22});
 c.save();c.translate(sx,0);
 c.globalAlpha=AL*(.34);for(const s of[-1,1]){c.fillStyle=RG(s*98,78,44,[0,'#ff4d5e'],[1,'#ff4d5e00']);c.fillRect(s*98-46,32,92,92)}c.globalAlpha=AL*(1);
 // olhos
 const ab=f.olho??1,wd=f.arreg||0,px=(f.px||0)*17+v*6,py=(f.py||0)*17;const ex=kid?80:76,R=kid?56:51;
 for(const s of[-1,1]){const k=1-.16*Math.max(0,s*v)*1;c.save();c.translate(s*ex,12);c.scale(k*(1+wd*.12),1+wd*.18);if(o.olheira){c.globalAlpha=AL*(.24);c.fillStyle='#5a2a72';c.fill(E(0,15,R*1.04,R*1.16));c.globalAlpha=AL*(1)}
  if(ab<.12){c.strokeStyle=LN;c.lineWidth=11;c.lineCap='round';c.beginPath();c.arc(0,f.feliz?26:-14,R*.86,f.feliz?-2.6:.55,f.feliz?-.54:2.6);c.stroke()}
  else{const hh=R*1.2*Math.min(1,.35+.65*ab);const e=E(0,0,R,hh);c.save();if(ab<1){const cp=new Path2D();cp.rect(-90,L(hh,-hh,ab)*.72-8,180,260);c.clip(cp)}c.fillStyle='#fff';c.fill(e);c.save();c.clip(e);const ir=o.sinistro?R*.2:R*L(.66,.42,wd);if(o.sinistro){c.fillStyle='#1b0f2e';c.fill(E(px,py,ir,ir))}else{c.fillStyle=G(0,py-ir,0,py+ir,[0,mix(o.iris,'#000000',.62)],[1,o.iris]);c.fill(E(px,4+py,ir,ir*1.12));c.lineWidth=6;c.strokeStyle=LN;c.stroke(E(px,4+py,ir,ir*1.12));c.fillStyle=LN;c.fill(E(px,4+py,ir*.5,ir*.58));c.fillStyle='#fff';c.fill(E(px-ir*.34,py-ir*.36,ir*.32,ir*.35));c.fill(E(px+ir*.36,py+ir*.52,ir*.14,ir*.15));if(f.brilha){c.globalAlpha=AL*(.8);c.fill(E(px,py+hh*.62,ir*.8,ir*.24));c.globalAlpha=AL*(1)}}
  c.globalAlpha=AL*(.24);c.fillStyle='#3b2466';c.fillRect(-90,-90,180,90-hh*.42);c.restore();c.lineWidth=7;c.strokeStyle=LN;c.stroke(e);c.restore();
  // cílio
  const y0=ab<1?L(hh,-hh,ab)*.72-8:-hh;c.lineCap='round';c.lineWidth=fem?16:13;c.strokeStyle=LN;c.beginPath();if(ab<1&&ab>.12){c.moveTo(-R*.95,y0+4);c.quadraticCurveTo(0,y0-9,R*.95,y0+4)}else c.ellipse(0,0,R,hh,0,-2.75,-.39);c.stroke();if(fem){c.lineWidth=9;for(const i of[0,1]){c.beginPath();c.moveTo(s*R*(.9-i*.16),-hh*(.42+i*.27));c.lineTo(s*R*(1.25-i*.13),-hh*(.62+i*.36));c.stroke()}}}
  if(f.choro){c.fillStyle='#8fdcff';c.strokeStyle='#4aa3dd';c.lineWidth=4;const h=f.choro;const g=new Path2D(`M-17 ${R*.95}C-23 ${R+70*h} -14 ${R+104*h} 0 ${R+108*h}C14 ${R+104*h} 23 ${R+70*h} 17 ${R*.95}Z`);c.globalAlpha=AL*(.86);c.fill(g);c.stroke(g);c.globalAlpha=AL*(1)}
  c.restore();
  // sobrancelha
  c.save();c.translate(s*ex,-74-(f.sobY||0)*26-wd*12);c.rotate(-s*(f.sob||0)*.4);c.fillStyle=o.sobc||mix(cab,'#000000',.25);const br=new Path2D(fem?'M-42 8C-20 -14 20 -16 44 2C20 -4 -14 0 -42 8Z':'M-46 12C-26 -16 26 -18 48 2C44 14 -20 6 -46 12Z');if(s<0)c.scale(-1,1);c.scale(-1,1);c.fill(br);c.lineWidth=4;c.strokeStyle=c.fillStyle;c.lineJoin='round';c.stroke(br);c.restore()}
 // nariz
 c.strokeStyle=mix(pel,'#5a1a3a',.55);c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(-9+v*12,62);c.quadraticCurveTo(4+v*16,74,13+v*10,60);c.stroke();
 // boca
 const b=f.boca||0,lg=f.larg||1,so=f.sorri||0,y=112;if(o.sinistro){const w=118;c.fillStyle='#2a0716';const m=new Path2D(`M${-w} 74C-70 ${126} 70 ${126} ${w} 74C92 ${168+b*30} -92 ${168+b*30} ${-w} 74Z`);c.fill(m);c.save();c.clip(m);c.fillStyle='#fff7ea';for(let i=-8;i<=8;i++){c.fill(new Path2D(`M${i*15-7.5} 70L${i*15+7.5} 70L${i*15+6} ${134-Math.abs(i)*3}L${i*15-6} ${134-Math.abs(i)*3}Z`));}c.restore();c.lineWidth=8;c.strokeStyle=LN;c.stroke(m)}
 else if(b>.1){const w=(34+b*20)*lg,h=16+b*50;const m=new Path2D(`M${-w} ${y-6+(so<0?14:0)}C${-w*.5} ${y-14-(so<0?16:0)} ${w*.5} ${y-14-(so<0?16:0)} ${w} ${y-6+(so<0?14:0)}C${w*.95} ${y+h*.85} ${w*.45} ${y+h} 0 ${y+h}C${-w*.45} ${y+h} ${-w*.95} ${y+h*.85} ${-w} ${y-6+(so<0?14:0)}Z`);c.fillStyle='#4a0f24';c.fill(m);c.save();c.clip(m);c.fillStyle='#ff6f7d';c.fill(E(0,y+h+6,w*.7,h*.46));if(b>.3){c.fillStyle='#fff';c.fill(B(-w*.72,y-22,w*1.44,20,8))}c.restore();c.lineWidth=8;c.strokeStyle=LN;c.stroke(m)}
 else{c.strokeStyle=fem?'#8a1f3c':LN;c.lineWidth=fem?11:9;c.beginPath();c.moveTo(-30*lg,y-so*8);c.quadraticCurveTo(0,y+so*22,30*lg,y-so*8);c.stroke()}
 if(o.ruga>0){c.save();c.globalAlpha=AL*(o.ruga);c.strokeStyle=mix(pel,'#4a1a3a',.5);c.lineWidth=6;c.lineCap='round';for(const s of[-1,1]){for(const[x0,y0,x1,y1,x2,y2]of[[132,2,146,8,152,20],[130,24,143,32,148,44],[62,92,80,110,78,138]]){c.beginPath();c.moveTo(s*x0,y0);c.quadraticCurveTo(s*x1,y1,s*x2,y2);c.stroke()}c.beginPath();c.moveTo(s*40,72);c.quadraticCurveTo(s*76,88,s*112,66);c.stroke()}for(const y of[-92,-106]){c.beginPath();c.moveTo(-26,y+16);c.quadraticCurveTo(0,y+8,26,y+16);c.stroke()}const bb=new Path2D('M-118 100C-96 128 -60 134 -34 146C-14 152 14 152 34 146C60 134 96 128 118 100C116 170 70 236 0 246C-70 236 -116 170 -118 100Z');c.fillStyle=o.barbac||'#e6e2f0';c.fill(bb);c.lineWidth=8;c.strokeStyle=LN;c.stroke(bb);c.restore()}
 if(f.suor){c.fillStyle='#a5e6ff';c.strokeStyle=LN;c.lineWidth=5;for(const[x,yy,k]of[[128,-70,1],[-134,-40,.7]]){const g=new Path2D(`M${x} ${yy-26*k+f.suor*30}C${x+18*k} ${yy+f.suor*30} ${x+17*k} ${yy+20*k+f.suor*30} ${x} ${yy+21*k+f.suor*30}C${x-17*k} ${yy+20*k+f.suor*30} ${x-18*k} ${yy+f.suor*30} ${x} ${yy-26*k+f.suor*30}Z`);c.fill(g);c.stroke(g)}}
 c.restore();
 // cabelo da frente
 c.save();c.translate(v*20,0);
 if(o.estilo==='baguncado'){F('M-186 6C-214 -70 -204 -150 -160 -196L-206 -214C-160 -236 -120 -238 -98 -246L-122 -290C-60 -276 -20 -262 4 -250L28 -304C60 -276 84 -254 92 -238L160 -262C158 -226 168 -206 176 -190L216 -186C202 -140 206 -60 184 6C176 -30 166 -56 150 -78C146 -54 134 -40 122 -34C122 -62 112 -84 92 -98C84 -66 60 -48 34 -42C44 -66 42 -88 30 -104C0 -62 -46 -44 -92 -44C-78 -62 -72 -78 -74 -92C-104 -80 -130 -58 -146 -30C-150 -50 -152 -60 -156 -70C-170 -50 -180 -24 -186 6Z',cab,{k:20});if(o.mecha){c.fillStyle=o.mecha;c.fill(P('M28 -300C60 -274 84 -254 92 -238C70 -180 60 -120 34 -46C44 -70 42 -90 30 -104C44 -150 46 -220 28 -300Z'));c.lineWidth=7;c.strokeStyle=LN;c.stroke(P('M28 -300C46 -220 44 -150 30 -104'));c.stroke(P('M92 -238C72 -180 60 -110 34 -44'))}}
 if(o.estilo==='coque'||o.estilo==='longo')F('M-180 10C-206 -90 -186 -230 0 -238C186 -230 206 -90 180 10C172 -30 160 -70 128 -104C70 -96 -10 -118 -52 -168C-70 -120 -120 -70 -156 -54C-168 -34 -176 -14 -180 10Z',cab,{k:20});
 if(o.estilo==='tranca')F('M-182 0C-206 -100 -180 -230 0 -236C180 -230 206 -100 182 0C170 -50 150 -84 124 -92C100 -70 60 -62 30 -66C10 -60 -30 -58 -50 -70C-80 -60 -110 -66 -128 -90C-152 -76 -172 -44 -182 0Z',cab,{k:20});
 if(o.estilo==='tigela')F('M-184 -14C-214 -140 -150 -240 0 -240C150 -240 214 -140 184 -14C176 -36 168 -50 160 -60L-160 -60C-170 -50 -178 -34 -184 -14Z',cab,{k:20});
 // brilho do cabelo
 c.save();c.globalAlpha=AL*(.3);c.globalCompositeOperation='screen';c.strokeStyle=luz.r;c.lineWidth=13;c.lineCap='round';c.beginPath();c.arc(-20,-30,160,-2.35,-1.75);c.stroke();c.restore();c.restore()}
// ---------- corpo inteiro ---------- origem nos pés; altura ~1000
export function pessoa(o,p={}){const kid=o.kid,HK=(kid?.92:.86)*(o.hk||1);c.save();c.translate(p.x||0,p.y||0);const k=(p.k||1)*(kid?.8:1);c.scale(k*(p.flip?-1:1),k);c.rotate(p.r||0);const b=p.by||0,le=p.incl||0;const hip=[0,-330+b],nk=[le*230,-600+b];
 const sh=s=>[nk[0]+s*104,nk[1]+52],pe=p.pe||[-62,0],pd=p.pd||[62,0];const saia=o.saia;
 if(o.capuz)F(E(nk[0],nk[1]+14,134,60),mix(o.roupa,'#000000',.22));
 const perna=(t,s)=>{const q=ik([hip[0]+s*52,hip[1]],[t[0],t[1]-36],149,149,t[2]??-1);memb(q,74,60,o.calca);const f=new Path2D(`M${t[0]-38} ${t[1]-40}L${t[0]+30} ${t[1]-44}C${t[0]+44} ${t[1]-26} ${t[0]+66} ${t[1]-22} ${t[0]+66} ${t[1]-2}L${t[0]-40} ${t[1]-2}Z`);F(f,o.sapato||'#f2f2f7',{k:9})};
 if(!p.meio){perna(pe,-1);perna(pd,1)}
 const T=p.t1||'punho',T2=p.t2||'punho';const braco=(m,s,t,a)=>{if((p.sem||0)&(s<0?1:2))return;const S=sh(s),q=ik(S,[S[0]+m[0],S[1]+m[1]],136,132,m[2]??s*-1);const e=q[2],d=Math.atan2(e[1]-q[1][1],e[0]-q[1][0])+Math.PI/2;if(o.manga){memb([q[0],[L(q[0][0],q[1][0],.55),L(q[0][1],q[1][1],.55)],q[1]],70,58,o.roupa);memb([q[1],[L(q[1][0],e[0],.5),L(q[1][1],e[1],.5)],e],50,44,o.pele);F(E(q[0][0],q[0][1],1,1),o.roupa,{w:0})}else{memb(q,70,62,o.roupa);}c.fillStyle=o.roupa;c.fill(E(q[0][0]-s*20,q[0][1]+12,30,34));if(p.marca&&s===1)p.marca(q,e,d);mao(e[0]+Math.sin(d)*22,e[1]-Math.cos(d)*22,a??d,o.pele,t)};
 const be=p.be||[-30,250],bd=p.bd||[30,250];if(p.tras){if(p.tras&1)braco(be,-1,T,p.a1);if(p.tras&2)braco(bd,1,T2,p.a2)}
 // tronco
 const hh=hip;if(p.meio)hip[1]+=p.meio===2?420:1000;const w=o.fem?.9:1,tq=new Path2D(`M${nk[0]-58} ${nk[1]+8}C${nk[0]-124*w} ${nk[1]+18} ${nk[0]-140*w} ${nk[1]+60} ${nk[0]-128*w} ${nk[1]+120}L${hip[0]-(p.meio?150:112)} ${hip[1]+36}Q${hip[0]} ${hip[1]+58} ${hip[0]+(p.meio?150:112)} ${hip[1]+36}L${nk[0]+128*w} ${nk[1]+120}C${nk[0]+140*w} ${nk[1]+60} ${nk[0]+124*w} ${nk[1]+18} ${nk[0]+58} ${nk[1]+8}Z`);F(tq,o.roupa,{k:20,tex:o.det?()=>o.det(nk,hip):null});
 if(o.capuz){F(`M${nk[0]-92} ${nk[1]+4}C${nk[0]-70} ${nk[1]+66} ${nk[0]+70} ${nk[1]+66} ${nk[0]+92} ${nk[1]+4}C${nk[0]+40} ${nk[1]+26} ${nk[0]-40} ${nk[1]+26} ${nk[0]-92} ${nk[1]+4}Z`,mix(o.roupa,'#ffffff',.1),{k:7});for(const s of[-1,1]){c.strokeStyle='#fff';c.lineWidth=7;c.beginPath();c.moveTo(nk[0]+s*28,nk[1]+50);c.lineTo(nk[0]+s*31,nk[1]+116);c.stroke()}}
 else F(B(nk[0]-34,nk[1]-24,68,52,18),o.pele,{k:8});
 if(p.antesCab)p.antesCab();
 c.save();c.translate(nk[0]+(p.hx||0),nk[1]-128+(p.hy||0));c.rotate(p.hr||0);c.scale(HK,HK);cabeca(o,p.f);c.restore();
 if(!(p.tras&1))braco(be,-1,T,p.a1);if(!(p.tras&2))braco(bd,1,T2,p.a2);if(p.depois)p.depois(sh);c.restore()}
export{mao,memb};export const velho=(u=0)=>({...CAIO,cab:mix('#dcd7ea','#2d2350',u),pele:mix('#d39c84','#e3a377',u),roupa:mix('#d8a83a','#ffc21f',u),calca:mix('#4a4f70','#3a4a86',u),ruga:cl(1-u*1.15),sobc:mix('#c8c2da','#2d2350',u)});export const CAIO={pele:'#e3a377',cab:'#2d2350',mecha:'#ff4d6a',iris:'#ffb11f',estilo:'baguncado',roupa:'#ffc21f',calca:'#3a4a86',capuz:1,olheira:1,sapato:'#ff4d6a'};
export const MAE={pele:'#d99a70',cab:'#6b2a3c',iris:'#3fae8c',estilo:'coque',roupa:'#2fa5a0',calca:'#47386e',fem:1,sapato:'#7a4fd0',manga:0,hk:.95};
export const MAE2={...MAE,sinistro:1,pele:'#b9a0a8',cab:'#2a1424',roupa:'#4a6f7e'};
export const VIZ={pele:'#8f5a3c',cab:'#1e1430',iris:'#a96bff',estilo:'tranca',roupa:'#ff7ab0',calca:'#6a4fc0',fem:1,kid:1,sapato:'#fff'};
export const IRM={pele:'#e9b088',cab:'#4a2f22',iris:'#4aa8ff',estilo:'tigela',roupa:'#5cc96a',calca:'#e06a3c',kid:1,sapato:'#fff',det:(n)=>{c.fillStyle='#fff';for(let i=0;i<4;i++)c.fillRect(-200,n[1]+80+i*58,400,22)}};
// ---------- texto ----------
export const txt=(t,x,y,s,cor='#fff',o={})=>{c.save();c.translate(x,y);c.rotate(o.r||0);c.scale(o.k??1,o.k??1);c.font=`900 ${s}px M`;c.textAlign='center';c.textBaseline='middle';c.letterSpacing='-2px';c.lineJoin='round';c.lineWidth=o.w??s*.24;c.strokeStyle=o.ln||LN;if(o.w!==0){c.strokeText(t,0,s*.05);c.strokeText(t,0,0)}c.fillStyle=cor;c.fillText(t,0,0);c.restore()};
export async function dados(d,cor){const J=async f=>(await fetch(d+f)).json();const[Q,R,V]=await Promise.all(['palavras.json','frases.json','vozes.json'].map(J));const q=t=>{for(let i=R.length-1;i>=0;i--)if(t>=R[i].inicio)return V.frases[i];return'c'};return{R,i:n=>R[n-1].inicio,f:n=>R[n-1].fim,q,boca:(t,k)=>{const w=Q.find(p=>t>=p.inicio-.02&&t<=p.fim+.03);return w&&q(t)===k?.25+.7*Math.abs(Math.sin((t-w.inicio)*14+.8)):0},leg:t=>{const w=Q.find((p,i)=>t>=p.inicio&&t<(Q[i+1]&&Q[i+1].inicio-p.fim<.35?Q[i+1].inicio:p.fim+.12));if(w)txt(w.palavra,W/2,1440,94,cor[q(t)]||'#fff',{k:.84+.16*cl((t-w.inicio)/.07)})}}}
