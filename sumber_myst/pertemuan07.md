---
jupytext:
  text_representation:
    format_name: myst
kernelspec:
  name: python3
  display_name: Python 3
---

# Modul Pertemuan 7: Relasi Poisson, Ketidakunikan, dan Bedah Artikel

Pengetahuan baru pertemuan ini ada dua. Pertama, **relasi Poisson** menghubungkan anomali gravitasi dan anomali magnetik dari sumber yang sama, sehingga kedua data dapat saling menguji. Kedua, **ketidakunikan**: satu anomali dapat dijelaskan oleh banyak model berbeda, sehingga interpretasi selalu membutuhkan informasi densitas, magnetisasi, dan geologi. Mahasiswa membuktikan keduanya dengan Python, lalu melihat cara peneliti menanganinya dengan membedah satu artikel gabungan gravitasi–magnetik dan skripsi sumber data proyek.

## Identitas modul

| Butir | Isi |
| --- | --- |
| Pertemuan | 7 dari 16, penutup blok teori sebelum UTS proyek |
| CPMK dan CPL | CPMK 1 (CPL 2) dan CPMK 4 (CPL 6) |
| Sub-CPMK | Sub-CPMK 3 dan Sub-CPMK 4: merumuskan masalah penelitian, menyusun tinjauan pustaka, dan menilai kecukupan data |
| Pengetahuan baru | Relasi Poisson dan pseudo-gravitasi, ketidakunikan, massa berlebih (teorema Gauss), anatomi artikel IMRaD |
| Indikator | (1) Menjelaskan relasi Poisson dan pseudo-gravitasi; (2) menunjukkan dua model berbeda yang menghasilkan anomali sama; (3) menghitung massa berlebih dari peta anomali; (4) membedah artikel gabungan gravitasi–magnetik; (5) menilai kecukupan dataset proyek terhadap rumusan masalah |
| Bahan | Notebook 03, modul ini, satu artikel gabungan gravitasi–magnetik per kelompok, skripsi sumber data proyek |
| Asesmen | Formatif: lembar bedah artikel dan konsultasi kemajuan proyek per kelompok |

## Materi


Seperti pertemuan sebelumnya, setiap persamaan langsung diikuti sel Python yang memperlihatkannya. Pertemuan ini hanya memakai pustaka yang sudah tersedia di Colab.

```{code-cell} ipython3
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from IPython.display import display, Math

G = 6.674e-11      # konstanta gravitasi (m^3 kg^-1 s^-2)
MGAL = 1e-5        # 1 mGal dalam m/s^2

def tampil(teks, ekspr):
    display(Math(teks + sp.latex(ekspr)))

x, y, z = sp.symbols("x y z", real=True)
Gs = sp.symbols("G", positive=True)
r = sp.sqrt(x**2 + y**2 + z**2)

def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in (x, y, z)])

def laplace(f):
    return sum(sp.diff(f, v, 2) for v in (x, y, z))

def gz_bola(x, y, z0, M):                     # Pers. (3.10) dalam bentuk peta, m/s^2
    return G * M * z0 / (x**2 + y**2 + z0**2)**1.5
```

### 1. Potensial magnet dan relasi Poisson

Di luar sumber, medan magnet anomali juga konservatif dan dapat ditulis sebagai gradien potensial skalar magnet *V*, yang juga memenuhi persamaan Laplace seperti potensial gravitasi di pertemuan 3:

$$
\mathbf{B} = -\,\nabla V \tag{7.1}
$$

$$
\nabla^{2} V = 0 \tag{7.2}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| **B** | induksi magnet anomali | T (praktik: nT) |
| V | potensial skalar magnet | T·m |

Sel berikut memakai potensial dipol, V = k_m **m**·**r**/r³ dengan k_m = μ₀/4π = 10⁻⁷ T·m/A, untuk memeriksa persamaan (7.2) secara simbolik, lalu menggambar garis medan **B** = −∇V dari persamaan (7.1) untuk dipol vertikal dan dipol dengan inklinasi −30° seperti di Indonesia.

```{code-cell} ipython3
k_m, mx, mz = sp.symbols("k_m m_x m_z", real=True)   # k_m = μ0/4π = 1e-7 T·m/A
V_dipol = k_m * (mx * x + mz * z) / r**3
tampil(r"V = ", V_dipol)
tampil(r"\nabla^2 V = ", sp.simplify(laplace(V_dipol)))

def B_dipol(X, Z, inkl_deg):
    I = np.deg2rad(inkl_deg)
    m_vec = np.array([np.cos(I), -np.sin(I)])        # arah momen dipol di bidang x-z (z ke atas)
    rr2 = X**2 + Z**2
    mr = m_vec[0]*X + m_vec[1]*Z
    Bx = (3*mr*X/rr2 - m_vec[0]) / rr2**1.5            # B ∝ [3(m·r̂)r̂ − m]/r³
    Bz = (3*mr*Z/rr2 - m_vec[1]) / rr2**1.5
    return Bx, Bz

g1 = np.linspace(-2, 2, 200)
X, Z = np.meshgrid(g1, g1)
fig, axs = plt.subplots(1, 2, figsize=(10, 4.6))
for ax, inkl, judul in [(axs[0], 90, "dipol vertikal (kutub)"), (axs[1], -30, "inklinasi −30° (Indonesia)")]:
    Bx, Bz = B_dipol(X, Z, inkl)
    ax.streamplot(X, Z, Bx, Bz, density=1.3, color="#1f4e79", linewidth=0.8, arrowsize=0.8)
    ax.plot(0, 0, "ko"); ax.set_aspect("equal"); ax.set_title(judul)
    ax.set_xlabel("x (satuan panjang)"); ax.set_ylabel("z")
fig.suptitle("Pers. (7.1): garis medan B = −∇V dari dipol")
plt.tight_layout(); plt.show()
```

Bila sebuah benda mempunyai densitas ρ dan magnetisasi **M** yang seragam, potensial magnetnya dapat dihitung langsung dari medan gravitasinya. Inilah **relasi Poisson** (Blakely, 1995), yang dengan konvensi tanda buku ini (g = −∇U) ditulis

$$
V = -\,\frac{\mu_0}{4\pi}\,\frac{1}{G\,\rho}\;\mathbf{M}\cdot\mathbf{g} \tag{7.3}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| V | potensial skalar magnet benda | T·m |
| μ₀/4π | k\_m = 10⁻⁷ | T·m/A |
| G | konstanta gravitasi, 6,674 × 10⁻¹¹ | m³ kg⁻¹ s⁻² |
| ρ | densitas (atau kontras densitas) benda, seragam | kg/m³ |
| **M** | magnetisasi benda, seragam | A/m |
| **g** | medan gravitasi benda di titik ukur | m/s² |

Sel berikut memeriksa persamaan (7.3) secara simbolik untuk bola: medan gravitasi bola dihitung dari potensialnya, dimasukkan ke persamaan (7.3), lalu dibandingkan dengan potensial dipol yang momennya **m** = **M** V\_b.

```{code-cell} ipython3
rho_s, Vb_s = sp.symbols("rho V_b", positive=True)
Mx_s, Mz_s = sp.symbols("M_x M_z", real=True)
U_bola = -Gs * rho_s * Vb_s / r                          # potensial gravitasi bola di luar (pertemuan 3)
g_bola = -grad(U_bola)                                    # g = −∇U
V_poisson = -(k_m / (Gs * rho_s)) * (Mx_s * g_bola[0] + Mz_s * g_bola[2])   # Pers. (7.3)
V_dipol_bola = k_m * Vb_s * (Mx_s * x + Mz_s * z) / r**3
tampil(r"V_{\text{Poisson}} = ", sp.simplify(V_poisson))
tampil(r"V_{\text{Poisson}} - V_{\text{dipol}} = ", sp.simplify(V_poisson - V_dipol_bola))
```

Selisihnya nol, jadi potensial magnet bola memang dapat diperoleh dari medan gravitasinya. Penerapan terpentingnya adalah **pseudo-gravitasi**: peta anomali magnetik diubah menjadi peta "gravitasi semu" yang seolah-olah ditimbulkan oleh benda yang sama. Bila peta pseudo-gravitasi mirip dengan peta gravitasi sebenarnya, kemungkinan besar kedua anomali berasal dari sumber yang sama; bila berbeda, sumbernya berbeda atau benda itu mempunyai remanen kuat. Transformasi ini dikerjakan di studio pertemuan 12.

Perbedaannya tetap penting: sumber magnetik adalah dipol yang arahnya bergantung pada inklinasi, sehingga anomali magnetik di Indonesia (inklinasi sekitar −30°) tidak simetris, seperti terlihat pada gambar kanan di atas dan dibahas di pertemuan 6.

### 2. Densitas batuan

Densitas batuan ditentukan oleh densitas mineral penyusun (matriks), porositas ϕ, dan fluida pengisi pori dengan derajat kejenuhan S:

$$
\rho_{b} = (1-\phi)\,\rho_{m} + \phi\, S\,\rho_{f} \tag{7.4}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| ρ\_b | Densitas bulk batuan | kg/m³ |
| ρ\_m | Densitas matriks (mineral penyusun), mis. 2.700 untuk andesit | kg/m³ |
| ρ\_f | Densitas fluida pengisi pori, air ≈ 1.000 | kg/m³ |
| ϕ | Porositas, fraksi volume pori (0 sampai 1) | tak berdimensi |
| S | Derajat kejenuhan pori oleh fluida (0 = kering, 1 = jenuh) | tak berdimensi |

Massa udara di pori diabaikan karena densitasnya sekitar 1,2 kg/m³.

Akibatnya, batuan yang sama bisa berbeda densitas. Andesit masif sekitar 2.700 kg/m³, sedangkan breksi atau tuf andesitik yang berpori 30% dan kering hanya sekitar 1.900 kg/m³. Di daerah gunung api seperti Manglayang, kontras densitas antara lava masif dan endapan piroklastik sering lebih penting daripada jenis batuannya.

Sel berikut menghitung persamaan (7.4) untuk matriks andesit (2.700 kg/m³) pada berbagai porositas dan kejenuhan, termasuk dua contoh di paragraf di atas.

```{code-cell} ipython3
def rho_bulk(phi, rho_m=2700.0, S=0.0, rho_f=1000.0):     # Pers. (7.4)
    return (1 - phi) * rho_m + phi * S * rho_f

print(f"Andesit masif (ϕ = 0,02, jenuh)        : {rho_bulk(0.02, S=1):.0f} kg/m³")
print(f"Breksi/tuf andesitik (ϕ = 0,30, kering) : {rho_bulk(0.30, S=0):.0f} kg/m³")
print(f"Breksi/tuf andesitik (ϕ = 0,30, jenuh)  : {rho_bulk(0.30, S=1):.0f} kg/m³")

phi = np.linspace(0, 0.5, 101)
fig, ax = plt.subplots(figsize=(6.5, 3.8))
for S_ in [0.0, 0.5, 1.0]:
    ax.plot(phi * 100, rho_bulk(phi, S=S_), label=f"S = {S_:.1f}")
ax.axhline(2670, color="gray", ls=":", label="densitas baku Bouguer 2.670")
ax.set_xlabel("porositas ϕ (%)"); ax.set_ylabel("ρ_b (kg/m³)")
ax.set_title("Pers. (7.4): porositas menurunkan densitas, air menaikkannya kembali")
ax.grid(alpha=0.3); ax.legend(fontsize=8); plt.show()
```

Sumber nilai densitas untuk artikel, dari yang paling kuat: (1) pengukuran sampel daerah studi, (2) analisis data gravitasi itu sendiri (Nettleton atau Parasnis, pertemuan 10), (3) nilai dari artikel lain di daerah atau litologi serupa, (4) tabel buku teks. Artikel harus menyebut sumber yang dipakai.

### 3. Ketidakunikan

Karena potensial di luar sumber memenuhi persamaan Laplace (pertemuan 3), banyak distribusi massa menghasilkan medan luar yang sama. Notebook 03 menunjukkan dua jenis:

| Jenis | Contoh di Notebook 03 | Cara mempersempit |
| --- | --- | --- |
| Ukuran vs densitas | Tiga bola dengan R dan Δρ berbeda tetapi massa sama memberi anomali identik | Densitas dari sampel atau literatur |
| Bentuk vs kedalaman | Lapisan dangkal 300–500 m dengan Δρ 0–140 kg/m³ meniru bola berpusat 1.000 m (RMS 0,005 mGal) | Data bor, geologi permukaan, metode lain (magnetik, seismik) |

Kedua model jenis kedua sama-sama masuk akal secara geologi. Inilah alasan artikel proyek memadukan gravitasi dan magnetik, dan bagian Pembahasan wajib menyebut model alternatif.

Jenis pertama dapat dibuktikan langsung dari persamaan (3.10): g\_z bola hanya bergantung pada M = 4/3 πR³Δρ dan z₀, sehingga R dan Δρ tidak dapat dipisahkan. Sel berikut memperlihatkannya secara simbolik, lalu menggambar tiga bola bermassa sama.

```{code-cell} ipython3
x, z0, R = sp.symbols("x z_0 R", positive=True)
drho = sp.Symbol(r"\Delta\rho", positive=True)
Gs = sp.symbols("G", positive=True)
gz_R_drho = Gs * sp.Rational(4, 3) * sp.pi * R**3 * drho * z0 / (x**2 + z0**2)**sp.Rational(3, 2)
tampil(r"\frac{\partial g_z}{\partial R}\Big/\frac{\partial g_z}{\partial \Delta\rho} = ",
       sp.simplify(sp.diff(gz_R_drho, R) / sp.diff(gz_R_drho, drho)))
print("Rasio ini tidak bergantung pada x: perubahan R selalu bisa diimbangi perubahan Δρ di semua titik.")

M_tetap, z0_ = 4/3 * np.pi * 300.0**3 * 400.0, 1000.0
xp = np.linspace(-4000, 4000, 401)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.8))
for R_, gaya, warna in [(200.0, "-", "C0"), (300.0, "--", "C1"), (450.0, ":", "C2")]:
    drho_ = M_tetap / (4/3 * np.pi * R_**3)
    a1.plot(xp, gz_bola(xp, 0, z0_, M_tetap) / MGAL, gaya, color=warna, lw=2, label=f"R = {R_:.0f} m, Δρ = {drho_:.0f} kg/m³")
    a2.add_patch(plt.Circle((0, -z0_), R_, fill=False, ls=gaya, color=warna, lw=2))
a1.set_xlabel("x (m)"); a1.set_ylabel("g_z (mGal)"); a1.legend(fontsize=8); a1.grid(alpha=0.3)
a1.set_title("Tiga model, satu anomali")
a2.set_xlim(-1000, 1000); a2.set_ylim(-1600, 0); a2.set_aspect("equal")
a2.set_xlabel("x (m)"); a2.set_ylabel("z (m)"); a2.set_title("Penampang ketiga bola")
plt.tight_layout(); plt.show()
```

### 4. Yang unik: massa berlebih

Teorema Gauss memberi massa total berlebih tanpa perlu mengetahui bentuk sumber:

$$
M_{e} = \frac{1}{2\pi G}\iint_{-\infty}^{\infty} \Delta g_z(x,y)\; dx\, dy \tag{7.5}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| M\_e | Massa berlebih (excess mass) total sumber anomali | kg |
| G | Konstanta gravitasi, 6,674 × 10⁻¹¹ | m³ kg⁻¹ s⁻² |
| Δg\_z(x,y) | Anomali (gangguan) gravitasi vertikal residual di titik (x, y) | m/s² (mGal × 10⁻⁵) |
| x, y | Koordinat horizontal titik pengamatan | m |
| dx dy | Elemen luas peta | m² |

Anomali dalam mGal harus dikalikan 10⁻⁵ sebelum dimasukkan ke Pers. (7.5) agar hasilnya dalam kg.

Sel pertama di bawah menghitung integral (7.5) secara simbolik untuk anomali bola dalam koordinat polar: hasilnya tepat M, berapa pun kedalamannya. Sel kedua menghitung integral yang sama secara numerik pada peta berukuran terbatas, sehingga terlihat berapa bagian massa yang tertangkap.

Syaratnya, peta mencakup anomali sampai mendekati nol. Di Notebook 03, peta ±4 km hanya menangkap 78% massa sebenarnya, sedangkan peta ±40 km menangkap 98%. Pelajaran untuk desain penelitian: daerah data harus jauh lebih lebar daripada target.

```{code-cell} ipython3
r, L = sp.symbols("r L", positive=True)
M = sp.symbols("M", positive=True)
integrand = Gs * M * z0 / (r**2 + z0**2)**sp.Rational(3, 2) * 2 * sp.pi * r     # cincin selebar dr
Me_L = sp.simplify(sp.integrate(integrand, (r, 0, L)) / (2 * sp.pi * Gs))
tampil(r"M_e(\text{peta berjari-jari } L) = ", Me_L)
tampil(r"\lim_{L\to\infty} M_e = ", sp.limit(Me_L, L, sp.oo))
```

```{code-cell} ipython3
M_bola = 4/3 * np.pi * 300.0**3 * 400.0      # bola R = 300 m, Δρ = 400 kg/m³, pusat 1.000 m
fraksi, lebar = [], [2, 4, 8, 16, 40, 80]
for setengah_km in lebar:
    sisi = setengah_km * 1000.0
    n = 801
    s = np.linspace(-sisi, sisi, n)
    X, Y = np.meshgrid(s, s)
    dA = (s[1] - s[0])**2
    Me = np.sum(gz_bola(X, Y, 1000.0, M_bola)) * dA / (2 * np.pi * G)   # Pers. (7.5)
    fraksi.append(100 * Me / M_bola)
    print(f"peta ±{setengah_km:>3} km: M_e = {Me:.3e} kg = {100*Me/M_bola:5.1f} % massa sebenarnya")

fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.semilogx(lebar, fraksi, "o-")
ax.set_xticks(lebar); ax.set_xticklabels([str(v) for v in lebar]); ax.minorticks_off()
ax.axhline(100, color="gray", ls=":")
ax.set_xlabel("setengah lebar peta (km), sumber pada kedalaman 1 km")
ax.set_ylabel("massa tertangkap (%)")
ax.set_title("Pers. (7.5): peta harus jauh lebih lebar daripada kedalaman sumber")
ax.grid(alpha=0.3, which="both"); plt.show()
```

### 5. Anatomi artikel dan pencarian pustaka

Artikel geofisika umumnya mengikuti IMRaD. Saat membedah artikel, cari empat hal: **pertanyaan** (celah apa yang diisi), **data** (sumber, resolusi, cakupan), **metode** (langkah dan parameter, termasuk densitas), dan **keterbatasan** (apa yang tidak dapat dijawab). Sumber pencarian pustaka: Google Scholar, Garuda (garuda.kemdiktisaintek.go.id), SINTA untuk mengecek akreditasi jurnal, dan arsip Jurnal ISTEK untuk gaya selingkung.

## Soal latihan (teori)

Soal berikut dikerjakan dengan kertas dan pena, tanpa komputer. Setelah selesai, cocokkan jawaban dengan sel Python pada bagian yang disebutkan.

1. Tuliskan relasi Poisson dan sebutkan dua syaratnya. Mengapa relasi ini tidak berlaku bila benda mempunyai remanen yang arahnya berubah-ubah? *(Cocokkan: sel persamaan 7.3)*
2. Jelaskan dengan kalimat sendiri arti pseudo-gravitasi dan bagaimana peta ini dipakai untuk menguji apakah anomali gravitasi dan magnetik berasal dari sumber yang sama. *(Cocokkan: bagian 1)*
3. Andesit dengan densitas matriks 2.700 kg/m³ mempunyai porositas 25%. Hitung densitas bulk-nya ketika kering dan ketika jenuh air. Mengapa hasilnya penting untuk memilih densitas Bouguer? *(Cocokkan: sel persamaan 7.4)*
4. Jelaskan dengan persamaan (3.10) mengapa jari-jari dan kontras densitas bola tidak dapat ditentukan sendiri-sendiri dari satu profil gravitasi. *(Cocokkan: sel tiga bola bermassa sama)*
5. Sebutkan dua cara mempersempit ketidakunikan bentuk dan kedalaman, lalu jelaskan peran data magnetik dalam proyek kelompok. *(Cocokkan: tabel ketidakunikan)*
6. Tunjukkan dengan integral dalam koordinat polar bahwa persamaan (7.5) memberi tepat M untuk anomali bola. *(Cocokkan: sel SymPy massa berlebih)*
7. Sebuah target diperkirakan berpusat pada kedalaman 2 km. Kira-kira seberapa lebar daerah survei yang diperlukan agar massa berlebihnya tertaksir lebih dari 90%? *(Cocokkan: grafik massa tertangkap)*

## Skenario kegiatan (2 × 50 menit, case method)

| Waktu | Kegiatan |
| --- | --- |
| 0–5 menit | Pemantik: dua penampang model berbeda ditampilkan berdampingan dengan satu kurva anomali yang sama. "Mana yang benar?" |
| 5–30 menit | Kuliah singkat: relasi Poisson dan pseudo-gravitasi, ketidakunikan, massa berlebih (bagian 1, 3, dan 4) |
| 30–70 menit | Case method: kelompok membedah satu artikel gabungan gravitasi–magnetik dan skripsi sumber data proyek [P8] dengan lembar di bawah |
| 70–100 menit | Konsultasi kemajuan proyek per kelompok (15 menit per kelompok): rumusan masalah, kecukupan dataset, rencana laporan kemajuan |

Notebook 03 bagian 1–3 dikerjakan mandiri sebelum kelas sebagai bahan diskusi ketidakunikan.

## Lembar bedah artikel (per kelompok)

| Butir | Isi dari artikel | Catatan kelompok |
| --- | --- | --- |
| Judul, penulis, jurnal, tahun |  |  |
| Pertanyaan atau celah penelitian |  |  |
| Data: sumber, resolusi, cakupan |  |  |
| Langkah reduksi dan nilai densitas (dan sumbernya) |  |  |
| Bagaimana data gravitasi dan magnetik dipadukan |  |  |
| Metode interpretasi |  |  |
| Bagaimana penulis menangani ketidakunikan |  |  |
| Keterbatasan yang disebut penulis |  |  |
| Satu hal yang dapat kelompok tiru untuk proyek |  |  |

## Tugas

- [ ] **Kelompok:** lembar bedah artikel terisi dan diunggah ke Drive kelompok.
- [ ] **Kelompok:** menyusun laporan kemajuan (maksimal 4 halaman) dan salindia untuk UTS proyek di pertemuan 8, dengan matriks pustaka minimal 8 rujukan (geologi Manglayang, gravitasi dan magnetik daerah serupa, metode) sebagai bahan Pendahuluan.
- [ ] **Individu:** setiap anggota menyiapkan bagian presentasinya, lalu menjawab Pertanyaan 1 dan 2 di Notebook 03.

## Rujukan

- Hinze, W. J., von Frese, R. R. B., & Saad, A. H. (2013). *Gravity and Magnetic Exploration*. Cambridge University Press.
- Blakely, R. J. (1995). *Potential Theory in Gravity and Magnetic Applications*. Cambridge University Press.
- Telford, W. M., Geldart, L. P., & Sheriff, R. E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.

