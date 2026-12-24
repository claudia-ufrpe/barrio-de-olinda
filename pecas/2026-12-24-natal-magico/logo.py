# Gera logo-nevada.png: logo dourada com neve no barril e em cima das letras de BARRIO.
# Medidas em pixels da logo original (719x740). Rodar da raiz do repositório.
import cv2, numpy as np
from scipy.ndimage import gaussian_filter as G, distance_transform_edt as DT
D='pecas/2026-12-24-natal-magico/'; rng=np.random.default_rng(11)
S=4; M=70                                   # ampliação de trabalho e moldura
L=np.pad(cv2.imread('marca/logo/barrio-logo-creme.png',-1)[...,3],M)
L=G(cv2.resize(L,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).astype(np.float32)/255,1.8)
a=np.clip((L-.5)*3+.5,0,1); H,W=a.shape; m=a>.5

def onda(n,s_):                             # ondulação suave, amplitude ~1
    r=G(rng.standard_normal(n+800),s_*S)[400:400+n]; r=r-r.mean(); return r/r.std()
def ruido(sh,s_):
    f=max(1,int(s_/4)); r=G(rng.standard_normal((sh[0]//f+2,sh[1]//f+2)).astype(np.float32),s_/f)
    r=cv2.resize(r,(sh[1],sh[0]),interpolation=cv2.INTER_CUBIC) if f>1 else r[:sh[0],:sh[1]]
    return r/r.std()
def sd(k): return (DT(~k)-DT(k)).astype(np.float32)/S       # distância até a borda (negativa dentro)

neve=np.full((H,W),50,np.float32)           # campo de distância da neve toda
relevo=np.zeros((H,W),np.float32)
def monte(topo,x0,x1,alt,desce,linguas,raio=9,pico=.5,k=3.5,inc=1.0):
    """Um monte de neve entre x0 e x1, sobre a superfície que fica entre as alturas topo=(y,y). alt=altura; desce=quanto cobre a frente;
    linguas=[(x, meia-largura, y final)], pontas sempre arredondadas."""
    global neve
    X0,X1=int((x0+M)*S),int((x1+M)*S); n=X1-X0; xs=np.arange(X0,X1)
    t0,t1=[int((q+M)*S) for q in topo]; faixa=m[t0:t1,X0:X1]
    top=faixa.argmax(0)+t0; i=np.flatnonzero(faixa.any(0))
    top=np.interp(np.arange(n),i,top[i]).astype(float)
    top=G(top,2.5*S,mode='nearest')
    u=np.linspace(-1,1,n); e=np.clip(1-np.abs(u)**3.2,0,1)**.55           # ombros redondos
    ass=1+.10*np.clip(1-np.abs(u-(pico*2-1)),0,1)-.05                   # ponto mais alto fora do centro
    h=alt*e*ass+(onda(n,16)*.055+onda(n,6)*.022)*alt*e
    b=desce*e**.4*(1+.12*onda(n,9))
    # recorte com folga
    ya=int(top.min()-(alt+14)*S); yb=int(max([(l[2]+M+l[1]+14)*S for l in linguas]+[top.max()+(desce+14)*S]))
    xa,xb=X0-14*S,X1+14*S; yy=np.arange(ya,yb)[:,None]; xx=np.arange(xa,xb)[None]
    corpo=np.zeros((yb-ya,xb-xa),bool); corpo[:,X0-xa:X1-xa]=(yy>=top-h*S)&(yy<=top+b*S)
    ds=[sd(corpo)]
    for lx,lr,ly in linguas:                 # cada língua: larga em cima, estreita um pouco, ponta redonda
        cx=(lx+M)*S; y1=(ly-lr*.8+M)*S
        y0=np.interp(cx,xs,top)
        t=np.clip((yy-y0)/max(y1-y0,1),0,1)
        r=lr*S*(1.55-.75*t**.6); torto=np.sin(t*2.6+lx)*.10*lr*S
        lin=(np.abs(xx-cx-torto)<=r)&(yy>=y0)&(yy<=y1)
        lin|=(((xx-cx-np.sin(2.6+lx)*.10*lr*S)/(.80*lr*S))**2+((yy-y1)/(.80*lr*S))**2)<=1
        ds.append(sd(lin))
    d=-k*np.log(sum(np.exp(-q/k) for q in ds))+k*.05                     # une tudo com cantos macios
    d+=ruido(d.shape,2.2*S)*.30+ruido(d.shape,.8*S)*.13                 # beira de neve fofa
    vol=raio*np.sqrt(np.clip(1-(1-np.clip(-d/raio,0,1))**2,0,1))
    vol=G(vol,1.3*S)
    neve[ya:yb,xa:xb]=np.minimum(neve[ya:yb,xa:xb],d); relevo[ya:yb,xa:xb]=np.maximum(relevo[ya:yb,xa:xb],vol)

# ---------- BARRIL (triângulos de cima: x 229-270 / 340-381 / 444-485)
monte((-5,30),201,507,36,7,[(303,18,106),(284,9,60),(413,18,84),(434,8,44),(216,8,62),(494,8,52)],raio=13,pico=.55,k=5)
monte((30,90),114,172,24,9,[(131,11,120),(156,8,82)],raio=11,pico=.6,k=5)
monte((30,90),536,606,24,9,[(589,11.5,108),(558,9,80)],raio=11,pico=.4,k=5)
# ---------- BARRIO
monte((505,530),-1,96,23,8,[(16,10,541),(70,9,531)],raio=9,pico=.35,k=3.5)
monte((505,530),164,216,21,9,[(179,9,537),(202,8,531)],raio=9,pico=.55,k=3.5)
monte((505,530),270,366,23,8,[(290,10,545),(340,9,531)],raio=9,pico=.6,k=3.5)
monte((505,530),399,495,23,8,[(413,9,535),(463,9,532)],raio=9,pico=.4,k=3.5)
monte((505,530),526,568,20,11,[(536,9,543),(558,8.5,534)],raio=9,pico=.45,k=3.5)
monte((505,530),602,699,23,8,[(630,10,533),(674,9,533)],raio=9,pico=.55,k=3.5)

nm=G(np.clip(.5-neve*S/3,0,1),.8)
z=relevo*S*1.0+(ruido((H,W),4.5*S)*2.0+ruido((H,W),1.8*S)*.75)*np.clip(-neve/3,0,1)+ruido((H,W),2.0)*.34
gy,gx=np.gradient(z); N=np.dstack([-gx,-gy,np.full_like(z,1.35)]); N/=np.linalg.norm(N,axis=2,keepdims=True)
l=np.array([-.38,-.70,.60]); l/=np.linalg.norm(l); dif=np.clip((N@l)*.62+.40,0,1)
sombraC,luzC=np.array([.60,.62,.75]),np.array([1.0,.995,.985])
corN=sombraC+(luzC-sombraC)*np.clip(dif*1.10,0,1)[...,None]**.9
# dourado uniforme, com variação mínima de cima a baixo
g=np.linspace(0,1,H)[:,None,None]
c=np.repeat(np.array([.995,.835,.52])*(1-g)+np.array([.965,.745,.385])*g,W,1)
som=np.roll(G(nm,2.6*S),(int(2.8*S),int(1.0*S)),(0,1)); con=np.roll(G(nm,.9*S),int(.8*S),0)
som=np.clip(.34*som+.22*con,0,1)[...,None]
c=c*(1-som)+np.array([.42,.20,.10])*som     # sombra quente e leve
c=c*(1-nm[...,None])+corN*nm[...,None]
A=np.maximum(a,nm)
res=np.dstack([c[...,::-1].clip(0,1)*255,A*255]).astype(np.float32)
res[...,:3]*=A[...,None]; res=cv2.resize(res,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA); res[...,:3]/=np.maximum(res[...,3:]/255,1e-3)
res[...,:3]+=rng.random(res.shape[:2])[...,None]+rng.random(res.shape[:2])[...,None]-1+.5   # grãozinho que evita faixas no dourado
cv2.imwrite(D+'logo-nevada.png',res.clip(0,255).astype(np.uint8))
# conferência: a neve não pode encostar em nenhum furinho/vão da logo
furos=cv2.connectedComponentsWithStats((~m).astype(np.uint8))
for i in range(1,furos[0]):
    x,y,w,h,ar=furos[2][i]
    if x>0 and ar>50*S*S: print('vão x=%d y=%d folga até a neve: %.1f px'%(x/S-M,y/S-M,neve[furos[1]==i].min()))
