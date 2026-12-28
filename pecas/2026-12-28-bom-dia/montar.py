# Bom dia: fachada de dia com gente, topo branco com azulejo clarinho e xícara soltando fumaça
import re
from PIL import Image,ImageEnhance,ImageFilter
D='pecas/2026-12-28-bom-dia/'
im=Image.open('fotos/fachada-barrio-dia.jpg').convert('RGB')
im=im.resize((1296,round(im.height*1296/im.width)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,3))
ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.06)).enhance(1.08).save(D+'foto.jpg',quality=93)
az=re.search(r'background: (url\(.*?\)) center / 180px 180px',open('pecas/2026-12-26-confraternizacao/festa.css').read()).group(1)
open(D+'dia.css','w').write('''.peca::before { display: none; }
.peca { background: #fff; color: var(--marrom); overflow: hidden; position: relative; }
.peca > * { position: absolute; }
.azulejo { inset: 0; background: '''+az+''' center / 180px 180px; opacity: .3; }
.zap { width: 1080px; height: 1080px; }
.janela { overflow: hidden; }
.janela img { position: absolute; display: block; transform-origin: 0% 80%; animation: perto 15s linear both; }
.pe { left: 0; right: 0; bottom: 0; background: var(--padrao) center / 120px 120px, var(--mostarda); }
.bom { font: 900 var(--t)/.86 var(--titulo); letter-spacing: -.04em; white-space: nowrap; }
.fim { font: 900 var(--f)/1.05 var(--titulo); letter-spacing: -.02em; text-align: center; }
.fumaca { fill: none; stroke: var(--mostarda); stroke-width: 9; stroke-linecap: round; animation: sobe 3s ease-in-out infinite; }
@keyframes perto { from { transform: scale(1); } to { transform: scale(1.05); } }
@keyframes sobe { 0% { transform: translateY(12px); opacity: .15; } 45% { transform: translateY(0); opacity: 1; } 100% { transform: translateY(-16px); opacity: .1; } }
''')
X='''<svg class="xic" viewBox="0 0 200 200" aria-hidden="true"><path class="fumaca" d="M66 74 C52 58 80 46 66 26"/><path class="fumaca" style="animation-delay:-1s" d="M96 74 C82 58 110 46 96 22"/><path class="fumaca" style="animation-delay:-2s" d="M126 74 C112 58 140 46 126 26"/><path d="M150 100 h12 a20 20 0 0 1 0 42 h-18" fill="none" stroke="#4a2a1a" stroke-width="12"/><path d="M34 88 H156 V122 a42 42 0 0 1 -42 42 H76 a42 42 0 0 1 -42 -42Z" fill="#4a2a1a"/><rect x="20" y="172" width="152" height="12" rx="6" fill="#4a2a1a"/></svg>'''
def pag(nome,tit,cls,css,corpo,data):
    open(D+nome,'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{tit}</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><link rel="stylesheet" href="dia.css">
<style>{css}</style></head><body><div class="peca {cls}" {data}><div class="azulejo"></div>{corpo}</div></body></html>''')
logo='<img class="logo" src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar">'
foto='<div class="janela"><img src="foto.jpg" alt=""></div>'
pag('story.html','Story — Bom dia','story','''
.janela{left:0;top:336px;width:1080px;height:1314px} .janela img{left:0;top:-125px;width:1080px}
.logo{left:58px;top:132px;width:164px} .bom{--t:150px;left:262px;top:158px} .xic{left:872px;top:112px;width:190px}
.pe{top:1650px} .fim{--f:68px;left:0;right:0;top:1676px}''',
foto+'<div class="pe"></div>'+logo+'<div class="bom">Bom dia</div>'+X+'<div class="fim">Que o seu dia seja leve</div>','data-duracao="15"')
pag('whatsapp.html','WhatsApp — Bom dia','zap','''
.janela{left:0;top:0;width:772px;height:1080px} .janela img{left:0;top:0;width:812px;animation:none}
.xic{left:826px;top:84px;width:200px} .bom{--t:112px;left:772px;width:308px;text-align:center;top:336px}
.fim{--f:44px;left:772px;width:308px;top:588px} .logo{left:832px;top:790px;width:190px}''',
foto+X+'<div class="bom">Bom<br>dia</div><div class="fim">Que o seu<br>dia seja leve</div>'+logo,'data-estatico')
