#!/usr/bin/env python3
"""Piezas impresas de Pipets: PDF con 3 mm de sangrado + vista previa PNG al corte.
Uso: python3 scripts/marca.py   (requiere Playwright y `pip install segno`)"""
import io, json, re, subprocess, sys
from pathlib import Path
import segno
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "marca")); sys.path.insert(0, str(R / "scripts"))
import datos as D
from carruseles import huella
F = lambda n: (R / "marca/fotos" / f"{n}.jpg").as_uri()
svg = lambda n, w: re.sub(r'width="\d+" height="\d+"', f'style="width:{w}mm;height:auto;display:block"', (R / "logo" / f"{n}.svg").read_text(), count=1)
LC = lambda w: svg("pipets-color", w); LM = lambda w: svg("pipets-marfil-transparente", w); ISO = lambda w: svg("isotipo-circular-verde", w)
def qr(w, c="#343A33"):
    b = io.BytesIO(); segno.make(D.URL_QR, error="m").save(b, kind="svg", border=0, dark=c, xmldecl=False, svgns=True, omitsize=True)
    return f'<div style="width:{w}mm;height:{w}mm">{b.getvalue().decode()}</div>'
def hu(mm, r, b, rot, c, o): return huella(0, 0, 0, rot, c, o).replace("width:0px;height:0px;right:0px;bottom:0px", f"width:{mm}mm;height:{mm}mm;right:{r}mm;bottom:{b}mm")
P = lambda t: f'<span class="pen">[PENDIENTE: {t}]</span>'
CSS = """@import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=Quicksand:wght@600;700&display=block');
*{box-sizing:border-box;margin:0}body{font-family:'DM Sans',sans-serif;color:#343A33;-webkit-print-color-adjust:exact}
.p{position:relative;overflow:hidden;break-after:page;break-inside:avoid}.p>*{position:absolute}h1,h2,h3,b.q{font-family:Quicksand;font-weight:700;line-height:1.08;letter-spacing:-.01em;text-wrap:balance}
.mar{background:#F5F0E7}.sal{background:#65745A;color:#FFFDF9}.sal h1,.sal h2{color:#F5F0E7}.ci{border-radius:50%}.pen{background:#FBEFD9;color:#8A5A1F;font-weight:600}
.lin{display:inline-block;border-bottom:.35mm solid currentColor}img.f{object-fit:cover}svg{overflow:visible}"""
def curva(txt, r, size, col, arriba=True, cx=43):
    d = f"M{cx-r},{cx} A{r},{r} 0 0 1 {cx+r},{cx}" if arriba else f"M{cx-r},{cx} A{r},{r} 0 0 0 {cx+r},{cx}"
    i = "a" if arriba else "b"
    return f'<path id="{i}{r}" d="{d}" fill="none"/><text font-family="Quicksand" font-weight="700" font-size="{size}" fill="{col}" text-anchor="middle"><textPath href="#{i}{r}" startOffset="50%">{txt}</textPath></text>'
def flyer(foto, pos, gancho, bajada):
    fr = f'''<div class="p sal" style="width:154mm;height:216mm"><img class="f" src="{F(foto)}" style="left:0;top:0;width:154mm;height:153mm;object-position:{pos}">
<div class="ci" style="width:300mm;height:300mm;left:-190mm;top:137mm;background:#65745A"></div>{hu(30,12,24,-16,'#F5F0E7',.14)}
<div style="left:15mm;top:154mm;width:124mm"><h1 style="font-size:35pt">{gancho}</h1><p style="font-size:13.5pt;line-height:1.35;margin-top:3mm">{bajada}</p></div><div style="left:13mm;bottom:7mm">{LM(31)}</div><p style="right:15mm;bottom:12mm;font-size:12pt;font-weight:600">{D.INSTAGRAM}</p></div>'''
    li = lambda n, w=24: f'<span class="lin" style="width:{w}mm;height:5mm"></span> {n}'
    ba = f'''<div class="p mar" style="width:154mm;height:216mm"><div class="ci" style="width:110mm;height:110mm;right:-42mm;bottom:-40mm;background:#E3E7DD"></div>{hu(24,14,24,14,'#65745A',.2)}
<div style="left:15mm;top:17mm;width:124mm"><h2 style="font-size:29pt;color:#4F5C46">¿Cuánto le dura el saco?</h2><p style="font-size:12.5pt;line-height:1.45;margin-top:4mm">Anota los kilos del saco y los gramos que come al día. Los gramos están en la tabla del envase.</p></div>
<div style="left:15mm;top:59mm;width:124mm;background:#FFFDF9;border-radius:6mm;padding:8mm;font-size:13.5pt;line-height:2.15">{li('kilos')} × 1.000<br>÷ {li('gramos al día',20)}<br><b class="q" style="font-size:18pt;color:#4F5C46">= {li('días',22)}</b><p style="font-size:10.5pt;line-height:1.4;color:#5A6158;margin-top:3mm">Ejemplo: 18 kilos a 300 gramos al día son 60 días.</p></div>
<div style="left:15mm;top:133mm;width:78mm"><h3 style="font-size:17pt">Escríbenos y te avisamos antes de que se acabe.</h3><p style="font-size:11.5pt;line-height:1.45;margin-top:3mm">Alimento, snacks, arena y accesorios para perros y gatos, elegidos con criterio.</p></div>
<div style="right:15mm;top:133mm;background:#FFFDF9;padding:4mm;border-radius:4mm">{qr(29)}</div><div style="left:14mm;bottom:12mm">{LC(37)}</div><p style="right:15mm;bottom:18mm;font-size:12pt;font-weight:600">{D.INSTAGRAM}</p></div>'''
    return fr + ba
def red(d, fondo, cont): return f'<div class="p {fondo}" style="width:{d}mm;height:{d}mm">{cont}</div>'
S86 = lambda x: f'<svg viewBox="0 0 86 86" style="inset:0;width:86mm;height:86mm">{x}</svg>'
I1 = red(86, "sal", S86(curva("Cuidar mejor", 30.5, 7, "#F5F0E7") + curva("también es querer más", 35, 5.6, "#F5F0E7", False)) + f'<div style="left:24mm;top:24.5mm;width:38mm">{LM(38)}</div><p style="left:0;width:86mm;top:46mm;text-align:center;font-size:8.5pt;font-weight:600">{D.INSTAGRAM}</p>')
I2 = red(86, "mar", hu(24, 31, 57, 0, "#C9B69A", .55) + f'<h2 style="left:12mm;width:62mm;top:31mm;text-align:center;font-size:17pt;color:#4F5C46">En esta casa manda</h2><i class="lin" style="left:18mm;top:53mm;width:50mm"></i><div style="left:32mm;top:59mm">{LC(22)}</div>')
I3 = red(86, "sal", f'<h2 style="left:13mm;width:60mm;top:13mm;text-align:center;font-size:19pt">¿Y mi comida?</h2><div style="left:14mm;top:27mm;width:58mm;height:33mm;background:#F5F0E7;border-radius:5mm;color:#343A33;padding:3mm 4mm;font-size:8pt;font-weight:600">Se me acaba el<br><i class="lin" style="width:100%;height:6mm"></i><div style="margin-top:2mm">Mi veterinario<br><i class="lin" style="width:100%;height:6mm"></i></div></div><div style="left:33mm;top:62mm">{LM(20)}</div>')
S1 = red(56, "sal", f'<h2 style="left:8mm;width:40mm;top:14.5mm;text-align:center;font-size:15.5pt">Ya llegó<br>lo mío.</h2><div style="left:18mm;top:32mm">{LM(20)}</div>')
S2 = red(56, "sal", f'<div style="left:0;top:0">{ISO(56)}</div>')
con = [D.WHATSAPP or P("WhatsApp"), D.CORREO or P("correo"), D.WEB or None, D.INSTAGRAM]
TJ = f'''<div class="p sal" style="width:91mm;height:61mm"><div class="ci" style="width:62mm;height:62mm;right:-20mm;bottom:-24mm;background:#56644C"></div>{hu(18,6,7,-16,'#F5F0E7',.16)}<div style="left:10mm;top:13mm">{LM(40)}</div><p style="left:13mm;bottom:11mm;width:46mm;font:700 10pt/1.25 Quicksand;color:#F5F0E7">Cuidar mejor también es querer más.</p></div>
<div class="p mar" style="width:91mm;height:61mm"><div style="left:10mm;top:11mm;width:50mm"><h3 style="font-size:12.5pt">{D.NOMBRE}</h3><p style="font-size:8.5pt;color:#5A6158;margin-top:1mm">{D.CARGO}</p></div><div style="left:10mm;bottom:10mm;font-size:8.5pt;line-height:1.65">{'<br>'.join(x for x in con if x)}</div><div style="right:10mm;bottom:10.5mm">{qr(18,'#4F5C46')}</div><div style="right:10mm;top:10mm">{ISO(10)}</div></div>'''
GR = f'''<div class="p mar" style="width:111mm;height:154mm"><img class="f" src="{F('juntos')}" style="left:0;top:0;width:111mm;height:82mm"><div style="left:13mm;top:91mm;width:85mm"><h1 style="font-size:31pt;color:#4F5C46">Llegó lo suyo.</h1><p style="font-size:12pt;line-height:1.45;margin-top:3mm">Gracias por elegir con calma y por confiarnos su día a día.</p></div><div style="left:12mm;bottom:10mm">{LC(32)}</div></div>
<div class="p sal" style="width:111mm;height:154mm">{hu(20,10,8,14,'#F5F0E7',.14)}<div style="left:13mm;top:16mm;width:85mm"><h2 style="font-size:20pt">Anota cuándo se acaba</h2><p style="font-size:11.5pt;line-height:1.45;margin-top:3mm">Así no te pilla sin comida.</p><i class="lin" style="width:100%;height:12mm"></i></div><div style="left:13mm;top:65mm;width:85mm"><h2 style="font-size:20pt">¿Algo no salió bien?</h2><p style="font-size:11.5pt;line-height:1.45;margin-top:3mm">Escríbenos y lo resolvemos contigo.</p></div><div style="left:13mm;top:103mm;background:#F5F0E7;padding:3mm;border-radius:3mm">{qr(24)}</div><p style="left:49mm;top:113mm;font-size:12pt;font-weight:600;line-height:1.4">Escríbenos en<br>{D.INSTAGRAM}</p></div>'''
Z = [  # id, ancho, alto (con sangrado), html, redondo
 ("flyer-perro", 154, 216, flyer("plato", "50% 72%", "¿Y mi comida?", "Te avisamos antes de que se acabe."), 0),
 ("flyer-gato", 154, 216, flyer("gato-puerta", "50% 48%", "Te escuché abrir el snack.", "Alimento y accesorios para perros y gatos."), 0),
 ("imanes-80mm", 86, 86, I1 + I2 + I3, 1), ("stickers-50mm", 56, 56, S1 + S2, 1),
 ("tarjeta-presentacion", 91, 61, TJ, 0), ("tarjeta-gracias", 111, 154, GR, 0)]
JS = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all(JSON.parse(process.argv[1]).map(async z=>{const p=await b.newPage({deviceScaleFactor:2});
await p.goto('file://'+z.h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.pdf({path:z.pdf,width:z.w+'mm',height:z.a+'mm',printBackground:true});
const m=96/25.4,n=await p.$$('.p');for(let i=0;i<n.length;i++){const q=await n[i].boundingBox();if(z.r)await n[i].evaluate((e,s)=>e.style.clipPath=`circle(${s}mm)`,z.w/2-3);await p.screenshot({path:z.png+'-'+(i+1)+'.png',omitBackground:true,fullPage:true,clip:{x:q.x+3*m,y:q.y+3*m,width:q.width-6*m,height:q.height-6*m}})}}));await b.close()})()"""
if __name__ == "__main__":
    T = R / "marca/impresos"; T.mkdir(exist_ok=True); V = T / "vista"; V.mkdir(exist_ok=True); L = []
    for i, w, a, h, r in Z:
        f = T / f"_{i}.html"; f.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}@page{{size:{w}mm {a}mm;margin:0}}</style>{h}')
        L.append(dict(h=str(f), w=w, a=a, r=r, pdf=str(T / f"{i}.pdf"), png=str(V / i)))
    subprocess.run(["node", "-e", JS, json.dumps(L)], check=True)
    for z in L: Path(z["h"]).unlink()
