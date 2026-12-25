# Recorta Baracho (máscara em mascara.png) e escreve as duas peças.
import cv2,numpy as np,random
D='pecas/2026-12-26-confraternizacao/'
im=cv2.imread('fotos/baracho-confraternizacao.jpg').astype(np.float32)/255; m=cv2.imread(D+'mascara.png',0).astype(np.float32)/255
m=np.clip((m-.35)/.5,0,1)
cv2.fillPoly(m,[np.array([(330,480),(453,480),(453,560),(494,732),(470,742),(441,746),(330,800)])],0,cv2.LINE_AA)  # tira o resto do pedestal do microfone
m[1120:]=0
n,l,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); k=1+st[1:,4].argmax(); m*=cv2.GaussianBlur((l==k).astype(np.float32),(5,5),0)
im=np.clip(im*np.array([1.08,1.02,.98]),0,1)**.86
x0,y0,x1,y1=325,280,955,1120
im,m=im[y0:y1,x0:x1],m[y0:y1,x0:x1]
f=cv2.inpaint((im*255).clip(0,255).astype(np.uint8),((m<.9)&(m>0)).astype(np.uint8),4,cv2.INPAINT_TELEA)
S=1.9; f=cv2.resize(f,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4); m=cv2.resize(m,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
f=cv2.addWeighted(f,1.4,cv2.GaussianBlur(f,(0,0),2.4),-.4,0)
cv2.imwrite(D+'baracho.png',np.dstack([f,(m.clip(0,1)*255).astype(np.uint8)]))

random.seed(4)
def varal(w,y,queda,n,h):
    P=lambda t:(-20+(w+40)*t, y+4*queda*t*(1-t)); o=''
    cor=['#e2a210','#4a2a1a','#f7c535','#ffffff']
    for i in range(n):
        a,b=P((i+.08)/n),P((i+.92)/n); mx=(a[0]+b[0])/2; c=cor[i%4]; ln='stroke="#e2a210" stroke-width="3"' if c=='#ffffff' else ''
        o+=f'<g class="band" style="transform-origin:{mx:.0f}px {a[1]:.0f}px;animation-delay:-{random.random()*4:.2f}s"><path d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f} L{b[0]:.0f},{b[1]+h:.0f} L{mx:.0f},{(a[1]+b[1])/2+h*.7:.0f} L{a[0]:.0f},{a[1]+h:.0f}Z" fill="{c}" {ln}/></g>'
    return f'<path d="M-20,{y} Q{w/2},{y+2*queda} {w+20},{y}" fill="none" stroke="#4a2a1a" stroke-width="4"/>'+o
def pag(arq,tit,cls,attr,css,W,H,var):
    open(D+arq,'w').write(f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>{tit}</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><link rel="stylesheet" href="festa.css">
<style>{css}</style></head><body>
<div class="peca {cls}" {attr}>
  <div class="azulejo"></div><div class="clarao"></div>
  <svg class="varal" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{var}</svg>
  <img class="cantor" src="baracho.png" alt="Baracho tocando e sorrindo">
  <div class="pe"></div>
  <img class="logo" src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar">
  <div class="conf">Confraternização<br>do Barrio</div>
  <div class="bloco"><div class="som">com o som de</div><div class="nome">Baracho</div></div>
  <div class="quando"><b class="l1">Sábado</b><b class="l2">26/12</b><b class="l3">16h</b></div>
  <div class="couvert">Couvert<br><b>R$ 15</b></div>
  <div class="prato"><div class="cortesia">Cortesia da casa</div><div class="gratinado">Gratinado de bacalhau</div><div class="ate">servido até acabar</div></div>
</div></body></html>''')
pag('story.html','Story — Confraternização','story','data-duracao="15"','''
.cantor { left: 178px; top: 512px; width: 920px; }
.logo { left: 64px; top: 158px; width: 138px; }
.conf { --t: 112px; left: 58px; top: 322px; }
.bloco { left: 62px; top: 590px; } .som { --s: 50px; } .nome { --n: 122px; margin-top: 8px; }
.quando { left: 62px; top: 812px; } .l1 { font-size: 66px; } .l2 { font-size: 92px; margin-top: 8px; } .l3 { font-size: 112px; margin-top: 8px; }
.couvert { --c: 46px; left: 62px; top: 1130px; } .couvert b { font-size: 62px; }
.pe { height: 420px; }
.prato { top: 1524px; } .cortesia { --k: 46px; } .gratinado { --g: 88px; margin-top: 10px; } .ate { --a: 52px; margin-top: 8px; }
''',1080,1920,varal(1080,24,46,13,82))
pag('whatsapp.html','WhatsApp — Confraternização','zap','data-estatico','''
.peca { width: 1080px; height: 1080px; }
.cantor, .cortesia { animation: none; } .varal { display: none; }
.cantor { left: 448px; top: 84px; width: 640px; }
.logo { left: 56px; top: 66px; width: 112px; }
.conf { --t: 78px; left: 53px; top: 206px; }
.bloco { left: 56px; top: 392px; } .som { --s: 36px; } .nome { --n: 82px; margin-top: 4px; }
.quando { left: 56px; top: 540px; } .l1 { font-size: 48px; } .l2 { font-size: 66px; margin-top: 4px; } .l3 { font-size: 66px; margin-top: 4px; }
.couvert { --c: 34px; left: 300px; top: 640px; } .couvert b { font-size: 46px; }
.pe { height: 306px; }
.prato { top: 792px; } .cortesia { --k: 38px; } .gratinado { --g: 86px; margin-top: 8px; } .ate { --a: 44px; margin-top: 6px; }
''',1080,1080,'')
