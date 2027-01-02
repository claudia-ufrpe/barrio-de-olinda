# Seis fotos (uma por grupo) passando dentro do story; bandeirinhas balançando no alto.
import random
from PIL import Image,ImageOps,ImageEnhance
D='pecas/2026-12-27-gente-querida/'; U='/root/.claude/uploads/79865cd8-3c2d-5571-8d15-aba69482cff9/'
# arquivo, brilho, quanto subir a foto (px), foco do zoom
F=[('469046da',1.05,-60,'50% 45%'),('f9ce2ed5',.93,-60,'52% 48%'),('90d8a3f4',1.05,-40,'50% 45%'),('5d011928',1.05,-60,'45% 48%'),('e8e016ed',1.0,-50,'50% 45%'),('62ea2b3e',1.10,-90,'48% 55%')]
import os
for i,(a,b,_,_) in enumerate(F):
    if not os.path.exists(U+a+'-image.jpg'): continue
    im=ImageOps.exif_transpose(Image.open(U+a+'-image.jpg')).convert('RGB'); print(a,im.size)
    im=im.resize((1296,round(im.height*1296/im.width)),Image.LANCZOS)
    ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(b)).enhance(1.05).save(f'{D}fotos/{i+1}.jpg',quality=92)
random.seed(4)
def varal(w,y,queda,n,h):
    P=lambda t:(-20+(w+40)*t, y+4*queda*t*(1-t)); o=''; cor=['#e2a210','#ffffff','#4a2a1a','#f7c535']
    for i in range(n):
        a,b=P((i+.08)/n),P((i+.92)/n); mx=(a[0]+b[0])/2
        o+=f'<g class="band" style="transform-origin:{mx:.0f}px {a[1]:.0f}px;animation-delay:-{random.random()*4:.2f}s"><path d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f} L{b[0]:.0f},{b[1]+h:.0f} L{mx:.0f},{(a[1]+b[1])/2+h*.7:.0f} L{a[0]:.0f},{a[1]+h:.0f}Z" fill="{cor[i%4]}"/></g>'
    return f'<path d="M-20,{y} Q{w/2},{y+2*queda} {w+20},{y}" fill="none" stroke="#4a2a1a" stroke-width="4"/>'+o
T=15/len(F)
fotos=''.join(f'<div class="f {"" if i==0 else "entra"+str(i%2)}" style="animation-delay:{i*T-.35:.2f}s"><img src="fotos/{i+1}.jpg" alt="" style="top:{y}px;transform-origin:{o};animation-delay:{max(0,i*T-.35):.2f}s"></div>' for i,(_,_,y,o) in enumerate(F))
open(D+'story.html','w').write(f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Story — Casa cheia de gente querida</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css">
<style>
.peca::before {{ display: none; }}
.peca {{ background: #fff; color: var(--marrom); overflow: hidden; position: relative; }}
.peca > * {{ position: absolute; }}
.janela {{ left: 0; top: 318px; width: 1080px; height: 1330px; overflow: hidden; }}
.f {{ position: absolute; inset: 0; overflow: hidden; }}
.f img {{ position: absolute; left: 0; width: 1080px; display: block; animation: chega 3.2s linear both; }}
.entra1 {{ animation: direita .7s cubic-bezier(.2,.75,.25,1) both; box-shadow: 0 0 0 10px #fff; }}
.entra0 {{ animation: esquerda .7s cubic-bezier(.2,.75,.25,1) both; box-shadow: 0 0 0 10px #fff; }}
.varal {{ left: 0; top: 0; filter: drop-shadow(0 6px 6px rgba(30,15,8,.35)); }}
.band {{ animation: vento 2.6s ease-in-out infinite alternate; }}
.logo {{ left: 58px; top: 122px; width: 150px; }}
.titulo {{ left: 252px; top: 124px; font: 900 86px/.94 var(--titulo); letter-spacing: -.03em; white-space: nowrap; }}
.azulejo {{ left: 0; top: 0; width: 1080px; height: 318px; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 120'%3E%3Cg fill='none' stroke='%23e2a210' stroke-width='2.4'%3E%3Cpath d='M60 0 120 60 60 120 0 60Z M60 26 94 60 60 94 26 60Z'/%3E%3Ccircle cx='60' cy='60' r='13'/%3E%3Ccircle cx='0' cy='0' r='20'/%3E%3Ccircle cx='120' cy='0' r='20'/%3E%3Ccircle cx='0' cy='120' r='20'/%3E%3Ccircle cx='120' cy='120' r='20'/%3E%3C/g%3E%3C/svg%3E") center / 180px 180px; opacity: .3; }}
.pe {{ left: 0; right: 0; top: 1648px; bottom: 0; background: var(--padrao) center / 120px 120px, var(--mostarda); }}
.fim {{ left: 0; right: 0; top: 1672px; text-align: center; font: 900 66px/1 var(--titulo); letter-spacing: -.02em; }}
@keyframes chega {{ from {{ transform: scale(1); }} to {{ transform: scale(1.03); }} }}
@keyframes direita {{ from {{ transform: translateX(125%) rotate(5deg); }} to {{ transform: none; }} }}
@keyframes esquerda {{ from {{ transform: translateX(-125%) rotate(-5deg); }} to {{ transform: none; }} }}
@keyframes vento {{ from {{ transform: rotate(-6deg) skewX(-6deg); }} to {{ transform: rotate(6deg) skewX(6deg); }} }}
</style></head><body>
<div class="peca story" data-duracao="15">
  <div class="azulejo"></div><div class="pe"></div>
  <div class="janela">{fotos}</div>
  <svg class="varal" width="1080" height="600" viewBox="0 0 1080 600">{varal(1080,310,34,13,72)}</svg>
  <img class="logo" src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar">
  <div class="titulo">Casa cheia<br>de gente querida</div>
  <div class="fim">Obrigada por tanta alegria</div>
</div></body></html>''')
