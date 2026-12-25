# Prepara: foto com luz de Natal (vermelho e dourado), logo nevada, névoa e grão.
import cv2, numpy as np
from scipy.ndimage import gaussian_filter as G, distance_transform_edt as DT
D='pecas/2026-12-24-natal-magico/'; rng=np.random.default_rng(7)
# ---------- foto
im=cv2.imread('fotos/fachada-barrio-gente.jpg')[:,:,::-1].astype(np.float32)/255
lum=(im*[.3,.59,.11]).sum(2)
hsv=cv2.cvtColor(im.astype(np.float32),cv2.COLOR_RGB2HSV)
paradas=np.array([0,.22,.5,.78,1]); cores=np.array([[.10,.012,.03],[.36,.03,.06],[.80,.20,.12],[1,.66,.34],[1,.93,.78]])
mapa=np.stack([np.interp(lum,paradas,cores[:,c]) for c in range(3)],2)
yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]]
azul=((hsv[...,0]>170)&(hsv[...,0]<250)&(lum>.45)&(xx<235)&(yy<860)).astype(np.float32); azul=G(azul,5)
base=np.clip((lum-.0)*1.0,0,1)
k=(.10+.62*azul)[...,None]
out=im*(1-k)+mapa*k
out*=np.array([1.08,1.0,.90])                       # luz quente
out=np.clip(out,0,1)**1.0
bloom=G(np.clip(out-.62,0,1),(22,22,0)); out=1-(1-out)*(1-np.clip(bloom*1.1*np.array([1,.8,.5]),0,1))
big=cv2.resize((out*255).clip(0,255).astype(np.uint8),(1800,2400),interpolation=cv2.INTER_LANCZOS4)
big=cv2.addWeighted(big,1.35,cv2.GaussianBlur(big,(0,0),2.2),-.35,0)
cv2.imwrite(D+'foto.jpg',big[:,:,::-1],[1,93])
# ---------- névoa e grão
def fbm(n):
    o=np.zeros((n,n));
    for s,p in((120,1),(60,.55),(30,.3),(14,.14)): r=G(rng.standard_normal((n,n)),s,mode='wrap'); o+=p*r/r.std()
    return (o-o.min())/(o.max()-o.min())
f=np.clip((fbm(1200)-.38)/.75,0,1)**1.5*.55
cv2.imwrite(D+'nevoa.png',np.dstack([np.full_like(f,120),np.full_like(f,170),np.full_like(f,255),f*255]).astype(np.uint8))
g=rng.normal(0,1,(512,512)); 
cv2.imwrite(D+'grao.png',np.dstack([np.where(g>0,255,0).astype(float)]*3+[np.clip(np.abs(g)*17,0,60)]).astype(np.uint8))
t=cv2.imread(D+'logo-nevada.png',-1).astype(float); q=t[...,3:]/255; v=t[...,:3]*q+np.array([32,18,130])*(1-q); cv2.imwrite('/tmp/ln.png',v)

