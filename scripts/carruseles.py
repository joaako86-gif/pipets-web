#!/usr/bin/env python3
"""
Genera los carruseles de Instagram de Pipets como imágenes PNG 1080x1350.

Uso:  python3 scripts/carruseles.py contenido/instagram/lote-01
Lee   <carpeta>/piezas.py  y escribe  <carpeta>/<id>/01.png, 02.png...
Requiere Playwright (ya instalado en el entorno de trabajo).
"""
import importlib.util
import json
import subprocess
import sys
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LOGO = RAIZ / "logo"

CSS = """
:root{--salvia:#65745A;--salvia-700:#56644C;--salvia-100:#E3E7DD;--marfil:#F5F0E7;--marfil-claro:#FFFDF9;
--arena:#C9B69A;--carbon:#343A33;--carbon-70:#5A6158;--salvia-texto:#4F5C46}
*{box-sizing:border-box;margin:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'DM Sans',Arial,sans-serif;-webkit-font-smoothing:antialiased}
.l{position:relative;width:1080px;height:1350px;padding:96px;display:flex;flex-direction:column;overflow:hidden}
.marfil{background:var(--marfil);color:var(--carbon)}
.salvia{background:var(--salvia);color:var(--marfil-claro)}
.cab{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2}
.cab img{width:190px;height:auto}
.cont{font-size:28px;font-weight:500;letter-spacing:.04em;opacity:.85;font-variant-numeric:tabular-nums}
.cuerpo-l{flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px;position:relative;z-index:2;max-width:860px}
.etq{font-size:30px;font-weight:600;letter-spacing:.1em;text-transform:uppercase}
.marfil .etq{color:var(--salvia-texto)}
h1,h2{font-family:'Quicksand',sans-serif;font-weight:700;letter-spacing:-.01em;text-wrap:balance}
.portada h1{font-size:104px;line-height:1.08;color:var(--marfil)}
h2{font-size:86px;line-height:1.1}
.txt{font-size:44px;line-height:1.45;color:var(--carbon-70);max-width:820px;text-wrap:pretty}
.salvia .txt{color:var(--marfil-claro)}
.pie{display:flex;justify-content:space-between;align-items:center;font-size:28px;position:relative;z-index:2}
.marfil .pie{color:var(--carbon-70)}
.desliza{display:flex;align-items:center;gap:14px;font-weight:600}
.circulo{position:absolute;border-radius:50%;z-index:1}
.num{width:150px;height:150px;border-radius:50%;background:var(--salvia);color:var(--marfil);display:grid;place-items:center;
font-family:'Quicksand',sans-serif;font-weight:700;font-size:84px}
.cierre .cuerpo-l{align-items:flex-start}
.cierre h2{color:var(--marfil);font-size:92px}
.marca-grande{width:420px}
.foto{color:var(--marfil-claro)}.foto .fondo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.foto::after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(40,46,37,.5),rgba(40,46,37,0) 24%,rgba(40,46,37,0) 42%,rgba(40,46,37,.9) 88%)}
.foto .cuerpo-l{justify-content:flex-end;padding-bottom:56px}.foto h1{font-size:92px;line-height:1.08;color:var(--marfil)}.foto .txt{color:var(--marfil-claro)}.foto .cab,.foto .pie{z-index:3}
.historia,.historia body{height:1920px}.historia .l{height:1920px;padding:270px 96px 300px}
"""

FLECHA = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def huella(tam, derecha, abajo, rot, color, opacidad):
    """Huella suave (4 dedos + almohadilla), mismo lenguaje redondeado del isotipo."""
    return (f'<svg class="huella" viewBox="0 0 100 100" style="position:absolute;z-index:1;width:{tam}px;height:{tam}px;'
            f'right:{derecha}px;bottom:{abajo}px;transform:rotate({rot}deg);opacity:{opacidad}" aria-hidden="true">'
            f'<g fill="{color}"><path d="M50 52c-15 0-28 13-28 26 0 11 10 16 28 16s28-5 28-16c0-13-13-26-28-26z"/>'
            '<ellipse cx="17" cy="42" rx="9" ry="12" transform="rotate(-22 17 42)"/>'
            '<ellipse cx="36" cy="22" rx="9.5" ry="13" transform="rotate(-8 36 22)"/>'
            '<ellipse cx="64" cy="22" rx="9.5" ry="13" transform="rotate(8 64 22)"/>'
            '<ellipse cx="83" cy="42" rx="9" ry="12" transform="rotate(22 83 42)"/></g></svg>')


HUELLA_PIE = ('<svg width="26" height="26" viewBox="0 0 100 100" aria-hidden="true" style="vertical-align:-4px;margin-left:10px">'
              '<g fill="#C9B69A"><path d="M50 52c-15 0-28 13-28 26 0 11 10 16 28 16s28-5 28-16c0-13-13-26-28-26z"/>'
              '<ellipse cx="17" cy="42" rx="9" ry="12" transform="rotate(-22 17 42)"/><ellipse cx="36" cy="22" rx="9.5" ry="13" transform="rotate(-8 36 22)"/>'
              '<ellipse cx="64" cy="22" rx="9.5" ry="13" transform="rotate(8 64 22)"/><ellipse cx="83" cy="42" rx="9" ry="12" transform="rotate(22 83 42)"/></g></svg>')


def lamina_html(l, i, total):
    tipo = l["tipo"]
    fondo = "salvia" if tipo in ("portada", "cierre") else "" if tipo == "foto" else "marfil"
    logo = (LOGO / ("pipets-marfil-transparente.svg" if fondo == "salvia" or tipo == "foto" else "pipets-color.svg")).as_uri()
    e = lambda k: escape(l.get(k, ""))
    ultima = i == total or l.get("alto") == 1920
    pie_der = "" if ultima else f'<span class="desliza">Desliza {FLECHA}</span>'
    if tipo == "portada":
        deco = '<div class="circulo" style="width:760px;height:760px;right:-260px;bottom:-240px;background:var(--salvia-700)"></div>' + huella(340, 90, 120, -18, '#F5F0E7', 0.14)
        centro = f'<p class="etq">{e("etiqueta")}</p><h1>{e("titulo")}</h1>'
    elif tipo == "foto":
        deco = f'<img class="fondo" src="{(RAIZ / "marca/fotos" / l["foto"]).as_uri()}" style="object-position:{l.get("pos", "50% 50%")}">'
        centro = (f'<p class="etq">{e("etiqueta")}</p>' if l.get("etiqueta") else "") + f'<h1>{e("titulo")}</h1>' + (f'<p class="txt">{e("cuerpo")}</p>' if l.get("cuerpo") else "")
    elif tipo == "texto":
        deco = '<div class="circulo" style="width:560px;height:560px;right:-220px;bottom:-200px;background:var(--salvia-100)"></div>' + huella(150, 85, 165, -18, '#65745A', 0.2)
        centro = f'<p class="etq">{e("etiqueta")}</p><h2>{e("titulo")}</h2><p class="txt">{e("cuerpo")}</p>'
    elif tipo == "filtro":
        deco = '<div class="circulo" style="width:560px;height:560px;right:-220px;bottom:-200px;background:var(--salvia-100)"></div>' + huella(150, 85, 165, 16, '#65745A', 0.2)
        centro = f'<div class="num">{e("numero")}</div><h2>{e("titulo")}</h2><p class="txt">{e("cuerpo")}</p>'
    else:  # cierre
        deco = '<div class="circulo" style="width:640px;height:640px;right:-240px;bottom:-260px;background:var(--salvia-700)"></div>' + huella(220, 90, 120, 14, '#F5F0E7', 0.14)
        centro = f'<h2>{e("titulo")}</h2><p class="txt">{e("cuerpo")}</p>'
    return f"""<!doctype html><html lang="es-CL" class="{'historia' if l.get("alto") == 1920 else ""}"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=Quicksand:wght@600;700&display=block">
<style>{CSS}</style></head><body>
<div class="l {fondo} {tipo}">{deco}
<div class="cab"><img src="{logo}" alt="Pipets"><span class="cont">{f"{i}/{total}" if total > 1 and l.get("alto") != 1920 else ""}</span></div>
<div class="cuerpo-l">{centro}</div>
<div class="pie"><span>@pipets.cl{HUELLA_PIE}</span>{pie_der}</div>
</div></body></html>"""


def main():
    carpeta = (RAIZ / sys.argv[1]).resolve() if len(sys.argv) > 1 else RAIZ / "contenido/instagram/lote-01"
    spec = importlib.util.spec_from_file_location("piezas", carpeta / "piezas.py")
    piezas = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(piezas)
    trabajos = []
    for c in piezas.CARRUSELES:
        destino = carpeta / c["id"]
        destino.mkdir(parents=True, exist_ok=True)
        total = len(c["laminas"])
        for i, l in enumerate(c["laminas"], 1):
            html = destino / f"{i:02d}.html"
            html.write_text(lamina_html(l, i, total), encoding="utf-8")
            trabajos.append([html.as_uri(), str(destino / f"{i:02d}.png"), l.get("alto", 1350)])
        (destino / "caption.txt").write_text(c["caption"], encoding="utf-8")
    js = """
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(const [u,o,h] of JSON.parse(process.argv[1])){await p.setViewportSize({width:1080,height:h});await p.goto(u);await p.evaluate(()=>document.fonts.ready);
await p.waitForTimeout(150);await p.screenshot({path:o});}await b.close();})();"""
    subprocess.run(["node", "-e", js, json.dumps(trabajos)], check=True)
    for _, o, _h in trabajos:
        Path(o).with_suffix(".html").unlink()
    print(f"{len(trabajos)} láminas generadas en {carpeta}")


if __name__ == "__main__":
    main()
