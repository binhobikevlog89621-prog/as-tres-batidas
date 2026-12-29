"""python3 video.py <tema> [saida_dir] [--quadros t1,t2..]"""
import sys,os,subprocess,json,numpy as np,cv2,colorsys,zlib
from PIL import Image,ImageDraw,ImageFont
import arte
from sim import *
AQ=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1920; BG=(58,60,59); PF=(31,29,30); LJ=(255,163,82)
def fonte(s): return ImageFont.truetype(AQ+'/Poppins-Bold.ttf',s)
def texto(t,larg,altmax,c1,c2,borda=14):
    s=altmax
    while fonte(s).getbbox(t)[2]>larg: s-=2
    f=fonte(s); b=f.getbbox(t); w=b[2]-b[0]+borda*4; h=b[3]-b[1]+borda*4; o=(borda*2-b[0],borda*2-b[1])
    im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im); d.text((o[0],o[1]+5),t,font=f,fill=(8,6,16,255),stroke_width=borda,stroke_fill=(8,6,16,255)); d.text(o,t,font=f,fill=(8,6,16,255),stroke_width=borda,stroke_fill=(8,6,16,255))
    m=Image.new('L',(w,h)); ImageDraw.Draw(m).text(o,t,font=f,fill=255); k=np.linspace(0,1,h)[:,None,None]; g=np.array(c1)*(1-k)+np.array(c2)*k
    g=np.broadcast_to(g,(h,w,3)).astype(np.uint8); im.paste(Image.fromarray(g),(0,0),m); return np.array(im)
def cola(q,s,cx,cy,al=1.):
    h,w=s.shape[:2]; x=int(round(cx-w/2)); y=int(round(cy-h/2)); x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    p=s[y0-y:y1-y,x0-x:x1-x]; a=p[...,3:].astype(np.float32)*(al/255); q[y0:y1,x0:x1]=(q[y0:y1,x0:x1]*(1-a)+p[...,:3]*a).astype(np.uint8)
def item(t):
    S=216; im=Image.new('RGBA',(S,S)); d=ImageDraw.Draw(im); c={1:(3,166,238),2:(207,200,31),3:(9,112,28)}.get(t)
    if t==5:
        p=[(S/2+(100 if i%2==0 else 44)*np.sin(i*np.pi/5),S/2+6-(100 if i%2==0 else 44)*np.cos(i*np.pi/5)) for i in range(10)]
        d.polygon(p,fill=(255,196,30,255),outline=(255,240,180,255),width=8); return np.array(im.resize((58,58),Image.LANCZOS))
    d.ellipse((4,4,S-4,S-4),fill=c+(255,),outline=(240,240,220,255),width=7); s={1:'+3',2:'x3',3:'<->'}[t]; f=fonte(92 if t<3 else 74); d.text((S/2,S/2),s,font=f,fill=(255,255,255,255),anchor='mm'); return np.array(im.resize((54,54),Image.LANCZOS))
IT={k:item(k) for k in (1,2,3,5)}
def rainb(k): r=colorsys.hsv_to_rgb(k%1,.78,1); return tuple(int(255*c) for c in r)
def bl(fr,x,y,c,s=C,al=1.):
    """um bloco de lado s centrado em x,y"""
    a=int(x-s/2+1); b=int(x+s/2-1); e=int(y-s/2+1); f=int(y+s/2-1)
    if b-a<2: return
    c=np.array(c,float); cv2.rectangle(fr,(a,e),(b-1,f-1),tuple(int(v) for v in np.clip(c*.72+72,0,255)*al+np.array(PF)*(1-al)),-1); cv2.rectangle(fr,(a+1,e+1),(b-2,f-2),tuple(int(v) for v in c*al+np.array(PF)*(1-al)),-1)
def capa(k,im):
    t=np.array(cv2.GaussianBlur(cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),150)); q=(t*.36+16).clip(0,255).astype(np.uint8)
    b=cv2.resize(arte.blocos(im),(994,994),interpolation=cv2.INTER_AREA); y=478; x=43; cv2.rectangle(q,(x-12,y-12),(x+994+11,y+994+11),(255,255,255),-1); q[y:y+994,x:x+994]=b
    br=((255,255,255),(214,228,255)); cola(q,texto('1 BALL VS',900,92,*br),540,214); cola(q,texto(arte.T[k][0]+' ALIEN',985,132,(255,236,84),(255,164,8)),540,352); cola(q,texto('WAIT FOR THE END!',900,92,*br),540,1582); return q
def tabela(im):
    cor=np.full((N,N,3),158,np.uint8); cor[1:49,1:49]=im; cor[grade()==2]=158; return cor
def prepara(k):
    s=zlib.crc32(k.encode())%900+7; e,sd,r,gap=melhor(s,int(os.environ.get('SEM','60'))); return r
def forma(k,im,cor,n):
    """alvo de cada bola na formação final: contorno do rosto + olhos, com a cor da própria arte"""
    return [(i,j) for i in range(24) for j in range(24)][:n]
def som(r,k,sai,T1,T2):
    sr=44100; n=int(DUR*sr); L=np.zeros(n+sr*4,np.float32); R_=np.zeros_like(L); rs=np.random.RandomState(5); ev=r[5]; tc,tf=r[6],r[7]
    def soma(t,w,v=1,pan=.5):
        a=int(t*sr); 
        if a<0 or a>=n: return
        L[a:a+len(w)]+=w*v*np.cos(pan*1.57); R_[a:a+len(w)]+=w*v*np.sin(pan*1.57)
    tt=lambda d:np.arange(int(d*sr))/sr
    def pluck(f,d=.22):
        t=tt(d); return ((np.sin(6.2832*f*t)+.35*np.sin(6.2832*2.01*f*t)*np.exp(-t*30)+.12*np.sin(6.2832*4.2*f*t)*np.exp(-t*60))*np.exp(-t*17)*np.minimum(1,t*900)).astype(np.float32)
    rng=zlib.crc32(k.encode()); tom=[0,2,-2,3,5,-3][rng%6]; mid=lambda m:440*2**((m-69+tom)/12)
    AC=[[0,3,7,10],[-4,0,3,7],[3,7,10,14],[-2,2,5,9]] if rng%2 else [[0,4,7,11],[-3,0,4,7],[5,9,12,16],[7,11,14,17]]
    esc=[0,3,5,7,10] if rng%2 else [0,2,4,7,9]; bpm=100+rng%14; bt=60/bpm; bar=bt*4
    cache={}
    def P(m,d=.22):
        if (m,d) not in cache: cache[(m,d)]=pluck(mid(m),d)
        return cache[(m,d)]
    # quebra de blocos: notas da escala, quanto mais alto o bloco mais aguda
    seq=0; ult=-1; cont={}
    for f,ti,a,b in ev:
        if ti: continue
        cont[f]=cont.get(f,0)+1
        if cont[f]>2 or f-ult<2 and cont[f]==1: continue
        ult=f; seq+=1; i=int((49-a)/49*9)+seq%3; m=72+esc[i%5]+12*(i//5); soma(f/FPS,P(m if m<=98 else m-12),.15 if f/FPS<tc else .085,.2+.6*b/49)
        t=tt(.03); soma(f/FPS,(rs.randn(len(t))*np.exp(-t*260)).astype(np.float32),.05,.2+.6*b/49)
    for f,ti,a,b in ev:
        t0=f/FPS
        if ti==1 and t0<tf: t=tt(.12); soma(t0,(np.sin(6.2832*(150*t+18*(1-np.exp(-t*40))))*np.exp(-t*32)).astype(np.float32),.26)
        if ti in (2,3,4) and t0<tf+.5:
            for j,z in enumerate((0,4,7,12) if ti!=4 else (0,7)): soma(t0+j*.055,P(79+z,.35),.2)
        if ti==6 and abs(t0-tc)<.02:
            for j,z in enumerate((0,4,7,12,16,19,24)): soma(t0+j*.06,P(72+z,.6),.26,.3+j*.06)
            t=tt(1.6); soma(t0,(np.sin(6.2832*np.cumsum(60+90*np.exp(-t*5))/sr)*np.exp(-t*3.2)).astype(np.float32),.7)
    # base musical leve
    b=0
    while b*bar<DUR-.6:
        t0=b*bar; ac=AC[b%4]; forte=t0>=tc-.2; t=tt(bar*1.04); env=np.minimum(1,t*3)*np.minimum(1,(bar*1.04-t)*3).clip(0)
        pad=sum(np.sin(6.2832*mid(60+z)*t+z)+.4*np.sin(6.2832*mid(60+z)*1.004*t) for z in ac)*env; soma(t0,pad.astype(np.float32),.022)
        t=tt(bt*.9)
        for q in (0,1.5,2.5): soma(t0+q*bt,((np.sin(6.2832*mid(36+ac[0])*t)+.3*np.sin(6.2832*mid(48+ac[0])*t))*np.exp(-t*3.4)*np.minimum(1,t*300)).astype(np.float32),.17)
        for q in range(4):
            u=tt(.2)
            if t0+q*bt>3 and (q%2==0 or forte): soma(t0+q*bt,(np.sin(6.2832*(48*u+9*(1-np.exp(-u*45))))*np.exp(-u*16)).astype(np.float32),.36)
            u=tt(.13)
            if t0>7 and q%2==1: soma(t0+q*bt,(rs.randn(len(u))*np.exp(-u*32)).astype(np.float32),.085)
            u=tt(.035)
            for h in (0,.5): 
                if t0>14: soma(t0+(q+h)*bt,(np.diff(rs.randn(len(u)+1))*np.exp(-u*130)).astype(np.float32),.035)
        b+=1
    # fim: impacto, formação e fechamento
    u=tt(2.2); soma(tf,(rs.randn(len(u))*np.exp(-u*3.4)).astype(np.float32),.11); soma(tf,(np.sin(6.2832*np.cumsum(44+80*np.exp(-u*6))/sr)*np.exp(-u*2.6)).astype(np.float32),.85)
    for j in range(16): soma(tf+.1+j*.09,P(72+esc[j%5]+12*(j//5%2),.5),.15,.2+.04*j)
    u=tt(T2-T1); soma(T1,(rs.randn(len(u))*(u/(T2-T1))**2.5).astype(np.float32),.06)
    for z in (0,4 if not rng%2 else 3,7,12,19): soma(T2,P(72+z,1.6),.3)
    x=np.stack([L[:n],R_[:n]],1); x=np.tanh(x*1.25); x[-int(.12*sr):]*=np.linspace(1,0,int(.12*sr))[:,None]
    import wave; w=wave.open(sai,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x/np.abs(x).max()*.95*32767).astype(np.int16).tobytes()); w.close()
def quadros(k,r,quais=None):
    fb,fn,fi,fp,fs,ev,tc,tf,tot=r; im=arte.imagem(k); cor=tabela(im); g=grade()
    base=np.empty((H,W,3),np.uint8); base[:]=BG; x1,y1=int(XR),int(YF)+20; cv2.rectangle(base,(15,int(Y0)),(x1-1,y1),PF,-1); cv2.rectangle(base,(15,65),(x1-1,75),(46,48,47),-1); cv2.rectangle(base,(15,80),(x1-1,90),(46,48,47),-1)
    bx,by=int(X0),int(Y0); full=arte.blocos(cor)
    for a in range(N):
        for b in range(N): 
            if g[a,b]: base[by+a*21:by+a*21+21,bx+b*21:bx+b*21+21]=full[a*21:a*21+21,b*21:b*21+21]
    sub=texto('SUBSCRIBE',800,142,(255,236,84),(255,164,8),17); subs=[cv2.resize(sub,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for s in np.linspace(.95,1.0,9)]
    CF=np.random.RandomState(9).rand(90,3); cp=capa(k,im); FC=int(74.35*FPS); T1=max(tf+3.2,67.4); T2=T1+1.7; F1,F2=int(T1*FPS),int(T2*FPS); nb=int(fn[F1]); Pf=forma(k,im,cor,nb)
    m24=cv2.resize(im,(24,24),interpolation=cv2.INTER_AREA); pf=np.array([(X0+(b*2+2)*C,Y0+(a*2+2)*C) for a,b in Pf]); p0=fb[F1,:nb].copy(); corf=[tuple(int(v) for v in np.clip(m24[a,b].astype(int)*1.05+8,0,255)) for a,b in Pf]
    # cada bola vai para um ponto próximo no ângulo, para o voo ficar limpo
    o1=np.argsort(np.arctan2(p0[:,1]-620,p0[:,0]-540)); o2=np.argsort(np.arctan2(pf[:,1]-620,pf[:,0]-540)); alvo=np.empty_like(pf); cf=[None]*nb
    for a,b in zip(o1,o2): alvo[a]=pf[b]; cf[a]=corf[b]
    ei=0; caindo=[]; resta=tot; barra=1.; moldura=[(a,b) for a in range(N) for b in range(N) if g[a,b]==2]; rs=np.random.RandomState(2); fl=[]; F_=int(tf*FPS); cg=[]
    for f in range(F):
        while ei<len(ev) and ev[ei,0]==f:
            _,ti,a,b=ev[ei]; ei+=1
            if ti==0:
                resta-=1; base[by+a*21:by+a*21+21,bx+b*21:bx+b*21+21]=PF; caindo.append((f,a,b,rs.uniform(-50,50),rs.uniform(-70,10)))
            elif 2<=ti<=6 and f<F_+30: fl.append((f,a,int(b)))
        caindo=[c for c in caindo if f-c[0]<16]; fl=[c for c in fl if f-c[0]<18]; barra+=(resta/tot-barra)*.12
        if quais is not None and f not in quais: continue
        if f>=FC: yield f,cp; continue
        t=f/FPS; q=base.copy(); est=fs[f]; L_=int(XR-X0)
        cv2.rectangle(q,(15,65),(15+int(L_*barra),75),(246,137,87),-1); cv2.rectangle(q,(15,80),(15+int(L_*(f/FC)),90),(222,228,230),-1)
        if est:
            fase=t*.35; on=min(1,(t-tc)*2.2)
            for a,b in moldura:
                d=(np.arctan2(a-24.5,b-24.5)/6.2832)+fase; c=rainb(d); c=tuple(158*(1-on)+v*on for v in c); miolo=0<a<49 and 0<b<49; bl(q,X0+(b+.5)*C,Y0+(a+.5)*C,c,al=1 if not miolo else max(0,min(1,1-(f-F1)/30)))
        for f0,a,b,vx,vy in caindo:
            u=(f-f0)/16; s=C*(1-u)**.8; w=min(1,u*3); c=cor[a,b].astype(float); c=c+(255-c)*max(0,.75-u*2.4); bl(q,X0+(b+.5)*C+vx*u*.35,Y0+(a+.5)*C+(vy*u+90*u*u)*.35,c,s,1-u*.5)
        if 34.6<=t and f<F1:
            if t>=36 or int(t*8)%2:
                cv2.rectangle(q,(int(CX)-10,int(Y0+37*C)-3),(int(CX)+10,int(Y0+37*C)+3),(20,176,235),-1)
                for z in range(3):
                    y=Y0+49.6*C-((t*36+z*75)%225); cv2.polylines(q,[np.int32([(CX-6,y+4),(CX,y-2),(CX+6,y+4)])],False,(24,150,180),3,cv2.LINE_AA)
        # piso e raquete
        cv2.rectangle(q,(15,int(YF)),(x1-1,int(YF)+20),(255,215,170),-1); cv2.rectangle(q,(17,int(YF)+2),(x1-3,int(YF)+18),LJ,-1)
        px,pw=fp[f]
        if f<F1+40:
            k2=max(0,(f-F1)/40); y=int(YP+k2*60); a,b=int(px-pw/2*(1-k2)),int(px+pw/2*(1-k2)); 
            if b>a+6: cv2.rectangle(q,(a,y),(b,y+20),(255,226,190),-1); cv2.rectangle(q,(a+2,y+2),(b-2,y+18),LJ,-1)
        for x,y,ti in fi[f]:
            if ti: cola(q,IT[int(ti)],x,y,1 if f<F1 else max(0,1-(f-F1)/20))
        for f0,a,b in fl:
            u=(f-f0)/18; cv2.circle(q,(int(a),int(b)),int(20+90*u),tuple(int(v) for v in np.array((255,240,150))*(1-u)+np.array(PF)*u),max(1,int(7*(1-u))),cv2.LINE_AA)
        # bolas
        n=int(fn[f]); cb=(255,255,255) if not est else (255,211,52)
        if f<F1: pts=fb[f,:n]; cs=None
        else:
            u=np.clip((f-F1)/(F2-F1),0,1); u=u*u*(3-2*u); u2=np.linspace(0,1,nb)*.0+u; pts=p0*(1-u)+alvo*u+np.stack([np.sin(np.linspace(0,60,nb)+t*3),np.cos(np.linspace(0,71,nb)+t*3)],1)*40*(u*(1-u)*4); cs=u
            if f>=F2: pts=pts+np.stack([np.zeros(nb),np.sin((t-T2)*6-alvo[:,0]*.006)*6*min(1,(t-T2)*2)],1)
        rr=R if cs is None else R+cs*9.5
        if f<F1 and f>2 and n<40:
            for z in (4,3,2,1):
                if f-z>=0:
                    m_=min(int(fn[f-z]),n)
                    for x,y in fb[f-z,:m_]: cv2.circle(q,(int(x*16),int(y*16)),int(R*16*(1-z*.16)),(92-z*12,)*3 if not est else (120-z*16,100-z*13,40),-1,cv2.LINE_AA,4)
        for i,(x,y) in enumerate(pts):
            c=cb if cs is None else tuple(cb[z]*(1-cs)+cf[i][z]*cs for z in range(3)); cv2.circle(q,(int(x*16),int(y*16)),int(rr*16),c,-1,cv2.LINE_AA,4)
        if 0<=f-F_<16: 
            u=1-(f-F_)/16; q[by:by+1050,bx:bx+1050]=(q[by:by+1050,bx:bx+1050]*(1-u*.75)+np.array((255,236,150))*u*.75).astype(np.uint8)
        # confete da vitória
        if f==F_: cg[:]=[]
        if f>=F_:
            for z in range(90):
                h,h2,h3=CF[z]; y=-40+(t-tf)*(260+h*300)-h2*900; x=h3*1080+np.sin(t*2+z)*30
                if -20<y<H: 
                    a=t*4+z; dx,dy=9*np.cos(a),9*np.sin(a); cv2.fillPoly(q,[np.int32([(x-dx,y-dy),(x+dy*.6,y-dx*.6),(x+dx,y+dy),(x-dy*.6,y+dx*.6)])],rainb(z*.13),cv2.LINE_AA)
        cola(q,subs[int(round((np.sin(t*3.2)+1)*4))],540,1637)
        yield f,q
def tempos(r): T1=max(r[7]+3.2,67.4); return T1,T1+1.7
if __name__=='__main__':
    k=sys.argv[1]; r=prepara(k); print(k,'estrela',round(r[6],2),'fim',round(r[7],2),flush=True)
    if '--quadros' in sys.argv:
        ts=[float(x) for x in sys.argv[-1].split(',')]; fs_={min(F-1,int(t*FPS)) for t in ts}; L=[cv2.resize(q,(360,640),interpolation=cv2.INTER_AREA) for f,q in quadros(k,r,fs_)]
        while len(L)%6: L.append(L[-1]*0)
        cv2.imwrite(f'/tmp/q_{k}.png',np.vstack([np.hstack(L[i:i+6]) for i in range(0,len(L),6)])[...,::-1]); sys.exit()
    d=sys.argv[2]; os.makedirs(d,exist_ok=True); som(r,k,f'{d}/{k}.wav',*tempos(r))
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-i',f'{d}/{k}.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','44100','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','75','-movflags','+faststart',f'{d}/{k}.tmp.mp4'],stdin=subprocess.PIPE)
    for f,q in quadros(k,r): p.stdin.write(q.tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(f'{d}/{k}.tmp.mp4',f'{d}/{k}.mp4'); os.remove(f'{d}/{k}.wav'); cv2.imwrite(f'{d}/{k}.jpg',capa(k,arte.imagem(k))[...,::-1],[1,92])
