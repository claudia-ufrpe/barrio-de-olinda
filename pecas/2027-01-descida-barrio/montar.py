# Descida pro bar mais aconchegante de Olinda - foto da Celeste
import re
D='pecas/2027-01-descida-barrio/'
az=re.search(r'background: (url\(.*?\)) center / 180px 180px',open('pecas/2026-12-26-confraternizacao/festa.css').read()).group(1)
css='''.peca::before{display:none} .peca{background:#fff;color:var(--marrom);overflow:hidden;position:relative} .peca>*{position:absolute}
.zap{width:1080px;height:1080px}
.az{inset:0;opacity:.3;background:'''+az+''' center/180px 180px}
.janela{left:0;width:1080px;overflow:hidden;border-top:10px solid var(--mostarda);border-bottom:10px solid var(--mostarda);box-sizing:border-box}
.janela img{position:absolute;left:0;width:1080px}
.bl{left:0;width:1080px;display:flex;align-items:center;justify-content:center;flex-direction:column;text-align:center}
.pe{flex-direction:row;gap:44px;text-align:left}
.a{font:900 var(--a)/1.1 var(--titulo)}
.b{font:400 var(--b)/1.25 var(--cartaz);color:var(--mostarda);text-shadow:4px 4px 0 var(--marrom),-3px -3px 0 var(--marrom),3px -3px 0 var(--marrom),-3px 3px 0 var(--marrom);white-space:nowrap}
.c{font:900 var(--c)/1.2 var(--titulo)} .c b{display:block;font:400 1.55em/1.15 var(--cartaz);color:var(--marrom)}
.pe img{width:var(--l)}'''
def pag(nome,cls,extra,corpo):
    open(D+nome,'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Descida pro Barrio</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><style>{css}{extra}</style></head><body><div class="peca {cls}" data-estatico><div class="az"></div>{corpo}</div></body></html>''')
pe='<div class="bl pe"><img src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar"><div class="c">Foto e frase da nossa cliente e amiga<b>Celeste Lelis</b>@celestelelles</div></div>'
pag('story.html','story','''.top{top:40px;height:450px;--a:76px;--b:100px}
.janela{top:490px;height:1160px} .janela img{top:-70px} .pe{top:1650px;height:270px;--c:42px;--l:132px}''',
'<div class="bl top"><div class="a">Descida pro bar</div><div class="b">mais aconchegante</div><div class="a">de Olinda</div></div><div class="janela"><img src="rua.jpg"></div>'+pe)
pag('whatsapp.html','zap','''.top{top:30px;height:240px;--a:60px;--b:74px}
.janela{top:270px;height:628px} .janela img{top:-270px} .pe{top:898px;height:132px;--c:28px;--l:88px}''',
'<div class="bl top"><div class="a">Descida pro bar mais</div><div class="b">aconchegante de Olinda</div></div><div class="janela"><img src="rua.jpg"></div>'+pe)
