# Último samba do ano: mostarda, "SAMBA" gigante dançando, fotos se revezando e confete
import random
from PIL import Image,ImageOps,ImageEnhance
D='pecas/2026-12-29-ultimo-samba/'; random.seed(7)
F=[('80a4e2c1',-400),('c0feba80',-400),('5ec8688c',-500),('0b7416ff',-260),('94c039a8',-330)]
U='/root/.claude/uploads/79865cd8-3c2d-5571-8d15-aba69482cff9/'
for n,_ in F:
    im=ImageOps.exif_transpose(Image.open(U+n+'-image.jpg')).convert('RGB')
    from PIL import ImageFilter
    im=ImageEnhance.Contrast(im).enhance(1.07).filter(ImageFilter.UnsharpMask(2,50,3))
    im=im.resize((1080,round(im.height*1080/im.width)),Image.LANCZOS)
    ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.02)).enhance(1.15).save(D+f'f{n}.jpg',quality=93)
def confete(n,h):
    c=['#e2a210','#f7c535','#1f8a8a','#2b5fb8','#4a2a1a']; o=''
    for i in range(n):
        o+=f'<i style="left:{random.randint(0,1060)}px;background:{c[i%5]};width:{random.choice([16,20,14])}px;height:{random.choice([26,32,20])}px;animation-duration:{random.uniform(3.2,5.5):.2f}s;animation-delay:-{random.uniform(0,6):.2f}s;--x:{random.randint(-90,90)}px;--h:{h}px"></i>'
    return o
letras=''.join(f'<span style="animation-delay:{-i*.12:.2f}s">{l}</span>' for i,l in enumerate('SAMBA'))
css='''.peca::before{display:none} .peca{background:#fff;color:var(--marrom);overflow:hidden;position:relative} .peca>*{position:absolute}
.zap{width:1080px;height:1080px}
.janela{left:0;width:1080px;overflow:hidden;border-top:10px solid var(--mostarda);border-bottom:10px solid var(--mostarda);box-sizing:border-box}
.janela img{position:absolute;left:0;width:1080px}
.ult,.ano{left:0;right:0;text-align:center;font:900 var(--u)/1 var(--titulo);letter-spacing:-.02em;white-space:nowrap}
.samba{left:0;right:0;text-align:center;font:400 var(--s)/1 var(--cartaz);color:var(--mostarda);white-space:nowrap;text-shadow:7px 7px 0 var(--marrom),-3px -3px 0 var(--marrom),3px -3px 0 var(--marrom),-3px 3px 0 var(--marrom)}
.samba span{display:inline-block;animation:gingado 1s ease-in-out infinite alternate}
.grupos{left:0;right:0;text-align:center;font:900 var(--g)/1.14 var(--titulo);white-space:nowrap}
.grupos small{display:block;font:700 .64em/1.2 var(--texto)}
.hora{left:40px;right:40px;display:flex;justify-content:center;gap:16px} .hora b{background:var(--marrom);color:#fff;border-radius:999px;padding:.22em .6em .3em;font:400 var(--h)/1 var(--cartaz);white-space:nowrap}
.dt{display:inline-block;background:var(--marrom);color:#fff;border-radius:16px;padding:.06em .3em .14em;margin-left:.12em;font-weight:900} .grupos{display:flex;flex-direction:column;justify-content:space-evenly} .conf{left:0;top:0;width:1080px;height:0;z-index:1} .ult,.samba,.ano,.grupos,.hora,.logo,.janela{z-index:2} .conf i{position:absolute;top:-40px;border-radius:4px;animation:cai linear infinite}
@keyframes cai{from{transform:translate(0,0) rotate(0)}to{transform:translate(var(--x),var(--h)) rotate(720deg)}}
@keyframes gingado{from{transform:translateY(-12px) rotate(-7deg)}to{transform:translateY(10px) rotate(7deg)}}'''
AZ='''.peca::after{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;opacity:.3;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 120'%3E%3Cg fill='none' stroke='%23e2a210' stroke-width='2.4'%3E%3Cpath d='M60 0 120 60 60 120 0 60Z M60 26 94 60 60 94 26 60Z'/%3E%3Ccircle cx='60' cy='60' r='13'/%3E%3Ccircle cx='0' cy='0' r='20'/%3E%3Ccircle cx='120' cy='0' r='20'/%3E%3Ccircle cx='0' cy='120' r='20'/%3E%3Ccircle cx='120' cy='120' r='20'/%3E%3C/g%3E%3C/svg%3E") center/180px 180px}'''
def pag(nome,cls,extra,fotos,data,conf):
    open(D+nome,'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Último samba do ano</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><style>{css}{AZ}{extra}</style></head><body><div class="peca {cls}" {data}>
<div class="conf">{conf}</div>
<div class="janela">{fotos}</div>
<img class="logo" src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar">
<div class="ult">Último</div><div class="samba">{letras}</div><div class="ano">do ano <b class="dt">Quarta, 30/12</b></div>
<div class="grupos"><span>Chapéu de 3</span><span>Olinda Samba Club</span><span>Turma da Farra</span><small>e outros convidados</small></div>
<div class="hora"><b>A partir das 16h</b><b>Couvert R$ 15</b></div>
</div></body></html>''')
T=3.0
rot=''.join(f'<div class="f" style="animation-delay:{i*T-.4 if i else 0:.2f}s;{"animation:none;" if i==0 else ""}z-index:{i}"><img src="f{n}.jpg" style="top:{y}px;animation-delay:{max(0,i*T-.4):.2f}s"></div>' for i,(n,y) in enumerate(F))
pag('story.html','story','''.logo{left:44px;top:116px;width:112px} .ult{top:146px;--u:80px} .samba{top:256px;--s:208px} .ano{top:468px;--u:70px}
.janela{top:556px;height:826px} .f{position:absolute;inset:0;overflow:hidden;animation:vem .6s cubic-bezier(.2,.8,.3,1.2) both} .f img{animation:chega 3.6s linear both}
.grupos{top:1384px;height:364px;--g:88px;line-height:1} .hora{top:1752px;--h:42px}
@keyframes vem{from{transform:translateX(105%) rotate(6deg)}to{transform:none}} @keyframes chega{from{transform:scale(1)}to{transform:scale(1.08)}}''',rot,'data-duracao="15"',confete(46,2000))
pag('whatsapp.html','zap','''.logo{left:40px;top:66px;width:130px} .ult{top:60px;--u:50px} .samba{top:112px;--s:150px} .samba span{animation:none} .samba span:nth-child(1){transform:translateY(6px) rotate(-9deg)} .samba span:nth-child(2){transform:translateY(-8px) rotate(5deg)} .samba span:nth-child(3){transform:translateY(5px) rotate(-5deg)} .samba span:nth-child(4){transform:translateY(-7px) rotate(8deg)} .samba span:nth-child(5){transform:translateY(5px) rotate(-6deg)} .ano{top:264px;--u:50px}
.janela{top:322px;height:458px} .janela img{top:-640px}
.grupos{top:782px;height:192px;--g:50px;line-height:1} .hora{top:978px;--h:30px} .conf{display:none}''','<img src="f80a4e2c1.jpg">','data-estatico','')
