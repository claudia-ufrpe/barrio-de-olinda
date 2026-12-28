# Bom dia com espaço para a figurinha de enquete (y 450-800, sobre o andar de cima da fachada)
from PIL import Image,ImageEnhance,ImageFilter
D='pecas/2026-12-28-bom-dia-enquete/'
im=Image.open('fotos/fachada-barrio-alegre.jpg').convert('RGB').resize((1080,1440),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,40,3))
ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.08)).enhance(1.06).save(D+'foto.jpg',quality=94)
def pag(nome,extra,estilo=''):
    open(D+nome,'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Story — Bom dia com enquete</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><link rel="stylesheet" href="../2026-12-28-bom-dia/dia.css">
<style>.ft{{left:0;top:410px;width:1080px}} .topo{{left:0;top:0;width:1080px;height:410px;background:#fff;overflow:hidden}} .topo .azulejo{{position:absolute}}
.logo{{left:58px;top:130px;width:164px}} .bom{{--t:150px;left:262px;top:138px}} .meu{{left:266px;top:300px;font:900 62px/1 var(--titulo);letter-spacing:-.02em;white-space:nowrap}}
.pe{{top:1690px}} .fim{{--f:62px;left:0;right:0;top:1706px}}{estilo}</style></head><body><div class="peca story" data-estatico>
<img class="ft" src="foto.jpg" alt=""><div class="topo"><div class="azulejo"></div></div>
<img class="logo" src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar"><div class="bom">Bom dia</div><div class="meu">Meu dia fica leve com</div>
<div class="pe"></div><div class="fim">Vote e tenha um lindo dia</div>{extra}</div></body></html>''')
pag('story.html','')
E='.enq{left:190px;top:470px;width:700px;display:grid;gap:18px} .enq div{background:#fff;border-radius:26px;padding:34px;font:900 46px/1.1 var(--texto);text-align:center;color:#222;box-shadow:0 6px 20px rgba(0,0,0,.25)}'
pag('exemplo.html','<div class="enq"><div>Café quentinho ☕</div><div>Abraço apertado ❤️</div></div>',E)
