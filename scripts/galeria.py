#!/usr/bin/env python3
"""
Arma la página de revisión del contenido de Instagram (dist/contenido/).
Uso: python3 scripts/galeria.py contenido/instagram/lote-01
"""
import importlib.util
import shutil
import sys
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "dist" / "contenido"


def main():
    carpeta = (RAIZ / sys.argv[1]).resolve() if len(sys.argv) > 1 else RAIZ / "contenido/instagram/lote-01"
    spec = importlib.util.spec_from_file_location("piezas", carpeta / "piezas.py")
    p = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(p)
    if DESTINO.exists():
        shutil.rmtree(DESTINO)
    (DESTINO / "img").mkdir(parents=True)
    shutil.copy(RAIZ / "logo" / "pipets-color.svg", DESTINO / "img" / "pipets-color.svg")

    orden = [p.CARRUSELES[0], p.CARRUSELES[1], p.CARRUSELES[2], "reel", p.CARRUSELES[3]]
    tarjetas = []
    for n, c in enumerate(orden, 1):
        if c == "reel":
            r = p.REEL
            tomas = "".join(f"<li><span class='t'>{escape(t)}</span><span>{escape(d)}</span></li>" for t, d in r["tomas"])
            tarjetas.append(f"""
<article class="pieza" id="pieza-{n}">
  <header class="pieza__cab"><span class="pieza__num">Publicación {n}</span><span class="chip chip--reel">Reel</span></header>
  <h2>{escape(r['titulo'].split('· ')[-1])}</h2>
  <p class="nota">{escape(r['duracion'])}. Lo grabas tú el día que llegue la compra; yo lo edito si me mandas los videos.</p>
  <ol class="guion" role="list">{tomas}</ol>
  <p class="nota"><strong>Audio:</strong> {escape(r['audio'])}</p>
  <div class="caption"><div class="caption__cab"><span>Texto de la publicación</span><button type="button" class="copiar" data-copiar="cap-{n}">Copiar</button></div><pre id="cap-{n}">{escape(r['caption'])}</pre></div>
</article>""")
            continue
        imgs = []
        for i in range(1, len(c["laminas"]) + 1):
            nombre = f"{c['id']}-{i:02d}.png"
            shutil.copy(carpeta / c["id"] / f"{i:02d}.png", DESTINO / "img" / nombre)
            imgs.append(f'<img src="img/{nombre}" alt="{escape(c["titulo"])}, lámina {i}" width="1080" height="1350" loading="lazy">')
        tarjetas.append(f"""
<article class="pieza" id="pieza-{n}">
  <header class="pieza__cab"><span class="pieza__num">Publicación {n}</span><span class="chip">Carrusel · {len(imgs)} láminas</span></header>
  <h2>{escape(c['titulo'])}</h2>
  <div class="carrusel" tabindex="0" aria-label="Láminas de {escape(c['titulo'])}">{''.join(imgs)}</div>
  <p class="nota">Desliza las láminas hacia el lado.</p>
  <div class="caption"><div class="caption__cab"><span>Texto de la publicación</span><button type="button" class="copiar" data-copiar="cap-{n}">Copiar</button></div><pre id="cap-{n}">{escape(c['caption'])}</pre></div>
</article>""")

    html = f"""<title>Contenido Pipets</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=Quicksand:wght@600;700&display=swap">
<style>
/* Una columna tipo feed de Instagram, sobre el marfil de marca */
:root{{--salvia:#65745A;--salvia-texto:#4F5C46;--salvia-100:#E3E7DD;--marfil:#F5F0E7;--superficie:#FBF8F2;--borde:#E0D7C8;--carbon:#343A33;--carbon-70:#5A6158;
--f-tit:"Quicksand","Nunito",system-ui,sans-serif;--f-txt:"DM Sans",Arial,system-ui,sans-serif;color-scheme:light}}
*{{box-sizing:border-box}}
body{{background:var(--marfil);color:var(--carbon);font-family:var(--f-txt);font-size:16px;line-height:1.55;margin:0}}
.envoltura{{max-width:620px;margin:0 auto;padding-block:32px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:grid;gap:28px}}
.intro{{display:grid;gap:10px}}
.intro img{{width:120px}}
h1{{font-family:var(--f-tit);font-size:clamp(28px,6vw,38px);line-height:1.1;margin:8px 0 0;text-wrap:balance}}
.intro p{{margin:0;color:var(--carbon-70)}}
.indice{{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}}
.indice a{{font-size:14px;padding:6px 12px;border-radius:999px;border:1px solid var(--borde);background:var(--superficie);color:var(--carbon);text-decoration:none}}
.indice a:hover{{border-color:var(--salvia)}}
.pieza{{background:var(--superficie);border:1px solid var(--borde);border-radius:20px;padding:20px;display:grid;gap:12px;min-width:0}}
.pieza__cab{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
.pieza__num{{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--salvia-texto)}}
.chip{{font-size:13px;font-weight:600;padding:4px 10px;border-radius:999px;background:var(--salvia-100);color:var(--salvia-texto)}}
.chip--reel{{background:var(--carbon);color:var(--marfil)}}
h2{{font-family:var(--f-tit);font-size:24px;line-height:1.2;margin:0}}
.carrusel{{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;border-radius:12px;scrollbar-width:thin}}
.carrusel img{{flex:0 0 86%;max-width:86%;height:auto;scroll-snap-align:start;border-radius:12px}}
.carrusel:focus-visible,.copiar:focus-visible,.indice a:focus-visible{{outline:2px solid var(--salvia-texto);outline-offset:3px}}
.nota{{margin:0;font-size:14px;color:var(--carbon-70)}}
.caption{{border-top:1px solid var(--borde);padding-top:12px;display:grid;gap:8px}}
.caption__cab{{display:flex;justify-content:space-between;align-items:center;font-size:13px;font-weight:600;color:var(--carbon-70)}}
.copiar{{font:inherit;font-size:14px;font-weight:600;padding:8px 16px;min-height:40px;border-radius:999px;border:1.5px solid var(--carbon);background:transparent;color:var(--carbon);cursor:pointer}}
.copiar:hover{{background:var(--carbon);color:var(--marfil)}}
pre{{margin:0;white-space:pre-wrap;word-wrap:break-word;font-family:var(--f-txt);font-size:15px;line-height:1.55}}
.guion{{list-style:none;margin:0;padding:0;display:grid;gap:8px}}
.guion li{{display:grid;grid-template-columns:72px 1fr;gap:12px;font-size:15px}}
.guion .t{{font-weight:600;color:var(--salvia-texto);font-variant-numeric:tabular-nums}}
.pie{{font-size:13px;color:var(--carbon-70);text-align:center}}
</style>
<main class="envoltura">
  <header class="intro">
    <img src="img/pipets-color.svg" alt="Pipets" width="550" height="258">
    <h1>Lote 1 · Lanzamiento en Instagram</h1>
    <p>5 publicaciones para presentar la marca antes de mostrar productos. Revisa láminas y textos; cuando las apruebes, se programan en Metricool.</p>
    <nav class="indice" aria-label="Publicaciones">{''.join(f'<a href="#pieza-{i}">{i}</a>' for i in range(1, 6))}</nav>
  </header>
  {''.join(tarjetas)}
  <p class="pie">Pipets · borrador de contenido · las imágenes son 1080 × 1350 px (formato 4:5)</p>
</main>
<script>
document.addEventListener('click', function (e) {{
  var b = e.target.closest('[data-copiar]'); if (!b) return;
  var pre = document.getElementById(b.getAttribute('data-copiar'));
  var listo = function () {{ b.textContent = 'Copiado'; setTimeout(function () {{ b.textContent = 'Copiar'; }}, 1800); }};
  var seleccionar = function () {{ var r = document.createRange(); r.selectNodeContents(pre); var s = getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent = 'Seleccionado'; }};
  try {{ navigator.clipboard.writeText(pre.textContent).then(listo, seleccionar); }} catch (err) {{ seleccionar(); }}
}});
</script>
"""
    (DESTINO / "index.html").write_text(html, encoding="utf-8")
    print("Listo:", DESTINO, len(list((DESTINO / "img").iterdir())), "imágenes")


if __name__ == "__main__":
    main()
