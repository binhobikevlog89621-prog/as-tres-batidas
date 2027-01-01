"""Luz dinâmica: escurece a cena e acende só perto de cada lâmpada."""
from direcao import *
# ---------- luz ----------
def ilumina(amb,luzes=()):
    """Escurece a cena e acende só o que está perto de cada luz: (x,y,raio,(R,G,B),força)."""
    h,w=p.A.shape[:2]; n=8; yy,xx=np.mgrid[0:h//n,0:w//n].astype(np.float32)*n; m=np.empty((h//n,w//n,3),np.float32); m[:]=amb[::-1]
    for x,y,r,c,k in luzes:
        if k<=0: continue
        u,v=p.at(x,y); rr=max(1,r*p.H); m+=(k*np.exp(-((xx-u)**2+(yy-v)**2)/rr**2))[:,:,None]*(np.float32(c[::-1])/255)
    m=cv2.resize(m,(w,h),interpolation=cv2.INTER_LINEAR); p.A[:]=np.clip(p.A.astype(np.float32)*m,0,255).astype(np.uint8)
NOITE=(.34,.42,.66); QUENTE=(255,196,110)
def feixe(x,y,dx,dy,abre,k=1,cor=(255,236,170)):
    """Facho de luz que se abre e some com a distância."""
    h,w=p.A.shape[:2]; n=4; a=np.array(p.at(x,y),np.float32)/n; b=np.array(p.at(x+dx,y+dy),np.float32)/n; d=b-a; c=np.hypot(*d)
    if c<4 or k<=0: return
    q=np.array([-d[1],d[0]])/c*abre*p.H/n; m=np.zeros((h//n,w//n),np.float32); cv2.fillPoly(m,[np.int32([a+q*.06,b+q,b-q,a-q*.06])],1.)
    yy,xx=np.mgrid[0:h//n,0:w//n].astype(np.float32); m*=np.clip(1-np.hypot(xx-a[0],yy-a[1])/c,0,1)**.8; m=cv2.resize(cv2.GaussianBlur(m,(0,0),3),(w,h))
    p.A[:]=np.clip(p.A+m[:,:,None]*np.float32(cor[::-1])*k,0,255).astype(np.uint8)
def facho(x,y,f,k=1,tam=300):
    """O farol girando: dois fachos opostos e um clarão quando aponta para nós."""
    if k<=0: return
    a=f*.06+.5; c=cos(a); feixe(x,y,tam*c,16*sin(a),26+14*abs(sin(a)),.62*k); feixe(x,y,-tam*c,-10*sin(a),22,.38*k); p.glow(x,y,32+46*(1-abs(c))**2,'fff0b8',.62*k); p.glow(x,y,13,'ffffff',k)
def relampago(x,y0,y1,s=0,k=1):
    pts=[(x,y0)]
    while pts[-1][1]<y1: n=len(pts); pts.append((pts[-1][0]+13*sin(n*2.7+s)+3,pts[-1][1]+11+5*sin(n*1.9+s)))
    L(pts,'cfe0ff',5*k); L(pts,'ffffff',2.2*k); m=pts[len(pts)//2]; L([m,(m[0]+14,m[1]+13),(m[0]+19,m[1]+27)],'dfeaff',1.5*k); p.glow(m[0],m[1],110,'9fb8ff',.7*k)
def clarao(f,a,d=7): return max(0,1-(f-a)/d) if f>=a else 0
