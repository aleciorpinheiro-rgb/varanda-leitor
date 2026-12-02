"""Gera as imagens das páginas da revista para o leitor.

Uso (na pasta do leitor):
    python -m pip install pymupdf
    python gerar-paginas.py revista.pdf

Cria a pasta `paginas/` com:
  - 001.jpg, 002.jpg, ...   páginas em boa resolução (para ler e ampliar)
  - mini/001.jpg, ...       miniaturas (painel "Nesta edição")
  - paginas.json            lista que o leitor usa
As páginas duplas são separadas e as marcas de corte da gráfica (TrimBox) são removidas.
"""
import json, shutil, sys
from pathlib import Path
import pymupdf

ALTURA = 1700      # altura de cada página em pixels
QUALIDADE = 80     # qualidade JPEG (0-100)
ALTURA_MINI = 300
ALTURA_HD = 2600   # versão para o modo leitura (zoom); só é baixada quando a pessoa amplia
QUALIDADE_HD = 76

pdf = Path(sys.argv[1] if len(sys.argv) > 1 else "revista.pdf")
dest = Path("paginas")
if dest.exists():
    shutil.rmtree(dest)
(dest / "mini").mkdir(parents=True)
(dest / "hd").mkdir(parents=True)

doc = pymupdf.open(pdf)
n = 0
ratio = None
for page in doc:
    trim = page.trimbox if page.trimbox.is_valid and not page.trimbox.is_empty else page.cropbox
    dupla = trim.width > trim.height * 1.15
    metades = [pymupdf.Rect(trim.x0, trim.y0, trim.x0 + trim.width / 2, trim.y1),
               pymupdf.Rect(trim.x0 + trim.width / 2, trim.y0, trim.x1, trim.y1)] if dupla else [trim]
    for clip in metades:
        n += 1
        if ratio is None:
            ratio = clip.height / clip.width
        zoom = ALTURA / clip.height
        pix = page.get_pixmap(clip=clip, matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
        pix.save(dest / f"{n:03d}.jpg", jpg_quality=QUALIDADE)
        z = ALTURA_MINI / clip.height
        page.get_pixmap(clip=clip, matrix=pymupdf.Matrix(z, z), alpha=False).save(dest / "mini" / f"{n:03d}.jpg", jpg_quality=72)
        z = ALTURA_HD / clip.height
        page.get_pixmap(clip=clip, matrix=pymupdf.Matrix(z, z), alpha=False).save(dest / "hd" / f"{n:03d}.jpg", jpg_quality=QUALIDADE_HD)
        print(f"página {n}", end="\r")

(dest / "paginas.json").write_text(json.dumps({"total": n, "ratio": round(ratio, 4), "pdf": pdf.name, "hd": True}), encoding="utf-8")
tam = sum(f.stat().st_size for f in dest.rglob("*.jpg"))
print(f"\n{n} páginas geradas em {dest}/ ({tam / 1e6:.1f} MB no total)")
