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

# story com movimento: tres fotos se revezando, confete caindo, letras pulando (o texto nao muda)
import random; random.seed(5)
h=open(D+'story.html').read().replace(' data-estatico',' data-duracao="15"')
C=['#e2a210','#1f8a8a','#2b5fb8','#e86aa6','#3fa34d','#f7c535']
conf=''.join(f'<u style="left:{random.randint(8,1050)}px;background:{C[i%6]};width:{random.choice([16,20,24])}px;height:{random.choice([26,34,18])}px;animation-delay:-{random.uniform(0,3):.2f}s;--r:{random.choice([360,-360,720])}deg"></u>' for i in range(34))
fotos=''.join(f'<img class="f{i}" src="{n}.jpg">' for i,n in enumerate(('casa','casa2','casa3')))
h=h.replace('<img src="casa.jpg">',fotos+'<div class="conf">'+conf+'</div>')
h=h.replace('<div class="m">super bem</div>','<div class="m">'+''.join('<span class="esp"></span>' if l==' ' else f'<span style="animation-delay:-{i*.12:.2f}s">{l}</span>' for i,l in enumerate('super bem'))+'</div>')
h=h.replace('</style>','''.janela .f0{animation:z 5s linear both} .janela .f1{z-index:1;animation:e 15s ease-out both,z 5s 5s linear both} .janela .f2{z-index:2;animation:d 15s ease-out both,z 5s 10s linear both}
.janela::after{z-index:3} .top{z-index:6!important} .conf{position:absolute;inset:0;z-index:4} u{position:absolute;top:-40px;border-radius:4px;animation:cai 3s linear infinite}
.m span{display:inline-block;animation:ginga .6s ease-in-out infinite alternate} .esp{width:.28em}
.pe .d{animation:pulsa 1s ease-in-out infinite alternate;transform-origin:left center}
@keyframes z{from{transform:scale(1)}to{transform:scale(1.09)}}
@keyframes e{0%,30%{clip-path:inset(0 0 0 100%)}34%,100%{clip-path:inset(0)}}
@keyframes d{0%,64%{clip-path:inset(0 100% 0 0)}68%,100%{clip-path:inset(0)}}
@keyframes cai{from{transform:translateY(0) rotate(0)}to{transform:translateY(1700px) rotate(var(--r))}}
@keyframes ginga{from{transform:translateY(8px) rotate(-4deg)}to{transform:translateY(-10px) rotate(4deg)}}
@keyframes pulsa{from{transform:scale(1)}to{transform:scale(1.07)}}</style>''')
open(D+'story.html','w').write(h)
