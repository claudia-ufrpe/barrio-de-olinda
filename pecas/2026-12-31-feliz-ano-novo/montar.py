# Obrigada e Feliz Ano Novo: todas as mesas passando em tela grande, branco com confete
import random,re
from PIL import Image,ImageOps,ImageEnhance
D='pecas/2026-12-31-feliz-ano-novo/'; U='/root/.claude/uploads/79865cd8-3c2d-5571-8d15-aba69482cff9/'; random.seed(12)
# (arquivo, quanto subir a foto em px)
F=[('5c598702',240),('49474647',170),('4eae7c69',110),('88a5933b',150),('9502a07a',170),('34ed8617',200),('b57eaa02',110),('0181cd09',150),
   ('c95d4ab5',110),('528575ad',210),('04e9a1ef',210),('36a32370',160),('54a6caf9',210),('ed512e03',150),('293d28ef',110)]
for i,(n,_) in enumerate(F):
    im=ImageOps.exif_transpose(Image.open(U+n+'-image.jpg')).convert('RGB')
    im=im.resize((1080,round(im.height*1080/im.width)),Image.LANCZOS)
    ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.03)).enhance(1.08).save(f'{D}f{i:02d}.jpg',quality=90)
az=re.search(r'background: (url\(.*?\)) center / 180px 180px',open('pecas/2026-12-26-confraternizacao/festa.css').read()).group(1)
C=['#e2a210','#1f8a8a','#2b5fb8','#e86aa6','#3fa34d','#f7c535']
def conf(n,h): return ''.join(f'<u style="left:{random.randint(8,1050)}px;background:{C[i%6]};width:{random.choice([14,18,22])}px;height:{random.choice([22,30,16])}px;animation-delay:-{random.uniform(0,3):.2f}s;--h:{h}px;--r:{random.choice([360,-360,720])}deg"></u>' for i in range(n))
def letras(t): return ''.join('<span class="esp"></span>' if l==' ' else f'<span style="--y:{(5,-6,4,-5,6,-4)[i%6]}px;--r:{(-7,5,-4,6,-5,4)[i%6]}deg;animation-delay:-{i*.13:.2f}s">{l}</span>' for i,l in enumerate(t))
css='''.peca::before{display:none} .peca{background:#fff;color:var(--marrom);overflow:hidden;position:relative} .peca>*{position:absolute}
.zap{width:1080px;height:1080px}
.az{inset:0;opacity:.3;background:'''+az+''' center/180px 180px}
.conf{left:0;width:1080px;overflow:hidden} u{position:absolute;top:-36px;border-radius:4px;animation:cai 3s linear infinite}
.janela{left:0;width:1080px;overflow:hidden;border-top:10px solid var(--mostarda);border-bottom:10px solid var(--mostarda);box-sizing:border-box;background:#fff}
.tit,.fim{left:0;right:0;text-align:center;white-space:nowrap;font:400 var(--t)/1 var(--cartaz);color:var(--mostarda);text-shadow:5px 5px 0 var(--marrom),-3px -3px 0 var(--marrom),3px -3px 0 var(--marrom),-3px 3px 0 var(--marrom)}
.tit span,.fim span{display:inline-block;transform:translateY(var(--y)) rotate(var(--r));animation:ginga .75s ease-in-out infinite alternate} .esp{width:.28em}
.pre{left:120px;right:0;text-align:center;font:900 var(--p)/1 var(--titulo)}
.sub{left:0;right:0;text-align:center;font:900 var(--s)/1 var(--titulo)}
@keyframes cai{from{transform:translateY(0) rotate(0)}to{transform:translateY(var(--h)) rotate(var(--r))}}
@keyframes ginga{from{transform:translateY(var(--y)) rotate(var(--r))}to{transform:translateY(calc(var(--y) * -1)) rotate(calc(var(--r) * -1))}}'''
def pag(nome,cls,extra,corpo,data):
    open(D+nome,'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Obrigada e Feliz Ano Novo</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><style>{css}{extra}</style></head><body><div class="peca {cls}" {data}><div class="az"></div>{corpo}</div></body></html>''')
logo='<img class="logo" src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar">'
T=2.0
rot=''.join(f'<div class="f {"" if i==0 else "e"+str(i%2)}" style="z-index:{i};animation-delay:{max(0,i*T-.3):.2f}s"><img src="f{i:02d}.jpg" style="top:-{y}px;animation-delay:{max(0,i*T-.3):.2f}s"></div>' for i,(_,y) in enumerate(F))
pag('story.html','story','''.logo{left:40px;top:118px;width:118px} .pre{top:108px;--p:54px;left:20px} .tit{top:166px;--t:146px;left:20px} .sub{top:334px;--s:50px;left:20px}
.janela{top:490px;height:1150px} .f{position:absolute;inset:0;overflow:hidden} .f img{position:absolute;left:0;width:1080px;animation:chega 2.6s linear both}
.e0{animation:esq .45s ease-out both;box-shadow:0 0 0 10px #fff} .e1{animation:dir .45s ease-out both;box-shadow:0 0 0 10px #fff}
.fim{top:1726px;--t:108px}
@keyframes dir{from{transform:translateX(105%) rotate(5deg)}to{transform:none}} @keyframes esq{from{transform:translateX(-105%) rotate(-5deg)}to{transform:none}}
@keyframes chega{from{transform:scale(1)}to{transform:scale(1.04)}}''',
f'<div class="conf" style="top:0;height:490px">{conf(40,540)}</div><div class="conf" style="top:1640px;height:280px">{conf(22,340)}</div><div class="janela">{rot}</div>{logo}<div class="pre">Nosso muito</div><div class="tit">{letras("Obrigado")}</div><div class="sub">por um ano tão bonito</div><div class="fim">{letras("Feliz Ano Novo")}</div>','data-duracao="30"')
pag('whatsapp.html','zap','''.logo{left:44px;top:68px;width:116px} .pre{top:58px;--p:42px;left:20px;right:40px} .tit{top:104px;--t:110px;left:20px;right:40px} .sub{top:224px;--s:38px;left:20px;right:40px}
.janela{left:100px;width:880px;top:312px;height:590px;border:10px solid var(--mostarda)} .janela img{position:absolute;left:-10px;top:-398px;width:880px}
.fim{top:946px;--t:70px} .tit span,.fim span{animation:none}''',
f'<div class="janela"><img src="f00.jpg"></div>{logo}<div class="pre">Nosso muito</div><div class="tit">{letras("Obrigado")}</div><div class="sub">por um ano tão bonito</div><div class="fim">{letras("Feliz Ano Novo")}</div>','data-estatico')
