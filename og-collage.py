"""Arma img/og-equipo.jpg (1200x630): collage del equipo para la vista previa al compartir el link.
Uso: python og-collage.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
ORDEN = "kuz rivero acosta antonio blanco vargas biela bustos silva franco escalante kelm antunez lautharte".split()
RASGADO = ("polygon(0 4%,3% 0,7% 3%,11% 0,16% 2%,21% 0,26% 3%,31% 1%,36% 3%,41% 0,46% 2%,51% 0,56% 3%,61% 1%,66% 3%,71% 0,"
           "76% 2%,81% 0,86% 3%,91% 1%,96% 3%,100% 0,100% 96%,97% 100%,93% 97%,88% 100%,83% 98%,78% 100%,73% 97%,68% 99%,"
           "63% 97%,58% 100%,53% 98%,48% 100%,43% 97%,38% 99%,33% 97%,28% 100%,23% 98%,18% 100%,13% 97%,8% 99%,4% 97%,0 100%)")

fotos = "".join(f'<div class="f" style="--r:{(-1.6, 1.2, -.6, 1.6, -1.1, .7, -1.4)[i % 7]}deg"><img src="img/fotos/{k}.jpg"></div>'
                for i, k in enumerate(ORDEN))
HTML = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@800;900&family=Figtree:wght@600;700&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#F4F2EE;font-family:Figtree;position:relative}}
.top{{position:absolute;left:34px;top:26px;right:34px;display:flex;align-items:center;gap:16px}}
.top img{{height:58px}}
.cinta{{display:inline-block;font-family:Archivo;font-weight:900;text-transform:uppercase;line-height:1;padding:.3em .5em .24em;clip-path:{RASGADO};color:#EFE8D8}}
.verde{{background:#1E7A4A}} .rojo{{background:#D2323A}} .crema{{background:#E6DCC4;color:#1E7A4A}}
.t1{{font-size:44px;transform:rotate(-1.5deg)}} .t2{{font-size:44px;transform:rotate(1deg)}}
.t3{{font-size:21px;margin-left:auto;transform:rotate(-1deg)}}
.grid{{position:absolute;left:30px;right:30px;top:118px;display:grid;grid-template-columns:repeat(7,1fr);gap:14px 14px}}
.f{{background:#fff;padding:7px 7px 7px;box-shadow:0 6px 14px -6px rgba(23,64,43,.45);transform:rotate(var(--r))}}
.f img{{display:block;width:100%;height:222px;object-fit:cover;object-position:50% 12%}}
.pie{{position:absolute;left:0;right:0;bottom:0;height:16px;background:#1E7A4A}}
</style></head><body>
<div class="top"><img src="img/isotipo.webp"><span class="cinta rojo t1">Gestión</span><span class="cinta verde t2">Sumar</span>
<span class="cinta crema t3">Asociación de Estudiantes<br>de Enfermería · UNaM</span></div>
<div class="grid">{fotos}</div>
<div class="pie"></div>
</body></html>"""

(AQUI / "og-collage.html").write_text(HTML, encoding="utf8")
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto((AQUI / "og-collage.html").as_uri())
    pg.wait_for_load_state("networkidle")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(AQUI / "img" / "og-equipo.jpg"), type="jpeg", quality=88)
    b.close()
(AQUI / "og-collage.html").unlink()
print("img/og-equipo.jpg")
