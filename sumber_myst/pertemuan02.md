---
jupytext:
  text_representation:
    format_name: myst
kernelspec:
  name: python3
  display_name: Python 3
---

# Modul Pertemuan 2: Pengenalan Metode Magnetik

Pengetahuan baru pertemuan ini: **metode magnetik mengukur gangguan medan magnet bumi akibat perbedaan suseptibilitas dan magnetisasi batuan**. Seperti pertemuan 1, pertemuan ini bersifat pengenalan. Mahasiswa melihat besarnya medan bumi dan anomali, cara kerja magnetometer (termasuk demonstrasi PPM Geotron G5 milik jurusan), lalu menyusun tabel perbandingan metode gravitasi dan magnetik. Teori lengkapnya dibahas di pertemuan 5 dan 6.

## Identitas modul

| Butir | Isi |
| --- | --- |
| Pertemuan | 2 dari 16, 2 × 50 menit tatap muka + tugas terstruktur dan mandiri |
| CPMK dan CPL | CPMK 1 (CPL 2) dan CPMK 4 (CPL 6), tahap pengenalan |
| Sub-CPMK | Sub-CPMK 2 (pengenalan metode magnetik) dan Sub-CPMK 3 |
| Pengetahuan baru | Metode magnetik mengukur gangguan medan magnet bumi akibat perbedaan suseptibilitas dan magnetisasi batuan |
| Indikator | (1) Menjelaskan prinsip metode magnetik dan satuan nT; (2) menyebutkan rentang suseptibilitas batuan umum; (3) membedakan magnetometer PPM, fluxgate, dan cesium; (4) menjelaskan survei darat dan udara serta contoh penerapannya; (5) membandingkan metode gravitasi dan magnetik (sifat fisis, bentuk anomali, kelebihan dan keterbatasan) |
| Bentuk pembelajaran | Kuliah interaktif, demonstrasi magnetometer PPM Geotron G5, diskusi contoh peta anomali magnetik |
| Asesmen | Formatif: tabel perbandingan gravitasi–magnetik per kelompok (tidak dinilai) |

## Materi: pengenalan metode magnetik

Setiap persamaan langsung diikuti sel Python yang memperlihatkannya: SymPy untuk bentuk simbolik, NumPy dan Matplotlib untuk angka dan grafik. Semua pustaka ini sudah tersedia di Google Colab.

```{code-cell} ipython3
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from IPython.display import display, Math

MU0 = 4e-7 * np.pi     # permeabilitas vakum (T·m/A)
NT = 1e-9              # 1 nT dalam tesla
G = 6.674e-11          # konstanta gravitasi (m^3 kg^-1 s^-2)
MGAL = 1e-5            # 1 mGal dalam m/s^2

def tampil(teks, ekspr):
    display(Math(teks + sp.latex(ekspr)))
```

### 1. Prinsip: medan magnet bumi dan anomali magnetik

Bumi mempunyai medan magnet yang di permukaan besarnya sekitar 25.000–65.000 nT. Batuan yang mengandung mineral magnetik (terutama magnetit) termagnetisasi oleh medan ini, lalu menimbulkan medan tambahan yang kecil, yaitu **anomali magnetik**, berorde beberapa sampai ribuan nT. Satuan yang dipakai adalah nanotesla:

$$
1\ \text{nT} = 10^{-9}\ \text{T} = 1\ \gamma, \qquad 1\ \text{G (gauss)} = 10^{-4}\ \text{T} = 10^{5}\ \text{nT} \tag{2.1}
$$

Sebagai pendekatan pertama, medan bumi menyerupai medan dipol di pusat bumi. Potensial dipol dan medan yang diturunkan darinya adalah

$$
V = \frac{\mu_0}{4\pi}\,\frac{m\cos\theta}{r^{2}}, \qquad F = B_0\sqrt{1 + 3\sin^{2}\lambda} \tag{2.2}
$$

$$
\tan I = 2\tan\lambda \tag{2.3}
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
| I | inklinasi, sudut medan terhadap bidang horizontal | derajat |

Sel berikut menurunkan F dan tan I dari potensial dipol dengan SymPy (komponen medan B = −∇V dalam koordinat bola), lalu menggambar keduanya terhadap lintang geomagnet.

```{code-cell} ipython3
r_, th, km = sp.symbols("r theta k_m", positive=True)       # k_m = μ0 m / 4π
V = km * sp.cos(th) / r_**2                                  # Pers. (2.2), potensial dipol
Br = -sp.diff(V, r_)                                         # komponen radial (keluar)
Bth = -sp.diff(V, th) / r_                                   # komponen kolintang (ke selatan)
F_sym = sp.simplify(sp.sqrt(Br**2 + Bth**2))
tampil(r"B_r = ", Br); tampil(r"B_\theta = ", Bth)
tampil(r"F = ", F_sym)
tampil(r"\left|\tan I\right| = \left|B_r / B_\theta\right| = ", sp.simplify(sp.Abs(Br / Bth)))

B0 = 30000.0                                                 # nT, kira-kira
lam = np.linspace(-90, 90, 361)
F = B0 * np.sqrt(1 + 3 * np.sin(np.deg2rad(lam))**2)         # Pers. (2.2)
I = np.rad2deg(np.arctan(2 * np.tan(np.deg2rad(lam))))       # Pers. (2.3)
for lq in [0, -10, -30, -60, -90]:
    Fq = B0 * np.sqrt(1 + 3*np.sin(np.deg2rad(lq))**2)
    Iq = np.rad2deg(np.arctan(2*np.tan(np.deg2rad(lq)))) if abs(lq) < 90 else np.sign(lq)*90
    print(f"λ = {lq:>4}°: F = {Fq:8,.0f} nT, I = {Iq:6.1f}°")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.6))
a1.plot(lam, F, color="#1f4e79"); a1.set_xlabel("lintang geomagnet λ (°)"); a1.set_ylabel("F (nT)")
a1.set_title("Pers. (2.2): kuat medan total"); a1.grid(alpha=0.3)
a2.plot(lam, I, color="#1f4e79"); a2.set_xlabel("lintang geomagnet λ (°)"); a2.set_ylabel("I (°)")
a2.set_title("Pers. (2.3): inklinasi"); a2.grid(alpha=0.3)
plt.tight_layout(); plt.show()
```

Model dipol hanya pendekatan. Medan bumi sebenarnya tidak simetris dan berubah terhadap waktu, sehingga nilai F, I, dan D untuk lokasi dan tanggal survei dihitung dengan model IGRF di pertemuan 5. Untuk sekarang cukup diingat: di Indonesia inklinasinya kecil dan negatif (medan mengarah sedikit ke atas), dan hal ini membuat bentuk anomali magnetik di Indonesia tidak simetris.

### 2. Suseptibilitas dan magnetisasi

Seberapa kuat batuan termagnetisasi oleh medan bumi ditentukan oleh suseptibilitas magnetiknya. Untuk magnetisasi induksi berlaku

$$
\mathbf{M} = \chi\,\mathbf{H} = \chi\,\frac{\mathbf{F}}{\mu_0} \tag{2.4}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| **M** | magnetisasi induksi (momen magnet per satuan volume) | A/m |
| χ | suseptibilitas magnetik (SI) | tak berdimensi |
| **H** | kuat medan magnet bumi | A/m |
| **F** | induksi magnet bumi | T |
| μ₀ | permeabilitas vakum, 4π × 10⁻⁷ | T·m/A |

Selain magnetisasi induksi, batuan dapat menyimpan **magnetisasi remanen** dari masa pembentukannya, misalnya lava yang membeku ketika arah medan bumi berbeda. Remanen inilah yang sering membuat interpretasi magnetik lebih sulit daripada gravitasi. Topik ini dibahas di pertemuan 5.

Sel berikut menggambar rentang suseptibilitas beberapa batuan dan mineral (nilai kira-kira, dirangkum dari Telford dkk., 1990), lalu menghitung persamaan (2.4) untuk medan 45.000 nT, orde besar medan bumi di Jawa.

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
    print(f"{nama:<26s}: M = χH = {x_*H:.3f} A/m")      # Pers. (2.4)
```

Perhatikan bahwa rentang suseptibilitas mencakup lima orde besar, jauh lebih lebar daripada rentang densitas (kurang dari dua kali lipat). Akibatnya anomali magnetik sangat peka terhadap sedikit saja kandungan magnetit, dan batuan yang tampak sama di lapangan bisa memberi anomali yang sangat berbeda. Mineral diamagnetik seperti kuarsa dan garam batu mempunyai χ negatif yang sangat kecil (sekitar −10⁻⁵) sehingga tidak tampak pada skala log.

### 3. Magnetometer

| Jenis | Prinsip | Yang diukur | Ketelitian (orde besar) | Pemakaian khas |
| --- | --- | --- | --- | --- |
| Proton precession (PPM), mis. Geotron G5 | Presesi proton dalam cairan kaya hidrogen | Medan total F (skalar) | 0,1–1 nT, satu bacaan per beberapa detik | Survei darat, base station |
| Overhauser | Presesi proton yang diperkuat resonansi elektron | Medan total | sekitar 0,01 nT | Survei darat dan laut |
| Fluxgate | Inti feromagnetik yang dijenuhkan arus bolak-balik | Komponen vektor (X, Y, Z) | 0,1–1 nT | Observatorium, gradiometer, drone |
| Cesium (optically pumped) | Pemompaan optik atom cesium | Medan total | 0,001–0,01 nT, puluhan bacaan per detik | Survei udara, survei detail |

PPM bekerja dengan mengukur frekuensi presesi proton (frekuensi Larmor), yang sebanding dengan kuat medan:

$$
f = \frac{\gamma_p\,F}{2\pi} \tag{2.5}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| f | frekuensi presesi proton | Hz |
| γ\_p | rasio giromagnetik proton, 2,675 × 10⁸ | rad s⁻¹ T⁻¹ |
| F | kuat medan total | T |

Sel berikut menghitung persamaan (2.5) untuk rentang medan bumi. Hasilnya menunjukkan mengapa PPM perlu mengukur frekuensi dengan sangat teliti.

```{code-cell} ipython3
GAMMA_P = 2.6752e8                                   # rad s^-1 T^-1
for F_nT in [25000, 45000, 65000]:
    f = GAMMA_P * F_nT * NT / (2 * np.pi)            # Pers. (2.5)
    print(f"F = {F_nT:>6,} nT -> f = {f:8.1f} Hz")
print(f"perubahan 1 nT = perubahan frekuensi {GAMMA_P * NT / (2*np.pi):.4f} Hz")
```

Frekuensinya sekitar 1–3 kHz, dan perubahan 1 nT hanya menggeser frekuensi sekitar 0,04 Hz. Di kelas, PPM Geotron G5 dipakai untuk mengukur medan total di dua tempat: jauh dari benda logam dan di dekat lemari besi. Selisih bacaan memperlihatkan langsung arti "gangguan medan magnet".

### 4. Survei darat, survei udara, dan variasi harian

**Survei darat** dilakukan sepanjang lintasan atau grid dengan spasi beberapa meter sampai puluhan meter. Operator melepas benda logam (ponsel, sabuk, kunci), mencatat posisi dengan GNSS, dan menjauhi pagar besi, kabel listrik, serta kendaraan. **Survei udara** memakai magnetometer cesium di pesawat, helikopter, atau drone, dengan lintasan rapat pada ketinggian tetap, sehingga daerah luas dapat dipetakan dengan cepat.

Medan bumi berubah sepanjang hari (variasi harian, orde puluhan nT) dan dapat terganggu badai magnet (ratusan nT). Karena itu satu magnetometer diletakkan diam sebagai **base station**, atau pengukuran kembali ke titik ikat secara berkala (metode looping). Koreksinya dipelajari di pertemuan 5 dan dipraktikkan pada data mentah Gunung Lamongan di pertemuan 9.

**Contoh penerapan:**

| Tema | Kontras yang dicari |
| --- | --- |
| Gunung api dan maar | Lava dan intrusi bermagnet kuat; zona panas atau teralterasi yang kehilangan kemagnetan |
| Mineral | Bijih besi (magnetit), endapan skarn, sistem porfiri |
| Struktur geologi | Sesar dan batas batuan sebagai kelurusan anomali |
| Arkeologi | Tungku, bata bakar, dan fondasi yang termagnetisasi |
| Lingkungan dan teknik | Pipa, drum, atau benda logam terpendam |

### 5. Bentuk anomali: dipolar, bukan monopolar

Perbedaan paling mencolok antara kedua metode terlihat pada bentuk anomalinya. Sumber gravitasi adalah massa (monopol), sehingga anomalinya selalu satu puncak simetris di atas benda. Sumber magnetik adalah dipol yang arahnya mengikuti medan bumi, sehingga anomalinya berupa pasangan tinggi dan rendah yang bentuknya bergantung pada inklinasi. Anomali medan total sebuah bola termagnetisasi induksi dapat ditulis sebagai proyeksi medan dipolnya ke arah medan bumi:

$$
\Delta T \approx \hat{\mathbf{t}}\cdot\mathbf{B}_a, \qquad \mathbf{B}_a = \frac{\mu_0}{4\pi}\,\frac{3(\mathbf{m}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{m}}{r^{3}}, \qquad \mathbf{m} = \mathbf{M}\,V_b \tag{2.6}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| ΔT | anomali medan total | nT |
| t̂ | vektor satuan arah medan bumi (bergantung inklinasi I) | – |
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
    m = chi_b * (45000 * NT) / MU0 * Vb * t              # Pers. (2.4), magnetisasi induksi
    rx, rz = x, -z0 * np.ones_like(x)                    # dari pusat benda ke titik ukur
    rr = np.sqrt(rx**2 + rz**2)
    mr = (m[0]*rx + m[1]*rz) / rr
    Bx = 1e-7 * (3*mr*rx/rr - m[0]) / rr**3              # Pers. (2.6)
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

### 6. Perbandingan gravitasi dan magnetik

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

Baris ketiga tabel dapat diperlihatkan langsung: sel berikut membandingkan puncak anomali sebuah sumber kecil (bola) bila kedalamannya digandakan. Anomali gravitasi turun sebanding 1/z², sedangkan anomali magnetik turun sebanding 1/z³.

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

Kedua metode saling melengkapi: gravitasi memberi gambaran struktur yang lebih dalam dan luas, magnetik memberi detail sumber dangkal. Karena itu proyek kelompok memakai keduanya.

## Soal latihan (teori)

Soal berikut dikerjakan dengan kertas dan pena, tanpa komputer. Setelah selesai, cocokkan jawaban dengan sel Python pada bagian yang disebutkan.

1. Nyatakan medan 0,45 gauss dalam nT. Mengapa anomali magnetik dinyatakan dalam nT? *(Cocokkan: persamaan 2.1)*
2. Dengan model dipol, tunjukkan bahwa kuat medan di kutub dua kali kuat medan di ekuator dan inklinasi di kutub ±90°. *(Cocokkan: sel persamaan 2.2–2.3)*
3. Hitung magnetisasi induksi basal dengan χ = 0,07 dalam medan 45.000 nT. *(Cocokkan: sel persamaan 2.4)*
4. Berapa frekuensi presesi proton PPM di tempat dengan F = 40.000 nT? *(Cocokkan: sel persamaan 2.5)*
5. Mengapa anomali magnetik sebuah bola di Indonesia berupa pasangan tinggi–rendah, sedangkan anomali gravitasinya satu puncak? *(Cocokkan: sel persamaan 2.6)*
6. Jika kedalaman sumber digandakan, berapa bagian anomali gravitasi dan anomali magnetik yang tersisa? *(Cocokkan: bagian 6)*

## Skenario kegiatan (2 × 50 menit)

| Waktu | Kegiatan dosen | Kegiatan mahasiswa |
| --- | --- | --- |
| 0–10 menit | Pemantik: kompas di meja diletakkan di dekat lemari besi, lalu menampilkan peta anomali magnetik suatu gunung api | Menebak penyebab perubahan arah jarum dan pola peta |
| 10–35 menit | Materi 1–2: medan bumi, satuan nT, model dipol, suseptibilitas dan magnetisasi | Menjalankan sel bagian 1–2 di Colab |
| 35–55 menit | Demonstrasi PPM Geotron G5: cara memasang sensor, membaca medan total jauh dari logam dan di dekat lemari besi | Mencatat bacaan, menghitung selisihnya |
| 55–75 menit | Materi 3–5: jenis magnetometer, survei darat dan udara, variasi harian, bentuk anomali dipolar | Mengubah inklinasi di sel bagian 5 dan mengamati pergeseran anomali |
| 75–92 menit | Memandu diskusi tabel perbandingan | Kelompok mengisi tabel perbandingan gravitasi–magnetik (formatif) |
| 92–100 menit | Penutup dan penugasan | Menulis satu kelebihan magnetik untuk proyek kelompok |

## Tugas

Tugas terstruktur, dikumpulkan sebelum pertemuan 3:

- [ ] **Individu, artikel magnetik:** cari satu artikel penelitian magnetik di Indonesia, lalu rangkum tujuan, data, dan hasilnya dalam satu halaman.
- [ ] **Kelompok:** lengkapi tabel perbandingan kedua metode dengan satu contoh artikel untuk setiap baris kelebihan dan keterbatasan.
- [ ] **Individu, soal latihan teori:** kerjakan soal 2, 3, dan 5 dengan tulisan tangan, lalu cocokkan dengan sel Python modul ini.

Belajar mandiri: Hinze dkk. (2013) bab pengantar metode magnetik; Telford dkk. (1990) bab magnetik.

## Sumber

- Blakely, R. J. (1995). *Potential Theory in Gravity and Magnetic Applications*. Cambridge University Press.
- Hinze, W. J., von Frese, R. R. B., & Saad, A. H. (2013). *Gravity and Magnetic Exploration*. Cambridge University Press.
- Telford, W. M., Geldart, L. P., & Sheriff, R. E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
