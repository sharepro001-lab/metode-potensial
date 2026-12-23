---
jupytext:
  text_representation:
    format_name: myst
kernelspec:
  name: python3
  display_name: Python 3
---


# Modul Pertemuan 2: Pengenalan Metode Magnetik: Instrumen, Survei, dan Penerapan

Pertemuan 1 sudah memberi dasar teori kedua metode: medan magnet bumi, unsur-unsurnya, kemagnetan batuan, dan anomali medan total. Pertemuan ini melanjutkan ke sisi praktik metode magnetik. Pengetahuan barunya: **cara medan magnet diukur, bagaimana survei dirancang dan dikoreksi terhadap variasi harian, serta di mana metode ini dipakai.** Kelas memuat demonstrasi magnetometer PPM Geotron G5 milik jurusan dan diakhiri dengan tabel perbandingan gravitasi–magnetik per kelompok.

## Identitas modul

| Butir | Isi |
| --- | --- |
| Pertemuan | 2 dari 16, 2 × 50 menit tatap muka + tugas terstruktur dan mandiri |
| CPMK dan CPL | CPMK 1 (CPL 2) dan CPMK 4 (CPL 6), tahap pengenalan |
| Sub-CPMK | Sub-CPMK 2 (pengenalan metode magnetik) dan Sub-CPMK 3 |
| Pengetahuan baru | Cara kerja magnetometer, desain survei, koreksi variasi harian, dan penerapan metode magnetik |
| Indikator | (1) Membedakan magnetometer PPM, Overhauser, fluxgate, dan cesium; (2) menjelaskan cara kerja PPM; (3) menjelaskan prosedur survei darat dan udara serta koreksi base station; (4) memilih spasi pengukuran yang sesuai dengan lebar anomali; (5) memberi contoh penerapan; (6) melengkapi tabel perbandingan gravitasi–magnetik dengan contoh artikel |
| Bentuk pembelajaran | Kuliah interaktif, demonstrasi PPM Geotron G5, diskusi kelompok |
| Asesmen | Formatif: tabel perbandingan gravitasi–magnetik per kelompok (tidak dinilai) |

## Materi

Setiap persamaan langsung diikuti sel Python yang memperlihatkannya. Semua pustaka yang dipakai sudah tersedia di Google Colab.

```{code-cell} ipython3
import numpy as np
import matplotlib.pyplot as plt

MU0 = 4e-7 * np.pi     # permeabilitas vakum (T·m/A)
NT = 1e-9              # 1 nT dalam tesla

def dT_bola(x, inkl_deg, R_b=100.0, z0=200.0, chi_b=0.01, F_nT=45000.0):
    """Anomali medan total bola termagnetisasi induksi (Pers. 1.14 di pertemuan 1), nT."""
    I = np.deg2rad(inkl_deg)
    t = np.array([np.cos(I), np.sin(I)])                   # (utara, bawah)
    m = chi_b * F_nT * NT / MU0 * (4/3 * np.pi * R_b**3) * t
    rx, rz = x, -z0 * np.ones_like(x)
    rr = np.sqrt(rx**2 + rz**2)
    mr = (m[0]*rx + m[1]*rz) / rr
    Bx = 1e-7 * (3*mr*rx/rr - m[0]) / rr**3
    Bz = 1e-7 * (3*mr*rz/rr - m[1]) / rr**3
    return (t[0]*Bx + t[1]*Bz) / NT
```

### 1. Magnetometer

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

Sel berikut menghitung persamaan (2.1) untuk rentang medan bumi. Hasilnya menunjukkan mengapa PPM perlu mengukur frekuensi dengan sangat teliti.

```{code-cell} ipython3
GAMMA_P = 2.6752e8                                   # rad s^-1 T^-1
for F_nT in [25000, 45000, 65000]:
    f = GAMMA_P * F_nT * NT / (2 * np.pi)            # Pers. (2.1)
    print(f"F = {F_nT:>6,} nT -> f = {f:8.1f} Hz")
print(f"perubahan 1 nT = perubahan frekuensi {GAMMA_P * NT / (2*np.pi):.4f} Hz")
```

Frekuensinya sekitar 1–3 kHz, dan perubahan 1 nT hanya menggeser frekuensi sekitar 0,04 Hz. Di kelas, PPM Geotron G5 dipakai untuk mengukur medan total di dua tempat: jauh dari benda logam dan di dekat lemari besi. Selisih bacaan memperlihatkan langsung arti "gangguan medan magnet".

### 2. Survei darat, survei udara, dan koreksi variasi harian

**Survei darat** dilakukan sepanjang lintasan atau grid dengan spasi beberapa meter sampai puluhan meter. Operator melepas benda logam (ponsel, sabuk, kunci), mencatat posisi dengan GNSS, dan menjauhi pagar besi, kabel listrik, serta kendaraan. **Survei udara** memakai magnetometer cesium di pesawat, helikopter, atau drone, dengan lintasan rapat pada ketinggian tetap, sehingga daerah luas dapat dipetakan dengan cepat.

Seperti dibahas di pertemuan 1, medan bumi berubah sepanjang hari sampai puluhan nT. Bila satu magnetometer diletakkan diam sebagai **base station**, perubahan itu dapat dikurangkan dari bacaan magnetometer keliling:

$$
T_{\text{kor}}(t) = T_{\text{obs}}(t) - \left[T_{\text{base}}(t) - T_{\text{base}}(t_0)\right] \tag{2.2}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| T\_kor(t) | medan total terkoreksi variasi harian | nT |
| T\_obs(t) | bacaan magnetometer keliling pada waktu t | nT |
| T\_base(t) | bacaan base station pada waktu yang sama | nT |
| T\_base(t₀) | bacaan base station pada waktu acuan | nT |

Tanpa base station, operator kembali ke titik ikat setiap satu sampai dua jam lalu menginterpolasi perubahannya (metode looping, pertemuan 9). Sel berikut membuat survei sintetis: lintasan 2 km di atas sebuah bola dengan anomali sekitar 30 nT puncak ke lembah, diukur pukul 08.00–14.00 ketika variasi harian berubah sekitar 20 nT. Tanpa koreksi, bentuk anomalinya terdistorsi.

```{code-cell} ipython3
x = np.linspace(-1000, 1000, 121)                           # m, satu bacaan tiap ~17 m
jam = np.linspace(8, 14, x.size)                            # waktu baca tiap titik (jam)
harian = 30 * np.sin(np.pi * (jam - 7) / 10)                # variasi harian sintetis (nT)
rng = np.random.default_rng(1)
anomali = dT_bola(x, -30)
T_obs = 44700 + anomali + harian + rng.normal(0, 0.5, x.size)
T_base = 44700 + harian + rng.normal(0, 0.3, x.size)        # base station mencatat variasi yang sama
T_kor = T_obs - (T_base - T_base[0])                        # Pers. (2.2)

print(f"variasi harian selama survei: {harian.max() - harian.min():.1f} nT")
print(f"anomali benda: puncak ke lembah {anomali.max() - anomali.min():.1f} nT")
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(x, T_obs - 44700, color="0.6", label="bacaan mentah")
ax.plot(x, T_kor - T_kor[0], color="#1f4e79", label="terkoreksi base station")
ax.plot(x, anomali - anomali[0], "k--", lw=1, label="anomali sebenarnya")
ax.set_xlabel("jarak ke utara (m)"); ax.set_ylabel("medan total relatif (nT)")
ax.set_title("Pers. (2.2): koreksi variasi harian dengan base station")
ax.grid(alpha=0.3); ax.legend(fontsize=8); plt.show()
```

### 3. Desain spasi pengukuran

Spasi titik ukur harus cukup rapat agar bentuk anomali sasaran terekam. Aturan praktis yang sering dipakai: spasi tidak lebih dari setengah lebar fitur terkecil yang ingin dilihat, dan lebar anomali sebanding dengan kedalaman sumbernya:

$$
\Delta x \le \frac{w}{2}, \qquad w \sim z_0 \tag{2.3}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| Δx | spasi titik ukur sepanjang lintasan | m |
| w | lebar fitur anomali terkecil (misalnya jarak puncak ke lembah) | m |
| z₀ | kedalaman pusat sumber | m |

Sel berikut mencuplik anomali bola sedalam 200 m (jarak puncak ke lembah sekitar 200 m) dengan spasi 10 m, 50 m, dan 200 m.

```{code-cell} ipython3
x_halus = np.linspace(-1000, 1000, 2001)
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(x_halus, dT_bola(x_halus, -30), color="k", lw=1, label="anomali sebenarnya")
for dx, c in [(10, "C0"), (50, "C1"), (200, "C3")]:
    xs = np.arange(-1000 + dx/3, 1000, dx)                  # titik ukur tidak harus tepat di atas benda
    ds = dT_bola(xs, -30)
    ax.plot(xs, ds, "o-", ms=3, color=c, label=f"spasi {dx} m")
    status = "memenuhi" if dx <= 100 else "tidak memenuhi"
    print(f"spasi {dx:>3} m ({status} Pers. 2.3): puncak ke lembah terekam {ds.max() - ds.min():5.1f} nT")
ax.set_xlabel("jarak ke utara (m)"); ax.set_ylabel("ΔT (nT)")
ax.set_title("Pers. (2.3): spasi terlalu jarang menghilangkan bentuk anomali")
ax.grid(alpha=0.3); ax.legend(fontsize=8); plt.show()
```

Spasi 200 m hanya menangkap sebagian anomali dan bentuk dipolarnya hilang. Pertanyaan yang sama berlaku untuk data proyek: apakah spasi data Kiarapayung dan Melatiwangi cukup rapat untuk sasaran yang dicari? Pertanyaan ini dibahas di laporan kemajuan.

### 4. Penerapan

| Tema | Kontras yang dicari |
| --- | --- |
| Gunung api dan maar | Lava dan intrusi bermagnet kuat; zona panas atau teralterasi yang kehilangan kemagnetan |
| Mineral | Bijih besi (magnetit), endapan skarn, sistem porfiri |
| Struktur geologi | Sesar dan batas batuan sebagai kelurusan anomali |
| Arkeologi | Tungku, bata bakar, dan fondasi yang termagnetisasi |
| Lingkungan dan teknik | Pipa, drum, atau benda logam terpendam |

Tabel perbandingan gravitasi–magnetik dari pertemuan 1 dilengkapi kelompok di akhir kelas: setiap baris kelebihan dan keterbatasan diberi satu contoh artikel nyata.

## Soal latihan (teori)

Soal berikut dikerjakan dengan kertas dan pena, tanpa komputer. Setelah selesai, cocokkan jawaban dengan sel Python pada bagian yang disebutkan.

1. Sebutkan perbedaan PPM dan fluxgate dari segi besaran yang diukur dan pemakaiannya. *(Cocokkan: bagian 1)*
2. Berapa frekuensi presesi proton PPM di tempat dengan F = 40.000 nT? *(Cocokkan: sel persamaan 2.1)*
3. Base station membaca 44.712 nT pukul 08.00 dan 44.731 nT pukul 11.00. Magnetometer keliling membaca 44.760 nT pukul 11.00. Berapa bacaan terkoreksinya? *(Cocokkan: sel persamaan 2.2)*
4. Mengapa variasi harian belasan sampai puluhan nT berbahaya bagi survei yang mencari anomali puluhan nT? *(Cocokkan: grafik koreksi base station)*
5. Sasaran diperkirakan berpusat pada kedalaman 50 m. Berapa spasi pengukuran maksimum yang disarankan? *(Cocokkan: sel persamaan 2.3)*

## Skenario kegiatan (2 × 50 menit)

| Waktu | Kegiatan dosen | Kegiatan mahasiswa |
| --- | --- | --- |
| 0–10 menit | Pemantik: kompas diletakkan di dekat lemari besi, lalu menampilkan peta anomali magnetik suatu gunung api | Menebak penyebab perubahan arah jarum dan pola peta |
| 10–30 menit | Bagian 1: jenis magnetometer dan cara kerja PPM | Menjalankan sel persamaan 2.1 |
| 30–50 menit | Demonstrasi PPM Geotron G5: memasang sensor, membaca medan total jauh dari logam dan di dekat lemari besi, lalu membaca ulang di titik awal | Mencatat bacaan dan waktu, menghitung selisihnya |
| 50–70 menit | Bagian 2–3: survei darat dan udara, koreksi base station, desain spasi | Mengubah spasi dan variasi harian di sel Python |
| 70–90 menit | Bagian 4 dan diskusi tabel perbandingan | Kelompok melengkapi tabel perbandingan dengan contoh artikel (formatif) |
| 90–100 menit | Penutup dan penugasan | Menulis satu kelebihan magnetik untuk proyek kelompok |

## Tugas

Tugas terstruktur, dikumpulkan sebelum pertemuan 3:

- [ ] **Individu, artikel magnetik:** cari satu artikel penelitian magnetik di Indonesia, lalu catat alat, spasi pengukuran, dan cara koreksi variasi hariannya.
- [ ] **Kelompok:** tabel perbandingan kedua metode dengan satu contoh artikel untuk setiap baris kelebihan dan keterbatasan.
- [ ] **Individu, soal latihan teori:** kerjakan soal 2, 3, dan 5 dengan tulisan tangan, lalu cocokkan dengan sel Python modul ini.

Belajar mandiri: Hinze dkk. (2013) bab tentang instrumen dan akuisisi data magnetik; Telford dkk. (1990) bab magnetik bagian peralatan dan survei lapangan.

## Sumber

- Hinze, W. J., von Frese, R. R. B., & Saad, A. H. (2013). *Gravity and Magnetic Exploration*. Cambridge University Press.
- Telford, W. M., Geldart, L. P., & Sheriff, R. E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
- Blakely, R. J. (1995). *Potential Theory in Gravity and Magnetic Applications*. Cambridge University Press.
