---
jupytext:
  text_representation:
    format_name: myst
kernelspec:
  name: python3
  display_name: Python 3
---


# Modul Pertemuan 3: Teori Medan Potensial dan Medan Gravitasi Benda Sederhana

Pengetahuan baru pertemuan ini: medan gravitasi adalah medan konservatif yang diturunkan dari potensial skalar yang memenuhi persamaan Laplace, dan dari potensial itu respons gravitasi benda geometri sederhana dapat dihitung. Bagian A membahas teori medan potensial, bagian B menerapkannya pada bola, silinder, dan prisma. Semua perhitungan dapat dijalankan di Google Colab, dan Latihan 1 dikerjakan di Notebook 01.

:::{tip}
Versi interaktif bagian A, dengan penggeser massa dan kedalaman, simulasi superposisi, dan kuis, ada di halaman [Simulasi interaktif teori potensial](interaktif03.md).
:::

## Identitas modul

| Butir | Isi |
| --- | --- |
| Pertemuan | 3 dari 16, 2 × 50 menit tatap muka + tugas terstruktur dan mandiri |
| CPMK dan CPL | CPMK 1 (CPL 2): menjelaskan dan menghitung respons medan gravitasi dan magnetik benda anomali sederhana berdasarkan teori potensial |
| Sub-CPMK | Sub-CPMK 1: menurunkan medan gravitasi dari potensial dan menghitung respons benda sederhana dengan Python |
| Pengetahuan baru | Medan konservatif, potensial skalar, persamaan Laplace dan Poisson, superposisi, respons gravitasi bola, silinder, dan prisma |
| Indikator | (1) Menjelaskan hubungan g = −∇U serta arti persamaan Laplace dan Poisson; (2) menurunkan g\_z untuk bola, silinder horizontal, dan prisma; (3) menghitung pengaruh kedalaman dan kontras densitas dengan Python; (4) menaksir kedalaman sumber dengan aturan setengah lebar |
| Bahan | Notebook 00 dan 01, modul ini, Blakely (1995) bab 1–3, Telford dkk. (1990) bab 2 |
| Asesmen | Latihan 1 (2,5%, bagian dari 10% latihan komputasi) |

## Bagian A. Teori medan potensial

Konvensi penulisan: besaran vektor dicetak tebal, besaran skalar miring, persamaan diberi nomor (Bab.urutan), dan setiap persamaan diikuti keterangan simbol beserta satuan SI-nya. Satuan anomali gravitasi dalam praktik adalah mGal, dengan 1 mGal = 10⁻⁵ m/s².

Setiap persamaan langsung diikuti sel Python yang memperlihatkan persamaan itu: bentuk simboliknya diperiksa dengan SymPy, lalu angkanya dihitung dan digambar dengan NumPy dan Matplotlib. Ketiga pustaka ini sudah tersedia di Google Colab, sehingga sel dapat langsung dijalankan.

```{code-cell} ipython3
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from IPython.display import display, Math

G = 6.674e-11          # konstanta gravitasi (m^3 kg^-1 s^-2)
MGAL = 1e-5            # 1 mGal dalam m/s^2

# simbol untuk perhitungan simbolik
x, y, z = sp.symbols("x y z", real=True)
Gs, m, rho, R = sp.symbols("G m rho R", positive=True)
r = sp.sqrt(x**2 + y**2 + z**2)

def tampil(teks, ekspr):
    display(Math(teks + sp.latex(ekspr)))

def grad(f):
    return sp.Matrix([sp.diff(f, v) for v in (x, y, z)])

def laplace(f):
    return sum(sp.diff(f, v, 2) for v in (x, y, z))
```

### 1. Hukum gravitasi Newton

Massa titik *m* di titik sumber *Q* menghasilkan percepatan gravitasi di titik pengamatan *P*:

$$
\mathbf{g}(P) = -\,\frac{G\,m}{r^{2}}\,\hat{\mathbf{r}} \tag{3.1}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| **g** | percepatan gravitasi di titik P | m/s² (praktik: mGal) |
| G | konstanta gravitasi, 6,674 × 10⁻¹¹ | m³ kg⁻¹ s⁻² |
| m | massa sumber | kg |
| r | jarak dari sumber Q ke titik pengamatan P | m |
| **r̂** | vektor satuan dari Q ke P; tanda minus berarti g mengarah ke sumber | tak berdimensi |

Sel berikut menulis persamaan (3.1) dalam komponen x, y, z (sumber di titik asal), lalu menghitung besarnya untuk massa 10¹² kg, kira-kira bola batuan berjari-jari 450 m. Pada grafik log-log, garis lurus dengan kemiringan −2 adalah tanda hukum kuadrat terbalik.

```{code-cell} ipython3
g_vec = -Gs * m / r**2 * sp.Matrix([x, y, z]) / r
tampil(r"\mathbf{g} = ", sp.simplify(g_vec))

massa = 1e12                                   # kg
jarak = np.logspace(2, np.log10(5000), 100)    # 100 m sampai 5 km
g_besar = G * massa / jarak**2 / MGAL          # mGal

print(f"|g| pada r = 1000 m : {G*massa/1000**2/MGAL:.3f} mGal")
print(f"|g| pada r = 2000 m : {G*massa/2000**2/MGAL:.3f} mGal  (seperempatnya)")

fig, ax = plt.subplots(figsize=(6, 3.8))
ax.loglog(jarak, g_besar)
ax.set_xlabel("jarak r (m)")
ax.set_ylabel("|g| (mGal)")
ax.set_title("Pers. (3.1): |g| turun sebanding 1/r²")
ax.grid(True, which="both", alpha=0.3)
plt.show()
```

### 2. Medan konservatif dan potensial skalar

Kerja untuk memindahkan massa uji dalam medan gravitasi tidak bergantung lintasan, sehingga medannya konservatif:

$$
\nabla \times \mathbf{g} = \mathbf{0} \tag{3.2}
$$

Sel berikut menghitung rotasi (curl) dari **g** pada persamaan (3.1) secara simbolik, lalu membuktikan secara numerik bahwa kerja dari titik A ke titik B sama untuk dua lintasan yang berbeda.

```{code-cell} ipython3
gx, gy, gz = g_vec
curl = sp.Matrix([sp.diff(gz, y) - sp.diff(gy, z),
                  sp.diff(gx, z) - sp.diff(gz, x),
                  sp.diff(gy, x) - sp.diff(gx, y)])
tampil(r"\nabla \times \mathbf{g} = ", sp.simplify(curl))

def g_num(p):                      # medan massa titik di titik asal, bidang x-y
    rr = np.linalg.norm(p, axis=-1, keepdims=True)
    return -G * massa * p / rr**3

def kerja(lintasan):               # integral garis W = ∫ g · dl (per satuan massa)
    dl = np.diff(lintasan, axis=0)
    tengah = 0.5 * (lintasan[1:] + lintasan[:-1])
    return np.sum(np.sum(g_num(tengah) * dl, axis=1))

t = np.linspace(0, 1, 20001)[:, None]
A, B = np.array([2000.0, 0.0]), np.array([0.0, 3000.0])
lintasan1 = A + t * (B - A)                                   # garis lurus
sudut = t[:, 0] * np.pi / 2
jari = 2000 + 1000 * t[:, 0] + 1500 * np.sin(np.pi * t[:, 0])  # lengkung memutar
lintasan2 = np.c_[jari * np.cos(sudut), jari * np.sin(sudut)]

print(f"Kerja lintasan 1 (lurus)   : {kerja(lintasan1):.6e} J/kg")
print(f"Kerja lintasan 2 (memutar) : {kerja(lintasan2):.6e} J/kg")

fig, ax = plt.subplots(figsize=(4.5, 4.5))
ax.plot(*lintasan1.T, label="lintasan 1")
ax.plot(*lintasan2.T, label="lintasan 2")
ax.plot(0, 0, "ko"); ax.annotate("massa m", (0, 0), (150, 250))
ax.plot(*A, "s", color="gray"); ax.annotate("A", A, (A[0]+100, A[1]+100))
ax.plot(*B, "s", color="gray"); ax.annotate("B", B, (B[0]+100, B[1]+100))
ax.set_aspect("equal"); ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)")
ax.set_title("Pers. (3.2): kerja tidak bergantung lintasan")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2); plt.show()
```

Medan konservatif selalu dapat ditulis sebagai gradien sebuah fungsi skalar, yaitu potensial gravitasi *U*:

$$
\mathbf{g} = -\,\nabla U \tag{3.3}
$$

$$
U(P) = -\,G \int_{V} \frac{\rho(Q)}{r}\, dV \tag{3.4}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| ∇ | operator gradien (nabla), ∂/∂x, ∂/∂y, ∂/∂z | m⁻¹ |
| U | potensial gravitasi di titik P | J/kg = m²/s² |
| ρ(Q) | densitas massa di titik sumber Q | kg/m³ |
| r | jarak dari elemen sumber Q ke titik P | m |
| dV | elemen volume sumber | m³ |
| V | volume seluruh benda (daerah integrasi) | m³ |

Catatan konvensi (mengikuti RPS): modul ini memakai U = −G∫ρ/r dV, sehingga U bernilai negatif (energi potensial per satuan massa), dan **g** = −∇U, seperti buku fisika dasar. Blakely (1995) memakai tanda sebaliknya (U positif dan **g** = ∇U). Nilai **g** yang dihasilkan sama, asal satu konvensi dipakai konsisten.

Sel pertama di bawah memeriksa persamaan (3.3): potensial massa titik U = −Gm/r, bila digradienkan dan diberi tanda minus, menghasilkan tepat **g** dari persamaan (3.1). Sel kedua menghitung integral (3.4) secara numerik untuk bola berjari-jari 500 m dengan memecahnya menjadi kubus kecil, lalu membandingkannya dengan potensial massa titik yang massanya sama.

```{code-cell} ipython3
U_titik = -Gs * m / r
tampil(r"U = ", U_titik)
tampil(r"-\nabla U - \mathbf{g} = ", sp.simplify(-grad(U_titik) - g_vec))
```

```{code-cell} ipython3
R_bola, rho_bola, h = 500.0, 2670.0, 20.0         # jari-jari (m), densitas (kg/m^3), sisi kubus (m)
s = np.arange(-R_bola + h/2, R_bola, h)
QX, QY, QZ = np.meshgrid(s, s, s, indexing="ij")
di_dalam = QX**2 + QY**2 + QZ**2 <= R_bola**2
Q = np.c_[QX[di_dalam], QY[di_dalam], QZ[di_dalam]]   # pusat tiap kubus di dalam bola
dV = h**3
M_bola = rho_bola * len(Q) * dV                 # massa total kubus-kubus

print(f"Jumlah kubus: {len(Q)}")
print(f"Volume kubus = {len(Q)*dV:.4e} m³, volume bola eksak = {4/3*np.pi*R_bola**3:.4e} m³")
for jarak_P in [600.0, 1000.0, 2000.0]:
    P = np.array([0.0, 0.0, jarak_P])
    U_integral = -G * np.sum(rho_bola * dV / np.linalg.norm(Q - P, axis=1))   # Pers. (3.4)
    U_rumus = -G * M_bola / jarak_P
    print(f"r = {jarak_P:6.0f} m | U integral = {U_integral:.5e} | -GM/r = {U_rumus:.5e} m²/s²"
          f" | selisih {100*abs(U_integral/U_rumus - 1):.3f} %")
```

Hasilnya menunjukkan bahwa di luar bola, potensial bola sama dengan potensial massa titik di pusatnya. Fakta ini dipakai di bagian B untuk anomali bola.

### 3. Superposisi

Karena U skalar, potensial dari *n* benda cukup dijumlahkan:

$$
U(P) = \sum_{i=1}^{n} U_i(P) \tag{3.5}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| Uᵢ | potensial dari benda ke-i di titik P | m²/s² |
| n | jumlah benda atau elemen sumber | – |

Prinsip ini memungkinkan benda rumit dipecah menjadi ribuan prisma kecil (pemodelan, pertemuan 14). Sel berikut menjumlahkan potensial dua massa terpendam di penampang x–z, lalu menghitung g_z di permukaan (z = 0) dari masing-masing massa dan dari jumlahnya.

```{code-cell} ipython3
sumber = [(-800.0, -600.0, 1.0e12), (900.0, -1000.0, 1.5e12)]   # (x, z, massa)

xs = np.linspace(-3000, 3000, 301)
zs = np.linspace(-2000, 0, 151)
XX, ZZ = np.meshgrid(xs, zs)
U_tot = np.zeros_like(XX)
for xq, zq, mq in sumber:
    U_tot += -G * mq / np.sqrt((XX - xq)**2 + (ZZ - zq)**2 + 50.0**2)   # Pers. (3.5)

def gz_permukaan(xq, zq, mq):     # komponen vertikal ke bawah, positif (mGal)
    return G * mq * (0 - zq) / ((xs - xq)**2 + zq**2)**1.5 / MGAL

gz_sendiri = [gz_permukaan(*s_) for s_ in sumber]

fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 6), sharex=True,
                             gridspec_kw={"height_ratios": [1, 1.3]})
for i, gi in enumerate(gz_sendiri, 1):
    a1.plot(xs, gi, "--", label=f"massa {i}")
a1.plot(xs, sum(gz_sendiri), "k", lw=2, label="jumlah")
a1.set_ylabel("g_z (mGal)"); a1.legend(); a1.grid(alpha=0.3)
a1.set_title("Pers. (3.5): medan total = jumlah medan tiap massa")
cs = a2.contourf(XX, ZZ, U_tot, levels=np.linspace(*np.percentile(U_tot, [2, 100]), 30),
                 cmap="viridis", extend="min")
for xq, zq, _ in sumber:
    a2.plot(xq, zq, "wo")
a2.set_xlabel("x (m)"); a2.set_ylabel("z (m)")
fig.colorbar(cs, ax=a2, label="U (m²/s²)")
plt.tight_layout(); plt.show()
```

### 4. Persamaan Poisson dan Laplace

Teorema Gauss menyatakan fluks medan melalui permukaan tertutup sebanding dengan massa di dalamnya. Bentuk diferensialnya:

$$
\nabla^{2} U = 4\pi G \rho \qquad \text{(di dalam massa)} \tag{3.6}
$$

$$
\nabla^{2} U = 0 \qquad \text{(di luar massa)} \tag{3.7}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| ∇² | operator Laplace, ∂²/∂x² + ∂²/∂y² + ∂²/∂z² | m⁻² |
| ∇²U | laplasian potensial | s⁻² |
| ρ | densitas di titik yang ditinjau | kg/m³ |
| G | konstanta gravitasi | m³ kg⁻¹ s⁻² |

Sel berikut memeriksa kedua persamaan pada bola homogen. Di luar bola potensialnya −GM/r; di dalam bola potensialnya −2πGρ(R² − r²/3). Laplasian keduanya dihitung secara simbolik, lalu secara numerik dengan beda hingga sepanjang garis yang menembus bola.

```{code-cell} ipython3
M = sp.Rational(4, 3) * sp.pi * R**3 * rho
U_luar = -Gs * M / r
U_dalam = -2 * sp.pi * Gs * rho * (R**2 - r**2 / 3)

tampil(r"\nabla^2 U_\mathrm{luar} = ", sp.simplify(laplace(U_luar)))
tampil(r"\nabla^2 U_\mathrm{dalam} = ", sp.simplify(laplace(U_dalam)))

# numerik: U(r) sepanjang sumbu, laplasian radial = (1/r^2) d/dr (r^2 dU/dr)
Rn, rhon = 500.0, 2670.0
rr = np.linspace(10, 1500, 2000)
U_r = np.where(rr <= Rn, -2*np.pi*G*rhon*(Rn**2 - rr**2/3), -G*(4/3*np.pi*Rn**3*rhon)/rr)
lap = np.gradient(rr**2 * np.gradient(U_r, rr), rr) / rr**2

print(f"4πGρ               = {4*np.pi*G*rhon:.4e} s^-2")
print(f"∇²U di r = 250 m   = {np.interp(250, rr, lap):.4e} s^-2  (di dalam bola)")
print(f"∇²U di r = 1000 m  = {np.interp(1000, rr, lap):.1e} s^-2  (di luar bola, ≈ 0)")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.6))
a1.plot(rr, U_r); a1.axvline(Rn, color="gray", ls=":")
a1.set_xlabel("r (m)"); a1.set_ylabel("U (m²/s²)"); a1.set_title("Potensial bola homogen")
a2.plot(rr[5:-5], lap[5:-5]); a2.axhline(4*np.pi*G*rhon, color="C1", ls="--", label="4πGρ")
a2.axvline(Rn, color="gray", ls=":", label="permukaan bola")
a2.set_xlabel("r (m)"); a2.set_ylabel("∇²U (s⁻²)"); a2.set_title("Pers. (3.6) di dalam, (3.7) di luar")
a2.legend(); plt.tight_layout(); plt.show()
```

Pengukuran selalu dilakukan di luar sumber, sehingga yang kita olah adalah fungsi harmonik yang memenuhi persamaan (3.7). Tiga akibatnya dipakai sepanjang semester:

| Akibat persamaan Laplace | Dipakai di pertemuan |
| --- | --- |
| Medan di satu ketinggian menentukan medan di ketinggian lain (kontinuasi) | 11, 12 |
| Medan dapat diwakili oleh lapisan sumber ekuivalen di bawah permukaan | 11 |
| Banyak distribusi massa berbeda menghasilkan medan luar yang sama (ketidakunikan) | 4, 14 |


## Bagian B. Dari potensial ke anomali gravitasi

Seperti di bagian A, setiap persamaan langsung diikuti sel Python yang memperlihatkannya: SymPy untuk menurunkan bentuk simboliknya, NumPy dan Matplotlib untuk menghitung dan menggambarnya. Sel pertama hanya memasang Harmonica bila dijalankan di Colab (sekitar 30 detik), karena pustaka lain sudah tersedia.

```{code-cell} ipython3
import sys, subprocess
if "google.colab" in sys.modules:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "harmonica"], check=True)

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import harmonica as hm
from IPython.display import display, Math

G = 6.674e-11      # konstanta gravitasi (m^3 kg^-1 s^-2)
MGAL = 1e-5        # 1 mGal dalam m/s^2

def tampil(teks, ekspr):
    display(Math(teks + sp.latex(ekspr)))
```

**Yang diukur.** Gravimeter mengukur komponen vertikal g\_z = ∂U/∂z. Dalam eksplorasi yang dianalisis adalah **anomali**, yaitu selisih g\_z terukur terhadap nilai normal setelah koreksi (pertemuan 4). Satuannya mGal: 1 mGal = 10⁻⁵ m/s², sekitar sepersejuta gravitasi bumi.

**Kontras densitas.** Anomali tidak ditimbulkan oleh densitas mutlak benda, tetapi oleh kontrasnya terhadap batuan sekitar:

$$
\Delta\rho = \rho_{\text{benda}} - \rho_{\text{sekitar}} \tag{3.8}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| Δρ | kontras densitas | kg/m³ |
| ρ\_benda | densitas benda anomali | kg/m³ |
| ρ\_sekitar | densitas batuan di sekelilingnya | kg/m³ |

Benda lebih rapat daripada sekelilingnya (Δρ > 0) memberi anomali positif, benda lebih ringan (Δρ < 0) memberi anomali negatif.

| Batuan / material | Densitas (kg/m³) |
| --- | --- |
| Tanah dan aluvium | 1.600–2.000 |
| Tuf dan endapan piroklastik | 1.500–2.300 |
| Batupasir | 2.000–2.600 |
| Batugamping | 2.500–2.700 |
| Andesit | 2.400–2.800 |
| Granit | 2.500–2.800 |
| Basal dan gabro | 2.700–3.100 |

Kisaran umum menurut Telford dkk. (1990); nilai sebenarnya bergantung porositas dan kandungan air.

Sel berikut menerapkan persamaan (3.8) pada beberapa pasangan benda dan batuan sekitar yang lazim di gunung api, memakai nilai tengah kisaran pada tabel di atas.

```{code-cell} ipython3
densitas = {   # nilai tengah kisaran tabel (kg/m^3)
    "aluvium": 1800, "tuf": 1900, "batupasir": 2300, "batugamping": 2600,
    "andesit": 2600, "granit": 2650, "basal": 2900,
}
pasangan = [("andesit", "tuf"), ("basal", "andesit"), ("aluvium", "andesit"),
            ("tuf", "batugamping"), ("granit", "batupasir")]

label, kontras = [], []
for benda, sekitar in pasangan:
    d_rho = densitas[benda] - densitas[sekitar]          # Pers. (3.8)
    label.append(f"{benda} dalam {sekitar}")
    kontras.append(d_rho)
    print(f"{benda:>8} dalam {sekitar:<12}: Δρ = {d_rho:+5d} kg/m³")

fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.barh(label, kontras, color=["C0" if k > 0 else "C3" for k in kontras])
ax.axvline(0, color="k", lw=0.8)
ax.set_xlabel("Δρ (kg/m³)")
ax.set_title("Pers. (3.8): tanda Δρ menentukan tanda anomali")
plt.tight_layout(); plt.show()
```

**Pemodelan ke depan.** Dengan superposisi (persamaan 1.5), anomali vertikal benda apa pun adalah integral kontribusi elemen-elemen massanya:

$$
g_z(P) = G \int_{V} \frac{\Delta\rho(Q)\,\left(z_Q - z_P\right)}{r^{3}}\, dV \tag{3.9}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| g\_z | komponen vertikal anomali gravitasi, positif ke bawah | m/s² (praktik: mGal) |
| G | konstanta gravitasi, 6,674 × 10⁻¹¹ | m³ kg⁻¹ s⁻² |
| Δρ(Q) | kontras densitas di titik sumber Q | kg/m³ |
| z\_Q, z\_P | kedalaman titik sumber dan titik pengamatan (sumbu z positif ke bawah) | m |
| r | jarak titik sumber Q ke titik pengamatan P | m |
| dV, V | elemen volume dan volume benda | m³ |

Untuk bentuk sederhana integral ini mempunyai penyelesaian tertutup. Bentuk rumit didekati dengan kumpulan prisma. Arah sebaliknya, yaitu menaksir benda dari anomali, disebut inversi (pertemuan 14).

Sel berikut menghitung integral (3.9) secara langsung: sebuah bola dipecah menjadi kubus kecil, lalu kontribusi setiap kubus dijumlahkan di setiap titik profil. Hasilnya nanti dibandingkan dengan rumus tertutup (3.10).

```{code-cell} ipython3
def gz_integral(xp, pusat_z, jari, d_rho, h=20.0):
    """Pers. (3.9) secara numerik: jumlahkan kubus bersisi h di dalam bola (z positif ke bawah)."""
    s = np.arange(-jari + h/2, jari, h)
    QX, QY, QZ = np.meshgrid(s, s, s, indexing="ij")
    di_dalam = QX**2 + QY**2 + QZ**2 <= jari**2
    qx, qy, qz = QX[di_dalam], QY[di_dalam], QZ[di_dalam] + pusat_z
    hasil = []
    for x in xp:                           # titik pengamatan di (x, 0, 0)
        r = np.sqrt((qx - x)**2 + qy**2 + qz**2)
        hasil.append(G * np.sum(d_rho * h**3 * (qz - 0.0) / r**3))
    return np.array(hasil), di_dalam.sum() * h**3

x_profil = np.linspace(-1500, 1500, 61)
gz_num, vol_kubus = gz_integral(x_profil, pusat_z=400.0, jari=150.0, d_rho=500.0)
print(f"Jumlah elemen volume: {int(vol_kubus / 20**3)} kubus, puncak = {gz_num.max()/MGAL:.3f} mGal")
```

### Rumus benda sederhana

Tiga benda ini dipakai sepanjang semester sebagai model pertama sebelum pemodelan numerik. Profil diukur sepanjang sumbu x di permukaan (z = 0), pusat benda di x = 0 pada kedalaman z₀, sumbu z positif ke bawah.

**Bola**, model untuk tubuh intrusi atau kantong magma kecil:

$$
g_z(x) = \frac{G\,M\,z_0}{\left(x^{2}+z_0^{2}\right)^{3/2}} \tag{3.10}
$$

$$
M = \tfrac{4}{3}\pi R^{3}\,\Delta\rho, \qquad g_{z,\max} = \frac{G\,M}{z_0^{2}} \tag{3.11}
$$

Sel pertama di bawah menurunkan persamaan (3.10) dari potensial massa titik di bagian A: g\_z = −∂U/∂z dengan sumbu z ke bawah, lalu dievaluasi di permukaan z = 0. Sel kedua membandingkan rumus ini dengan integral numerik di atas, lalu menggambar pengaruh kedalaman.

```{code-cell} ipython3
x, z = sp.symbols("x z", real=True)
z0 = sp.symbols("z_0", positive=True)
Gs, M = sp.symbols("G M", positive=True)
U_bola = -Gs * M / sp.sqrt(x**2 + (z - z0)**2)     # potensial massa titik di (0, z0)
gz_bola = sp.simplify(-sp.diff(U_bola, z).subs(z, 0))
tampil(r"g_z(x) = -\left.\frac{\partial U}{\partial z}\right|_{z=0} = ", gz_bola)
tampil(r"g_{z,\max} = g_z(0) = ", sp.simplify(gz_bola.subs(x, 0)))
```

```{code-cell} ipython3
def gz_bola_np(xp, z0, R, d_rho):                  # Pers. (3.10) dan (3.11)
    M = 4/3 * np.pi * R**3 * d_rho
    return G * M * z0 / (xp**2 + z0**2)**1.5

gz_rumus = gz_bola_np(x_profil, 400.0, 150.0, 500.0)
print(f"Puncak rumus (3.10)   : {gz_rumus.max()/MGAL:.3f} mGal")
print(f"Puncak integral (3.9): {gz_num.max()/MGAL:.3f} mGal")
print(f"Volume kubus-kubus {vol_kubus:.3e} m³ vs volume bola {4/3*np.pi*150**3:.3e} m³: "
      f"selisih volume {100*(vol_kubus/(4/3*np.pi*150**3)-1):.1f} % menjelaskan selisih puncak")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.8))
a1.plot(x_profil, gz_rumus / MGAL, label="rumus tertutup (3.10)")
a1.plot(x_profil, gz_num / MGAL, "o", ms=3, label="integral numerik (3.9)")
a1.set_xlabel("x (m)"); a1.set_ylabel("g_z (mGal)"); a1.legend()
a1.set_title("Bola R = 150 m, z₀ = 400 m, Δρ = 500 kg/m³")
x_rapat = np.linspace(-1500, 1500, 601)
for z0_ in [200, 400, 800]:
    a2.plot(x_rapat, gz_bola_np(x_rapat, z0_, 150.0, 500.0) / MGAL, label=f"z₀ = {z0_} m")
a2.set_xlabel("x (m)"); a2.set_ylabel("g_z (mGal)"); a2.legend()
a2.set_title("Makin dalam: puncak turun ∝ 1/z₀², anomali melebar")
for a in (a1, a2): a.grid(alpha=0.3)
plt.tight_layout(); plt.show()
```

**Silinder horizontal tak hingga** sejajar sumbu y, model untuk saluran lava atau dike yang memanjang:

$$
g_z(x) = \frac{2\,G\,\lambda\,z_0}{x^{2}+z_0^{2}} \tag{3.12}
$$

$$
\lambda = \pi R^{2}\,\Delta\rho, \qquad g_{z,\max} = \frac{2\,G\,\lambda}{z_0} \tag{3.13}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| g\_z(x) | anomali gravitasi vertikal pada jarak horizontal x | m/s² (praktik: mGal) |
| g\_z,maks | puncak anomali, tepat di atas pusat benda (x = 0) | m/s² (praktik: mGal) |
| x | jarak horizontal titik ukur dari pusat benda | m |
| z₀ | kedalaman pusat benda | m |
| R | jari-jari bola atau silinder | m |
| Δρ | kontras densitas | kg/m³ |
| M | massa anomali (berlebih) bola | kg |
| λ | massa anomali per satuan panjang silinder | kg/m |

Silinder tak hingga mempunyai potensial logaritmik U = 2Gλ ln r (dua dimensi). Sel berikut menurunkan persamaan (3.12) dari potensial itu dengan cara yang sama, lalu membandingkan bola dan silinder berjari-jari, kedalaman, dan kontras densitas sama.

```{code-cell} ipython3
lam = sp.symbols("lambda", positive=True)
U_silinder = 2 * Gs * lam * sp.log(sp.sqrt(x**2 + (z - z0)**2))
gz_silinder = sp.simplify(-sp.diff(U_silinder, z).subs(z, 0))
tampil(r"g_z(x) = ", gz_silinder)
tampil(r"g_{z,\max} = ", sp.simplify(gz_silinder.subs(x, 0)))

def gz_silinder_np(xp, z0, R, d_rho):              # Pers. (3.12) dan (3.13)
    lam_ = np.pi * R**2 * d_rho
    return 2 * G * lam_ * z0 / (xp**2 + z0**2)

x_profil2 = np.linspace(-1500, 1500, 601)
gs = gz_silinder_np(x_profil2, 400.0, 150.0, 500.0) / MGAL
gb = gz_bola_np(x_profil2, 400.0, 150.0, 500.0) / MGAL
fig, ax = plt.subplots(figsize=(6.5, 3.8))
ax.plot(x_profil2, gs, label=f"silinder, puncak {gs.max():.2f} mGal")
ax.plot(x_profil2, gb, label=f"bola, puncak {gb.max():.2f} mGal")
ax.plot(x_profil2, gs / gs.max(), "C0:", label="silinder dinormalkan")
ax.plot(x_profil2, gb / gb.max(), "C1:", label="bola dinormalkan")
ax.set_xlabel("x (m)"); ax.set_ylabel("g_z (mGal) atau relatif")
ax.set_title("Pers. (3.10) vs (3.12): silinder lebih besar dan lebih lebar")
ax.grid(alpha=0.3); ax.legend(fontsize=8); plt.show()
```

**Prisma tegak** adalah bata dasar pemodelan 3D. Rumus tertutupnya panjang (Nagy dkk., 2000), sehingga dihitung dengan `harmonica.prism_gravity`. Benda apa pun dapat didekati sebagai kumpulan prisma.

Sel berikut membandingkan kubus dan bola bermassa sama. Harmonica memakai sumbu z ke atas, sehingga kedalaman ditulis negatif. Pada kedalaman yang cukup besar dibandingkan ukurannya, keduanya tidak dapat dibedakan: bentuk benda hanya terlihat dari dekat.

```{code-cell} ipython3
R_b, d_rho = 150.0, 500.0
sisi = (4/3 * np.pi * R_b**3) ** (1/3)              # kubus bervolume sama dengan bola
for z0_ in [200.0, 400.0, 1000.0]:
    prisma = [-sisi/2, sisi/2, -sisi/2, sisi/2, -z0_ - sisi/2, -z0_ + sisi/2]
    gz_kubus = hm.prism_gravity((x_profil, np.zeros_like(x_profil), np.zeros_like(x_profil)),
                                prisma, d_rho, field="g_z")          # sudah dalam mGal
    gz_b = gz_bola_np(x_profil, z0_, R_b, d_rho) / MGAL
    beda = 100 * abs(gz_kubus.max() / gz_b.max() - 1)
    print(f"z₀ = {z0_:6.0f} m: puncak kubus {gz_kubus.max():.4f}, bola {gz_b.max():.4f} mGal, beda {beda:.2f} %")
```

**Aturan setengah lebar.** Jarak x½ adalah jarak horizontal dari puncak ke titik saat anomali turun menjadi setengahnya. Dari persamaan (3.10) dan (3.12):

$$
z_0 \approx 1{,}305\,x_{1/2} \ \ \text{(bola)}, \qquad z_0 = x_{1/2} \ \ \text{(silinder horizontal)} \tag{3.14}
$$

| Simbol | Besaran | Satuan |
| --- | --- | --- |
| x½ | setengah lebar anomali (jarak puncak ke titik g\_z = g\_z,maks/2) | m |
| z₀ | kedalaman pusat benda hasil taksiran | m |

Sel berikut menyelesaikan g\_z(x½) = g\_z,maks/2 secara simbolik untuk kedua benda, sehingga angka 1,305 pada persamaan (3.14) muncul dari rumusnya sendiri. Setelah itu aturan ini diuji pada profil bola sintetis.

```{code-cell} ipython3
xh = sp.symbols("x_h", positive=True)
z0p = sp.symbols("z_0", positive=True)
sol_bola = sp.solve(sp.Eq((z0p**2 / (xh**2 + z0p**2))**sp.Rational(3, 2), sp.Rational(1, 2)), xh)
sol_sil = sp.solve(sp.Eq(z0p**2 / (xh**2 + z0p**2), sp.Rational(1, 2)), xh)
tampil(r"\text{bola: } x_{1/2} = ", sol_bola[0])
tampil(r"\text{bola: } z_0 / x_{1/2} = ", sp.N(z0p / sol_bola[0], 4))
tampil(r"\text{silinder: } x_{1/2} = ", sol_sil[0])

# uji: ukur x½ dari profil bola z0 = 400 m, lalu taksir kedalamannya
xf = np.linspace(0, 2000, 20001)
gf = gz_bola_np(xf, 400.0, 150.0, 500.0)
x_setengah = xf[np.argmin(abs(gf - gf.max() / 2))]
print(f"x½ terukur = {x_setengah:.1f} m -> z₀ bola = {1.305*x_setengah:.1f} m, "
      f"z₀ bila dikira silinder = {x_setengah:.1f} m (sebenarnya 400 m)")
```

Aturan ini memberi kedalaman pusat benda, bukan kedalaman puncaknya, dan hanya berlaku bila bentuk benda ditebak dengan benar. Sel di atas menunjukkan bahwa bola pada kedalaman 400 m memberi x½ sekitar 307 m: salah mengira bentuknya sebagai silinder menggeser taksiran kedalaman sekitar 25–30%.

### Contoh soal

Kedua contoh berikut dikerjakan dengan tangan terlebih dulu. Sel Python di bawah masing-masing hanya untuk mencocokkan hasilnya.

**Soal 1. Puncak anomali bola dan silinder.** Benda berjari-jari 150 m dengan Δρ = 500 kg/m³ berpusat pada kedalaman 400 m. Hitung puncak anomalinya bila benda berbentuk bola dan bila berbentuk silinder horizontal.

Penyelesaian. Bola: M = 4/3 · π · 150³ · 500 = 7,07 × 10⁹ kg, sehingga g\_z,maks = G M / z₀² = 6,674 × 10⁻¹¹ · 7,07 × 10⁹ / 400² = 2,95 × 10⁻⁶ m/s² = **0,29 mGal**. Silinder: λ = π · 150² · 500 = 3,53 × 10⁷ kg/m, sehingga g\_z,maks = 2 G λ / z₀ = **1,18 mGal**. Silinder memberi anomali empat kali lebih besar karena massanya memanjang tak hingga.

```{code-cell} ipython3
print(f"Bola    : {gz_bola_np(0.0, 400.0, 150.0, 500.0)/MGAL:.2f} mGal")
print(f"Silinder: {gz_silinder_np(0.0, 400.0, 150.0, 500.0)/MGAL:.2f} mGal")
```

**Soal 2. Menaksir kedalaman dan ukuran.** Sebuah profil gravitasi menunjukkan anomali positif simetris dengan puncak 0,50 mGal dan setengah lebar 250 m. Anggap sumbernya bola dengan Δρ = 400 kg/m³. Taksir kedalaman pusat dan jari-jarinya.

Penyelesaian. Kedalaman z₀ = 1,305 · 250 = **326 m**. Massa anomali M = g\_z,maks z₀² / G = 5 × 10⁻⁶ · 326² / 6,674 × 10⁻¹¹ = 7,97 × 10⁹ kg. Volume V = M / Δρ = 1,99 × 10⁷ m³, sehingga R = (3V / 4π)^(1/3) = **168 m**. Catatan: puncak bola berada 326 − 168 = 158 m di bawah permukaan.

```{code-cell} ipython3
z0_t = 1.305 * 250
M_t = 0.50 * MGAL * z0_t**2 / G
R_t = (3 * M_t / 400 / (4 * np.pi)) ** (1/3)
print(f"z₀ = {z0_t:.0f} m, M = {M_t:.2e} kg, R = {R_t:.0f} m, puncak benda pada {z0_t - R_t:.0f} m")
print(f"Cek: puncak anomali model = {gz_bola_np(0.0, z0_t, R_t, 400.0)/MGAL:.2f} mGal")
```

**Soal 3. Konteks Lamongan (diskusi).** Sebuah maar 600 m × 600 m terisi endapan setebal 150 m dengan Δρ = −300 kg/m³. Notebook 01 memberi anomali sekitar **−1,5 mGal**. Mengapa anomali ini hampir tidak terlihat pada XGM2019e yang resolusinya sekitar 4 km? Jawaban yang diharapkan: anomali maar hanya selebar beberapa ratus meter, jauh di bawah resolusi model, sehingga terhaluskan. Data gravitasi terbuka dipakai untuk struktur regional, sedangkan detail maar dicari dari data magnetik.


## Soal latihan (teori)

Soal berikut dikerjakan dengan kertas dan pena, tanpa komputer. Setelah selesai, cocokkan jawaban dengan sel Python pada bagian yang disebutkan.

1. Mengapa medan gravitasi boleh dinyatakan sebagai gradien potensial? Kaitkan jawaban dengan persamaan (3.2) dan (3.3). *(Cocokkan: bagian A.2)*
2. Turunkan **g** dari U = −Gm/r dengan persamaan (3.3), lalu tunjukkan hasilnya sama dengan persamaan (3.1). *(Cocokkan: bagian A.2, sel pertama)*
3. Tunjukkan bahwa U = −Gm/r memenuhi ∇²U = 0 untuk r ≠ 0. Jelaskan dalam satu paragraf mengapa hasil ini penting untuk kontinuasi ke atas. *(Cocokkan: bagian A.4)*
4. Bola homogen berjari-jari R dan densitas ρ. Tanpa menghitung integral, jelaskan mengapa potensial di luar bola sama dengan potensial massa titik di pusatnya. *(Cocokkan: bagian A.2, sel kedua)*
5. Persamaan apa yang dipenuhi potensial di titik pengukuran, dan apa satu akibatnya bagi pengolahan data? *(Cocokkan: bagian A.4)*
6. Mengapa anomali gravitasi ditentukan oleh kontras densitas Δρ, bukan densitas mutlak benda? Berikan satu contoh benda yang memberi anomali negatif di lingkungan gunung api. *(Cocokkan: persamaan 3.8)*
7. Turunkan persamaan (3.10) dari potensial massa titik U = −GM/r dengan g\_z = −∂U/∂z dan sumbu z ke bawah. *(Cocokkan: sel SymPy setelah persamaan 3.11)*
8. Jika kedalaman bola digandakan sementara massanya tetap, berapa kali puncak anomalinya berubah, dan bagaimana lebar anomalinya berubah? *(Cocokkan: grafik pengaruh kedalaman)*
9. Tunjukkan bahwa untuk bola x½ = z₀ √(2^(2/3) − 1), sehingga z₀ ≈ 1,305 x½. Mengapa untuk silinder hasilnya x½ = z₀? *(Cocokkan: sel aturan setengah lebar)*
10. Jelaskan mengapa kubus dan bola bermassa sama memberi anomali yang hampir sama bila letaknya cukup dalam. Apa akibatnya bagi interpretasi? *(Cocokkan: sel prisma)*

## Skenario kegiatan (2 × 50 menit)

| Waktu | Kegiatan dosen | Kegiatan mahasiswa |
| --- | --- | --- |
| 0–10 menit | Apersepsi: mengulang rentang densitas dari pertemuan 1, lalu bertanya "bila gravimeter di atas sebuah maar membaca nilai lebih kecil, apa yang ada di bawahnya?" | Menjawab berpasangan |
| 10–35 menit | Bagian A: dari hukum Newton ke potensial, medan konservatif, persamaan Laplace dan Poisson, superposisi | Menurunkan ulang ∇²(1/r) = 0 untuk r ≠ 0 secara berpasangan |
| 35–55 menit | Bagian B: kontras densitas, menurunkan g\_z bola, rumus silinder dan prisma, Contoh soal 1–2 | Mencatat, mengerjakan contoh soal, mencocokkan dengan sel Python |
| 55–85 menit | Live coding: superposisi massa titik (Notebook 00 bagian 4–5) dan forward model dengan Harmonica (Notebook 01 bagian 1–3) | Mengubah z₀, R, Δρ, menjawab Pertanyaan 1–3 di notebook |
| 85–95 menit | Kuis formatif: soal 1, 5, dan 8 dari Soal latihan | Menjawab kuis tanpa komputer |
| 95–100 menit | Penugasan Latihan 1 | Menulis satu kalimat dasar teori untuk artikel |

Diferensiasi: mahasiswa yang cepat selesai mengerjakan soal 3 Latihan 1 di kelas; mahasiswa yang tertinggal dibantu penjaga reprodusibilitas kelompoknya.

## Latihan 1, rubrik, dan potongan artikel

Latihan 1 dikerjakan individu di akhir Notebook 01 dan dikumpulkan sebagai `Latihan1_NIM.ipynb` sebelum pertemuan 4. Setiap mahasiswa mendapat data berbeda karena seed bilangan acak diganti dengan 4 digit terakhir NIM.

1. Taksir kedalaman dan jari-jari bola dari profil berderau dengan aturan setengah lebar.
2. Tunjukkan ketidakunikan: dua pasangan (R, Δρ) yang memberi puncak sama pada kedalaman sama.
3. Tentukan kedalaman ketika kubus dan bola bermassa sama berbeda kurang dari 1%.

| Kriteria | Bobot | 4 Sangat baik | 3 Baik | 2 Cukup | 1 Kurang |
| --- | --- | --- | --- | --- | --- |
| Kebenaran fisis | 40% | Taksiran z₀ dan R bergalat < 10%, satuan benar | Galat 10–20% | Galat > 20% atau satuan keliru | Tidak dikerjakan |
| Ketidakunikan | 25% | Grafik dua model berimpit dan dijelaskan dengan prinsip massa ekuivalen | Grafik benar, penjelasan dangkal | Grafik saja | Tidak ada |
| Reprodusibilitas | 20% | Notebook jalan dari awal tanpa error | Perlu perbaikan kecil | Sebagian sel gagal | Tidak dapat dijalankan |
| Kualitas gambar | 15% | Sumbu, satuan, legenda lengkap | Kurang satu unsur | Kurang beberapa unsur | Tidak informatif |

Potongan artikel: setiap kelompok menulis satu paragraf subbab Dasar Teori tentang medan gravitasi dan persamaan Laplace (100–150 kata, minimal 2 rujukan buku teks), lalu menyimpannya di dokumen draft kelompok. Paragraf ini dilengkapi dengan teori magnetik pada pertemuan 5.


## Tugas

- [ ] **Individu:** Latihan 1 di akhir Notebook 01 (lihat di atas), dikumpulkan sebelum pertemuan 4.
- [ ] **Individu, soal latihan teori:** kerjakan soal 2, 3, 4, 7, dan 9 dengan tulisan tangan, lalu cocokkan dengan sel Python modul ini.

Belajar mandiri: Blakely (1995) bab 1–3 tentang potensial, fungsi harmonik, dan medan benda sederhana.

## Rujukan

- Blakely, R. J. (1995). *Potential Theory in Gravity and Magnetic Applications*. Cambridge University Press.
- Telford, W. M., Geldart, L. P., & Sheriff, R. E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
- Hinze, W. J., von Frese, R. R. B., & Saad, A. H. (2013). *Gravity and Magnetic Exploration*. Cambridge University Press.
- Nagy, D., Papp, G., & Benedek, J. (2000). The gravitational potential and its derivatives for the prism. *Journal of Geodesy*, 74, 552–560.
- [Harmonica, Fatiando a Terra](https://www.fatiando.org/harmonica)
