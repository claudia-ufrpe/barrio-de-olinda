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
claro='.janela{top:0;border-top:0} .janela::after{content:"";position:absolute;left:0;top:0;width:1080px;height:var(--v);background:linear-gradient(rgba(30,14,6,.55),rgba(30,14,6,.3) 70%,transparent)} .top .a{color:#fff;text-shadow:0 3px 14px rgba(30,14,6,.95),0 0 4px rgba(30,14,6,.9)} .top{z-index:2}'
titulo=lambda l: '<div class="bl top">'+l+'</div>'
pag('story.html','story',claro+'''.janela{height:1690px;--v:560px} .janela img{width:1270px;left:-95px;top:0}
.top{top:140px;height:300px;--a:76px;--b:98px} .pe{top:1680px;height:240px;--c:40px;--l:128px}''',
titulo('<div class="a">“Descida pro bar</div><div class="b">mais aconchegante</div><div class="a">de Olinda”</div>')+'<div class="janela"><img src="rua.jpg"></div>'+pe)
pag('whatsapp.html','zap',claro+'''.janela{height:874px;--v:330px} .janela img{top:-120px}
.top{top:55px;height:165px;--a:58px;--b:72px} .pe{top:872px;height:188px;--c:30px;--l:96px}''',
titulo('<div class="a">“Descida pro bar mais</div><div class="b">aconchegante de Olinda”</div>')+'<div class="janela"><img src="rua.jpg"></div>'+pe)
