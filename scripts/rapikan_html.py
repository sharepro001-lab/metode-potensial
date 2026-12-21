"""Rapikan hasil build Jupyter Book.

Jupyter Book 1.x menyisipkan skrip MathJax dan konfigurasi Thebe dua kali pada
setiap halaman. Skrip ini membuang salinan kedua agar MathJax tidak dimuat ulang,
lalu menambahkan .nojekyll agar GitHub Pages menyajikan folder berawalan garis bawah.
"""
import pathlib
import sys

html_dir = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "book/_build/html")
for page in html_dir.rglob("*.html"):
    lines = page.read_text(encoding="utf-8").split("\n")
    seen, out = set(), []
    for line in lines:
        key = "thebe" if "THEBE_JS_URL" in line else "mathjax" if "tex-svg.js" in line else None
        if key:
            if key in seen:
                continue
            seen.add(key)
        out.append(line)
    page.write_text("\n".join(out), encoding="utf-8")
(html_dir / ".nojekyll").touch()
print(f"Selesai merapikan {html_dir}")
