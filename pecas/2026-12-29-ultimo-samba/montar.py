# Último samba do ano: mostarda, "SAMBA" gigante dançando, fotos se revezando e confete
import random
from PIL import Image,ImageOps,ImageEnhance
D='pecas/2026-12-29-ultimo-samba/'; random.seed(7)
F=[('25',-300),('06',-150),('23',-330),('14',-150)]
for n,_ in F:
    im=ImageOps.exif_transpose(Image.open(f'fotos/expo-abertura/{n}.jpg')).convert('RGB')
    im=im.resize((1080,round(im.height*1080/im.width)),Image.LANCZOS)
    ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.07)).enhance(1.1).save(D+f'f{n}.jpg',quality=93)
def confete(n,h):
    c=['#ffffff','#f7c535','#1f8a8a','#2b5fb8','#4a2a1a']; o=''
    for i in range(n):
        o+=f'<i style="left:{random.randint(0,1060)}px;background:{c[i%5]};width:{random.choice([16,20,14])}px;height:{random.choice([26,32,20])}px;animation-duration:{random.uniform(3.2,5.5):.2f}s;animation-delay:-{random.uniform(0,6):.2f}s;--x:{random.randint(-90,90)}px;--h:{h}px"></i>'
    return o
letras=''.join(f'<span style="animation-delay:{-i*.12:.2f}s">{l}</span>' for i,l in enumerate('SAMBA'))
css='''.peca::before{display:none} .peca{background:var(--padrao) center/120px 120px,var(--mostarda);color:var(--marrom);overflow:hidden;position:relative} .peca>*{position:absolute}
.zap{width:1080px;height:1080px}
.janela{left:0;width:1080px;overflow:hidden;border-top:10px solid #fff;border-bottom:10px solid #fff;box-sizing:border-box}
.janela img{position:absolute;left:0;width:1080px}
.ult,.ano{left:0;right:0;text-align:center;font:900 var(--u)/1 var(--titulo);letter-spacing:-.02em;white-space:nowrap}
.samba{left:0;right:0;text-align:center;font:400 var(--s)/1 var(--cartaz);color:#fff;white-space:nowrap;text-shadow:7px 7px 0 var(--marrom),-3px -3px 0 var(--marrom),3px -3px 0 var(--marrom),-3px 3px 0 var(--marrom)}
.samba span{display:inline-block;animation:gingado 1s ease-in-out infinite alternate}
.grupos{left:0;right:0;text-align:center;font:900 var(--g)/1.14 var(--titulo);white-space:nowrap}
.grupos small{display:block;font:700 .72em/1.3 var(--texto)}
.hora{left:40px;right:40px;display:flex;justify-content:center;gap:16px} .hora b{background:var(--marrom);color:#fff;border-radius:999px;padding:.22em .6em .3em;font:400 var(--h)/1 var(--cartaz);white-space:nowrap}
.conf{left:0;top:0;width:1080px;height:0;z-index:1} .ult,.samba,.ano,.grupos,.hora,.logo,.janela{z-index:2} .conf i{position:absolute;top:-40px;border-radius:4px;animation:cai linear infinite}
@keyframes cai{from{transform:translate(0,0) rotate(0)}to{transform:translate(var(--x),var(--h)) rotate(720deg)}}
@keyframes gingado{from{transform:translateY(-12px) rotate(-7deg)}to{transform:translateY(10px) rotate(7deg)}}'''
def pag(nome,cls,extra,fotos,data,conf):
    open(D+nome,'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Último samba do ano</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><style>{css}{extra}</style></head><body><div class="peca {cls}" {data}>
<div class="conf">{conf}</div>
<div class="janela">{fotos}</div>
<img class="logo" src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar">
<div class="ult">Último</div><div class="samba">{letras}</div><div class="ano">do ano</div>
<div class="grupos">Chapéu de 3 · Olinda Samba Club<br>Turma da Farra<small>e outros convidados</small></div>
<div class="hora"><b>A partir das 16h</b><b>Couvert R$ 15</b></div>
</div></body></html>''')
T=3.75
rot=''.join(f'<div class="f" style="animation-delay:{i*T-.4 if i else 0:.2f}s;{"animation:none;" if i==0 else ""}z-index:{i}"><img src="f{n}.jpg" style="top:{y}px;animation-delay:{max(0,i*T-.4):.2f}s"></div>' for i,(n,y) in enumerate(F))
pag('story.html','story','''.logo{left:44px;top:116px;width:112px} .ult{top:146px;--u:80px} .samba{top:256px;--s:208px} .ano{top:468px;--u:70px}
.janela{top:556px;height:880px} .f{position:absolute;inset:0;overflow:hidden;animation:vem .6s cubic-bezier(.2,.8,.3,1.2) both} .f img{animation:chega 4.4s linear both}
.grupos{top:1456px;--g:50px} .grupos small:first-child{display:inline} .hora{top:1684px;--h:44px}
@keyframes vem{from{transform:translateX(105%) rotate(6deg)}to{transform:none}} @keyframes chega{from{transform:scale(1)}to{transform:scale(1.08)}}''',rot,'data-duracao="15"',confete(46,2000))
pag('whatsapp.html','zap','''.logo{left:40px;top:66px;width:130px} .ult{top:60px;--u:50px} .samba{top:112px;--s:150px} .samba span{animation:none} .ano{top:264px;--u:50px}
.janela{top:322px;height:490px} .janela img{top:-350px}
.grupos{top:814px;--g:36px} .hora{top:950px;--h:36px} .conf{display:none}''','<img src="f25.jpg">','data-estatico','')
