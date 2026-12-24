#!/usr/bin/env python3
"""Arma las páginas del prototipo: prototipo/_src/layout.html + prototipo/_src/paginas/*.html → prototipo/*.html
Uso: python3 scripts/construir.py   (editar siempre los archivos de _src, no los generados)"""
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "prototipo"
layout = (R / "_src/layout.html").read_text(encoding="utf-8").replace("{{iconos}}", (R / "_src/iconos.html").read_text(encoding="utf-8"))
for f in sorted((R / "_src/paginas").glob("*.html")):
    cab, cuerpo = f.read_text(encoding="utf-8").split("\n---\n", 1)
    html = layout.replace("{{contenido}}", cuerpo.rstrip())
    for l in cab.splitlines():
        k, v = l.split(": ", 1)
        html = html.replace("{{" + k + "}}", v)
    (R / f.name).write_text(html, encoding="utf-8")
    print("  ", f.name)
