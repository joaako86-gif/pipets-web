#!/usr/bin/env python3
"""
Arma la versión del prototipo que se publica como enlace privado de revisión.

El visor envuelve la página principal en su propio <html><head><body>, así que
a index.html se le quitan esas etiquetas (se conserva lo de adentro).
Las demás páginas y los assets se copian tal cual.

Uso:  python3 scripts/build-artifact.py
Sale: dist/artifact/
"""
import re
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "prototipo"
DESTINO = RAIZ / "dist" / "artifact"


def desenvolver(html: str, titulo: str) -> str:
    head = re.search(r"<head>(.*?)</head>", html, re.S).group(1)
    body = re.search(r"<body[^>]*>(.*?)</body>", html, re.S).group(1)
    # metas que ya pone el visor
    head = re.sub(r'\s*<meta charset="utf-8">', "", head)
    head = re.sub(r'\s*<meta name="viewport"[^>]*>', "", head)
    head = re.sub(r"<title>.*?</title>", f"<title>{titulo}</title>", head)
    return head.strip() + "\n" + body.strip() + "\n"


def main() -> None:
    if DESTINO.exists():
        shutil.rmtree(DESTINO)
    shutil.copytree(ORIGEN, DESTINO)
    indice = DESTINO / "index.html"
    indice.write_text(desenvolver(indice.read_text(encoding="utf-8"), "Prototipo Pipets"), encoding="utf-8")
    archivos = sorted(p.relative_to(DESTINO).as_posix() for p in DESTINO.rglob("*") if p.is_file())
    print("Listo:", DESTINO)
    for a in archivos:
        print("  ", a)


if __name__ == "__main__":
    main()
