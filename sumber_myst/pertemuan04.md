---
jupytext:
  text_representation:
    format_name: myst
kernelspec:
  name: python3
  display_name: Python 3
---

# Modul Pertemuan 4: Gravitasi Normal dan Reduksi Data Gravitasi

Pengetahuan baru pertemuan ini: nilai gravitasi yang terukur sebagian besar berasal dari bentuk bumi, ketinggian, dan topografi, sehingga anomali geologi baru terlihat setelah gravitasi normal dikurangkan dan efek topografi dikoreksi. Mahasiswa membuktikannya sendiri pada data sintetis gunung api di Notebook 02.

## Identitas modul

| Butir | Isi |
| --- | --- |
| Pertemuan | 4 dari 16, 2 × 50 menit tatap muka + tugas terstruktur dan mandiri |
| CPMK dan CPL | CPMK 1 (CPL 2) dan pengantar CPMK 2 (CPL 5) |
| Sub-CPMK | Sub-CPMK 1 dan Sub-CPMK 6 (bagian gravitasi): mereduksi data gravitasi menjadi anomali atau gangguan Bouguer |
| Pengetahuan baru | Geoid dan elipsoid, gravitasi normal, perbedaan anomali dan gangguan gravitasi, koreksi udara bebas, Bouguer, dan medan, model gravitasi global |
| Indikator | (1) Menghitung gravitasi normal pada lintang dan tinggi tertentu; (2) membedakan anomali dan gangguan gravitasi; (3) menerapkan koreksi udara bebas, Bouguer, dan medan pada profil; (4) menjelaskan efek pilihan densitas Bouguer yang salah |
| Bahan | Notebook 02, modul ini, Hinze dkk. (2013) bab 6, Li & Götze (2001) |
| Asesmen | Latihan 2 (2,5%, bagian dari 10% latihan komputasi) |

## Materi

Seperti pertemuan 3, setiap persamaan langsung diikuti sel Python yang memperlihatkannya. Sel pertama memasang Boule dan Harmonica bila dijalankan di Colab.

```{code-cell} ipython3
import sys, subprocess
if "google.colab" in sys.modules:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "boule", "harmonica"], check=True)

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import boule as bl
import harmonica as hm
from IPython.display import display, Math

G = 6.674e-11      # konstanta gravitasi (m^3 kg^-1 s^-2)
SI2MGAL = 1e5      # m/s^2 -> mGal

def tampil(teks, ekspr):
    display(Math(teks + sp.latex(ekspr)))

def gamma_boule(lintang, tinggi):
    """Gravitasi normal WGS84 di lintang (derajat) dan tinggi elipsoid (m), dalam mGal."""
    lintang, tinggi = np.broadcast_arrays(np.asarray(lintang, float), np.asarray(tinggi, float))
    return bl.WGS84.normal_gravity((np.zeros_like(lintang), lintang, tinggi))
```

### 1. Geoid, elipsoid, dan gravitasi normal

Bumi berotasi dan pepat, sehingga gravitasi di kutub sekitar 5.200 mGal lebih besar daripada di ekuator. **Elipsoid acuan** (WGS84) adalah bentuk matematis yang mendekati bumi; **geoid** adalah bidang ekuipotensial yang berimpit dengan muka laut rata-rata. Tinggi dari GPS adalah tinggi di atas elipsoid, sedangkan tinggi dari peta (DEM) umumnya di atas geoid. Di Jawa, selisih keduanya (undulasi geoid) sekitar 20–30 m.

**Gravitasi normal** adalah gravitasi elipsoid berotasi yang massanya homogen. Rumus Somigliana memberi nilainya di permukaan elipsoid:

$$
\gamma_0(\varphi) = \gamma_e\,\frac{1 + k\,\sin^{2}\varphi}{\sqrt{1 - e^{2}\sin^{2}\varphi}} \tag{4.1}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| γ₀(φ) | Gravitasi normal di permukaan elipsoid pada lintang φ | mGal (1 mGal = 10⁻⁵ m/s²) |
| γₑ | Gravitasi normal di ekuator, WGS84: 978.032,53 | mGal |
| φ | Lintang geodetik titik ukur (negatif di belahan selatan) | derajat (°) |
| k | Konstanta Somigliana, WGS84: 0,001931852652 | tak berdimensi |
| e² | Kuadrat eksentrisitas pertama elipsoid, WGS84: 0,00669437999 | tak berdimensi |

Notebook 02 memberi 978.032,5 mGal di ekuator, 978.107 mGal di Bandung, dan 983.218,5 mGal di kutub. Boule menghitung gravitasi normal langsung di ketinggian titik ukur, sehingga koreksi udara bebas sudah tercakup.

Sel berikut menulis persamaan (4.1) apa adanya, membandingkannya dengan Boule, lalu menggambar γ₀ terhadap lintang.

```{code-cell} ipython3
gamma_e, k_s, e2 = 978032.53359, 0.001931852652, 0.00669437999   # WGS84

def somigliana(lintang_deg):                    # Pers. (4.1), mGal
    s2 = np.sin(np.deg2rad(lintang_deg))**2
    return gamma_e * (1 + k_s * s2) / np.sqrt(1 - e2 * s2)

for nama, lt in [("ekuator", 0.0), ("Bandung", -6.9), ("kutub", 90.0)]:
    print(f"{nama:>8} ({lt:+5.1f}°): Pers. (4.1) = {somigliana(lt):11.2f} mGal | Boule = {gamma_boule(lt, 0):11.2f} mGal")

lt = np.linspace(-90, 90, 361)
fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.plot(lt, somigliana(lt))
ax.plot(-6.9, somigliana(-6.9), "o", label="Bandung")
ax.set_xlabel("lintang φ (°)"); ax.set_ylabel("γ₀ (mGal)")
ax.set_title("Pers. (4.1): gravitasi normal naik ≈ 5.200 mGal dari ekuator ke kutub")
ax.grid(alpha=0.3); ax.legend(); plt.show()
```

### 2. Anomali gravitasi dan gangguan gravitasi

| Besaran | Definisi | Kapan dipakai |
| --- | --- | --- |
| Gangguan gravitasi | g terukur − gravitasi normal di titik ukur yang sama | Eksplorasi modern, data GPS, produk ICGEM (XGM2019e) |
| Anomali gravitasi | g terukur di geoid − gravitasi normal di elipsoid | Geodesi dan data lama berbasis tinggi ortometrik |

Dalam bentuk persamaan, kedua besaran itu ditulis:

$$
\delta g(P) = g(P) - \gamma(P) \tag{4.2}
$$

$$
\Delta g = g(P_0) - \gamma(Q_0) \tag{4.3}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| δg(P) | Gangguan gravitasi di titik ukur P | mGal |
| Δg | Anomali gravitasi | mGal |
| g(P) | Gravitasi terukur di titik ukur P | mGal |
| γ(P) | Gravitasi normal di titik P yang sama (pada tinggi elipsoid h) | mGal |
| P₀ | Titik pada geoid di bawah titik ukur | (posisi) |
| Q₀ | Titik pada elipsoid di bawah titik ukur | (posisi) |

Gangguan gravitasilah yang lebih tepat mewakili efek massa di bawah permukaan (Li & Götze, 2001). Bila undulasi geoid N (selisih tinggi elipsoid h dan tinggi ortometrik H) diketahui, keduanya berhubungan lewat δg − Δg ≈ 0,3086 N. Untuk N sekitar 20–30 m di Jawa, selisihnya 6–9 mGal, tetapi hampir konstan di daerah seluas beberapa puluh kilometer, sehingga bentuk anomali lokal nyaris sama. Istilahnya tetap harus tepat ketika menulis artikel.

Sel berikut menghitung kedua besaran untuk satu stasiun dengan persamaan (4.2) dan (4.3), lalu memeriksa hubungan di atas.

```{code-cell} ipython3
lintang, h, N = -6.9, 850.0, 25.0          # lintang (°), tinggi elipsoid (m), undulasi geoid (m)
H = h - N                                  # tinggi ortometrik (di atas geoid)
g_P = 977850.00                            # g terukur di titik P (mGal)

dg = g_P - gamma_boule(lintang, h)                          # Pers. (4.2): gangguan
g_P0 = g_P + 0.3086 * H                                     # g diturunkan ke geoid (udara bebas)
Dg = g_P0 - gamma_boule(lintang, 0.0)                       # Pers. (4.3): anomali
print(f"Gangguan gravitasi δg = {dg:7.2f} mGal")
print(f"Anomali gravitasi  Δg = {Dg:7.2f} mGal")
print(f"δg − Δg = {dg - Dg:5.2f} mGal, sedangkan 0,3086·N = {0.3086*N:5.2f} mGal")
```

### 3. Koreksi udara bebas, Bouguer, dan medan

| Koreksi | Rumus | Yang dihilangkan | Tanda |
| --- | --- | --- | --- |
| Udara bebas | Pers. (4.4) | Efek ketinggian titik ukur | + bila di atas datum |
| Bouguer (lempeng) | Pers. (4.5) | Massa batuan antara titik ukur dan datum | − |
| Medan | Dihitung dari DEM | Kelebihan dan kekurangan massa terhadap lempeng | selalu + |
| Bouguer lengkap | Efek gravitasi topografi sebagai prisma | Menggantikan lempeng + medan sekaligus | − |

Koreksi udara bebas dan koreksi lempeng Bouguer ditulis:

$$
C_{FA} = 0{,}3086\,h \tag{4.4}
$$

$$
C_{B} = 2\pi G \rho\, h = 0{,}04193\,\rho\, h \tag{4.5}
$$

Gangguan Bouguer sederhana dan lengkap kemudian menjadi:

$$
\delta g_{B} = g(P) - \gamma_0(\varphi) + C_{FA} - C_{B} + C_{T} \tag{4.6}
$$

$$
\delta g_{BL} = g(P) - \gamma(P) - g_{topo}(P) \tag{4.7}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| C\_FA | Koreksi udara bebas | mGal |
| 0,3086 | Gradien vertikal gravitasi normal | mGal/m |
| h | Tinggi titik ukur di atas datum (elipsoid) | m |
| C\_B | Koreksi lempeng Bouguer | mGal |
| G | Konstanta gravitasi, 6,674 × 10⁻¹¹ | m³ kg⁻¹ s⁻² |
| ρ | Densitas reduksi (Bouguer); pada bentuk 0,04193 ρ h, ρ ditulis dalam g/cm³ | kg/m³ (atau g/cm³) |
| C\_T | Koreksi medan dari DEM, selalu positif | mGal |
| δg\_B | Gangguan Bouguer sederhana (C\_T = 0) atau dengan koreksi medan | mGal |
| δg\_BL | Gangguan Bouguer lengkap | mGal |
| g\_topo(P) | Efek gravitasi topografi di titik P, dihitung sebagai kumpulan prisma | mGal |

Bentuk 2πGρh dalam SI menghasilkan m/s²; dikalikan 10⁵ menjadi mGal. Dengan ρ = 2,67 g/cm³ dan h = 1 m hasilnya 0,1119 mGal.

Angka 0,3086 pada persamaan (4.4) dan 0,04193 pada persamaan (4.5) dapat diturunkan sendiri. Sel pertama menurunkan gradien vertikal gravitasi bumi bulat, ∂γ/∂h = −2γ/R. Sel kedua menurunkan efek lempeng tak hingga dengan mengintegrasikan cakram berjari-jari a, lalu mengambil limit a → ∞.

```{code-cell} ipython3
GM, R, h_ = sp.symbols("GM R h", positive=True)
gamma_bulat = GM / (R + h_)**2
grad = sp.simplify(sp.diff(gamma_bulat, h_).subs(h_, 0))
tampil(r"\left.\frac{\partial \gamma}{\partial h}\right|_{h=0} = ", grad)
tampil(r"= -\frac{2\gamma}{R} = ", sp.N(grad.subs({GM: 3.986004418e14, R: 6371000}) * 1e5, 5))
print("mGal/m. Bumi bulat memberi 0,3083 mGal/m; nilai baku 0,3086 mGal/m memasukkan kepepatan dan rotasi bumi.")

Gs, rho, t, a, zz = sp.symbols("G rho t a z", positive=True)
# cakram tipis setebal dz pada kedalaman z, jari-jari a, titik ukur di atas pusatnya
cakram = 2 * sp.pi * Gs * rho * (1 - zz / sp.sqrt(zz**2 + a**2))
lempeng = sp.integrate(cakram, (zz, 0, t))
tampil(r"g_z(\text{cakram } a) = ", sp.simplify(lempeng))
tampil(r"\lim_{a\to\infty} g_z = ", sp.limit(lempeng, a, sp.oo))
print(f"2πG × 1000 kg/m³ × 1 m = {2*np.pi*G*1000*SI2MGAL:.5f} mGal  -> koefisien 0,04193 untuk ρ dalam g/cm³")
```

```{code-cell} ipython3
# perbandingan numerik: lempeng setebal 100 m sebagai satu prisma yang makin lebar (Harmonica)
rho_B, tebal = 2670.0, 100.0
print(f"Pers. (4.5): C_B = 0,04193 × 2,67 × {tebal:.0f} = {0.04193*2.67*tebal:.3f} mGal")
for setengah in [500, 2000, 10000, 100000]:
    prisma = [-setengah, setengah, -setengah, setengah, -tebal, 0.0]
    gz = hm.prism_gravity(([0.0], [0.0], [0.1]), prisma, rho_B, field="g_z")[0]
    print(f"prisma selebar {2*setengah/1000:6.0f} km : g_z = {gz:.3f} mGal")
```

Dengan densitas baku 2.670 kg/m³, koreksi lempeng Bouguer bernilai 0,1119 mGal per meter. Koreksi medan selalu positif karena bukit di atas titik ukur menarik ke atas, sedangkan lembah dianggap berisi batuan oleh lempeng padahal kosong. Keduanya mengurangi g terukur.

Di daerah gunung api seperti Jawa, koreksi medan bisa mencapai puluhan mGal, sehingga metode prisma dengan DEM menjadi keharusan. Notebook 02 menunjukkan bahwa Bouguer lengkap mengembalikan efek intrusi dengan selisih RMS 0,05 mGal, setara derau data.

Sel berikut menguji persamaan (4.6) dan (4.7) pada profil sintetis: bukit setinggi 400 m di atas datum dengan densitas 2.670 kg/m³, ditambah bola terpendam di bawah kaki bukit. Data "terukur" dibuat dari gravitasi normal di setiap titik ditambah efek topografi (prisma) dan efek bola, sehingga jawaban yang benar diketahui. Hasilnya: gangguan udara bebas masih didominasi topografi, Bouguer sederhana menyisakan galat di lereng, dan Bouguer lengkap mengembalikan anomali bola.

```{code-cell} ipython3
dx = 200.0
e = np.arange(-10000, 10000 + dx, dx)
E, Nn = np.meshgrid(e, e)
topo = 400.0 * np.exp(-(E**2 + Nn**2) / 3000.0**2)                 # bukit (m)
lapisan = hm.prism_layer((e, e), surface=topo, reference=0.0,
                         properties={"density": np.full_like(topo, rho_B)})

x_p = e                                                             # profil di N = 0
h_p = 400.0 * np.exp(-x_p**2 / 3000.0**2) + 1.0                     # titik ukur 1 m di atas tanah
titik = (x_p, np.zeros_like(x_p), h_p)
g_topo = lapisan.prism_layer.gravity(titik, field="g_z")           # mGal

xb, zb, Rb, drho_b = 4000.0, -1500.0, 800.0, 400.0                  # bola terpendam
rb = np.sqrt((x_p - xb)**2 + (h_p - zb)**2)
g_bola = G * (4/3*np.pi*Rb**3*drho_b) * (h_p - zb) / rb**3 * SI2MGAL

lintang_p = -6.9
g_ukur = gamma_boule(lintang_p, h_p) + g_topo + g_bola              # data sintetis

fa = g_ukur - gamma_boule(lintang_p, h_p)                           # gangguan udara bebas, Pers. (4.2)
bs = fa - 0.04193 * rho_B / 1000 * h_p                              # Bouguer sederhana, Pers. (4.6) dengan C_T = 0
bl_ = g_ukur - gamma_boule(lintang_p, h_p) - g_topo                 # Bouguer lengkap, Pers. (4.7)

print(f"RMS galat Bouguer sederhana: {np.sqrt(np.mean((bs - g_bola)**2)):.2f} mGal")
print(f"RMS galat Bouguer lengkap  : {np.sqrt(np.mean((bl_ - g_bola)**2)):.4f} mGal "
      "(nol karena topografi dimodelkan sama persis; pada data nyata galatnya berasal dari DEM dan densitas)")

fig, (a1, a2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
a1.plot(x_p/1000, fa, label="gangguan udara bebas")
a1.plot(x_p/1000, bs, label="Bouguer sederhana (4.6)")
a1.plot(x_p/1000, bl_, lw=2.5, label="Bouguer lengkap (4.7)")
a1.plot(x_p/1000, g_bola, "k--", label="efek bola (jawaban)")
a1.set_ylabel("mGal"); a1.grid(alpha=0.3); a1.legend(fontsize=8)
a1.set_title("Reduksi profil sintetis di atas bukit")
a2.fill_between(x_p/1000, 0, h_p, color="0.8"); a2.plot(xb/1000, zb, "ko", ms=10)
a2.set_xlabel("x (km)"); a2.set_ylabel("elevasi (m)"); a2.set_ylim(-2500, 600)
plt.tight_layout(); plt.show()
```

## Data gravitasi terbuka: XGM2019e dari ICGEM

XGM2019e adalah model gravitasi global yang menggabungkan data satelit, data darat, dan topografi (Zingerle dkk., 2020). Grid untuk daerah mana pun dapat dihitung gratis lewat ICGEM Calculation Service.

1. Buka [ICGEM Calculation Service](https://icgem.gfz-potsdam.de/calcgrid) dan pilih model **XGM2019e\_2159**.
2. Pilih besaran (functional) **gravity\_disturbance**.
3. Isi batas daerah (bujur dan lintang) serta spasi grid, misalnya 0,02° (sekitar 2 km). Daerah sebaiknya diperlebar 20–30 km dari daerah studi agar efek tepi koreksi medan dan filter tidak mengganggu.
4. Isi ketinggian perhitungan. Cara paling aman untuk kuliah ini: ketinggian tetap sedikit di atas puncak tertinggi daerah studi, lalu efek topografi dihitung di ketinggian yang sama dengan Harmonica.
5. Unduh berkas `.gdf`, unggah ke folder Drive kelompok, lalu baca dengan pandas di Colab.

Keterbatasan yang wajib ditulis di bagian Pembahasan artikel: di daratan, detail berpanjang gelombang pendek XGM2019e sebagian diturunkan dari topografi, bukan dari pengukuran. Karena itu model ini andal untuk struktur regional (cekungan, sesar besar), bukan untuk benda kecil seperti maar selebar beberapa ratus meter.

## Contoh soal

Kedua contoh berikut dikerjakan dengan tangan terlebih dulu. Sel Python sesudahnya hanya untuk mencocokkan hasilnya.

**Soal 1. Reduksi satu titik.** Sebuah stasiun di lintang 6,9° LS pada tinggi 850 m di atas elipsoid mencatat g = 977.850,00 mGal. Hitung gangguan udara bebas dan gangguan Bouguer sederhana dengan ρ = 2.670 kg/m³.

Penyelesaian. Gravitasi normal di titik itu (Boule) = 977.844,65 mGal, sehingga gangguan udara bebas = 977.850,00 − 977.844,65 = **5,35 mGal**. Koreksi lempeng Bouguer = 0,04193 · 2,67 · 850 = 95,16 mGal, sehingga gangguan Bouguer sederhana = 5,35 − 95,16 = **−89,81 mGal**. Cara lama dengan gradien 0,3086 mGal/m memberi gravitasi normal 977.844,75 mGal, berbeda 0,1 mGal.

**Soal 2. Pengaruh densitas.** Ulangi Soal 1 dengan ρ = 2.300 kg/m³ (batuan piroklastik). Penyelesaian: koreksi Bouguer = 81,97 mGal, gangguan Bouguer = **−76,62 mGal**. Selisih 13 mGal hanya karena pilihan densitas, lebih besar daripada banyak anomali target. Karena itu densitas Bouguer harus dipilih dengan alasan (pertemuan 10) dan ditulis di bagian Metode.

```{code-cell} ipython3
g_st, lt_st, h_st = 977850.00, -6.9, 850.0
fa_st = g_st - gamma_boule(lt_st, h_st)
for rho_ in [2670, 2300]:
    cb = 0.04193 * rho_ / 1000 * h_st
    print(f"ρ = {rho_} kg/m³: udara bebas {fa_st:.2f} mGal, C_B {cb:.2f} mGal, Bouguer sederhana {fa_st - cb:.2f} mGal")
print(f"Gravitasi normal: Boule {gamma_boule(lt_st, h_st):.2f} mGal, cara gradien {gamma_boule(lt_st, 0) - 0.3086*h_st:.2f} mGal")
```

## Soal latihan (teori)

Soal berikut dikerjakan dengan kertas dan pena, tanpa komputer. Setelah selesai, cocokkan jawaban dengan sel Python pada bagian yang disebutkan.

1. Mengapa gravitasi normal di kutub lebih besar daripada di ekuator? Sebutkan dua penyebabnya. *(Cocokkan: persamaan 4.1)*
2. Jelaskan perbedaan gangguan gravitasi dan anomali gravitasi, lalu tunjukkan bahwa δg − Δg ≈ 0,3086 N. *(Cocokkan: sel persamaan 4.2–4.3)*
3. Turunkan angka 0,3086 mGal/m dari γ = GM/(R + h)². *(Cocokkan: sel persamaan 4.4)*
4. Turunkan efek lempeng tak hingga 2πGρt dari integral cakram. Mengapa hasilnya tidak bergantung pada jarak titik ukur ke lempeng? *(Cocokkan: sel persamaan 4.5)*
5. Mengapa koreksi medan selalu positif, baik untuk bukit maupun lembah di sekitar titik ukur? *(Cocokkan: profil sintetis setelah persamaan 4.7)*

## Skenario kegiatan (2 × 50 menit)

| Waktu | Sesi | Kegiatan |
| --- | --- | --- |
| 0–10 menit | Pemantik | "Gravimeter di puncak gunung membaca lebih kecil daripada di kaki gunung. Apakah di bawah puncak ada massa yang kurang?" Mahasiswa menebak, jawabannya dibuka di akhir |
| 10–40 menit | Materi | Geoid dan elipsoid, gravitasi normal, anomali vs gangguan, tabel koreksi, Contoh soal 1–2 |
| 40–75 menit | Latih | Notebook 02 bagian 1–5: membuat data sintetis gunung api lalu mereduksinya |
| 75–90 menit | Proyek | Kelompok mencoba ICGEM Calculation Service untuk daerah contoh dan menyimpan grid ke Drive kelompok |
| 90–100 menit | Penutup | Membuka jawaban pemantik, penugasan Latihan 2 |

## Latihan 2 dan potongan artikel

Latihan 2 (individu, di akhir Notebook 02, dikumpulkan sebelum pertemuan 5). Sesuai RPS, mahasiswa menghitung anomali Bouguer sederhana dari grid contoh (Notebook 02 bagian 7, grid sintetis 20 km × 20 km yang formatnya sama dengan grid ICGEM):

1. Hitung peta gangguan udara bebas dengan Pers. (4.2), lalu peta anomali Bouguer sederhana dengan koreksi lempeng Pers. (4.5) dan ρ = 2.670 kg/m³. Tampilkan berdampingan dalam mGal dan tunjukkan letak benda terpendam.
2. Ulangi dengan ρ = 2.300 dan 3.000 kg/m³, bandingkan dengan peta elevasi, dan jelaskan bagaimana densitas yang salah tampak pada peta (dasar metode Nettleton, pertemuan 10).
3. Tulis satu paragraf (150 kata) tentang perbedaan anomali dan gangguan gravitasi, serta mengapa artikel yang memakai XGM2019e sebaiknya menyebut gangguan Bouguer.

Rubrik Latihan 2 mengikuti rubrik Latihan 1: kebenaran fisis 40%, penjelasan 25%, reprodusibilitas 20%, kualitas gambar 15%.

Potongan artikel: paragraf ketiga Latihan 2 menjadi bahan subbab Metode tentang reduksi data gravitasi.

## Rujukan

- Hinze, W. J., von Frese, R. R. B., & Saad, A. H. (2013). *Gravity and Magnetic Exploration*. Cambridge University Press.
- Li, X., & Götze, H.-J. (2001). Ellipsoid, geoid, gravity, geodesy, and geophysics. *Geophysics*, 66(6), 1660–1668.
- Zingerle, P., Pail, R., Gruber, T., & Oikonomidou, X. (2020). The combined global gravity field model XGM2019e. *Journal of Geodesy*, 94, 66.
- [Boule, Fatiando a Terra](https://www.fatiando.org/boule)
- [ICGEM Calculation Service](https://icgem.gfz-potsdam.de/calcgrid)
