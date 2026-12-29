"""Simulação determinística do quebra-blocos: 50x50 células, física + "diretor" que controla o ritmo."""
import numpy as np
from numba import njit
N=50; C=21.0; X0=15.0; Y0=100.0; YB=Y0+N*C; YP=1344.0; YF=1492.0; XL=X0; XR=X0+N*C
FPS=60; SUB=5; DUR=75.0; PS=.05; F=int(FPS*DUR); MAXB=576; MAXI=60; R=9.5
CX=X0+24.5*C
def grade():
    """0 vazio, 1 bloco colorido, 2 moldura fixa"""
    g=np.ones((N,N),np.int8)
    g[0]=g[-1]=2; g[:,0]=g[:,-1]=2
    g[32:37,21:28]=0
    g[31,22:27]=2; g[33:36,20]=2; g[33:36,28]=2
    g[37:,23]=2; g[37:,25]=2; g[37,22]=g[37,26]=2; g[37:,24]=0
    return g
@njit(cache=True)
def sim(g,seed,alvoT,alvoP,tGate,tStar):
    np.random.seed(seed)
    dt=1.0/(FPS*SUB)
    B=np.zeros((MAXB,5)) # x y vx vy modo(0 livre,1 no canal subindo,2 descendo)
    nb=1; B[0,0]=CX; B[0,1]=YP-R-1; B[0,3]=-1.0; B[0,4]=1
    I=np.zeros((MAXI,5)) # x y tipo vivo vy
    fb=np.zeros((F,MAXB,2),np.float32); fn=np.zeros(F,np.int32)
    fi=np.zeros((F,MAXI,3),np.float32); fp=np.zeros((F,2),np.float32); fs=np.zeros(F,np.int8)
    ev=np.zeros((20000,4),np.int32); ne=0
    px=CX; pw=215.0; pwa=215.0
    tot=0
    for a in range(N):
        for b in range(N):
            if g[a,b]==1: tot+=1
    rest=tot; estrela=False; tCatch=-1.0; tFim=-1.0; ultItem=0.0; pend=0; starSolta=False; lastrow=25;lastcol=25
    for f in range(F):
        t=f/FPS
        gate = t>=tGate
        # diretor
        prog=1-rest/tot
        alvo=np.interp(t,alvoT,alvoP)
        if not estrela and pend==0:
            if t>=tStar and not starSolta: pend=5
            elif t<tStar-1.5 and t>3.0 and ((t-ultItem>3.4 and (prog<alvo or nb<1+t/9.0)) or t-ultItem>7.0):
                pend = 1 if (nb<=2+t/14 and np.random.random()<.6) else 2
                if np.random.random()<.16: pend=3
        for s in range(SUB):
            sp=(980.0 if not estrela else 1180.0)
            if t<1.2: sp=1250.0
            if tFim>0: sp=640.0
            for i in range(nb):
                x,y,vx,vy,m=B[i]
                if m==1:  # sobe pelo canal
                    y-=sp*1.15*dt
                    if y<Y0+37*C-R:
                        an=(np.random.random()-.5)*2.0
                        if abs(an)<.25: an=.25 if an>=0 else -.25
                        vx=np.sin(an);vy=-np.cos(an);m=0
                    B[i,0]=CX;B[i,1]=y;B[i,2]=vx;B[i,3]=vy;B[i,4]=m; continue
                if m==2:
                    y+=sp*dt
                    if y>YB+R:
                        an=(np.random.random()-.5)*1.1
                        vx=np.sin(an);vy=np.cos(an);m=0
                    B[i,0]=CX;B[i,1]=y;B[i,2]=vx;B[i,3]=vy;B[i,4]=m; continue
                dentro = y<YB
                # eixo x
                nx=x+vx*sp*dt; hit=False
                if dentro:
                    c=int((nx+(R if vx>0 else -R)-X0)//C)
                    for k in range(3):
                        r=int((y+(k-1)*R*.62-Y0)//C)
                        if 0<=r<N and 0<=c<N and g[r,c]>0:
                            if g[r,c]==1:
                                g[r,c]=0; rest-=1; ev[ne,0]=f;ev[ne,1]=0;ev[ne,2]=r;ev[ne,3]=c; ne+=1
                                if not estrela or np.random.random()<.8: hit=True
                                if estrela and nb<MAXB and np.random.random()<PS:
                                    an=np.random.random()*6.2832; B[nb]=B[i]; B[nb,4]=0; B[nb,2]=np.cos(an);B[nb,3]=np.sin(an); nb+=1
                                if pend>0 and not (pend==5 and (r<8)):
                                    for j in range(MAXI):
                                        if I[j,3]==0:
                                            I[j,0]=X0+(c+.5)*C;I[j,1]=Y0+(r+.5)*C;I[j,2]=pend;I[j,3]=1;I[j,4]=0;break
                                    if pend==5: starSolta=True
                                    pend=0; ultItem=t
                                elif estrela and np.random.random()<.012:
                                    for j in range(MAXI):
                                        if I[j,3]==0:
                                            q=np.random.random()
                                            I[j,0]=X0+(c+.5)*C;I[j,1]=Y0+(r+.5)*C;I[j,2]=(2 if q<.55 else (1 if q<.8 else (3 if q<.92 else 5)));I[j,3]=1;I[j,4]=0;break
                            else: hit=True
                else:
                    if nx<XL+R or nx>XR-R: hit=True
                if hit:
                    vx=-vx; vy+=(np.random.random()-.5)*.16
                else: x=nx
                # eixo y
                ny=y+vy*sp*dt; hit=False
                if ny-R<YB and ny+R>Y0:
                    r=int((ny+(R if vy>0 else -R)-Y0)//C)
                    for k in range(3):
                        c=int((x+(k-1)*R*.62-X0)//C)
                        if 0<=r<N and 0<=c<N and g[r,c]>0:
                            if g[r,c]==1:
                                g[r,c]=0; rest-=1; ev[ne,0]=f;ev[ne,1]=0;ev[ne,2]=r;ev[ne,3]=c; ne+=1
                                if not estrela or np.random.random()<.8: hit=True
                                if estrela and nb<MAXB and np.random.random()<PS:
                                    an=np.random.random()*6.2832; B[nb]=B[i]; B[nb,4]=0; B[nb,2]=np.cos(an);B[nb,3]=np.sin(an); nb+=1
                                if pend>0 and not (pend==5 and (r<8)):
                                    for j in range(MAXI):
                                        if I[j,3]==0:
                                            I[j,0]=X0+(c+.5)*C;I[j,1]=Y0+(r+.5)*C;I[j,2]=pend;I[j,3]=1;I[j,4]=0;break
                                    if pend==5: starSolta=True
                                    pend=0; ultItem=t
                            else: hit=True
                # entrada do canal por cima
                if vy>0 and abs(x-CX)<11 and y<Y0+37*C and ny+R>=Y0+37*C:
                    if gate or t<1.5: hit=True
                    else:
                        B[i,0]=CX;B[i,1]=y;B[i,4]=2; continue
                if ny+R>YF: hit=True
                pad=False
                if vy>0 and y+R<=YP+4 and ny+R>=YP and abs(x-px)<pwa/2+R:
                    pad=True
                    if ne<19990: ev[ne,0]=f;ev[ne,1]=1;ev[ne,2]=0;ev[ne,3]=0; ne+=1
                    if abs(x-CX)<46:
                        B[i,0]=CX;B[i,1]=YP-R-1;B[i,4]=1; continue
                    # mira: bate na moldura e volta embaixo do canal
                    alt=2*(YP-R-YB-R); dx=CX-x+(np.random.random()-.5)*60
                    if abs(dx)>alt*1.5: dx=np.sign(dx)*alt*1.5
                    L=np.sqrt(dx*dx+alt*alt); vx=dx/L; vy=-alt/L
                elif hit:
                    vy=-vy; vx+=(np.random.random()-.5)*.16
                else: y=ny
                # normaliza e evita trajetórias presas
                L=np.sqrt(vx*vx+vy*vy); vx/=L;vy/=L
                if abs(vy)<.2: vy=.2*(1 if vy>=0 else -1)
                if abs(vx)<.09 and dentro: vx=.09*(1 if vx>=0 else -1)
                # fim: puxa para os últimos blocos
                if estrela and tFim<0 and rest>0 and (rest<520 or t>tCatch+3.0) and i%2==0:
                    tx=X0+(lastcol+.5)*C-x; ty=Y0+(lastrow+.5)*C-y; l2=np.sqrt(tx*tx+ty*ty)+1e-6
                    vx+=tx/l2*.04; vy+=ty/l2*.04
                    L=np.sqrt(vx*vx+vy*vy); vx/=L;vy/=L
                B[i,0]=min(max(x,XL+R),XR-R);B[i,1]=y;B[i,2]=vx;B[i,3]=vy
        if estrela and rest>0:
            # escolhe um bloco que ainda resta
            k=np.random.randint(rest); q=0
            if f%9==0:
                for a in range(N):
                    for b in range(N):
                        if g[a,b]==1:
                            if q==k: lastrow=a;lastcol=b
                            q+=1
        if rest==0 and tFim<0:
            tFim=t; ev[ne,0]=f;ev[ne,1]=9; ne+=1
        if tFim>0 and nb<MAXB and f%2==0:
            for z in range(min(nb,14)):
                if nb<MAXB:
                    i=np.random.randint(nb)
                    if B[i,4]==0 and B[i,1]<YB-20:
                        an=np.random.random()*6.2832
                        B[nb]=B[i]; B[nb,2]=np.cos(an);B[nb,3]=np.sin(an); nb+=1
        # itens
        melhorI=-1; ybest=-1.0
        for j in range(MAXI):
            if I[j,3]==1:
                I[j,4]=min(I[j,4]+900/FPS,430.0); I[j,1]+=I[j,4]/FPS
                if I[j,1]>YP-14 and I[j,1]<YP+30 and abs(I[j,0]-px)<pwa/2+22:
                    I[j,3]=0; k=int(I[j,2]); ev[ne,0]=f;ev[ne,1]=1+k;ev[ne,2]=int(I[j,0]);ev[ne,3]=int(I[j,1]); ne+=1
                    if k==1:
                        for z in range(3):
                            if nb<MAXB:
                                B[nb,0]=CX;B[nb,1]=YP-R-1+z*46;B[nb,2]=0;B[nb,3]=-1;B[nb,4]=1; nb+=1
                    elif k==2:
                        n0=nb
                        lim=(MAXB if estrela else int(6+t*.42))
                        for z in range(n0):
                            for w in range(2):
                                if nb<lim and B[z,4]==0:
                                    an=np.random.random()*6.2832
                                    B[nb]=B[z]; B[nb,2]=np.cos(an);B[nb,3]=np.sin(an); nb+=1
                    elif k==3: pw=min(pw+55,470)
                    elif k==5 and not estrela:
                        estrela=True; tCatch=t; n0=nb
                        for z in range(n0):
                            for w in range(1):
                                if nb<MAXB and B[z,4]==0:
                                    an=np.random.random()*6.2832
                                    B[nb]=B[z]; B[nb,2]=np.cos(an);B[nb,3]=np.sin(an); nb+=1
                elif I[j,1]>YF-10: I[j,3]=0
                elif I[j,1]>ybest and I[j,1]>YB-260: ybest=I[j,1]; melhorI=j
        # raquete
        alvox=CX; tmin=9e9
        for i in range(nb):
            if B[i,4]==0 and B[i,1]>YB and B[i,3]>0 and B[i,1]<YP:
                tt=(YP-B[i,1])/(B[i,3]*980)
                if tt<tmin:
                    tmin=tt; xx=B[i,0]+B[i,2]*980*tt
                    if xx<XL: xx=2*XL-xx
                    if xx>XR: xx=2*XR-xx
                    alvox=xx
        if melhorI>=0 and tmin>.3: alvox=I[melhorI,0]
        elif tmin>8e9: alvox=CX+np.sin(t*1.3)*30
        pwa+=(pw-pwa)*.12
        d=(alvox-px)*.22; d=min(max(d,-34.0),34.0); px+=d
        px=min(max(px,XL+pwa/2),XR-pwa/2)
        fn[f]=nb
        for i in range(nb): fb[f,i,0]=B[i,0];fb[f,i,1]=B[i,1]
        for j in range(MAXI):
            if I[j,3]==1: fi[f,j,0]=I[j,0];fi[f,j,1]=I[j,1];fi[f,j,2]=I[j,2]
        fp[f,0]=px;fp[f,1]=pwa; fs[f]=1 if estrela else 0
    return fb,fn,fi,fp,fs,ev[:ne],tCatch,tFim,tot
AT=np.array([0,8,20,30,40,50,57,75.]); AP=np.array([0,.02,.08,.16,.27,.42,.55,.6])
def melhor(base,n=60):
    """testa várias sementes e fica com a de ritmo melhor"""
    best=None
    for s in range(n):
        r=sim(grade(),base*1000+s,AT,AP,36.0,55.0)
        tc,tf,tot,ev=r[6],r[7],r[8],r[5]
        if tf<0 or tc<0: continue
        q=ev[ev[:,1]==0][:,0]/FPS
        e=sum(abs((q<t).sum()/tot-p) for t,p in zip([12,20,30,40,50,57],[.03,.08,.16,.27,.42,.55]))
        # buracos longos sem quebrar nada são chatos
        gap=np.diff(np.concatenate([[0],q[q<tc]])).max()
        e+=max(0,gap-1.6)*.25+abs(tf-64.5)*.06+abs(tc-57.5)*.05+max(0,tf-66)*.6
        if best is None or e<best[0]: best=(e,s,r,gap)
    return best
if __name__=="__main__":
    import time;t=time.time();b=melhor(1,60);print(time.time()-t)
    e,s,r,gap=b;ev=r[5];q=ev[ev[:,1]==0][:,0]/FPS
    print(e,s,"gap",gap,"star",r[6],"fim",r[7],"tot",r[8]);print([(t,round((q<t).sum()/r[8],3),int(r[1][min(F-1,t*FPS)])) for t in (3,8,12,20,30,40,50,57,60,62,64,66)])
    print([(t,round((q<t).sum()/r[8],2),int(r[1][int(t*60)])) for t in np.arange(57,66,.5)]);print([(round(a/60,1),b-1) for a,b,_,_ in ev if b>1][:30])
