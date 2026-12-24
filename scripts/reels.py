#!/usr/bin/env python3
"""Reels 1080x1920 sin audio, a partir de fotos y textos. Uso: python3 scripts/reels.py contenido/instagram/lote-02 [id]"""
import json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from html import escape as e
from pathlib import Path
R = Path(__file__).resolve().parent.parent; D = R / sys.argv[1]
sys.path.insert(0, str(R / "scripts")); from carruseles import huella
LOGO = (R / "logo/pipets-marfil-transparente.svg").as_uri()
REELS = {
 "04-reel-te-suena": [("gato-puerta", "Te escucha abrir el snack desde la otra pieza.", ""), ("perro-sofa", "El sofá ya no es tuyo.", ""), ("perro-juguete", "El juguete nuevo duró una tarde.", ""), ("juntos", "Y no lo cambiarías por nada.", ""), (None, "¿Cuál te pasó hoy?", "Cuéntanos en comentarios.")],
 "06-reel-cuanto-dura": [("plato", "¿Y mi comida?", ""), (None, "18 kilos", "Lo que trae el saco."), (None, "÷ 300 gramos", "Lo que come al día."), (None, "= 60 días", "Lo que te dura."), (None, "¿Y a ti?", "Comenta kilos y gramos, y te lo calculamos.")]}
CSS = """@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;600&family=Quicksand:wght@700&display=block');*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;color:#FFFDF9;font-family:'DM Sans'}div.s{position:relative;width:1080px;height:1920px;overflow:hidden}
.v{background:linear-gradient(rgba(40,46,37,.45),transparent 22%,transparent 45%,rgba(40,46,37,.88) 78%)}.g{background:#65745A}
.t{position:absolute;left:90px;width:830px;z-index:2}.v .t{bottom:460px}.g .t{top:660px}h1{font:700 100px/1.08 Quicksand;color:#F5F0E7;letter-spacing:-.01em;text-wrap:balance}.g h1{font-size:128px}p{font-size:50px;margin-top:28px;font-weight:500}img{position:absolute;left:80px;top:250px;width:250px;z-index:2}"""
if len(sys.argv) > 2: REELS = {k: v for k, v in REELS.items() if k == sys.argv[2]}
T = 2.8; X = .4
def main():
    tmp = Path(tempfile.mkdtemp()); J = []
    for r, E in REELS.items():
        for i, (foto, t, b) in enumerate(E):
            for capa, con in (("fondo", 0), ("texto", 1)):
                h = tmp / f"{r}-{i}-{capa}.html"
                cl = ("v" if foto else "g") if not con else ("v" if foto else "g")
                est = "background:none" if con else ""
                deco = "" if con or foto else '<i style="position:absolute;width:900px;height:900px;border-radius:50%;right:-320px;bottom:-260px;background:#56644C"></i>' + huella(330, 110, 230, -16, "#F5F0E7", .16)
                h.write_text(f'<meta charset="utf-8"><style>{CSS}</style><div class="s {cl}" style="{est}">{deco}' + (f'<div class="t"><h1>{e(t)}</h1>' + (f"<p>{e(b)}</p>" if b else "") + "</div>" if con else f'<img src="{LOGO}">') + "</div>")
                J.append([str(h), str(h.with_suffix(".png"))])
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [h,o] of JSON.parse(process.argv[1])){await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(120);await p.screenshot({path:o,omitBackground:true})}await b.close()})()"
    subprocess.run(["node", "-e", js, json.dumps(J)], check=True)
    def esc(a):
        r, i, foto = a; o = tmp / f"{r}-{i}.mp4"; n = int(T * 30)
        base = (["-i", str(R / "marca/fotos" / f"{foto}.jpg")] if foto else ["-f", "lavfi", "-i", "color=0x65745A:s=1080x1920:r=30"])
        pos = {"juntos": ".3", "hero": ".55"}.get(foto, ".5")
        f0 = f"[0]scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880:(iw-1620)*{pos}:(ih-2880)/2,zoompan=z='1+0.07*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps=30[b];" if foto else "[0]null[b];"
        fc = f0 + "[b][1]overlay=0:0[c];[2]format=rgba,fade=in:st=0.15:d=0.35:alpha=1[t];[c][t]overlay=0:'40*pow(max(0,1-t/0.5),2)',format=yuv420p[v]"
        subprocess.run(["ffmpeg", "-y", "-v", "error", *base, "-loop", "1", "-r", "30", "-i", str(tmp / f"{r}-{i}-fondo.png"), "-loop", "1", "-r", "30", "-i", str(tmp / f"{r}-{i}-texto.png"), "-filter_complex", fc, "-map", "[v]", "-t", str(T), "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(o)], check=True)
    with ThreadPoolExecutor(4) as x: list(x.map(esc, [(r, i, s[0]) for r, E in REELS.items() for i, s in enumerate(E)]))
    for r, E in REELS.items():
        d = D / r; d.mkdir(parents=True, exist_ok=True); fc = ""; a = "[0]"
        for i in range(1, len(E)): fc += f"{a}[{i}]xfade=transition=fade:duration={X}:offset={i*(T-X):.2f}[x{i}];"; a = f"[x{i}]"
        subprocess.run(["ffmpeg", "-y", "-v", "error", *sum((["-i", str(tmp / f"{r}-{i}.mp4")] for i in range(len(E))), []), "-filter_complex", fc.rstrip(";"), "-map", a, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(d / "reel.mp4")], check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1.5", "-i", str(d / "reel.mp4"), "-frames:v", "1", str(d / "portada.png")], check=True)
main()
