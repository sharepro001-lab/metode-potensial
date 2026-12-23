---
jupytext:
  text_representation:
    format_name: myst
kernelspec:
  name: python3
  display_name: Python 3
---

# Modul Pertemuan 1: Gambaran Umum, Kontrak Kuliah, dan Pengenalan Metode Gravitasi

Pertemuan pertama memberi dua hal: peta perjalanan satu semester beserta kontraknya, dan pengetahuan baru pertama, yaitu bahwa **metode gravitasi mengukur variasi kecil percepatan gravitasi akibat perbedaan densitas batuan**. Pertemuan ini bersifat pengenalan: mahasiswa melihat besarnya angka-angka yang terlibat, jenis data yang tersedia, dan contoh penerapannya. Penurunan persamaannya dikerjakan mulai pertemuan 3.

## Identitas modul

| Butir | Isi |
| --- | --- |
| Mata kuliah | Metode Potensial (Gravitasi dan Magnetik), 2 SKS, semester 6 |
| Pertemuan | 1 dari 16, 2 × 50 menit tatap muka + 2 × 60 menit tugas terstruktur + 2 × 60 menit belajar mandiri |
| CPMK dan CPL | CPMK 1 (CPL 2) dan CPMK 4 (CPL 6), tahap pengenalan |
| Sub-CPMK | Sub-CPMK 1 (pengenalan metode gravitasi) dan Sub-CPMK 3 (memahami alur riset dari data sampai artikel) |
| Pengetahuan baru | Metode gravitasi mengukur variasi kecil percepatan gravitasi akibat perbedaan densitas batuan |
| Indikator | (1) Menjelaskan alur riset dari data sampai artikel dan sistem penilaian; (2) menjelaskan prinsip metode gravitasi dan satuan mGal; (3) menyebutkan rentang densitas batuan umum; (4) membedakan jenis data gravitasi (gravimeter darat, gravitasi udara, satelit, model global) beserta resolusinya; (5) memberi contoh penerapan di Indonesia; (6) kelompok terbentuk |
| Bentuk pembelajaran | 40 menit gambaran umum dan kontrak, 60 menit kuliah interaktif dengan studi kasus singkat |
| Asesmen | Formatif: kuis konsep singkat di akhir kelas (tidak dinilai) |

## Gambaran umum perkuliahan

Minggu 1 dan 2 memperkenalkan kedua metode. Minggu 3–4 membahas teori dan reduksi gravitasi, minggu 5–6 teori dan anomali magnetik, lalu minggu 7 menggabungkan keduanya. Minggu 9–14 menjadi studio terpadu yang mengolah kedua metode per tahap pengolahan, dan minggu 15–16 dipakai untuk penulisan. Di studio, setiap pertemuan terdiri atas **sesi latih** (notebook kerangka yang dilengkapi mahasiswa: data magnetik mentah Gunung Lamongan untuk QC dan koreksi harian di minggu 9, data gravitasi Bushveld dari Ensaio untuk minggu 10, 11, dan 14, serta grid magnetik Lightning Creek dari Ensaio untuk minggu 12 dan 13) dan **sesi proyek** (tahap yang sama diterapkan pada dataset kelompok).

| Pertemuan | Blok | Pengetahuan baru | Asesmen |
| --- | --- | --- | --- |
| 1 | Pengantar | Gambaran umum, kontrak, dan pengenalan metode gravitasi | Formatif |
| 2 | Pengantar | Pengenalan metode magnetik dan perbandingannya dengan gravitasi | Formatif |
| 3 | Gravitasi | Teori medan potensial dan medan gravitasi benda sederhana | Latihan 1 |
| 4 | Gravitasi | Gravitasi normal dan reduksi data gravitasi (XGM2019e) | Latihan 2 |
| 5 | Magnetik | Medan geomagnet, IGRF, variasi harian | Latihan 3 |
| 6 | Magnetik | Anomali magnetik benda sederhana dan pengaruh inklinasi | Latihan 4 |
| 7 | Gabungan | Relasi Poisson, ketidakunikan, dan bedah artikel | Formatif |
| 8 | UTS proyek | Melaporkan kemajuan penelitian kelompok | Laporan kemajuan dan presentasi |
| 9 | Studio | Kontrol kualitas dan reduksi data magnetik | – |
| 10 | Studio | Reduksi gravitasi lengkap dengan DEM, pemilihan densitas (Nettleton) | – |
| 11 | Studio | Gridding dan pemisahan regional–residual | Milestone 1 |
| 12 | Studio | Reduksi ke kutub, kontinuasi, turunan, tilt | – |
| 13 | Studio | Euler deconvolution dan interpretasi terintegrasi | Milestone 2 |
| 14 | Studio | Forward modeling, inversi, ketidakunikan | Milestone 3 |
| 15 | Penulisan | Abstrak dwibahasa, menanggapi reviewer, peer review | Formatif |
| 16 | UAS proyek | Seminar hasil | Draft final dan seminar |

Data proyek: Kelompok A memakai data magnetik Kiarapayung dan Kelompok B data Melatiwangi (kaki Gunung Manglayang). Keduanya dilengkapi gravitasi XGM2019e untuk konteks regional.

## Kontrak kuliah

Penilaian sepenuhnya berbasis proyek, termasuk UTS dan UAS. Setiap milestone adalah satu bagian artikel, jadi tidak ada tugas yang terlepas dari proyek.

| Asesmen | Bentuk | Minggu | Bobot |
| --- | --- | --- | --- |
| Latihan komputasi | Individu, 4 notebook (2,5% per latihan) | 3, 4, 5, 6 | 10% |
| UTS proyek: laporan kemajuan | Kelompok, laporan ≤4 halaman dan presentasi 40 menit, setiap anggota membawakan satu bagian | 8 | 20% |
| Milestone 1: data bersih | Kelompok, laporan QC, magnetik terkoreksi, grid Bouguer, bab Data dan Metode | 11 | 10% |
| Milestone 2: analisis | Kelompok, notebook regional–residual dan transformasi beserta gambar | 13 | 15% |
| Milestone 3: model dan interpretasi | Kelompok, penampang model, bab Hasil dan Pembahasan | 14 | 10% |
| UAS proyek: draft artikel final | Kelompok, templat Jurnal ISTEK, abstrak dwibahasa, notebook terlampir | 16 | 20% |
| UAS proyek: seminar | Individu, presentasi dan tanya jawab | 16 | 15% |
| Total | Kelompok 75%, individu 25% |  | 100% |

Aturan kelompok yang disepakati hari ini:

- Dua kelompok, masing-masing 3 mahasiswa, dengan peran bergilir: **pengolah data**, **penulis**, dan **penjaga reprodusibilitas** (memastikan notebook jalan dari awal).
- Nilai kelompok dikalikan faktor kontribusi individu 0,8–1,1 dari penilaian sejawat dan log kontribusi notebook.
- Umpan balik milestone diberikan paling lambat satu minggu; revisi dinilai ulang pada draft final.
- Data latihan dan data proyek disitasi sesuai lisensinya. Data milik dosen atau skripsi hanya dipakai untuk perkuliahan dan tidak disebarkan.
- Penggunaan AI generatif boleh untuk membantu kode dan bahasa, wajib dilaporkan di bagian Ucapan Terima Kasih atau Metode, dan isi ilmiah tetap tanggung jawab kelompok.

## Materi: pengenalan metode gravitasi

Konvensi penulisan: besaran vektor dicetak tebal, besaran skalar miring, persamaan diberi nomor (Bab.urutan), dan setiap persamaan diikuti keterangan simbol beserta satuan SI-nya. Setiap persamaan langsung diikuti sel Python yang memperlihatkannya. Pertemuan ini hanya memakai NumPy dan Matplotlib, yang sudah tersedia di Google Colab.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

G = 6.674e-11          # konstanta gravitasi (m^3 kg^-1 s^-2)
M_BUMI = 5.972e24      # massa bumi (kg)
R_BUMI = 6.371e6       # jari-jari rata-rata bumi (m)
MGAL = 1e-5            # 1 mGal dalam m/s^2
```

### 1. Prinsip: gravitasi bumi dan anomali yang sangat kecil

Percepatan gravitasi di permukaan bumi dapat ditaksir dari hukum gravitasi Newton dengan menganggap bumi sebagai bola homogen:

$$
g = \frac{G\,M}{R^{2}} \tag{1.1}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| g | percepatan gravitasi di permukaan | m/s² |
| G | konstanta gravitasi, 6,674 × 10⁻¹¹ | m³ kg⁻¹ s⁻² |
| M | massa bumi, 5,972 × 10²⁴ | kg |
| R | jari-jari rata-rata bumi, 6.371 km | m |

Batuan yang lebih rapat daripada sekitarnya menambah sedikit nilai g di atasnya, dan batuan yang lebih ringan menguranginya. Tambahan ini sangat kecil, sehingga dipakai satuan khusus, yaitu Gal (dari nama Galileo):

$$
1\ \text{Gal} = 1\ \text{cm/s}^{2} = 10^{-2}\ \text{m/s}^{2}, \qquad 1\ \text{mGal} = 10^{-5}\ \text{m/s}^{2} \tag{1.2}
$$

Sel berikut menghitung persamaan (1.1), lalu membandingkan besarnya beberapa efek dalam mGal. Anomali sebuah bola kecil dihitung dengan g_max = GΔm/z², yang penurunannya dibahas di pertemuan 3.

```{code-cell} ipython3
g0 = G * M_BUMI / R_BUMI**2                           # Pers. (1.1)
print(f"g = GM/R² = {g0:.3f} m/s² = {g0/MGAL:,.0f} mGal")
print(f"1 mGal = {MGAL/g0:.1e} kali g bumi, sekitar sepersejuta")

dm = 4/3 * np.pi * 100.0**3 * 500.0                   # bola R = 100 m, Δρ = 500 kg/m³
g_bola = G * dm / 200.0**2                            # pusat pada kedalaman 200 m
efek = {
    "g bumi rata-rata": g0 / MGAL,
    "selisih g ekuator–kutub": 5186,
    "anomali cekungan sedimen besar": 50,
    "naik 1 m dari permukaan": 0.3086,
    "bola R = 100 m, Δρ = 500, z = 200 m": g_bola / MGAL,
    "ketelitian gravimeter darat modern": 0.005,
}
for nama, nilai in efek.items():
    print(f"{nama:<38s}: {nilai:>12,.4f} mGal")

fig, ax = plt.subplots(figsize=(7, 3.6))
ax.barh(list(efek.keys()), list(efek.values()), color="#1f4e79")
ax.set_xscale("log"); ax.invert_yaxis()
ax.set_xlabel("besar efek (mGal, skala log)")
ax.set_title("Pers. (1.2): anomali geologi jauh lebih kecil daripada g bumi")
ax.grid(alpha=0.3, axis="x"); plt.show()
```

Angka selisih ekuator–kutub diambil dari rumus gravitasi normal WGS84 yang dibahas di pertemuan 4. Pesan utamanya: anomali yang dicari dalam eksplorasi berorde 0,1 sampai puluhan mGal, atau sepersejuta sampai seperseratus ribu g bumi. Karena itu gravimeter harus sangat peka, dan efek lain yang jauh lebih besar (lintang, ketinggian, topografi) harus dikoreksi lebih dulu.

Salah satu efek itu adalah ketinggian. Dengan menurunkan persamaan (1.1) terhadap jarak dari pusat bumi diperoleh gradien udara bebas:

$$
\frac{\partial g}{\partial h} \approx -\frac{2g}{R} \approx -0{,}3086\ \text{mGal/m} \tag{1.3}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| ∂g/∂h | perubahan g per meter kenaikan | mGal/m |
| h | ketinggian di atas permukaan acuan | m |
| g, R | seperti pada persamaan (1.1) | m/s², m |

Nilai baku 0,3086 mGal/m sedikit berbeda dari hasil model bola karena bumi sebenarnya pepat dan berputar. Sel berikut menghitung persamaan (1.3) dan menunjukkan akibatnya bagi pengukuran tinggi stasiun.

```{code-cell} ipython3
grad_fa = 2 * g0 / R_BUMI / MGAL                      # Pers. (1.3), mGal/m
print(f"gradien model bola : {grad_fa:.4f} mGal/m (nilai baku 0,3086 mGal/m)")
for ketelitian in [0.1, 0.01, 0.005]:
    print(f"agar galat tinggi < {ketelitian} mGal, tinggi stasiun harus teliti sampai {100*ketelitian/0.3086:.1f} cm")
```

Akibatnya, survei gravitasi darat selalu disertai pengukuran posisi dan tinggi yang teliti (GNSS geodetik), dan kesalahan tinggi 10 cm sudah setara dengan anomali 0,03 mGal.

### 2. Densitas batuan

Sifat fisis yang "dilihat" metode gravitasi adalah densitas. Yang menimbulkan anomali bukan densitas mutlak, tetapi **kontras densitas** benda terhadap batuan di sekitarnya. Grafik berikut merangkum rentang densitas beberapa batuan dan mineral umum. Nilainya kira-kira, dirangkum dari tabel densitas pada Telford dkk. (1990) dan Hinze dkk. (2013).

```{code-cell} ipython3
densitas = {             # (minimum, maksimum) dalam kg/m³, nilai kira-kira
    "air": (1000, 1030),
    "aluvium dan tanah": (1600, 2200),
    "batupasir": (1600, 2760),
    "serpih": (1770, 3200),
    "batugamping": (1930, 2900),
    "andesit": (2400, 2800),
    "granit": (2500, 2810),
    "basal": (2700, 3300),
    "gabro": (2700, 3500),
    "peridotit": (2780, 3370),
    "magnetit (bijih besi)": (4900, 5200),
}
fig, ax = plt.subplots(figsize=(7, 4.2))
for i, (nama, (a, b)) in enumerate(densitas.items()):
    ax.plot([a, b], [i, i], lw=7, solid_capstyle="butt", color="#1f4e79")
ax.axvline(2670, color="gray", ls=":", label="densitas baku Bouguer 2.670 kg/m³")
ax.set_yticks(range(len(densitas))); ax.set_yticklabels(list(densitas.keys()))
ax.invert_yaxis(); ax.set_xlabel("densitas (kg/m³)")
ax.set_title("Rentang densitas batuan umum (kira-kira)")
ax.grid(alpha=0.3, axis="x"); ax.legend(loc="upper right", fontsize=8); plt.show()
```

Tiga pengamatan dari grafik: (1) batuan sedimen lepas dan berpori umumnya lebih ringan daripada batuan beku, sehingga cekungan sedimen memberi anomali negatif; (2) batuan beku basa (basal, gabro) lebih rapat daripada batuan beku asam (granit), sehingga intrusi basa memberi anomali positif; (3) rentang tiap batuan lebar dan saling tumpang tindih, karena porositas dan fluida pori sangat berpengaruh. Pengaruh porositas dihitung di pertemuan 7, dan pemilihan densitas dari data dibahas di pertemuan 10.

### 3. Instrumen dan sumber data

| Jenis data | Contoh alat atau misi | Ketelitian atau resolusi (orde besar) | Kegunaan |
| --- | --- | --- | --- |
| Gravimeter relatif darat | Gravimeter pegas, mis. Scintrex CG-5/CG-6, LaCoste & Romberg | 0,001–0,01 mGal per titik; jarak titik puluhan meter sampai kilometer | Survei detail daerah kecil |
| Gravimeter absolut | Gravimeter jatuh bebas, mis. FG5 | sekitar 0,002 mGal | Titik ikat jaringan, pemantauan |
| Gravitasi udara | Gravimeter di pesawat atau helikopter | sekitar 0,5–1 mGal; resolusi beberapa kilometer | Daerah luas dan sulit dijangkau |
| Satelit | GRACE (2002–2017), GRACE-FO (sejak 2018), GOCE (2009–2013) | resolusi ratusan sampai sekitar 100 km | Medan global, perubahan massa air |
| Model global gabungan | EGM2008, XGM2019e | XGM2019e penuh sekitar 4 km; versi XGM2019e_2159 sekitar 9 km | Konteks regional, daerah tanpa data darat |

Resolusi menentukan benda sebesar apa yang dapat dilihat. Sel berikut membuat profil sintetis sepanjang 300 km yang berisi cekungan lebar (anomali negatif selebar puluhan km) dan satu benda dangkal kecil, lalu menghaluskannya seperti yang "dilihat" data dengan resolusi 1 km, 10 km, dan 100 km.

```{code-cell} ipython3
x = np.linspace(-150e3, 150e3, 3001)                       # m, spasi 100 m
cekungan = -30 * np.exp(-(x / 30e3)**2)                    # mGal, cekungan selebar puluhan km
z0 = 500.0                                                 # benda dangkal: bola, pusat 500 m
dm_kecil = 4/3 * np.pi * 250.0**3 * 600.0
benda = G * dm_kecil * z0 / (x**2 + z0**2)**1.5 / MGAL     # mGal
profil = cekungan + benda

def haluskan(data, lebar_m):
    """Rata-rata bergerak Gauss dengan lebar setengah daya kira-kira lebar_m."""
    dx = x[1] - x[0]
    sig = lebar_m / 2.355 / dx
    k = np.arange(-int(4*sig) - 1, int(4*sig) + 2)
    w = np.exp(-0.5 * (k / sig)**2); w /= w.sum()
    return np.convolve(np.pad(data, len(k), mode="edge"), w, mode="same")[len(k):-len(k)]

print(f"puncak benda kecil pada medan sebenarnya: {benda.max():.2f} mGal")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8))
for ax in (a1, a2):
    ax.plot(x / 1e3, profil, color="k", lw=1, label="medan sebenarnya")
for lebar, c in [(1e3, "C0"), (10e3, "C1"), (100e3, "C3")]:
    h = haluskan(profil, lebar)
    for ax in (a1, a2):
        ax.plot(x / 1e3, h, color=c, label=f"resolusi {lebar/1e3:.0f} km")
    print(f"resolusi {lebar/1e3:>5.0f} km: puncak benda kecil tersisa {h[1500] - haluskan(cekungan, lebar)[1500]:6.2f} mGal")
a1.set_title("Seluruh profil: cekungan lebar")
a2.set_xlim(-6, 6); a2.set_ylim(-31, -27.5); a2.set_title("Diperbesar di atas benda dangkal")
for ax in (a1, a2):
    ax.set_xlabel("jarak (km)"); ax.set_ylabel("anomali (mGal)")
    ax.grid(alpha=0.3)
a2.legend(fontsize=8); plt.tight_layout(); plt.show()
```

Benda dangkal yang memberi puncak sekitar 1 mGal pada data darat hampir hilang pada resolusi 10 km dan lenyap pada resolusi satelit, sedangkan cekungan lebar tetap terlihat. Inilah alasan proyek kelompok memakai XGM2019e hanya untuk konteks regional, sedangkan detail daerah studi dicari dari data magnetik darat.

### 4. Contoh penerapan di Indonesia

Tatanan tektonik Indonesia yang aktif membuat kontras densitas mudah dijumpai. Tema penelitian gravitasi yang sering muncul di jurnal nasional antara lain:

| Tema | Kontras densitas yang dicari | Bentuk anomali yang diharapkan |
| --- | --- | --- |
| Cekungan sedimen (migas, air tanah) | Sedimen ringan di atas batuan dasar yang rapat | Rendahan lebar |
| Sesar aktif, misalnya di sekitar Bandung | Batuan berbeda densitas yang bersentuhan di bidang sesar | Gradien tajam memanjang |
| Panas bumi di Jawa Barat | Intrusi rapat, batuan teralterasi yang lebih ringan | Tinggian atau rendahan lokal |
| Gunung api dan kaldera | Tubuh intrusi, rongga, endapan piroklastik ringan | Pola melingkar |
| Geoteknik dan rongga | Rongga atau gua di batugamping | Rendahan kecil (gravitasi mikro) |

Contoh artikel nyata dicari sendiri oleh mahasiswa sebagai tugas pertemuan ini, sehingga setiap kelompok mulai mengenal jurnal dan gaya penulisan di bidangnya.

## Soal latihan (teori)

Soal berikut dikerjakan dengan kertas dan pena, tanpa komputer, karena tujuannya menguji pemahaman konsep. Setelah selesai, cocokkan jawaban dengan sel Python pada bagian materi yang disebutkan.

1. Mengapa anomali gravitasi dinyatakan dalam mGal, bukan m/s²? Berapa bagian g bumi yang diwakili 1 mGal? *(Cocokkan: sel persamaan 1.1–1.2)*
2. Sebuah gravimeter mempunyai ketelitian 0,01 mGal. Seberapa teliti tinggi stasiun harus diukur agar galat tinggi tidak melebihi ketelitian alat? *(Cocokkan: sel persamaan 1.3)*
3. Dari grafik densitas, pilih satu pasangan batuan yang memberi kontras positif besar dan satu pasangan yang memberi kontras negatif. Jelaskan anomali yang diharapkan di atasnya. *(Cocokkan: bagian 2)*
4. Mengapa data satelit GOCE tidak dapat dipakai untuk mencari benda selebar 500 m? *(Cocokkan: sel resolusi di bagian 3)*
5. Sebutkan tiga penerapan metode gravitasi di Indonesia beserta kontras densitas yang dicari. *(Cocokkan: bagian 4)*

## Skenario kegiatan (2 × 50 menit)

| Waktu | Kegiatan dosen | Kegiatan mahasiswa |
| --- | --- | --- |
| 0–10 menit | Pemantik: menampilkan peta anomali gravitasi suatu daerah di Jawa, lalu bertanya "bagaimana kita bisa melihat ke bawah permukaan tanpa mengebor?" | Menulis dugaan awal |
| 10–40 menit | Gambaran umum: peta 16 pertemuan, sesi latih dan sesi proyek, luaran artikel Jurnal ISTEK, kontrak dan rubrik | Bertanya, menyepakati kontrak, membentuk 2 kelompok |
| 40–60 menit | Materi 1–2: prinsip metode gravitasi, satuan mGal, gradien udara bebas, densitas batuan | Menjalankan sel bagian 1–2 di Colab |
| 60–80 menit | Materi 3–4: instrumen, sumber data, resolusi, studi kasus singkat (cekungan, sesar, panas bumi) | Diskusi berpasangan: data mana yang cocok untuk tiap tema |
| 80–92 menit | Kuis formatif: soal 1, 3, dan 4 dari Soal latihan | Menjawab kuis tanpa komputer |
| 92–100 menit | Refleksi dan penugasan | Menulis satu hal yang masih membingungkan |

## Tugas

Tugas terstruktur, dikumpulkan sebelum pertemuan 2:

- [ ] **Individu, artikel gravitasi:** cari satu artikel penelitian gravitasi di Indonesia (Google Scholar atau Garuda), lalu rangkum tujuan, data, dan hasilnya dalam satu halaman.
- [ ] **Individu, Notebook 00 (halo Colab):** buka Notebook 00 di Google Colab, jalankan semua sel (Runtime → Run all), lalu kirim tangkapan layar plot garis medan massa titik serta sel terakhir yang mencetak SEMUA CEK LULUS. Notebook ini memastikan lingkungan Colab siap dipakai mulai pertemuan 3.
- [ ] **Kelompok:** lembar identitas kelompok (nama, peran tiap anggota, minat topik).

Belajar mandiri: Hinze dkk. (2013) bab pengantar metode gravitasi; Telford dkk. (1990) bab gravitasi.

Catatan Colab: paket tambahan dipasang ulang setiap sesi baru (sekitar 1 menit), dan semua berkas kerja disimpan di Drive agar tidak hilang. Untuk laptop tanpa koneksi stabil tersedia instalasi luring dengan [Miniforge](https://github.com/conda-forge/miniforge) dan berkas `environment.yml`.

## Sumber

- Hinze, W. J., von Frese, R. R. B., & Saad, A. H. (2013). *Gravity and Magnetic Exploration*. Cambridge University Press.
- Telford, W. M., Geldart, L. P., & Sheriff, R. E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
- Zingerle, P., Pail, R., Gruber, T., & Oikonomidou, X. (2020). The combined global gravity field model XGM2019e. *Journal of Geodesy*, 94, 66.
- [ICGEM, International Centre for Global Earth Models](https://icgem.gfz-potsdam.de)
