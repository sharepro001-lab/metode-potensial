# Metode Potensial: Gravitasi dan Magnetik

Buku digital mata kuliah **Metode Potensial** (70303090, 2 SKS, semester VI), Jurusan Fisika, Fakultas Sains dan Teknologi, UIN Sunan Gunung Djati Bandung.

**Baca buku:** https://sharepro001-lab.github.io/metode-potensial/

Setiap pertemuan berisi modul (teori, persamaan bernomor, dan sel Python yang memperlihatkan setiap persamaan) serta notebook latihan yang dijalankan di Google Colab.

## Isi

| Pertemuan | Modul | Notebook |
| --- | --- | --- |
| 1 | Gambaran umum perkuliahan dan teori medan potensial | 00 Halo Colab |
| 2 | Medan gravitasi benda sederhana | 01 Gravitasi benda sederhana |
| 3 | Bentuk bumi, gravitasi normal, dan koreksi gravitasi | 02 Gravitasi normal dan koreksi |
| 4 | Densitas batuan, ketidakunikan, dan bedah artikel | 03 Densitas dan ketidakunikan |

## Struktur repositori

```
book/
  _config.yml, _toc.yml   pengaturan dan daftar isi buku
  intro.md                halaman pembuka
  pertemuan0N.ipynb       modul per pertemuan (sudah dijalankan)
  notebooks/              notebook latihan (sudah dijalankan)
  extra/interaktif/       halaman simulasi interaktif
  _static/                MathJax lokal
scripts/rapikan_html.py   perapian HTML setelah build
.github/workflows/        build dan penerbitan otomatis ke GitHub Pages
```

## Memperbarui buku

1. Ubah atau tambah berkas di `book/`. Notebook disimpan **beserta keluarannya**, karena build tidak menjalankan ulang notebook.
2. Daftarkan halaman baru di `book/_toc.yml`.
3. Push ke cabang `main`. GitHub Actions membangun dan menerbitkan ulang buku dalam beberapa menit.

Membangun di komputer sendiri:

```bash
pip install -r requirements.txt
jupyter-book build book
python scripts/rapikan_html.py book/_build/html
```
