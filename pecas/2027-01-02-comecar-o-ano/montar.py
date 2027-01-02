# Comece o ano super bem - sabado 2/01/2027, casa cheia
import re
D='pecas/2027-01-02-comecar-o-ano/'
az=re.search(r'background: (url\(.*?\)) center / 180px 180px',open('pecas/2026-12-26-confraternizacao/festa.css').read()).group(1)
css='''.peca::before{display:none} .peca{background:#fff;color:var(--marrom);overflow:hidden;position:relative} .peca>*{position:absolute}
.zap{width:1080px;height:1080px}
.az{inset:0;opacity:.3;background:'''+az+''' center/180px 180px}
.janela{left:0;top:0;width:1080px;overflow:hidden;border-bottom:10px solid var(--mostarda);box-sizing:border-box}
.janela img{position:absolute}
.bl{left:0;width:1080px;display:flex;align-items:center;justify-content:center;text-align:center}
.col{flex-direction:column}
.m{font:400 var(--m)/1.2 var(--cartaz);color:var(--mostarda);text-shadow:4px 4px 0 var(--marrom),-3px -3px 0 var(--marrom),3px -3px 0 var(--marrom),-3px 3px 0 var(--marrom);white-space:nowrap}
.a{font:900 var(--a)/1.15 var(--titulo);white-space:nowrap}
.d{font:400 var(--d)/1.25 var(--cartaz);white-space:nowrap}
.bl img{width:var(--l)}'''
def pag(nome,cls,extra,corpo):
    open(D+nome,'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Comece o ano no Barrio</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><style>{css}{extra}</style></head><body><div class="peca {cls}" data-estatico><div class="az"></div>{corpo}</div></body></html>''')
logo='<img src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar">'
pag('story.html','story','''.janela{height:1620px} .janela img{width:1216px;left:-68px;top:0}
.janela::after{content:"";position:absolute;left:0;top:0;width:1080px;height:520px;background:linear-gradient(rgba(30,14,6,.7),rgba(30,14,6,.5) 65%,transparent)}
.top{top:130px;height:260px;--a:84px;--m:146px;z-index:2} .top .a{color:#fff;text-shadow:0 3px 14px rgba(30,14,6,.95)}
.pe{top:1620px;height:300px;gap:48px;--d:60px;--a:50px;--l:150px} .pe .col{display:flex;align-items:flex-start;text-align:left}''',
'<div class="janela"><img src="casa.jpg"></div><div class="bl col top"><div class="a">Comece o ano</div><div class="m">super bem</div></div>'
f'<div class="bl pe">{logo}<div class="col"><div class="d">Sábado, 2 de janeiro</div><div class="a">Das 11h às 21h</div><div class="a">Venha pro Barrio</div></div></div>')
pag('whatsapp.html','zap','''.janela{height:776px} .janela img{width:1080px;left:0;top:-322px}
.pe{top:786px;height:294px;--m:74px;--d:42px;--l:100px} .lin{display:flex;align-items:center;gap:30px;margin-top:14px}''',
'<div class="janela"><img src="casa.jpg"></div>'
f'<div class="bl col pe"><div class="m">Comece o ano super bem</div><div class="lin">{logo}<div class="d" style="text-align:left">Sábado, 2 de janeiro<br>Das 11h às 21h</div></div></div>')
