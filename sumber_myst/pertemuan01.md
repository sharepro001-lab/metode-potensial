---
jupytext:
  text_representation:
    format_name: myst
kernelspec:
  name: python3
  display_name: Python 3
---


# Modul Pertemuan 1: Dasar Teori Metode Gravitasi dan Magnetik serta Persiapan Google Colab

Pertemuan pertama memberi gambaran lengkap kedua metode yang dipelajari semester ini. Pengetahuan barunya: **metode gravitasi dan metode magnetik sama-sama mengukur medan alami bumi, lalu mencari gangguan kecil pada medan itu yang ditimbulkan oleh perbedaan sifat fisis batuan di bawah permukaan.** Gravitasi peka terhadap densitas, magnetik peka terhadap suseptibilitas dan magnetisasi. Bab ini membahas dari mana medan itu berasal, besarnya, mengapa berubah terhadap tempat dan waktu, bagaimana anomali didefinisikan, dan apa perbedaan kedua metode. Bab ini ditutup dengan langkah persiapan Google Colab yang dipakai mulai pertemuan ini sampai akhir semester.

Peta perjalanan semester dan kontrak kuliah ada di halaman [Gambaran umum dan kontrak kuliah](kontrak.md), yang dibahas singkat di awal kelas.

## Identitas modul

| Butir | Isi |
| --- | --- |
| Mata kuliah | Metode Potensial (Gravitasi dan Magnetik), 2 SKS, semester 6 |
| Pertemuan | 1 dari 16, 2 × 50 menit tatap muka + 2 × 60 menit tugas terstruktur + 2 × 60 menit belajar mandiri |
| CPMK dan CPL | CPMK 1 (CPL 2) dan CPMK 4 (CPL 6), tahap pengenalan |
| Sub-CPMK | Sub-CPMK 1 dan 2 (dasar fisis metode gravitasi dan magnetik), Sub-CPMK 3 (alur riset dari data sampai artikel) |
| Pengetahuan baru | Kedua metode mengukur gangguan kecil pada medan alami bumi akibat kontras densitas atau kemagnetan batuan |
| Indikator | (1) Menjelaskan asal dan besar medan gravitasi dan medan magnet bumi; (2) menjelaskan mengapa gravitasi berubah terhadap lintang dan ketinggian; (3) menyebutkan unsur medan magnet bumi dan hubungannya; (4) membedakan magnetisasi induksi dan remanen; (5) mendefinisikan anomali gravitasi dan anomali medan total; (6) membandingkan kedua metode; (7) menyiapkan Google Colab dan menjalankan sel cek lingkungan |
| Bentuk pembelajaran | Kuliah interaktif dengan sel Python, diskusi berpasangan, praktik persiapan Colab |
| Asesmen | Formatif: kuis konsep singkat di akhir kelas (tidak dinilai) |

## Materi

Konvensi penulisan: besaran vektor dicetak tebal, besaran skalar miring, persamaan diberi nomor (Bab.urutan), dan setiap persamaan diikuti keterangan simbol beserta satuan SI-nya. Setiap persamaan langsung diikuti sel Python yang memperlihatkannya. Pustaka yang dipakai bab ini (NumPy, SymPy, Matplotlib) sudah tersedia di Google Colab.

```{code-cell} ipython3
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from IPython.display import display, Math

G = 6.674e-11          # konstanta gravitasi (m^3 kg^-1 s^-2)
M_BUMI = 5.972e24      # massa bumi (kg)
R_BUMI = 6.371e6       # jari-jari rata-rata bumi (m)
MGAL = 1e-5            # 1 mGal dalam m/s^2
MU0 = 4e-7 * np.pi     # permeabilitas vakum (T·m/A)
NT = 1e-9              # 1 nT dalam tesla

def tampil(teks, ekspr):
    display(Math(teks + sp.latex(ekspr)))
```

### 1. Gambaran besar: dua metode, satu cara berpikir

Metode gravitasi dan magnetik disebut **metode potensial** karena medan yang diukur dapat diturunkan dari fungsi potensial (dibahas lengkap di pertemuan 3). Keduanya **pasif**: tidak ada sumber buatan, alat hanya mencatat medan alami bumi. Yang dicari bukan medan bumi itu sendiri, tetapi penyimpangan kecil darinya:

| Unsur | Metode gravitasi | Metode magnetik |
| --- | --- | --- |
| Medan alami yang diukur | Percepatan gravitasi bumi, sekitar 9,8 m/s² | Medan magnet bumi, sekitar 25.000–65.000 nT |
| Medan acuan yang dikurangkan | Gravitasi normal (model elipsoid) | Medan utama IGRF |
| Sifat fisis batuan | Densitas ρ | Suseptibilitas χ dan magnetisasi remanen |
| Besar anomali | 0,01 sampai ratusan mGal | Beberapa sampai ribuan nT |
| Perubahan terhadap waktu yang harus dikoreksi | Pasang surut bumi, drift alat | Variasi harian, badai magnet |

Setiap penelitian dengan kedua metode mengikuti alur yang sama, dan alur ini menjadi susunan semester:

| Tahap | Pertanyaan | Minggu |
| --- | --- | --- |
| Akuisisi atau pengumpulan data | Data apa, dari mana, seberapa rapat? | 1–2, 4 |
| Koreksi dan reduksi | Bagaimana memisahkan efek non-geologi? | 4–5, 9–10 |
| Pemrosesan | Bagaimana menonjolkan anomali sasaran? | 11–12 |
| Interpretasi dan pemodelan | Benda apa, di mana, sedalam apa? | 6–7, 13–14 |
| Pelaporan | Bagaimana menuliskannya sebagai artikel? | 15–16 |

### 2. Medan gravitasi bumi

**Hukum Newton.** Percepatan gravitasi di permukaan bumi dapat ditaksir dengan menganggap bumi sebagai bola homogen:

$$
g = \frac{G\,M}{R^{2}} \tag{1.1}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| g | percepatan gravitasi di permukaan | m/s² |
| G | konstanta gravitasi, 6,674 × 10⁻¹¹ | m³ kg⁻¹ s⁻² |
| M | massa bumi, 5,972 × 10²⁴ | kg |
| R | jari-jari rata-rata bumi, 6.371 km | m |

Batuan yang lebih rapat daripada sekitarnya menambah sedikit nilai g di atasnya, dan batuan yang lebih ringan menguranginya. Tambahan ini sangat kecil, sehingga dipakai satuan Gal (dari nama Galileo):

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

**Rotasi bumi.** Bumi berputar sekali sehari, sehingga benda di permukaannya mengalami percepatan sentrifugal yang mengurangi gravitasi efektif, paling besar di ekuator dan nol di kutub:

$$
a_c = \omega^{2} R \cos\varphi \tag{1.3}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| a\_c | percepatan sentrifugal (tegak lurus sumbu rotasi) | m/s² |
| ω | kecepatan sudut rotasi bumi, 7,292 × 10⁻⁵ | rad/s |
| R | jari-jari bumi | m |
| φ | lintang geografis | derajat |

**Bentuk bumi dan gravitasi normal.** Akibat rotasi itu bumi menjadi pepat: jari-jari ekuator sekitar 21 km lebih panjang daripada jari-jari kutub, sehingga titik di ekuator lebih jauh dari pusat massa. Kedua efek digabung dalam rumus gravitasi normal pada elipsoid acuan WGS84 (rumus Somigliana):

$$
\gamma(\varphi) = \gamma_e\,\frac{1 + k\sin^{2}\varphi}{\sqrt{1 - e^{2}\sin^{2}\varphi}} \tag{1.4}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| γ(φ) | gravitasi normal di permukaan elipsoid pada lintang φ | m/s² |
| γ\_e | gravitasi normal di ekuator, 9,7803253359 | m/s² |
| k | konstanta Somigliana WGS84, 0,00193185265241 | tak berdimensi |
| e² | kuadrat eksentrisitas pertama elipsoid, 0,00669437999013 | tak berdimensi |
| φ | lintang geodetik | derajat |

Sel berikut menghitung persamaan (1.3) dan (1.4). Dua hal tampak: rotasi saja mengurangi gravitasi di ekuator sekitar 3.400 mGal, dan selisih gravitasi normal kutub–ekuator sekitar 5.200 mGal, ribuan kali lebih besar daripada anomali yang dicari.

```{code-cell} ipython3
OMEGA = 7.292115e-5                                    # rad/s
GE, K_S, E2 = 9.7803253359, 0.00193185265241, 0.00669437999013

def gamma_normal(lintang_deg):                         # Pers. (1.4), m/s^2
    s2 = np.sin(np.deg2rad(lintang_deg))**2
    return GE * (1 + K_S * s2) / np.sqrt(1 - E2 * s2)

print(f"sentrifugal di ekuator, Pers. (1.3): {OMEGA**2 * 6.378137e6 / MGAL:,.0f} mGal")
for nama, lt in [("ekuator", 0.0), ("Bandung", -6.9), ("Lumajang", -8.1), ("kutub", 90.0)]:
    print(f"{nama:<9s} (φ = {lt:6.1f}°): γ = {gamma_normal(lt)/MGAL:12,.2f} mGal")
print(f"selisih kutub–ekuator: {(gamma_normal(90) - gamma_normal(0))/MGAL:,.0f} mGal")

lt = np.linspace(-90, 90, 361)
fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.plot(lt, gamma_normal(lt) / MGAL, color="#1f4e79")
ax.axvline(-6.9, color="gray", ls=":", label="Bandung")
ax.set_xlabel("lintang φ (°)"); ax.set_ylabel("γ (mGal)")
ax.set_title("Pers. (1.4): gravitasi normal naik dari ekuator ke kutub")
ax.grid(alpha=0.3); ax.legend(); plt.show()
```

**Ketinggian.** Dengan menurunkan persamaan (1.1) terhadap jarak dari pusat bumi diperoleh gradien udara bebas:

$$
\frac{\partial g}{\partial h} \approx -\frac{2g}{R} \approx -0{,}3086\ \text{mGal/m} \tag{1.5}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| ∂g/∂h | perubahan g per meter kenaikan | mGal/m |
| h | ketinggian di atas permukaan acuan | m |
| g, R | seperti pada persamaan (1.1) | m/s², m |

Nilai baku 0,3086 mGal/m sedikit berbeda dari hasil model bola karena bumi sebenarnya pepat dan berputar. Sel berikut menghitung persamaan (1.5) dan akibatnya bagi pengukuran tinggi stasiun.

```{code-cell} ipython3
grad_fa = 2 * g0 / R_BUMI / MGAL                      # Pers. (1.5), mGal/m
print(f"gradien model bola : {grad_fa:.4f} mGal/m (nilai baku 0,3086 mGal/m)")
for ketelitian in [0.1, 0.01, 0.005]:
    print(f"agar galat tinggi < {ketelitian} mGal, tinggi stasiun harus teliti sampai {100*ketelitian/0.3086:.1f} cm")
```

Akibatnya, survei gravitasi darat selalu disertai pengukuran posisi dan tinggi yang teliti (GNSS geodetik): kesalahan tinggi 10 cm sudah setara dengan 0,03 mGal.

**Perubahan terhadap waktu.** Bulan dan matahari menarik bumi sehingga nilai g di satu titik naik turun sampai sekitar 0,3 mGal dalam sehari (pasang surut bumi). Pegas gravimeter juga perlahan memanjang (drift). Kedua efek ini dikoreksi dengan kembali ke titik ikat (base) secara berkala.

**Anomali gravitasi.** Setelah semua efek yang bukan geologi diperhitungkan, sisanya adalah anomali yang dicari:

$$
\Delta g = g_{\text{obs}} - \gamma(\varphi, h) - \text{(koreksi topografi)} \tag{1.6}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| Δg | anomali gravitasi (misalnya anomali Bouguer) | mGal |
| g\_obs | gravitasi terukur setelah koreksi pasang surut dan drift | mGal |
| γ(φ, h) | gravitasi normal di lintang dan ketinggian titik ukur | mGal |
| koreksi topografi | efek massa batuan di antara titik ukur dan permukaan acuan (Bouguer dan medan) | mGal |

| Efek | Orde besar | Dibahas di |
| --- | --- | --- |
| Lintang (gravitasi normal) | sampai 5.200 mGal | Pertemuan 4 |
| Ketinggian (udara bebas) | 0,3086 mGal per meter | Pertemuan 4 |
| Massa topografi (Bouguer) | sekitar 0,11 mGal per meter batuan | Pertemuan 4 dan 10 |
| Relief sekitar (koreksi medan) | sampai puluhan mGal di gunung api | Pertemuan 4 dan 10 |
| Pasang surut bumi dan drift | sampai sekitar 0,3 mGal | Pertemuan 10 |

**Densitas batuan.** Sifat fisis yang "dilihat" metode gravitasi adalah densitas. Yang menimbulkan anomali bukan densitas mutlak, tetapi **kontras densitas** terhadap batuan di sekitarnya:

$$
\Delta\rho = \rho_{\text{benda}} - \rho_{\text{sekitar}} \tag{1.7}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| Δρ | kontras densitas; positif memberi anomali positif | kg/m³ |
| ρ\_benda, ρ\_sekitar | densitas benda dan batuan di sekitarnya | kg/m³ |

Grafik berikut merangkum rentang densitas beberapa batuan dan mineral umum. Nilainya kira-kira, dirangkum dari tabel densitas pada Telford dkk. (1990) dan Hinze dkk. (2013).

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

Tiga pengamatan dari grafik: (1) batuan sedimen lepas dan berpori umumnya lebih ringan daripada batuan beku, sehingga cekungan sedimen memberi anomali negatif; (2) batuan beku basa (basal, gabro) lebih rapat daripada batuan beku asam (granit), sehingga intrusi basa memberi anomali positif; (3) rentang tiap batuan lebar dan saling tumpang tindih karena porositas dan fluida pori. Perhatikan pula bahwa seluruh rentang densitas batuan kurang dari dua kali lipat. Pengaruh porositas dihitung di pertemuan 7, dan pemilihan densitas dari data dibahas di pertemuan 10.

**Sumber data gravitasi.**

| Jenis data | Contoh alat atau misi | Ketelitian atau resolusi (orde besar) | Kegunaan |
| --- | --- | --- | --- |
| Gravimeter relatif darat | Gravimeter pegas, mis. Scintrex CG-5/CG-6, LaCoste & Romberg | 0,001–0,01 mGal per titik; jarak titik puluhan meter sampai kilometer | Survei detail daerah kecil |
| Gravimeter absolut | Gravimeter jatuh bebas, mis. FG5 | sekitar 0,002 mGal | Titik ikat jaringan, pemantauan |
| Gravitasi udara | Gravimeter di pesawat atau helikopter | sekitar 0,5–1 mGal; resolusi beberapa kilometer | Daerah luas dan sulit dijangkau |
| Satelit | GRACE (2002–2017), GRACE-FO (sejak 2018), GOCE (2009–2013) | resolusi ratusan sampai sekitar 100 km | Medan global, perubahan massa air |
| Model global gabungan | EGM2008, XGM2019e | XGM2019e penuh sekitar 4 km; versi XGM2019e_2159 sekitar 9 km | Konteks regional, daerah tanpa data darat |

Resolusi menentukan benda sebesar apa yang dapat dilihat. Sel berikut membuat profil sintetis sepanjang 300 km yang berisi cekungan lebar dan satu benda dangkal kecil, lalu menghaluskannya seperti yang "dilihat" data dengan resolusi 1 km, 10 km, dan 100 km.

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

Benda dangkal yang memberi puncak sekitar 1 mGal hampir hilang pada resolusi 10 km dan lenyap pada resolusi satelit, sedangkan cekungan lebar tetap terlihat. Karena itu proyek kelompok memakai XGM2019e untuk konteks regional, sedangkan detail daerah studi dicari dari data magnetik darat.

### 3. Medan magnet bumi

**Asal medan.** Sekitar 90% medan magnet bumi di permukaan adalah **medan utama** yang dibangkitkan oleh aliran besi cair di inti luar (geodinamo). Sisanya berasal dari batuan termagnetisasi di kerak (inilah sasaran eksplorasi) dan dari arus listrik di ionosfer dan magnetosfer, yang menimbulkan variasi harian. Medan utama berubah perlahan dari tahun ke tahun (variasi sekuler), sehingga nilainya untuk tanggal survei dihitung dengan model IGRF.

**Unsur medan.** Medan magnet di satu titik adalah vektor **F** yang dapat diuraikan ke komponen utara (X), timur (Y), dan vertikal ke bawah (Z). Dari komponen itu diperoleh komponen horizontal H, kuat medan total F, inklinasi I, dan deklinasi D:

$$
H = \sqrt{X^{2}+Y^{2}}, \qquad F = \sqrt{H^{2}+Z^{2}}, \qquad \tan I = \frac{Z}{H}, \qquad \tan D = \frac{Y}{X} \tag{1.8}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| X, Y, Z | komponen medan ke utara geografis, ke timur, dan ke bawah | nT |
| H | komponen horizontal | nT |
| F | kuat medan total (yang diukur PPM) | nT, dengan 1 nT = 10⁻⁹ T |
| I | inklinasi, sudut terhadap bidang horizontal; positif bila medan menunjuk ke bawah | derajat |
| D | deklinasi, sudut antara utara magnet dan utara geografis; positif ke timur | derajat |

Sel berikut menghitung persamaan (1.8) untuk contoh komponen yang orde besarnya serupa dengan medan di Jawa (bukan nilai IGRF sebenarnya, yang dihitung di pertemuan 5).

```{code-cell} ipython3
X, Y, Z = 37500.0, 600.0, -23500.0                     # nT, contoh angka (Z negatif = medan menunjuk ke atas)
H = np.hypot(X, Y)                                      # Pers. (1.8)
F = np.hypot(H, Z)
I = np.rad2deg(np.arctan2(Z, H))
D = np.rad2deg(np.arctan2(Y, X))
print(f"H = {H:,.0f} nT, F = {F:,.0f} nT, I = {I:.1f}°, D = {D:.2f}°")
print("Inklinasi negatif: di belahan selatan khatulistiwa magnet, medan sedikit mengarah ke atas.")
```

**Model dipol.** Sebagai pendekatan pertama, medan utama menyerupai medan dipol di pusat bumi. Potensial dipol dan medan yang diturunkan darinya adalah

$$
V = \frac{\mu_0}{4\pi}\,\frac{m\cos\theta}{r^{2}}, \qquad F = B_0\sqrt{1 + 3\sin^{2}\lambda} \tag{1.9}
$$

$$
\tan I = 2\tan\lambda \tag{1.10}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| V | potensial skalar magnet | T·m |
| μ₀ | permeabilitas vakum, 4π × 10⁻⁷ | T·m/A |
| m | momen dipol bumi | A·m² |
| r, θ | jarak dari pusat bumi dan kolintang geomagnet (θ = 90° − λ) | m, derajat |
| λ | lintang geomagnet | derajat |
| F | kuat medan total di permukaan | nT |
| B₀ | kuat medan di ekuator geomagnet, sekitar 30.000 nT | nT |
| I | inklinasi | derajat |

Sel berikut menurunkan F dan tan I dari potensial dipol dengan SymPy (komponen medan **B** = −∇V dalam koordinat bola), lalu menggambar keduanya terhadap lintang geomagnet.

```{code-cell} ipython3
r_, th, km = sp.symbols("r theta k_m", positive=True)       # k_m = μ0 m / 4π
V = km * sp.cos(th) / r_**2                                  # Pers. (1.9), potensial dipol
Br = -sp.diff(V, r_)                                         # komponen radial (keluar)
Bth = -sp.diff(V, th) / r_                                   # komponen kolintang (ke selatan)
F_sym = sp.simplify(sp.sqrt(Br**2 + Bth**2))
tampil(r"B_r = ", Br); tampil(r"B_\theta = ", Bth)
tampil(r"F = ", F_sym)
tampil(r"\left|\tan I\right| = \left|B_r / B_\theta\right| = ", sp.simplify(sp.Abs(Br / Bth)))

B0 = 30000.0                                                 # nT, kira-kira
lam = np.linspace(-90, 90, 361)
F = B0 * np.sqrt(1 + 3 * np.sin(np.deg2rad(lam))**2)         # Pers. (1.9)
I = np.rad2deg(np.arctan(2 * np.tan(np.deg2rad(lam))))       # Pers. (1.10)
for lq in [0, -10, -30, -60, -90]:
    Fq = B0 * np.sqrt(1 + 3*np.sin(np.deg2rad(lq))**2)
    Iq = np.rad2deg(np.arctan(2*np.tan(np.deg2rad(lq)))) if abs(lq) < 90 else np.sign(lq)*90
    print(f"λ = {lq:>4}°: F = {Fq:8,.0f} nT, I = {Iq:6.1f}°")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.6))
a1.plot(lam, F, color="#1f4e79"); a1.set_xlabel("lintang geomagnet λ (°)"); a1.set_ylabel("F (nT)")
a1.set_title("Pers. (1.9): kuat medan total"); a1.grid(alpha=0.3)
a2.plot(lam, I, color="#1f4e79"); a2.set_xlabel("lintang geomagnet λ (°)"); a2.set_ylabel("I (°)")
a2.set_title("Pers. (1.10): inklinasi"); a2.grid(alpha=0.3)
plt.tight_layout(); plt.show()
```

Model dipol hanya pendekatan: kutub geomagnet tidak berimpit dengan kutub geografis, dan ada bagian medan yang bukan dipol. Karena itu nilai F, I, dan D untuk lokasi dan tanggal survei dihitung dengan IGRF di pertemuan 5. Yang perlu diingat sekarang: di Indonesia inklinasinya kecil dan negatif, sehingga bentuk anomali magnetik di Indonesia tidak simetris.

**Perubahan terhadap waktu.**

| Variasi | Penyebab | Orde besar | Penanganan |
| --- | --- | --- | --- |
| Sekuler | Perubahan aliran di inti luar | puluhan nT per tahun | IGRF untuk tanggal survei |
| Harian (Sq) | Arus ionosfer yang dipanaskan matahari | puluhan nT | Base station atau metode looping (pertemuan 5 dan 9) |
| Badai magnet | Aktivitas matahari | ratusan nT | Data pada hari badai dibuang atau diulang |
| Pulsasi | Gelombang di magnetosfer | sampai beberapa nT, periode detik–menit | Base station |

### 4. Kemagnetan batuan

**Magnetisasi induksi dan remanen.** Batuan yang mengandung mineral magnetik (terutama magnetit) termagnetisasi oleh medan bumi. Magnetisasi totalnya adalah jumlah bagian induksi, yang searah medan bumi sekarang, dan bagian remanen, yang tersimpan sejak batuan terbentuk:

$$
\mathbf{M} = \mathbf{M}_i + \mathbf{M}_r = \chi\,\frac{\mathbf{F}}{\mu_0} + \mathbf{M}_r \tag{1.11}
$$

$$
Q = \frac{|\mathbf{M}_r|}{|\mathbf{M}_i|} \tag{1.12}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| **M** | magnetisasi total (momen magnet per satuan volume) | A/m |
| **M**\_i, **M**\_r | magnetisasi induksi dan remanen | A/m |
| χ | suseptibilitas magnetik (SI) | tak berdimensi |
| **F** | medan magnet bumi | T |
| μ₀ | permeabilitas vakum, 4π × 10⁻⁷ | T·m/A |
| Q | rasio Koenigsberger | tak berdimensi |

Bila Q kecil, anomali dapat dihitung dengan menganggap magnetisasi searah medan bumi. Bila Q besar (misalnya lava muda yang membeku cepat), arah magnetisasi bisa sangat berbeda dan interpretasi menjadi lebih sulit. Kemagnetan juga hilang di atas **suhu Curie** (sekitar 580 °C untuk magnetit), sehingga zona panas di bawah gunung api atau lapangan panas bumi tampak sebagai daerah bermagnet lemah.

Sel berikut menggambar rentang suseptibilitas beberapa batuan dan mineral (nilai kira-kira, dirangkum dari Telford dkk., 1990), lalu menghitung persamaan (1.11) untuk medan 45.000 nT, orde besar medan bumi di Jawa.

```{code-cell} ipython3
chi = {                       # (minimum, maksimum), SI, nilai kira-kira
    "batugamping": (1e-5, 3e-3),
    "batupasir": (1e-5, 2e-2),
    "serpih": (1e-5, 1.8e-2),
    "granit": (1e-5, 5e-2),
    "andesit": (1e-3, 0.2),
    "basal": (2e-4, 0.175),
    "gabro": (1e-3, 9e-2),
    "peridotit": (9e-2, 0.2),
    "magnetit": (1.2, 19.2),
}
fig, ax = plt.subplots(figsize=(7, 3.8))
for i, (nama, (a, b)) in enumerate(chi.items()):
    ax.plot([a, b], [i, i], lw=7, solid_capstyle="butt", color="#1f4e79")
ax.set_xscale("log"); ax.set_yticks(range(len(chi))); ax.set_yticklabels(list(chi.keys()))
ax.invert_yaxis(); ax.set_xlabel("suseptibilitas χ (SI, skala log)")
ax.set_title("Rentang suseptibilitas batuan (kira-kira)"); ax.grid(alpha=0.3, axis="x"); plt.show()

F_bumi = 45000 * NT                                    # T
H = F_bumi / MU0                                       # A/m
print(f"H = F/μ0 = {H:.1f} A/m")
for nama, x_ in [("batugamping, χ = 0,0003", 3e-4), ("andesit, χ = 0,01", 0.01), ("basal, χ = 0,07", 0.07)]:
    print(f"{nama:<26s}: M = χH = {x_*H:.3f} A/m")      # Pers. (1.11)
```

Rentang suseptibilitas mencakup lima orde besar, jauh lebih lebar daripada rentang densitas yang kurang dari dua kali lipat. Akibatnya anomali magnetik sangat peka terhadap sedikit saja kandungan magnetit, dan batuan yang tampak sama di lapangan bisa memberi anomali yang sangat berbeda. Mineral diamagnetik seperti kuarsa dan garam batu mempunyai χ negatif yang sangat kecil (sekitar −10⁻⁵) sehingga tidak tampak pada skala log.

Sel berikut menghitung persamaan (1.12) untuk dua contoh: andesit tua yang remanennya lemah dan lava basal muda yang remanennya kuat (angka contoh).

```{code-cell} ipython3
Mi_ref = lambda chi_: chi_ * (45000 * NT) / MU0         # magnetisasi induksi, Pers. (1.11)
for nama, chi_, Mr in [("andesit tua", 0.01, 0.1), ("lava basal muda", 0.03, 8.0)]:
    Q = Mr / Mi_ref(chi_)                               # Pers. (1.12)
    print(f"{nama:<16s}: M_i = {Mi_ref(chi_):.2f} A/m, M_r = {Mr:.1f} A/m, Q = {Q:.1f}")
```

**Anomali medan total.** Magnetometer PPM hanya mengukur besar medan, bukan arahnya. Karena medan anomali **ΔB** jauh lebih kecil daripada medan bumi, besar medan terukur dikurangi besar medan IGRF sama dengan proyeksi medan anomali ke arah medan bumi:

$$
\Delta T = |\mathbf{F} + \Delta\mathbf{B}| - |\mathbf{F}| \approx \hat{\mathbf{t}}\cdot\Delta\mathbf{B} \tag{1.13}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| ΔT | anomali medan total | nT |
| **F** | medan utama (IGRF) di titik ukur | nT |
| Δ**B** | medan anomali dari batuan di kerak | nT |
| t̂ | vektor satuan searah **F** | – |

Sel berikut menguji pendekatan persamaan (1.13) untuk medan anomali sampai 5.000 nT pada berbagai arah terhadap medan bumi 45.000 nT.

```{code-cell} ipython3
F_vec = np.array([45000.0, 0.0])                        # nT, medan bumi (komponen sejajar dan tegak lurus)
for dB in [100, 1000, 5000]:
    galat = []
    for sudut in np.deg2rad(np.arange(0, 181, 15)):
        dBv = dB * np.array([np.cos(sudut), np.sin(sudut)])
        tepat = np.linalg.norm(F_vec + dBv) - np.linalg.norm(F_vec)
        dekat = dBv[0]                                  # Pers. (1.13): proyeksi ke arah F
        galat.append(abs(tepat - dekat))
    print(f"|ΔB| = {dB:>5} nT: galat pendekatan maksimum {max(galat):7.2f} nT ({100*max(galat)/dB:.2f} % dari |ΔB|)")
```

Untuk anomali sampai sekitar 1.000 nT galatnya sekitar 1% atau kurang, jadi ΔT dapat diperlakukan sebagai satu komponen medan anomali. Pendekatan ini baru mulai kasar untuk anomali ribuan nT, misalnya di atas tubuh bijih besi. Sifat inilah yang membuat anomali medan total juga memenuhi persamaan Laplace dan dapat diolah dengan teori potensial.

### 5. Perbandingan kedua metode

**Bentuk anomali.** Sumber gravitasi adalah massa (monopol), sehingga anomalinya satu puncak simetris di atas benda. Sumber magnetik adalah dipol yang arahnya mengikuti medan bumi, sehingga anomalinya berupa pasangan tinggi dan rendah yang bentuknya bergantung pada inklinasi. Untuk bola termagnetisasi induksi, persamaan (1.13) dengan medan dipol memberi

$$
\Delta T \approx \hat{\mathbf{t}}\cdot\mathbf{B}_a, \qquad \mathbf{B}_a = \frac{\mu_0}{4\pi}\,\frac{3(\mathbf{m}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{m}}{r^{3}}, \qquad \mathbf{m} = \mathbf{M}\,V_b \tag{1.14}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| **B**\_a | medan anomali dari benda | T |
| **m** | momen dipol benda | A·m² |
| **r**, r̂ | vektor dari pusat benda ke titik ukur dan vektor satuannya | m |
| V\_b | volume benda | m³ |

Sel berikut menghitung anomali gravitasi dan anomali medan total dari bola yang sama (jari-jari 100 m, pusat 200 m, Δρ = 500 kg/m³, χ = 0,01, F = 45.000 nT) sepanjang lintasan utara–selatan, pada inklinasi −90° dan −30°. Pembahasan lengkapnya ada di pertemuan 6.

```{code-cell} ipython3
R_b, z0, drho, chi_b = 100.0, 200.0, 500.0, 0.01
Vb = 4/3 * np.pi * R_b**3
x = np.linspace(-1500, 1500, 601)                        # m, positif ke utara

gz = G * drho * Vb * z0 / (x**2 + z0**2)**1.5 / MGAL     # mGal, bola (pertemuan 3)

def dT_bola(inkl_deg):
    I = np.deg2rad(inkl_deg)
    t = np.array([np.cos(I), np.sin(I)])                 # (utara, bawah), I positif ke bawah
    m = chi_b * (45000 * NT) / MU0 * Vb * t              # Pers. (1.11), magnetisasi induksi
    rx, rz = x, -z0 * np.ones_like(x)                    # dari pusat benda ke titik ukur
    rr = np.sqrt(rx**2 + rz**2)
    mr = (m[0]*rx + m[1]*rz) / rr
    Bx = 1e-7 * (3*mr*rx/rr - m[0]) / rr**3              # Pers. (1.14)
    Bz = 1e-7 * (3*mr*rz/rr - m[1]) / rr**3
    return (t[0]*Bx + t[1]*Bz) / NT                      # nT

fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 5.6), sharex=True)
a1.plot(x, gz, color="k"); a1.set_ylabel("g_z (mGal)")
a1.set_title("Gravitasi: satu puncak simetris"); a1.grid(alpha=0.3)
for inkl, c in [(-90, "C0"), (-30, "C3")]:
    d = dT_bola(inkl)
    a2.plot(x, d, color=c, label=f"I = {inkl}°")
    print(f"I = {inkl:>4}°: ΔT maks {d.max():6.1f} nT di x = {x[d.argmax()]:6.0f} m, min {d.min():6.1f} nT di x = {x[d.argmin()]:6.0f} m")
print(f"g_z maks = {gz.max():.3f} mGal di x = 0 m")
a2.set_xlabel("jarak ke utara (m)"); a2.set_ylabel("ΔT (nT)")
a2.set_title("Magnetik: pasangan tinggi–rendah yang bergantung inklinasi"); a2.grid(alpha=0.3); a2.legend()
plt.tight_layout(); plt.show()
```

Di kutub (I = −90°) anomali magnetik masih memusat di atas benda, tetapi di Indonesia (I sekitar −30°) puncak dan lembahnya bergeser sehingga letak benda tidak lagi tepat di bawah puncak anomali. Masalah ini diatasi dengan reduksi ke kutub (pertemuan 6 dan 12).

**Tabel perbandingan.**

| Aspek | Gravitasi | Magnetik |
| --- | --- | --- |
| Sifat fisis | Densitas ρ (kg/m³), rentang kurang dari dua kali lipat | Suseptibilitas χ dan remanensi, rentang lima orde besar |
| Sumber | Monopol (massa) | Dipol |
| Potensial berkurang terhadap jarak | 1/r | 1/r² |
| Besaran ukur | g\_z (mGal) | Medan total (nT) |
| Arah medan acuan | Selalu vertikal | Bergantung inklinasi dan deklinasi |
| Bentuk anomali | Satu puncak di atas benda | Pasangan tinggi–rendah, bergeser menurut inklinasi |
| Kelebihan | Sumber dalam dan luas (cekungan, batuan dasar) | Murah dan cepat, peka terhadap sumber dangkal dan struktur |
| Keterbatasan | Butuh tinggi teliti dan koreksi topografi | Remanen dan variasi harian, sulit di lintang rendah |

Baris ketiga tabel dapat diperlihatkan langsung: sel berikut membandingkan puncak anomali sebuah sumber kecil bila kedalamannya digandakan. Anomali gravitasi turun sebanding 1/z², sedangkan anomali magnetik turun sebanding 1/z³.

```{code-cell} ipython3
kedalaman = np.linspace(100, 1000, 100)
puncak_grav = (100 / kedalaman)**2     # g_z puncak bola ∝ 1/z^2, dinormalkan ke z = 100 m
puncak_mag = (100 / kedalaman)**3      # B_z puncak dipol vertikal ∝ 1/z^3

for zq in [200, 400]:
    print(f"z = {zq} m: gravitasi tersisa {100*(100/zq)**2:5.1f} %, magnetik tersisa {100*(100/zq)**3:5.1f} %")

fig, ax = plt.subplots(figsize=(6, 3.8))
ax.plot(kedalaman, puncak_grav, label="gravitasi (∝ 1/z²)")
ax.plot(kedalaman, puncak_mag, label="magnetik (∝ 1/z³)")
ax.set_xlabel("kedalaman pusat sumber z (m)")
ax.set_ylabel("puncak anomali (relatif)")
ax.set_title("Anomali magnetik lebih cepat melemah terhadap kedalaman")
ax.grid(alpha=0.3); ax.legend(); plt.show()
```

Kedua metode saling melengkapi: gravitasi memberi gambaran struktur yang lebih dalam dan luas, magnetik memberi detail sumber dangkal. Karena itu proyek kelompok memakai keduanya. Contoh tema penelitian di Indonesia:

| Tema | Gravitasi mencari | Magnetik mencari |
| --- | --- | --- |
| Cekungan sedimen (migas, air tanah) | Sedimen ringan di atas batuan dasar rapat | Kedalaman batuan dasar bermagnet |
| Sesar aktif, misalnya di sekitar Bandung | Gradien tajam memanjang | Kelurusan anomali |
| Panas bumi di Jawa Barat | Intrusi rapat, batuan teralterasi ringan | Zona demagnetisasi akibat panas dan alterasi |
| Gunung api, kaldera, dan maar | Tubuh intrusi, endapan piroklastik ringan | Lava dan intrusi bermagnet kuat |
| Mineral dan arkeologi | Tubuh bijih rapat | Magnetit, skarn, tungku, dan bata bakar |

## Persiapan Google Colab

Semua notebook kuliah ini dijalankan di Google Colab, sehingga mahasiswa cukup memakai browser dan akun Google, tanpa memasang Python di laptop.

### Langkah persiapan

1. **Akun Google.** Pakai satu akun Google yang sama sepanjang semester (akun kampus atau pribadi). Seluruh hasil kerja disimpan di Google Drive akun ini.
2. **Folder di Drive.** Buat folder `MetodePotensial` di *My Drive* dengan subfolder `data`, `notebook`, dan `hasil`. Kelompok membuat satu folder bersama, misalnya `Proyek_KelompokA`, lalu membagikannya ke anggota dan dosen.
3. **Membuka notebook dari buku ini.** Klik ikon roket di kanan atas halaman, pilih **Colab**, lalu segera simpan salinannya dengan *File → Save a copy in Drive*. Tanpa langkah ini perubahan tidak tersimpan.
4. **Runtime.** Pilihan bawaan (CPU) sudah cukup; GPU tidak diperlukan. Sesi Colab gratis terputus bila dibiarkan menganggur sekitar satu setengah jam dan dibatasi paling lama sekitar 12 jam, dan semua variabel hilang ketika sesi berakhir. Berkas yang disimpan di Drive tetap aman.
5. **Memasang paket.** Colab sudah menyediakan NumPy, SciPy, pandas, xarray, Matplotlib, dan SymPy. Paket Fatiando a Terra dan ppigrf harus dipasang ulang setiap kali sesi baru dimulai dengan sel persiapan di bawah (sekitar satu menit).
6. **Menghubungkan Drive.** Sel persiapan meminta izin akses Drive. Setujui dengan akun yang sama, lalu berkas di Drive dapat dibaca di alamat `/content/drive/MyDrive/MetodePotensial`.
7. **Menjalankan sel.** Jalankan sel berurutan dari atas (`Shift + Enter`). Bila muncul error setelah sel diubah, pilih *Runtime → Restart session and run all* untuk memastikan notebook jalan dari awal. Kebiasaan ini yang dinilai pada kriteria reprodusibilitas.
8. **Laptop tanpa koneksi stabil.** Tersedia instalasi luring dengan [Miniforge](https://github.com/conda-forge/miniforge) dan berkas `environment.yml`.

| Paket | Kegunaan | Mulai dipakai |
| --- | --- | --- |
| NumPy, SciPy, pandas | Perhitungan dan tabel data | Pertemuan 1 |
| Matplotlib | Grafik dan peta | Pertemuan 1 |
| SymPy | Penurunan rumus simbolik | Pertemuan 1 |
| xarray | Grid data (XGM2019e, DEM) | Pertemuan 4 |
| [Harmonica](https://www.fatiando.org/harmonica) | Pemodelan ke depan, koreksi topografi, transformasi | Pertemuan 3 |
| [Boule](https://www.fatiando.org/boule) | Elipsoid acuan dan gravitasi normal | Pertemuan 4 |
| [Verde](https://www.fatiando.org/verde) | Gridding dan validasi silang | Pertemuan 11 |
| [Ensaio](https://www.fatiando.org/ensaio) dan Pooch | Mengunduh dataset latihan (Bushveld, Lightning Creek) | Pertemuan 10 |
| [ppigrf](https://github.com/IAGA-VMOD/ppigrf) | Medan IGRF untuk lokasi dan tanggal survei | Pertemuan 5 |

### Sel persiapan

Sel berikut disalin ke awal setiap notebook. Di Colab, sel ini memasang paket yang belum tersedia dan menghubungkan Drive. Di komputer yang sudah memiliki semua paket (seperti saat buku ini dibangun), bagian pemasangan otomatis dilewati.

```{code-cell} ipython3
import sys, subprocess, os
DI_COLAB = "google.colab" in sys.modules
if DI_COLAB:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                    "harmonica", "boule", "verde", "ensaio", "pooch", "ppigrf"], check=True)
    from google.colab import drive
    drive.mount("/content/drive")
    FOLDER = "/content/drive/MyDrive/MetodePotensial"
else:
    FOLDER = "MetodePotensial"
for sub in ["data", "notebook", "hasil"]:
    os.makedirs(os.path.join(FOLDER, sub), exist_ok=True)
print("Di Colab:", DI_COLAB, "| folder kerja:", FOLDER)
```

### Sel cek lingkungan

Sel berikut memeriksa versi Python dan setiap paket, lalu menjalankan dua uji kecil: gravitasi normal dengan Boule dibandingkan dengan persamaan (1.4), dan medan IGRF dengan ppigrf. Lingkungan siap bila sel terakhir mencetak **SEMUA CEK LULUS**.

```{code-cell} ipython3
import importlib, datetime
print("Python", sys.version.split()[0])
gagal = []
for p in ["numpy", "scipy", "pandas", "xarray", "matplotlib", "sympy",
          "harmonica", "boule", "verde", "ensaio", "pooch", "ppigrf"]:
    try:
        m = importlib.import_module(p)
        print(f"  OK    {p:<10s} {getattr(m, '__version__', '-')}")
    except ImportError:
        print(f"  GAGAL {p}")
        gagal.append(p)

import boule as bl, ppigrf
g_boule = bl.WGS84.normal_gravity((0.0, -6.9, 0.0))          # mGal, Bandung di permukaan elipsoid
selisih = abs(g_boule - gamma_normal(-6.9) / MGAL)
print(f"\nBoule: γ Bandung = {g_boule:,.2f} mGal, selisih dengan Pers. (1.4) = {selisih:.4f} mGal")

Be, Bn, Bu = (float(np.squeeze(v)) for v in ppigrf.igrf(107.6, -6.9, 0.7, datetime.datetime(2026, 1, 1)))
F_igrf = np.sqrt(Be**2 + Bn**2 + Bu**2)
I_igrf = np.degrees(np.arctan2(-Bu, np.hypot(Be, Bn)))
D_igrf = np.degrees(np.arctan2(Be, Bn))
print(f"ppigrf: IGRF Bandung 2026 → F = {F_igrf:,.0f} nT, I = {I_igrf:.1f}°, D = {D_igrf:.1f}°")

lulus = (not gagal) and selisih < 0.01 and 25000 < F_igrf < 65000
print("\nSEMUA CEK LULUS" if lulus else "\nADA CEK YANG GAGAL: periksa daftar di atas")
```

Hasil IGRF di atas sekaligus menunjukkan seberapa jauh model dipol meleset untuk Bandung. Bandingkan dengan grafik persamaan (1.9) dan (1.10). Pembahasannya ada di pertemuan 5.

## Soal latihan (teori)

Soal berikut dikerjakan dengan kertas dan pena, tanpa komputer, karena tujuannya menguji pemahaman konsep. Setelah selesai, cocokkan jawaban dengan sel Python pada bagian materi yang disebutkan.

1. Sebutkan medan alami, medan acuan, dan sifat fisis yang diukur oleh masing-masing metode. Mengapa keduanya disebut metode pasif? *(Cocokkan: bagian 1)*
2. Berapa bagian g bumi yang diwakili 1 mGal? Sebuah gravimeter mempunyai ketelitian 0,01 mGal; seberapa teliti tinggi stasiun harus diukur? *(Cocokkan: sel persamaan 1.2 dan 1.5)*
3. Jelaskan dua penyebab gravitasi normal di kutub lebih besar daripada di ekuator. *(Cocokkan: sel persamaan 1.3–1.4)*
4. Diketahui X = 38.000 nT, Y = 0, dan Z = −22.000 nT. Hitung H, F, dan I, lalu jelaskan arti tanda I. *(Cocokkan: sel persamaan 1.8)*
5. Dengan model dipol, tunjukkan bahwa kuat medan di kutub dua kali kuat medan di ekuator dan inklinasi di kutub ±90°. *(Cocokkan: sel persamaan 1.9–1.10)*
6. Apa perbedaan magnetisasi induksi dan remanen? Mengapa batuan dengan Q besar menyulitkan interpretasi? *(Cocokkan: sel persamaan 1.11–1.12)*
7. Mengapa PPM yang hanya mengukur besar medan tetap dapat dipakai untuk mempelajari medan anomali? *(Cocokkan: sel persamaan 1.13)*
8. Mengapa anomali magnetik sebuah bola di Indonesia berupa pasangan tinggi–rendah, sedangkan anomali gravitasinya satu puncak? Jika kedalaman bola digandakan, berapa bagian masing-masing anomali yang tersisa? *(Cocokkan: bagian 5)*

## Skenario kegiatan (2 × 50 menit)

| Waktu | Kegiatan dosen | Kegiatan mahasiswa |
| --- | --- | --- |
| 0–15 menit | Pemantik: menampilkan peta anomali gravitasi dan magnetik daerah yang sama, lalu bertanya "mengapa polanya berbeda padahal batuannya sama?" Membahas singkat halaman gambaran umum dan kontrak | Menulis dugaan awal, membentuk 2 kelompok |
| 15–40 menit | Bagian 1–2: gambaran besar, medan gravitasi bumi, gravitasi normal, anomali, densitas, sumber data | Menjalankan sel bagian 2 bersama dosen |
| 40–65 menit | Bagian 3–4: unsur medan magnet bumi, model dipol, variasi waktu, magnetisasi induksi dan remanen, anomali medan total | Menghitung unsur medan dan Q di sel bagian 3–4 |
| 65–75 menit | Bagian 5: perbandingan kedua metode | Diskusi berpasangan: metode mana untuk tiap tema |
| 75–90 menit | Praktik persiapan Google Colab | Membuat folder Drive, menjalankan sel persiapan dan sel cek lingkungan |
| 90–100 menit | Kuis formatif (soal 1, 3, dan 8) dan penugasan | Menjawab kuis tanpa komputer |

## Tugas

Tugas terstruktur, dikumpulkan sebelum pertemuan 2:

- [ ] **Individu, persiapan Colab:** jalankan sel persiapan dan sel cek lingkungan di Colab sampai tercetak SEMUA CEK LULUS, lalu jalankan Notebook 00. Kirim tangkapan layar kedua hasilnya.
- [ ] **Individu, artikel:** cari satu artikel penelitian gravitasi atau magnetik di Indonesia (Google Scholar atau Garuda), lalu rangkum tujuan, data, metode, dan hasilnya dalam satu halaman.
- [ ] **Individu, soal latihan teori:** kerjakan soal 2, 4, 5, dan 6 dengan tulisan tangan, lalu cocokkan dengan sel Python modul ini.
- [ ] **Kelompok:** lembar identitas kelompok (nama, peran tiap anggota, minat topik) dan folder Drive kelompok yang sudah dibagikan ke dosen.

Belajar mandiri: Hinze dkk. (2013) bab pengantar metode gravitasi dan magnetik; Telford dkk. (1990) bab gravitasi dan bab magnetik.

## Sumber

- Blakely, R. J. (1995). *Potential Theory in Gravity and Magnetic Applications*. Cambridge University Press.
- Hinze, W. J., von Frese, R. R. B., & Saad, A. H. (2013). *Gravity and Magnetic Exploration*. Cambridge University Press.
- Telford, W. M., Geldart, L. P., & Sheriff, R. E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
- Alken, P., dkk. (2021). International Geomagnetic Reference Field: the thirteenth generation. *Earth, Planets and Space*, 73, 49.
- Zingerle, P., Pail, R., Gruber, T., & Oikonomidou, X. (2020). The combined global gravity field model XGM2019e. *Journal of Geodesy*, 94, 66.
- [Google Colab](https://colab.research.google.com) dan [Fatiando a Terra](https://www.fatiando.org)
