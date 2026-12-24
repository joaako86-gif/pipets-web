#!/usr/bin/env python3
"""Arma las páginas del prototipo: prototipo/_src/layout.html + prototipo/_src/paginas/*.html → prototipo/*.html
Uso: python3 scripts/construir.py   (editar siempre los archivos de _src, no los generados)"""
import html as H, json, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "prototipo"
layout = (R / "_src/layout.html").read_text(encoding="utf-8").replace("{{iconos}}", (R / "_src/iconos.html").read_text(encoding="utf-8"))
for f in sorted((R / "_src/paginas").glob("*.html")):
    cab, cuerpo = f.read_text(encoding="utf-8").split("\n---\n", 1)
    html = layout.replace("{{contenido}}", cuerpo.rstrip())
    for l in cab.splitlines():
        k, v = l.split(": ", 1)
        html = html.replace("{{" + k + "}}", v)
    # datos estructurados para Google (en Shopify los genera el tema)
    t = lambda x: H.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", re.sub(r'<span class="pendiente">.*?</span>', "", x)))).strip()
    d = []
    if f.name == "index.html":
        d.append({"@context": "https://schema.org", "@type": "OnlineStore", "name": "Pipets", "legalName": "JQP SpA", "sameAs": ["https://www.instagram.com/pipets.cl"]})
    if f.name == "preguntas.html":
        q = re.findall(r"<summary>(.*?)</summary>(.*?)</details>", cuerpo, re.S)
        d.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": t(a), "acceptedAnswer": {"@type": "Answer", "text": t(b)}} for a, b in q]})
    if f.name.startswith("guia-"):
        d.append({"@context": "https://schema.org", "@type": "Article", "headline": t(re.search(r"<h1>(.*?)</h1>", cuerpo).group(1)), "inLanguage": "es-CL", "author": {"@type": "Organization", "name": "Pipets"}})
    html = html.replace("{{datos}}", "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace("<", "\\u003c") + "</script>" for x in d))
    (R / f.name).write_text(html, encoding="utf-8")
    print("  ", f.name)
