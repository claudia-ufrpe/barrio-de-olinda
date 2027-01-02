# Horário da semana do Ano-Novo: branco com azulejo, foto alegre do salão, bandeirinhas e três linhas de horário
import random
D='pecas/2026-12-28-horario-semana/'
random.seed(4)
def varal(w,y,q,n,h):
    P=lambda t:(-20+(w+40)*t, y+4*q*t*(1-t)); o=''; cor=['#e2a210','#ffffff','#4a2a1a','#f7c535']
    for i in range(n):
        a,b=P((i+.08)/n),P((i+.92)/n); mx=(a[0]+b[0])/2
        o+=f'<g class="band" style="transform-origin:{mx:.0f}px {a[1]:.0f}px;animation-delay:-{random.random()*4:.2f}s"><path d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f} L{b[0]:.0f},{b[1]+h:.0f} L{mx:.0f},{(a[1]+b[1])/2+h*.7:.0f} L{a[0]:.0f},{a[1]+h:.0f}Z" fill="{cor[i%4]}"/></g>'
    return f'<svg class="varal" width="1080" height="500"><path d="M-20,{y} Q{w/2},{y+2*q} {w+20},{y}" fill="none" stroke="#4a2a1a" stroke-width="4"/>{o}</svg>'
L=[('28, 29 e 30 de dezembro','Segunda a quarta','11h às 21h',''),('31 de dezembro e 1º de janeiro','Quinta e sexta','FECHADO','nao'),('2 de janeiro','Sábado','11h às 21h','')]
linhas='<div class="lista">'+''.join(f'<div class="li {c}"><div><b>{b}</b><span>{a}</span></div><i>{h}</i></div>' for a,b,h,c in L)+'</div>'
def pag(nome,cls,css,corpo,data):
    open(D+nome,'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Horário da semana</title>
<link rel="stylesheet" href="../../marca/barrio.css"><link rel="stylesheet" href="../../marca/simbolos.css"><link rel="stylesheet" href="../2026-12-28-bom-dia/dia.css">
<style>.band{{animation:vento 1.3s ease-in-out infinite alternate}} @keyframes vento{{from{{transform:rotate(-13deg) skewX(-9deg)}}to{{transform:rotate(13deg) skewX(9deg)}}}}
.varal{{left:0;top:0;filter:drop-shadow(0 5px 5px rgba(30,15,8,.3))}}
.janela{{left:0;width:1080px}} .janela img{{left:0;width:1080px;transform-origin:50% 45%}}
.lista{{left:44px;right:44px;display:grid;background:#fff;border-radius:26px}} .li{{display:flex;align-items:center;justify-content:space-between;height:var(--h);padding:0 22px}} .li+.li{{border-top:5px solid var(--mostarda)}}
.li b{{display:block;font:900 var(--b)/1 var(--titulo);letter-spacing:-.02em}} .li span{{display:block;margin-top:10px;font:700 var(--s)/1 var(--texto)}} .li i{{font:400 var(--i)/1 var(--cartaz);white-space:nowrap}}
.nao i{{background:var(--mostarda);padding:.2em .3em .24em;border-radius:14px;margin-right:-.1em}} {css}</style></head><body><div class="peca {cls}" {data}><div class="azulejo"></div>{corpo}</div></body></html>''')
logo='<img class="logo" src="../../marca/logo/barrio-logo-marrom.png" alt="Barrio Café e Bar">'
foto='<div class="janela"><img src="foto.jpg" alt=""></div>'
fotos='<div class="janela">'+''.join(f'<div class="f f{i+1}"><img src="{a}.jpg" alt=""></div>' for i,a in enumerate(['foto','foto2','foto3']))+'</div>'
tit='<div class="bom">Nosso horário<br>desta semana</div>'
pag('story.html','story','''.janela{top:326px;height:770px} .f{position:absolute;inset:0;overflow:hidden} .f img{top:-335px;animation:chega 5.6s linear both}
.f2,.f3{animation:vem .7s cubic-bezier(.2,.75,.25,1) both;box-shadow:0 0 0 10px #fff} .f2{animation-delay:4.8s} .f2 img{animation-delay:4.8s} .f3{animation-delay:9.7s;--l:-125%} .f3 img{animation-delay:9.7s}
@keyframes vem{from{transform:translateX(var(--l,125%)) rotate(4deg)}to{transform:none}} @keyframes chega{from{transform:scale(1)}to{transform:scale(1.07)}}
.li i{animation:pulo 4.5s ease-in-out infinite} .li:nth-child(2) i{animation-delay:1.5s} .li:nth-child(3) i{animation-delay:3s} @keyframes pulo{0%,24%,100%{transform:scale(1)}10%{transform:scale(1.13)}} .logo{left:58px;top:130px;width:154px} .bom{--t:96px;left:254px;top:134px;line-height:.92}
.lista{top:1116px;--h:172px;--b:64px;--s:37px;--i:60px} .pe{top:1652px} .fim{--f:60px;left:0;right:0;top:1676px}''',
fotos+varal(1080,318,30,13,66)+logo+tit+linhas+'<div class="pe"></div><div class="fim">Venha se sentir em casa</div>','data-duracao="15"')
pag('whatsapp.html','zap','''.janela{top:0;height:474px} .janela img{top:-430px;animation:none} .logo{left:60px;top:496px;width:120px} .bom{--t:66px;left:216px;top:502px;line-height:.95}
.lista{top:650px;--h:122px;--b:49px;--s:30px;--i:49px}''',foto+logo+tit+linhas,'data-estatico')
