"""Worked twins for the Physics II potential questions: the same type of question with other numbers, solved in steps.

potential.py puts each one on its question as `twin`; the site shows them as slides, twin first, then the real question
(#/college-physics-2/duo). Keys are the numbers in the potential set: 1-80 for the MC, "P1"-"P11" for the problems.
Written for this site, not from the teacher. `chk` holds (formula, value stated in the text); check() recomputes each.
"""
from math import acos, cos, degrees, hypot, pi, radians, sin, sqrt  # used by the chk formulas

ENV = dict(k=9e9, e0=8.85e-12, mu0=4e-7 * pi, me=9.11e-31, mp=1.67e-27, e=1.6e-19, c=3e8, h=6.63e-34, pi=pi, sqrt=sqrt,
           sin=lambda d: sin(radians(d)), cos=lambda d: cos(radians(d)), acos=lambda x: degrees(acos(x)), hypot=hypot)
TWINS = {}


def T(key, q, steps, answer, tip, chk=(), fig=False):
    """fig=True: the twin uses the real question's figure."""
    TWINS[key] = {"q": q, "steps": steps, "answer": answer, "tip": tip, "fig": fig, "chk": chk}


# ---------- Exact matches ----------
T(1, r"A −4.0 C charge is 20 m from a +3.0 C charge. What is the electrostatic force on the negative charge?",
  [r"Rumus Coulomb: $F = k\frac{|q_1q_2|}{r^2}$. Tanda minus dipakai buat arah aja, jangan dimasukin ke rumus.",
   r"Masukin angka: $F = 9\times10^9\cdot\frac{4.0\cdot3.0}{20^2} = 2.7\times10^8$ N.",
   r"Arah: beda tanda = tarik-menarik, jadi gayanya **menuju** muatan positif."],
  r"$2.7\times10^8$ N, toward the positive charge", r"Jaraknya jangan lupa dikuadratin.", [("k*12/20**2", 2.7e8)])
T(2, r"A glass rod and a copper rod contain a similar number of electrons. Why does only the copper conduct electricity?",
  [r"Jumlah elektron total gak nentuin apa-apa: di kaca elektronnya banyak juga, tapi terikat kuat di atomnya.",
   r"Di tembaga, sebagian elektron luar lepas dari atomnya dan bebas jalan ke seluruh logam.",
   r"Proton gak pernah ikut jalan, dia diam di inti atom."],
  r"Copper has many **nearly free electrons**; glass has almost none", r"Bedain “electrons” (semua) sama “nearly free electrons” (yang bisa jalan).")
T(3, r"Identical point charges $Q = 60$ μC are placed at the four corners of a 6.0 m × 8.0 m rectangle. What is the magnitude of the force on any one of them?",
  [r"Hitung $kQ^2$ sekali aja: $9\times10^9(60\times10^{-6})^2 = 32.4$ N·m².",
   r"Dua tetangga: $32.4/6^2 = 0.90$ N dan $32.4/8^2 = 0.506$ N, saling tegak lurus.",
   r"Diagonalnya $\sqrt{6^2+8^2} = 10$ m: $32.4/10^2 = 0.324$ N. Pecah: $0.324\cdot0.8 = 0.259$ N (searah sisi 8 m) dan $0.324\cdot0.6 = 0.194$ N (searah sisi 6 m).",
   r"Jumlahin per arah: $0.506 + 0.259 = 0.765$ N dan $0.90 + 0.194 = 1.094$ N.",
   r"$F = \sqrt{0.765^2 + 1.094^2} = 1.3$ N."],
  r"1.3 N", r"Tiga muatan lain = tiga gaya. Yang diagonal harus dipecah dulu, gak boleh langsung dijumlah.",
  [("hypot(32.4/64+.324*.8, 32.4/36+.324*.6)", 1.3), ("k*(60e-6)**2", 32.4)])
T(4, r"A charge $Q$ is at the origin and a charge $3Q$ is on the $x$ axis at $x = +6.0$ m. If $Q = 80$ μC, what is the magnitude of the force on a charge $-Q$ on the $y$ axis at $y = +8.0$ m?",
  [r"$kQ^2 = 9\times10^9(80\times10^{-6})^2 = 57.6$ N·m².",
   r"Dari $Q$ (jarak 8 m): $57.6/64 = 0.90$ N, ditarik ke origin, jadi arah $-y$.",
   r"Dari $3Q$: jarak $\sqrt{6^2+8^2} = 10$ m, $3\cdot57.6/100 = 1.73$ N ke arah $(6, 0)$. Pecah: $x$: $1.73\cdot0.6 = +1.04$; $y$: $-1.73\cdot0.8 = -1.38$.",
   r"Total: $(+1.04,\ -0.90-1.38) = (1.04,\ -2.28)$ N, jadi $F = \sqrt{1.04^2+2.28^2} = 2.5$ N."],
  r"2.5 N", r"Gambar panahnya dulu. Muatan yang ditanya negatif, jadi dia **ditarik** ke dua-duanya.",
  [("hypot(1.728*.6, .9+1.728*.8)", 2.5), ("3*k*(80e-6)**2/100", 1.73)])
T(5, r"A particle with charge 4 μC is at the origin. Two identical 4 μC particles are placed 3 m from the origin, one on the $x$ axis and one on the $y$ axis. What is the magnitude of the force on the particle at the origin?",
  [r"Gaya dari satu muatan: $F_1 = 9\times10^9\frac{(4\times10^{-6})^2}{3^2} = 1.6\times10^{-2}$ N. Yang satunya sama besar.",
   r"Satu dorong di arah $x$, satu di arah $y$: tegak lurus, jadi pakai Pythagoras.",
   r"$F = \sqrt2\,F_1 = 2.3\times10^{-2}$ N."],
  r"$2.3\times10^{-2}$ N", r"Dua gaya sama besar dan tegak lurus: kali $\sqrt2$, bukan kali 2.", [("sqrt(2)*k*(4e-6)**2/9", 2.3e-2)])
T(6, r"Two particles with charge $+Q$ are at the bottom corners of an equilateral triangle. A particle with charge $-q$ is at the top corner. What is the direction of the total force on $-q$?",
  [r"$-q$ ditarik ke pojok kiri bawah **dan** ke pojok kanan bawah, sama kuat.",
   r"Bagian ke kiri dan ke kanan saling hapus karena simetris.",
   r"Yang sisa cuma bagian ke bawah."],
  r"Straight down, perpendicular to the bottom side", r"Cari simetrinya dulu: yang berlawanan hilang, yang searah nambah.")
T(7, r"A uniformly charged spherical shell has radius 10 cm. A particle $q$ feels a force $F$ when it is 20 cm from the center. What force does it feel (a) 40 cm and (b) 5 cm from the center?",
  [r"Di luar: kulit bola dianggap muatan titik di pusatnya. Jarak 2×, gaya jadi $\frac{1}{2^2}$: $F/4$.",
   r"5 cm itu **di dalam** kulit (radius 10 cm). Shell theorem: di dalam, tarikan dari semua sisi saling hapus.",
   r"Jadi di dalam gayanya 0, di titik mana pun, bukan cuma di pusat."],
  r"(a) $F/4$; (b) 0", r"Cek dulu titiknya di dalam atau di luar kulit.")
T(8, r"A uniform electric field of 500 N/C makes an angle of 30° with the dipole moment of an electric dipole. If the torque is $4.0\times10^{-7}$ N·m, what is the dipole moment?",
  [r"Rumus torsi dipol: $\tau = pE\sin\theta$.",
   r"Balik rumusnya: $p = \frac{\tau}{E\sin\theta}$.",
   r"$p = \frac{4.0\times10^{-7}}{500\cdot0.5} = 1.6\times10^{-9}$ C·m."],
  r"$1.6\times10^{-9}$ C·m", r"Torsi pakai **sin**, energi pakai **cos**. Kalkulator harus mode derajat.", [("4e-7/(500*sin(30))", 1.6e-9)])
T(9, r"An isolated point charge produces a field of magnitude $E$ at a point 3 m away. What is the field 1 m away?",
  [r"Medan muatan titik: $E \propto \frac{1}{r^2}$.", r"Jaraknya jadi $\frac13$, jadi medannya $3^2 = 9$ kali."],
  r"$9E$", r"Makin dekat makin besar, dan perbandingannya dikuadratin.")
T(10, r"A charge $Q = 4.0$ nC is spread uniformly along a semicircle of radius $a = 0.10$ m. What is the force on a charge $q = 2.0$ μC at the center?",
  [r"Panjang setengah lingkaran $\pi a$, jadi $\lambda = \frac{Q}{\pi a}$.",
   r"Tiap potongan kecil bikin medan $\frac{k\lambda\,d\theta}{a}$. Bagian sampingnya saling hapus, sisanya $\int_0^\pi \sin\theta\,d\theta = 2$.",
   r"Jadi $E = \frac{2k\lambda}{a} = \frac{2kQ}{\pi a^2}$, dan $F = qE$.",
   r"$F = \frac{2\cdot9\times10^9\cdot2.0\times10^{-6}\cdot4.0\times10^{-9}}{\pi(0.10)^2} = 4.6\times10^{-3}$ N."],
  r"$4.6\times10^{-3}$ N", r"Faktor 2 dari integral sinus, $\pi$ dari panjang busur. Satuannya harus $1/a^2$.", [("2*k*2e-6*4e-9/(pi*.01)", 4.6e-3)])
T(11, r"The diagram shows the field lines between two charged plates. An electron is placed at X and then at Y. Compare the two forces.",
  [r"Di antara dua pelat garisnya lurus, sejajar, jaraknya rata: artinya medan **seragam**.",
   r"$F = qE$. $q$ sama dan $E$ sama, jadi besar gayanya sama di X dan Y.",
   r"Panah medannya ke atas. Elektron negatif, jadi gayanya berlawanan: ke bawah."],
  r"Same magnitude and same direction (down, opposite to the field)", r"Garis rapat = medan kuat. Jarak garis rata = medan sama di mana-mana.", fig=True)
T("P1", r"Two particles with charges $q_1 = 2.00$ nC and $q_2 = 18.0$ nC are 0.800 m apart. Where on the line between them is the total electric field zero?",
  [r"Dua-duanya positif, jadi di antara mereka medannya berlawanan arah. Titik nolnya di situ, lebih dekat ke $q_1$ yang kecil.",
   r"**Applying** the superposition principle, di titik yang jaraknya $d$ dari $q_1$: $E = \frac{kq_1}{d^2} - \frac{kq_2}{(x-d)^2} = 0$.",
   r"Akarin dua sisi: $\frac{x-d}{d} = \sqrt{\frac{q_2}{q_1}}$, jadi $d = \frac{x}{1+\sqrt{q_2/q_1}}$.",
   r"**Substituting** $x = 0.800$ m, $q_1 = 2.00$ nC, $q_2 = 18.0$ nC: $d = \frac{0.800}{1+\sqrt{18.0/2.00}} = \frac{0.800}{4}$.",
   r"∴ $d = 0.200$ m dari $q_1$ (0.600 m dari $q_2$)."],
  r"0.200 m from $q_1$ (0.600 m from $q_2$)", r"Langsung akarin, gak usah buka persamaan kuadrat.", [("2/.2**2", 18/.6**2)])
T("P2", r"A positively charged rod of length $L = 0.300$ m with linear charge density $\lambda = 4.00$ μC/m lies along the $x$ axis from the origin (figure). Find the electric field at P, 0.500 m from the origin.",
  [r"Potong batang jadi potongan kecil: $dq = \lambda\,dr$, jaraknya ke P adalah $x - r$.",
   r"**Applying** Coulomb's law ke tiap potongan, lalu diintegralin: $E = \int_0^L \frac{k\lambda\,dr}{(x-r)^2} = k\lambda\left(\frac{1}{x-L} - \frac1x\right)$.",
   r"**Substituting** $\lambda = 4.00\times10^{-6}$ C/m, $L = 0.300$ m, $x = 0.500$ m: $E = 9\times10^9(4.00\times10^{-6})\left(\frac{1}{0.200} - \frac{1}{0.500}\right)$.",
   r"∴ $E = 1.08\times10^5$ N/C, arah $+x$ (batang positif, P di kanannya)."],
  r"$1.08\times10^5$ N/C in the $+x$ direction", r"$x - L$ = jarak P ke ujung batang yang dekat, $x$ = jarak ke ujung yang jauh.", [("k*4e-6*(1/.2-1/.5)", 1.08e5)], fig=True)
T(12, r"A constant field $\vec E = (2\hat i + 5\hat j)$ N/C goes through a surface with area $\vec A = (6\hat j + 3\hat k)$ m². What is the magnitude of the flux?",
  [r"Flux medan konstan = dot product: $\Phi = \vec E\cdot\vec A$.",
   r"Kaliin komponen yang sama: $\hat i$: $2\cdot0$; $\hat j$: $5\cdot6$; $\hat k$: $0\cdot3$.",
   r"$\Phi = 0 + 30 + 0 = 30$ N·m²/C."],
  r"30 N·m²/C", r"Komponen yang gak punya pasangan hasilnya 0. Gak perlu ngitung sudut.")
T(13, r"A particle with charge $-Q$ is placed outside a large neutral conducting sheet. Inside the sheet, what is the direction of the field produced by the charges on its surface?",
  [r"Di dalam konduktor medan **total** = 0.",
   r"Medan dari $-Q$ arahnya **menuju** $Q$.",
   r"Biar totalnya nol, medan dari muatan permukaan harus kebalikannya: **menjauhi** $Q$."],
  r"Away from $Q$", r"Yang ditanya medan dari muatan permukaan aja, bukan medan total (yang nol).")
T(14, r"A long wire with +5.0 pC/m runs along the axis of a hollow metal cylinder (inner radius 1.0 cm, outer radius 2.5 cm) with a net charge of −15.0 pC/m. What is the magnitude of the field 4.0 cm from the axis?",
  [r"4.0 cm ada di luar silinder, jadi silinder Gauss ngurung **dua-duanya**.",
   r"$\lambda = 5.0 - 15.0 = -10.0$ pC/m.",
   r"Medan garis panjang: $E = \frac{2k|\lambda|}{r} = \frac{2\cdot9\times10^9\cdot10.0\times10^{-12}}{0.040} = 4.5$ N/C."],
  r"4.5 N/C", r"Garis panjang pakai $1/r$, bukan $1/r^2$. Tandanya ikut waktu ngejumlah $\lambda$.", [("2*k*10e-12/.04", 4.5)])
T(15, r"A spherical conducting shell has a net charge of +6 nC. A particle with charge −2 nC is at the center of its cavity. What are the charges on the inner and outer surfaces?",
  [r"Di dalam logam $E = 0$, jadi permukaan dalam harus ngehapus muatan di tengah: $+2$ nC.",
   r"Total di kulit tetap +6 nC: luar = $6 - 2 = +4$ nC."],
  r"Inner +2 nC, outer +4 nC", r"Dalam = kebalikan muatan di tengah. Luar = total − dalam.")
T(16, r"Charge of uniform density 80 nC/m³ fills a long nonconducting cylindrical rod (radius 5.0 cm). What is the magnitude of the potential difference between points 1.0 cm and 3.0 cm from the axis?",
  [r"Dua titiknya di **dalam** batang: $E = \frac{\rho r}{2\varepsilon_0}$ (dari hukum Gauss).",
   r"Integralin: $|\Delta V| = \int_{r_A}^{r_B} E\,dr = \frac{\rho}{4\varepsilon_0}(r_B^2 - r_A^2)$.",
   r"$\frac{80\times10^{-9}}{4\cdot8.85\times10^{-12}}(0.030^2 - 0.010^2) = 2260\cdot8.0\times10^{-4} = 1.8$ V."],
  r"1.8 V", r"Kuadratin dulu, baru dikurangin. Radius batangnya cuma buat ngecek titiknya di dalam.", [("80e-9/(4*e0)*(.03**2-.01**2)", 1.8)])
T(17, r"It takes 600 J of work to carry a 15 C charge from one point to another. What is the potential difference?",
  [r"Beda potensial = kerja per muatan: $\Delta V = \frac{W}{q}$.", r"$\Delta V = \frac{600}{15} = 40$ V."],
  r"40 V", r"Volt = joule per coulomb. Jalurnya gak ngaruh.", [("600/15", 40)])
T(18, r"The graph shows $E_x$ as a function of position. If $E_{xs} = 80$ N/C, what is the potential difference $V(3) - V(0)$ between $x = 0$ and $x = 3$ m?",
  [r"$\Delta V = -\int E_x\,dx$ = minus luas di bawah grafik.",
   r"Dari 0 sampai 3 m grafiknya segitiga di **bawah** sumbu: alas 3 m, tinggi 80. Luas = $-\frac12\cdot3\cdot80 = -120$.",
   r"$\Delta V = -(-120) = +120$ V."],
  r"+120 V", r"Luas di bawah sumbu itu negatif, terus kena minus lagi dari rumus.", [(".5*3*80", 120)], fig=True)
T(19, r"A charge of $4.0\times10^{-8}$ C is fixed at the origin. A charge of $-3.0\times10^{-8}$ C moves from $x = 2.0$ cm to $y = 5.0$ cm. What is the change in potential energy?",
  [r"$U = \frac{kq_1q_2}{r}$. Yang penting cuma **jarak** ke origin, arah sumbunya gak ngaruh.",
   r"$kq_1q_2 = 9\times10^9(4.0\times10^{-8})(-3.0\times10^{-8}) = -1.08\times10^{-5}$ J·m.",
   r"$\Delta U = -1.08\times10^{-5}\left(\frac{1}{0.050} - \frac{1}{0.020}\right) = -1.08\times10^{-5}(20 - 50) = +3.2\times10^{-4}$ J."],
  r"$+3.2\times10^{-4}$ J", r"Cek tanda: beda tanda = tarik-menarik, dijauhin butuh energi, jadi $\Delta U$ positif.",
  [("k*4e-8*-3e-8*(1/.05-1/.02)", 3.2e-4)])
T("P3", r"On a line, a +5.0 nC charge is at 0 and a −5.0 nC charge at 3.0 cm. A dust particle ($m = 2.0\times10^{-9}$ kg, $q_0 = 1.0$ nC) starts from rest at a (1.0 cm) and moves to b (2.0 cm). What is its speed at b?",
  [r"**Applying** superposition of potentials: $V = \frac{kq}{r_1} - \frac{kq}{r_2}$ ($r_1$ = jarak ke muatan +, $r_2$ = jarak ke muatan −).",
   r"**Substituting** $q = 5.0\times10^{-9}$ C, di a $r_1 = 0.010$ m dan $r_2 = 0.020$ m: $V_a = 9\times10^9(5.0\times10^{-9})\left(\frac{1}{0.010} - \frac{1}{0.020}\right) = 2250$ V. Di b jaraknya kebalik: $V_b = -2250$ V.",
   r"**Applying** conservation of energy: $\frac12mv^2 = q_0(V_a - V_b)$, jadi $v = \sqrt{\frac{2q_0(V_a - V_b)}{m}}$.",
   r"**Substituting** $q_0 = 1.0\times10^{-9}$ C, $V_a - V_b = 4500$ V, $m = 2.0\times10^{-9}$ kg: $v = \sqrt{\frac{2(1.0\times10^{-9})(4500)}{2.0\times10^{-9}}}$.",
   r"∴ $v = 67$ m/s."],
  r"67 m/s", r"Potensial itu angka biasa (bukan vektor): tinggal dijumlah sama tandanya.",
  [("k*5e-9*(100-50)", 2250), ("sqrt(2*1e-9*4500/2e-9)", 67)])
T(20, r"In the circuit shown, determine the energy stored in $C_2$ when $C_1 = 20$ μF, $C_2 = 6$ μF, $C_3 = 14$ μF and $V_0 = 24$ V.",
  [r"$C_2$ dan $C_3$ paralel: $6 + 14 = 20$ μF.",
   r"Seri sama $C_1$: $C = \frac{20\cdot20}{20+20} = 10$ μF. Muatan total $Q = 10\cdot24 = 240$ μC.",
   r"Tegangan di $C_2$ (dan $C_3$): $V = \frac{240}{20} = 12$ V.",
   r"$U_2 = \frac12C_2V^2 = \frac12(6\times10^{-6})(12)^2 = 4.3\times10^{-4}$ J = 0.43 mJ."],
  r"0.43 mJ", r"Jangan pakai $V_0$ langsung. Cari dulu tegangan di $C_2$ sendiri.", [(".5*6e-6*144", 4.3e-4)], fig=True)
T(21, r"The radius of an isolated spherical conductor is tripled. What happens to its capacitance?",
  [r"Potensial bola: $V = \frac{kQ}{R}$.", r"$C = \frac{Q}{V} = \frac{R}{k} = 4\pi\varepsilon_0R$.", r"$R$ jadi 3×, $C$ juga jadi 3×."],
  r"It becomes 3 times as large", r"Kapasitansi cuma tergantung bentuk dan ukuran, bukan $Q$ atau $V$.")
T(22, r"A parallel-plate capacitor has a plate area of 0.20 m² and a separation of 0.50 mm. The charge on each plate is $4.0\times10^{-6}$ C. What is the energy density in its field?",
  [r"$\sigma = \frac{Q}{A} = \frac{4.0\times10^{-6}}{0.20} = 2.0\times10^{-5}$ C/m².",
   r"$E = \frac{\sigma}{\varepsilon_0}$, jadi $u = \frac12\varepsilon_0E^2 = \frac{\sigma^2}{2\varepsilon_0}$.",
   r"$u = \frac{(2.0\times10^{-5})^2}{2\cdot8.85\times10^{-12}} = 23$ J/m³."],
  r"23 J/m³", r"Jarak pelatnya jebakan: gak kepake.", [("(4e-6/.2)**2/(2*e0)", 23)])
T(23, r"$C_1$ is charged by a battery until each plate holds $6.0\times10^{-8}$ C. It is then disconnected and joined to uncharged $C_2$ and $C_3$ as shown. The charge on $C_1$ becomes $2.5\times10^{-8}$ C. What are the charges on $C_2$ and $C_3$?",
  [r"Baterai udah dilepas, jadi muatan total tetap.",
   r"Yang pindah dari $C_1$: $6.0 - 2.5 = 3.5$ (dalam $10^{-8}$ C).",
   r"$C_2$ dan $C_3$ **seri**, jadi muatannya sama: masing-masing $3.5\times10^{-8}$ C, bukan dibagi dua."],
  r"$q_2 = q_3 = 3.5\times10^{-8}$ C", r"Seri = muatan sama. Paralel baru muatannya dibagi.", fig=True)
T("P4", r"$C_1 = 4.0$ μF and $C_2 = 12$ μF are connected in series to $V_{ab} = 24$ V. Find (a) the equivalent capacitance and (b) the charge and potential difference for each capacitor.",
  [r"(a) **Applying** the series rule: $\frac1C = \frac{1}{C_1} + \frac{1}{C_2}$, jadi $C = \frac{C_1C_2}{C_1+C_2}$.",
   r"**Substituting** $C_1 = 4.0$ μF, $C_2 = 12$ μF: $C = \frac{4.0\cdot12}{4.0+12}$. ∴ $C = 3.0$ μF.",
   r"(b) **Applying** $Q = CV$. Seri, jadi muatannya sama: $Q_1 = Q_2 = CV_{ab}$, lalu $V_1 = \frac{Q}{C_1}$ dan $V_2 = \frac{Q}{C_2}$.",
   r"**Substituting** $C = 3.0$ μF, $V_{ab} = 24$ V: $Q = 3.0\cdot24 = 72$ μC, $V_1 = \frac{72}{4.0}$, $V_2 = \frac{72}{12}$.",
   r"∴ $Q_1 = Q_2 = 72$ μC, $V_1 = 18$ V, $V_2 = 6.0$ V. Cek: $18 + 6 = 24$ V ✓"],
  r"(a) 3.0 μF; (b) $Q_1 = Q_2 = 72$ μC, $V_1 = 18$ V, $V_2 = 6.0$ V", r"Seri: $Q$ sama, $V$ dibagi. Yang $C$-nya kecil dapet $V$ besar.", [("1/(1/4+1/12)", 3), ("72/4+72/12", 24)], fig=True)
T("P5", r"$C_1 = 4.0$ μF and $C_2 = 12$ μF are connected in parallel to $V_{ab} = 24$ V. Find (a) the equivalent capacitance and (b) the charge and potential difference for each capacitor.",
  [r"(a) **Applying** the parallel rule: $C = C_1 + C_2$.",
   r"**Substituting** $C_1 = 4.0$ μF, $C_2 = 12$ μF: $C = 4.0 + 12$. ∴ $C = 16$ μF.",
   r"(b) **Applying** $Q = CV$. Paralel, jadi tegangannya sama: $V_1 = V_2 = V_{ab}$, lalu $Q_1 = C_1V_{ab}$ dan $Q_2 = C_2V_{ab}$.",
   r"**Substituting** $V_{ab} = 24$ V: $Q_1 = 4.0\cdot24$, $Q_2 = 12\cdot24$.",
   r"∴ $V_1 = V_2 = 24$ V, $Q_1 = 96$ μC, $Q_2 = 288$ μC."],
  r"(a) 16 μF; (b) $V_1 = V_2 = 24$ V, $Q_1 = 96$ μC, $Q_2 = 288$ μC", r"Paralel: $V$ sama, $Q$ dibagi. Kebalikan dari seri.", [("4*24", 96), ("12*24", 288)], fig=True)
T(24, r"A uniform magnetic field is directed into the page. A charged particle moving in the page follows a **counterclockwise** spiral of decreasing radius. What can you say about its charge and speed?",
  [r"Tes pakai muatan positif: $\vec B$ masuk halaman, $\vec v$ ke kanan. $\vec v\times\vec B$ arahnya ke atas, yaitu ke **kiri** dari arah gerak.",
   r"Belok kiri terus = berlawanan jarum jam. Cocok, jadi muatannya positif.",
   r"$r = \frac{mv}{|q|B}$: radius mengecil, jadi $v$ mengecil."],
  r"Positive and slowing down", r"Arah putaran kasih tau tanda muatan. Radius kasih tau kecepatannya.")
T(25, r"A loop with magnetic dipole moment $8.0\times10^{-4}$ A·m² is aligned with a 0.25 T field. How much work must you do to turn it so that the moment points **opposite** to the field?",
  [r"$U = -\mu B\cos\theta$.", r"Awal (0°): $U = -\mu B$. Akhir (180°): $U = +\mu B$.",
   r"$W = \Delta U = \mu B - (-\mu B) = 2\mu B = 2(8.0\times10^{-4})(0.25) = 4.0\times10^{-4}$ J."],
  r"$4.0\times10^{-4}$ J", r"Selalu akhir − awal. Tegak lurus itu $\cos90^\circ = 0$, jadi $U = 0$ di situ.", [("2*8e-4*.25", 4e-4)])
T(26, r"In a velocity selector $E$ is fixed, and a field $B$ selects particles of a certain mass and energy. What field selects particles of equal mass but **three times** the energy?",
  [r"Yang lolos: gaya listrik = gaya magnet, $qE = qvB$, jadi $v = \frac{E}{B}$.",
   r"$K = \frac12mv^2$: energi 3× berarti $v$ jadi $\sqrt3$×.",
   r"$B = \frac{E}{v}$, jadi $B' = \frac{B}{\sqrt3} = 0.58B$."],
  r"$0.58B$", r"Makin cepat partikelnya, makin **kecil** $B$ yang dibutuhin.", [("1/sqrt(3)", .58)])
T(27, r"You are facing a loop that carries a counterclockwise current of 2.0 A around an area of $4.0\times10^{-2}$ m². What is its magnetic dipole moment?",
  [r"$\mu = IA = 2.0\cdot0.040 = 0.080$ A·m².",
   r"Arah: lengkungin jari tangan kanan ngikutin arus. Berlawanan jarum jam, jempol nunjuk ke arah lu: keluar halaman."],
  r"0.080 A·m², out of the page", r"Searah jarum jam = masuk halaman, berlawanan = keluar.", [("2*.04", .08)])
T("P6", r"A **proton** ($q = 1.60\times10^{-19}$ C, $m = 1.67\times10^{-27}$ kg) at A moves straight up at $2.0\times10^5$ m/s, then follows a semicircle to B, 8.0 cm to the right of A. Find (a) the magnitude and direction of the magnetic field and (b) the time from A to B.",
  [r"8.0 cm itu diameter, jadi $r = 0.040$ m.",
   r"(a) **Applying** Newton's second law, gaya magnet = gaya sentripetal: $|q|vB = \frac{mv^2}{r}$, jadi $B = \frac{mv}{|q|r}$.",
   r"**Substituting** $m = 1.67\times10^{-27}$ kg, $v = 2.0\times10^5$ m/s, $|q| = 1.60\times10^{-19}$ C, $r = 0.040$ m: $B = \frac{1.67\times10^{-27}\cdot2.0\times10^5}{1.60\times10^{-19}\cdot0.040}$.",
   r"Arah: di A geraknya ke atas dan harus didorong ke kanan. Buat muatan positif, $\vec v\times\vec B$ ke kanan kalau $\vec B$ **keluar** halaman.",
   r"∴ $B = 5.2\times10^{-2}$ T, keluar halaman (out of the page).",
   r"(b) **Applying** kecepatan tetap sepanjang setengah lingkaran: $t = \frac{\pi r}{v}$.",
   r"**Substituting** $r = 0.040$ m, $v = 2.0\times10^5$ m/s: $t = \frac{\pi\cdot0.040}{2.0\times10^5}$. ∴ $t = 6.3\times10^{-7}$ s."],
  r"(a) $5.2\times10^{-2}$ T, out of the page; (b) $6.3\times10^{-7}$ s", r"Kalau partikelnya **elektron**, arah $\vec B$ dibalik.",
  [("mp*2e5/(e*.04)", 5.2e-2), ("pi*.04/2e5", 6.3e-7)])
T(28, r"Two long parallel wires repel each other with a force $F$ per unit length. One current is doubled, the other is tripled, and the separation is halved. What is the new force per unit length?",
  [r"$\frac FL = \frac{\mu_0I_1I_2}{2\pi d}$: sebanding sama $I_1I_2$, terbalik sama $d$.",
   r"Arus: $2\cdot3 = 6$×. Jarak setengah: 2×.", r"Total $6\cdot2 = 12$×."],
  r"$12F$", r"Jaraknya pangkat **satu**, bukan kuadrat kayak Coulomb.")
T(29, r"Two parallel wires, 6 cm apart, carry currents of 3 A and 5 A in the **same** direction. What is the force per unit length?",
  [r"$\frac{\mu_0}{2\pi} = 2\times10^{-7}$, jadi $\frac FL = \frac{2\times10^{-7}\cdot3\cdot5}{0.06} = 5\times10^{-5}$ N/m.",
   r"Arus searah = tarik-menarik."],
  r"$5\times10^{-5}$ N/m, attractive", r"Kebalikan dari muatan: arus **searah** tarik, **berlawanan** tolak.", [("mu0*15/(2*pi*.06)", 5e-5)])
T(30, r"A conducting hollow cylinder (inner radius 2.0 mm, outer radius 4.0 mm) carries 60 A spread uniformly over its cross section. What is $\oint\vec B\cdot d\vec s$ around a circle of radius 3.0 mm centered on the axis?",
  [r"Hukum Ampère: $\oint\vec B\cdot d\vec s = \mu_0I_{enc}$. Cari arus yang **di dalam** lingkaran.",
   r"Arus rata per luas: $I_{enc} = 60\cdot\frac{3^2-2^2}{4^2-2^2} = 60\cdot\frac{5}{12} = 25$ A.",
   r"$\mu_0I_{enc} = 4\pi\times10^{-7}\cdot25 = 3.1\times10^{-5}$ T·m = 31 μT·m."],
  r"31 μT·m", r"Perbandingan luas (radius kuadrat), dan lubang tengahnya dikurangin di atas dan di bawah.", [("mu0*60*5/12", 3.1e-5)])
T(31, r"Which graph gives the magnitude of the magnetic field **inside** a thick straight wire with a uniform current, as a function of the distance $r$ from its center?",
  [r"Di dalam kawat: $I_{enc} = I\frac{r^2}{a^2}$.",
   r"$B\cdot2\pi r = \mu_0I_{enc}$, jadi $B = \frac{\mu_0Ir}{2\pi a^2}$.",
   r"$B \propto r$: garis lurus dari nol, grafik II."],
  r"Graph II", r"Tulis rumus $B$ dulu, baru cocokin bentuknya. Cek kawatnya tebal (di dalam) atau di luar.", fig=True)
T(32, r"A **solid** cylindrical wire of radius $b$ carries a current spread uniformly over its cross section. Describe the graph of $B$ against the distance $r$ from the center.",
  [r"Di dalam ($r < b$): arus yang kekurung nambah, $B \propto r$, garis lurus naik dari nol.",
   r"Di permukaan ($r = b$): $B$ paling besar.", r"Di luar ($r > b$): semua arus udah kekurung, $B \propto \frac1r$, turun."],
  r"A straight rise from 0 up to $r = b$, then a $1/r$ fall",
  r"Kalau tengahnya **bolong**, tanya dulu: di lubang ada arus yang kekurung gak? Bikin per daerah.")
T(33, r"A long straight wire carrying a 5.0 A current passes through a doorway 2.0 m high and 1.0 m wide. What is $\oint\vec B\cdot d\vec s$ around the door frame?",
  [r"Hukum Ampère: hasilnya cuma tergantung arus yang nembus bingkai.",
   r"$\mu_0I = 4\pi\times10^{-7}\cdot5.0 = 6.3\times10^{-6}$ T·m."],
  r"$6.3\times10^{-6}$ T·m", r"Ukuran pintunya jebakan, gak kepake.", [("mu0*5", 6.3e-6)])
T(34, r"Use the figure, but suppose the Amperian loop is traced in the **opposite** direction (clockwise). What is the sign of the contribution of each current to $\oint\vec B\cdot d\vec s$?",
  [r"Tangan kanan: jari ngikutin loop, jempol = arah arus yang positif. Loop searah jarum jam, jempol masuk halaman.",
   r"$i_1$ keluar halaman (titik) dan di dalam loop: −.", r"$i_2$ masuk halaman (silang) dan di dalam loop: +.",
   r"$i_3$ di luar loop: 0."],
  r"$i_1$ −, $i_2$ +, $i_3$ 0", r"Lihat panah loop-nya dulu. Kalau arah loop dibalik, semua tanda ikut kebalik.", fig=True)
T(35, r"Two long wires pass through a window. One carries 6.0 A into the room, the other 2.0 A out. What is the magnitude of $\oint\vec B\cdot d\vec s$ around the frame?",
  [r"Arahnya berlawanan, jadi dikurangin: $I_{enc} = 6.0 - 2.0 = 4.0$ A.", r"$\mu_0\cdot4.0 = 5.0\times10^{-6}$ T·m."],
  r"$5.0\times10^{-6}$ T·m", r"Arus **bersih**: beda arah dikurangin, searah dijumlahin.", [("mu0*4", 5.0e-6)])
T("P7", r"A long cylindrical conductor of radius $a = 1.50$ cm carries a uniform current of 90 A. What is the magnitude of the magnetic field at radial distance (a) 0, (b) 0.50 cm, (c) 1.50 cm and (d) 3.00 cm?",
  [r"**Applying** Ampère's law: $\oint\vec B\cdot d\vec s = \mu_0I_{enc}$, jadi $B\cdot2\pi r = \mu_0I_{enc}$.",
   r"(a) Di $r = 0$ gak ada arus yang kekurung, $I_{enc} = 0$. ∴ $B = 0$.",
   r"(b) Di dalam kawat $I_{enc} = I\frac{r^2}{a^2}$, jadi $B = \frac{\mu_0Ir}{2\pi a^2}$.",
   r"**Substituting** $\frac{\mu_0}{2\pi} = 2\times10^{-7}$ T·m/A, $I = 90$ A, $r = 0.0050$ m, $a = 0.0150$ m: $B = \frac{2\times10^{-7}\cdot90\cdot0.0050}{0.0150^2}$. ∴ $B = 4.0\times10^{-4}$ T.",
   r"(c) Di permukaan $I_{enc} = I$ dan $r = a$, jadi $B = \frac{\mu_0I}{2\pi a}$.",
   r"**Substituting** $a = 0.0150$ m: $B = \frac{2\times10^{-7}\cdot90}{0.0150}$. ∴ $B = 1.2\times10^{-3}$ T.",
   r"(d) Di luar $I_{enc} = I$, jadi $B = \frac{\mu_0I}{2\pi r}$.",
   r"**Substituting** $r = 0.0300$ m: $B = \frac{2\times10^{-7}\cdot90}{0.0300}$. ∴ $B = 6.0\times10^{-4}$ T."],
  r"(a) 0; (b) $4.0\times10^{-4}$ T; (c) $1.2\times10^{-3}$ T; (d) $6.0\times10^{-4}$ T",
  r"Tiap titik tanya dulu: di dalam ($\propto r$) atau di luar ($\propto 1/r$)? Ubah cm ke m.",
  [("2e-7*90*.005/.015**2", 4e-4), ("2e-7*90/.015", 1.2e-3), ("2e-7*90/.03", 6e-4)], fig=True)
T(36, r"A 6.0 mH inductor and a 12 mH inductor are connected in parallel. What is the equivalent inductance?",
  [r"Induktor digabung kayak **resistor**: paralel pakai kebalikan.",
   r"$\frac1L = \frac{1}{6.0} + \frac{1}{12} = \frac{3}{12}$, jadi $L = 4.0$ mH."],
  r"4.0 mH", r"Hasil paralel harus lebih kecil dari yang paling kecil. Yang kebalik aturannya cuma kapasitor.", [("1/(1/6+1/12)", 4)])
T(37, r"In the setup shown, a rod with $m = 0.10$ kg slides on rails 0.50 m apart at 30° to the horizontal, with $R = 2.0$ Ω and $B = 1.0$ T perpendicular to the rails' plane. What is its terminal speed? ($g = 9.8$ m/s²)",
  [r"Batang gerak, jadi ada emf $Blv$ dan arus $I = \frac{Blv}{R}$.",
   r"Arus itu bikin gaya rem $F = BIl = \frac{B^2l^2v}{R}$, makin cepat makin besar.",
   r"Kecepatan akhir: rem = tarikan gravitasi **sepanjang rel**, $mg\sin30^\circ = 0.49$ N.",
   r"$\frac{(1.0)^2(0.50)^2v}{2.0} = 0.125v = 0.49$, jadi $v = 3.9$ m/s."],
  r"3.9 m/s", r"Sepanjang bidang miring pakai $\sin\theta$. Cek ekstrem: rel datar ($\theta = 0$) harusnya $v = 0$.", [(".1*9.8*2*sin(30)/(1*.25)", 3.9)], fig=True)
T(38, r"In the figure, $x$ changes at a constant rate of 10 cm/s. What is the magnitude of the emf in the loop when $x = 5.0$ cm? Let $I = 30$ A, $a = 40$ cm, $b = 5.0$ cm.",
  [r"Medan kawat $B = \frac{\mu_0I}{2\pi r}$ gak rata, jadi sisi dekat dan sisi jauh beda.",
   r"Emf dari sisi dekat dikurang sisi jauh: $\mathcal E = \frac{\mu_0Iav}{2\pi}\left(\frac1x - \frac{1}{x+b}\right)$.",
   r"$2\times10^{-7}\cdot30\cdot0.40\cdot0.10 = 2.4\times10^{-7}$ dan $\frac{1}{0.050} - \frac{1}{0.100} = 10$.",
   r"$\mathcal E = 2.4\times10^{-6}$ V = 2.4 μV."],
  r"2.4 μV", r"$a$ itu sisi yang sejajar kawat. Semua cm diubah ke m dulu.", [("2e-7*30*.4*.1*(1/.05-1/.1)", 2.4e-6)], fig=True)
T(39, r"A square loop (side 0.10 m, resistance 0.20 Ω) moves at a constant 2.0 m/s into, through and out of a wide region with $B = 0.50$ T. What is the current while it is (a) entering, (b) fully inside and (c) leaving?",
  [r"(a) Masuk: flux nambah dengan laju tetap. $\mathcal E = Blv = 0.50\cdot0.10\cdot2.0 = 0.10$ V, $i = \frac{0.10}{0.20} = 0.50$ A, **konstan**.",
   r"(b) Semua di dalam: flux gak berubah, $i = 0$.",
   r"(c) Keluar: flux berkurang dengan laju yang sama, 0.50 A tapi arahnya **kebalik** (Lenz)."],
  r"(a) 0.50 A; (b) 0; (c) 0.50 A in the opposite direction", r"Arus ikut **perubahan** flux, bukan besar flux-nya.", [(".5*.1*2/.2", .5)])
T(40, r"If the kinetic energy of a particle is **twice** its rest energy, what is its speed?",
  [r"$K = (\gamma - 1)mc^2 = 2mc^2$, jadi $\gamma = 3$.",
   r"$v = c\sqrt{1 - \frac{1}{\gamma^2}} = c\sqrt{1 - \frac19} = 0.94c$."],
  r"$0.94c$", r"Cari $\gamma$ dulu. $K$ itu $\gamma - 1$, bukan $\gamma$. Massanya gak dibutuhin.", [("sqrt(1-1/9)", .94)])
T(41, r"An electron ($m = 9.11\times10^{-31}$ kg) has a speed of $0.80c$. What is the magnitude of its momentum?",
  [r"$\gamma = \frac{1}{\sqrt{1-0.80^2}} = \frac{1}{0.60} = 1.67$.",
   r"$p = \gamma mv = 1.67(9.11\times10^{-31})(0.80\cdot3\times10^8) = 3.6\times10^{-22}$ kg·m/s."],
  r"$3.6\times10^{-22}$ kg·m/s", r"Biasanya ada pilihan jebakan $mv$ tanpa $\gamma$.", [("me*.8*c/.6", 3.6e-22)])
T(42, r"The mass of a particle is $m$. What must its momentum be for its total energy to be **three times** its rest energy?",
  [r"$E^2 = (pc)^2 + (mc^2)^2$ dengan $E = 3mc^2$.", r"$(pc)^2 = 9(mc^2)^2 - (mc^2)^2 = 8(mc^2)^2$.", r"$p = \sqrt8\,mc = 2.8\,mc$."],
  r"$\sqrt8\,mc \approx 2.8\,mc$", r"Kuadratin dulu, kurangin 1, baru akar.", [("sqrt(8)", 2.8)])
T(43, r"A particle has a kinetic energy of $2.0\times10^{-10}$ J and a momentum of $1.2\times10^{-18}$ kg·m/s. What is its mass?",
  [r"Total energi $E = K + mc^2$, masukin ke $E^2 = (pc)^2 + (mc^2)^2$.",
   r"Buka kuadratnya, $(mc^2)^2$ kecoret: $mc^2 = \frac{(pc)^2 - K^2}{2K}$.",
   r"$pc = 1.2\times10^{-18}\cdot3\times10^8 = 3.6\times10^{-10}$ J.",
   r"$mc^2 = \frac{(3.6^2 - 2.0^2)\times10^{-20}}{4.0\times10^{-10}} = 2.24\times10^{-10}$ J.",
   r"$m = \frac{2.24\times10^{-10}}{9\times10^{16}} = 2.5\times10^{-27}$ kg."],
  r"$2.5\times10^{-27}$ kg", r"Hafal rumus $mc^2 = \frac{(pc)^2-K^2}{2K}$, hemat waktu.", [("((1.2e-18*c)**2-4e-20)/4e-10/c**2", 2.5e-27)])
T(44, r"An object with rest mass $m_0$ moves so fast that $\gamma = 1.5$. What are its total energy and its kinetic energy?",
  [r"Energi total: $E = \gamma m_0c^2 = 1.5\,m_0c^2$.", r"Energi diam: $m_0c^2$.", r"Kinetik = total − diam = $0.5\,m_0c^2$."],
  r"$E = 1.5\,m_0c^2$, $K = 0.5\,m_0c^2$", r"$\frac12mv^2$ cuma berlaku kalau $v$ jauh lebih kecil dari $c$.")
T("P8", r"Observer S reports an event at $x = 6.00\times10^8$ m, $t = 4.00$ s. Frame S′ moves in the $+x$ direction at $0.600c$, with $x = x' = 0$ at $t = t' = 0$. Find (a) $x'$ and (b) $t'$. If S′ moved in the $-x$ direction instead, find (c) $x'$ and (d) $t'$. Use $c = 3.00\times10^8$ m/s.",
  [r"**Applying** the Lorentz transformation: $x' = \gamma(x - vt)$ dan $t' = \gamma\left(t - \frac{vx}{c^2}\right)$ dengan $\gamma = \frac{1}{\sqrt{1-v^2/c^2}}$.",
   r"**Substituting** $v = 0.600c = 1.80\times10^8$ m/s: $\gamma = \frac{1}{\sqrt{1-0.600^2}} = 1.25$.",
   r"(a) **Substituting** $x = 6.00\times10^8$ m, $t = 4.00$ s: $x' = 1.25(6.00 - 7.20)\times10^8$. ∴ $x' = -1.50\times10^8$ m.",
   r"(b) **Substituting** $\frac xc = 2.00$ s: $t' = 1.25(4.00 - 0.600\cdot2.00)$. ∴ $t' = 3.50$ s.",
   r"(c) S′ ke arah $-x$, jadi ganti $v$ jadi $-v$: $x' = \gamma(x + vt) = 1.25(6.00 + 7.20)\times10^8$. ∴ $x' = 1.65\times10^9$ m.",
   r"(d) $t' = \gamma\left(t + \frac{vx}{c^2}\right) = 1.25(4.00 + 1.20)$. ∴ $t' = 6.50$ s."],
  r"(a) $-1.50\times10^8$ m; (b) 3.50 s; (c) $1.65\times10^9$ m; (d) 6.50 s", r"Hitung $\frac xc$ dulu, biar $\frac{vx}{c^2}$ tinggal $0.600\cdot\frac xc$.",
  [("1.25*(6e8-1.8e8*4)", -1.5e8), ("1.25*(4-.6*2)", 3.5), ("1.25*(6e8+7.2e8)", 1.65e9), ("1.25*5.2", 6.5)])
T(45, r"A photon with wavelength $8.00\times10^{-11}$ m is scattered at **90°**. What is the wavelength of the scattered wave?",
  [r"Geseran Compton: $\Delta\lambda = \frac{h}{mc}(1 - \cos\phi)$ dengan $\frac{h}{mc} = 2.43\times10^{-12}$ m.",
   r"$\cos90^\circ = 0$, jadi $\Delta\lambda = 2.43\times10^{-12}$ m.",
   r"$\lambda' = 80.0\times10^{-12} + 2.43\times10^{-12} = 8.24\times10^{-11}$ m."],
  r"$8.24\times10^{-11}$ m", r"Balik lurus = 180°, $\cos = -1$, jadi $1 - \cos\phi = 2$. Panjang gelombangnya selalu **nambah**.", [("8e-11+h/(me*c)", 8.24e-11)])
T(46, r"Rank these by the wavelength of their matter waves, least to greatest: 1. a free electron with kinetic energy $2K_0$; 2. a free electron with $K_0$; 3. a free proton with $K_0$.",
  [r"$\lambda = \frac hp$ dan $p = \sqrt{2mK}$: makin besar $mK$, makin pendek $\lambda$.",
   r"Proton sekitar 1836× lebih berat, jadi $p$-nya paling besar: 3 paling pendek.",
   r"Dua elektron: $2K_0$ punya $p$ lebih besar, jadi 1 lebih pendek dari 2."],
  r"3, 1, 2", r"Lihat massa dulu (bedanya ribuan kali), baru energinya.")
T(47, r"Particles with energy $E$ hit three barriers: 1. height $2E$, width $L$; 2. height $5E$, width $L$; 3. height $10E$, width $L/2$. Rank the barriers by tunneling probability, least to greatest.",
  [r"$T \approx e^{-2bL}$ dengan $b \propto \sqrt{U - E}$. Bandingin $\sqrt{\frac UE - 1}\times$ lebar.",
   r"1: $\sqrt1\cdot L = L$. 2: $\sqrt4\cdot L = 2L$. 3: $\sqrt9\cdot\frac L2 = 1.5L$.",
   r"Angka paling besar = paling susah nembus: 2, lalu 3, lalu 1."],
  r"2, 3, 1", r"Jangan lupa dikurangin $E$ dulu. Lebarnya di luar akar.")
T(48, r"What are the frequency and wavelength of the matter wave of a 40 eV free electron?",
  [r"$K = 40\cdot1.6\times10^{-19} = 6.4\times10^{-18}$ J.",
   r"$f = \frac Eh = \frac{6.4\times10^{-18}}{6.63\times10^{-34}} = 9.7\times10^{15}$ Hz.",
   r"$p = \sqrt{2mK} = \sqrt{2(9.11\times10^{-31})(6.4\times10^{-18})} = 3.4\times10^{-24}$ kg·m/s.",
   r"$\lambda = \frac hp = 1.9\times10^{-10}$ m."],
  r"$9.7\times10^{15}$ Hz, $1.9\times10^{-10}$ m", r"Buat elektron jangan pakai $\lambda = c/f$, itu cuma buat cahaya.",
  [("40*e/h", 9.7e15), ("h/sqrt(2*me*40*e)", 1.9e-10)])
T(49, r"A free electron and a free proton have the same **wavelength**. Compare their momentum, speed and kinetic energy.",
  [r"$\lambda = \frac hp$: panjang gelombang sama berarti momentum sama.",
   r"$v = \frac pm$: elektron jauh lebih ringan, jadi lebih cepat.",
   r"$K = \frac{p^2}{2m}$: elektron juga lebih besar, jadi frekuensinya ($f = \frac Eh$) lebih tinggi."],
  r"Same momentum; the electron has the greater speed and kinetic energy", r"Pakai dua rumus: $\lambda = h/p$ dan $f = E/h$. Lihat apa yang **sama** di soal.")
T("P9", r"An X-ray photon with $\lambda = 0.5000$ nm scatters from an electron, giving it a kinetic energy of 10.00 eV. Find the scattering angle. ($h/mc = 2.42\times10^{-3}$ nm, $hc = 1240$ eV·nm)",
  [r"**Applying** conservation of energy: $\frac{hc}{\lambda'} = \frac{hc}{\lambda} - K$, jadi $\lambda' = \frac{hc}{hc/\lambda - K}$.",
   r"**Substituting** $hc = 1240$ eV·nm, $\lambda = 0.5000$ nm, $K = 10.00$ eV: $\lambda' = \frac{1240}{2480 - 10.00} = 0.50202$ nm.",
   r"**Applying** the Compton shift formula: $\lambda' - \lambda = \frac{h}{mc}(1 - \cos\phi)$, jadi $\cos\phi = 1 - \frac{\lambda' - \lambda}{h/mc}$.",
   r"**Substituting** $\lambda' - \lambda = 2.02\times10^{-3}$ nm, $\frac{h}{mc} = 2.42\times10^{-3}$ nm: $\cos\phi = 1 - \frac{2.02\times10^{-3}}{2.42\times10^{-3}} = 0.164$.",
   r"∴ $\phi = 81^\circ$."],
  r"$\phi \approx 81^\circ$", r"$\Delta\lambda$ kecil banget, jadi simpan 5 angka di $\lambda'$.", [("acos(1-(1240/2470-.5)/2.42e-3)", 81)])

# ---------- Approx. matches ----------
T(50, r"Two charged objects repel with a force $F$ at distance $d$. Each charge is **tripled** and the distance is **doubled**. What is the new force?",
  [r"$F \propto \frac{q_1q_2}{r^2}$.", r"Muatan: $3\cdot3 = 9$×. Jarak 2×: dibagi $2^2 = 4$.", r"$\frac94F = 2.25F$."],
  r"$\frac94F$", r"Dua muatannya berubah, jadi faktornya dikali dua kali.")
T(51, r"A particle with charge $Q$ is on the $y$ axis, $a = 6.0$ cm from the origin. A charge $q$ is on the $x$ axis at distance $d$. For which $d$ is the $x$ component of the force on $q$ greatest?",
  [r"Jarak kuadratnya $a^2 + d^2$, dan bagian $x$ = kali $\frac{d}{\sqrt{a^2+d^2}}$: $F_x = kQq\frac{d}{(a^2+d^2)^{3/2}}$.",
   r"Turunin dan samain nol: $(a^2+d^2) - 3d^2 = 0$.", r"$2d^2 = a^2$, jadi $d = \frac{a}{\sqrt2} = \frac{6.0}{\sqrt2} = 4.2$ cm."],
  r"4.2 cm", r"Terlalu dekat: arahnya hampir ke $y$. Terlalu jauh: gayanya lemah. Maksimumnya di tengah.", [("6/sqrt(2)", 4.2)])
T(52, r"On a line, from left to right, are a proton $p_1$, an electron $e$ and a proton $p_2$. This time $e$ is closer to $p_2$. What are the directions of the force of $p_1$ on $e$, of $p_2$ on $e$, and the total?",
  [r"Proton narik elektron: $p_1$ di kiri narik ke ←, $p_2$ di kanan narik ke →.",
   r"Yang lebih dekat lebih kuat: $p_2$ menang.", r"Totalnya →."],
  r"←, →, →", r"Arah dari tarik/tolak, pemenangnya dari jarak.")
T(53, r"Particle 1 (charge $q_1$) is at $x = a$ and particle 2 (charge $q_2$) is at $x = -3a$. What must $q_2$ be for the net force on a charge at the origin to be zero?",
  [r"Dua muatan di sisi yang berlawanan, jadi biar saling hapus tandanya harus **sama**.",
   r"$\frac{q_1}{a^2} = \frac{q_2}{(3a)^2}$, jadi $q_2 = 9q_1$."],
  r"$q_2 = 9q_1$", r"Jarak 3× butuh muatan $3^2 = 9$×.")
T(54, r"Identical conducting spheres A and B have equal charge and exert a force $F$ on each other. An identical uncharged sphere C touches A, then B, then **A again**, and is removed. What is the new force?",
  [r"Bola identik yang nempel: muatannya dibagi rata.", r"C–A: dua-duanya $\frac Q2$.",
   r"C–B: $\frac{Q/2 + Q}{2} = \frac{3Q}{4}$. B selesai di $\frac{3Q}{4}$.",
   r"C–A lagi: $\frac{3Q/4 + Q/2}{2} = \frac{5Q}{8}$. A selesai di $\frac{5Q}{8}$.",
   r"$F' = \frac58\cdot\frac34F = \frac{15}{32}F$."],
  r"$\frac{15}{32}F$", r"Bikin tabel A, B, C, terus update tiap kali nempel.", [("5/8*3/4", 15/32)])
T(55, r"A point charge produces a field $E$ at 3 m. At what distance is the field $E/9$?",
  [r"$E \propto \frac{1}{r^2}$. Medan $\frac19$ berarti $r^2$ jadi 9×.", r"$r$ jadi 3×: $3\cdot3 = 9$ m."],
  r"9 m", r"Akarin perbandingannya dulu, baru dikali jarak awal.")
T(56, r"A dipole of moment $3\times10^{-9}$ C·m in a 400 N/C field starts pointing **opposite** to the field and turns until it is aligned with it. How much work does the field do?",
  [r"$U = -pE\cos\theta$. Awal (180°): $+pE$. Akhir (0°): $-pE$.", r"$W_{field} = U_{awal} - U_{akhir} = 2pE$.",
   r"$2(3\times10^{-9})(400) = 2.4\times10^{-6}$ J."],
  r"$+2.4\times10^{-6}$ J", r"Dipol muter ke arah medan dengan sendirinya, jadi kerja medannya **positif**.", [("2*3e-9*400", 2.4e-6)])
T(57, r"In a region without charges, the field lines get closer together toward the right. Where is the field stronger, and may a line start or cross another line inside the region?",
  [r"Garis rapat = medan kuat, jadi lebih kuat di kanan.",
   r"Garis cuma boleh mulai atau berhenti **di muatan**. Gak ada muatan, jadi harus nembus terus.",
   r"Garis gak boleh berpotongan: di titik potong medannya bakal punya dua arah."],
  r"Stronger on the right; lines may neither start nor cross there", r"Ngecek gambar: cari yang berpotongan atau putus di tempat kosong.")
T(58, r"A 20 nC charge is spread uniformly along the $x$ axis from $x = 1$ m to $x = 5$ m. Which integral gives the field at $x = +9$ m?",
  [r"$\lambda = \frac{20}{5-1} = 5$ nC/m, jadi $k\lambda = 9\times10^9\cdot5\times10^{-9} = 45$.",
   r"Potongan di $x$ jaraknya $9 - x$ dari titiknya.", r"$E = \int_1^5\frac{45\,dx}{(9-x)^2}$ (hasilnya 5.6 N/C)."],
  r"$\int_1^5 \frac{45\,dx}{(9-x)^2}$", r"Pakai $\lambda$ (dibagi panjang), bukan muatan total. Jaraknya ke **titik**, bukan ke origin.",
  [("k*5e-9", 45), ("45*(1/4-1/8)", 5.6)])
T("P10", r"A +4.00 nC charge is at $(-2.0, 0)$ cm and a −10.0 nC charge is at $(3.0, 4.0)$ cm. Find the electric field at the origin. $k = 9.0\times10^9$ N·m²/C².",
  [r"**Applying** Coulomb's law: $E = \frac{k|q|}{r^2}$, lalu the superposition principle: $\vec E = \vec E_1 + \vec E_2$.",
   r"**Substituting** $q_1 = 4.00\times10^{-9}$ C, $r_1 = 0.020$ m: $E_1 = \frac{9\times10^9\cdot4.00\times10^{-9}}{0.020^2} = 9.0\times10^4$ N/C, menjauhi muatan +, jadi $+x$.",
   r"**Substituting** $|q_2| = 10.0\times10^{-9}$ C, $r_2^2 = 0.03^2 + 0.04^2 = 0.0025$ m²: $E_2 = \frac{9\times10^9\cdot10.0\times10^{-9}}{0.0025} = 3.6\times10^4$ N/C, **menuju** muatan −, arahnya $(0.6, 0.8)$.",
   r"Per arah: $E_x = (9.0 + 3.6\cdot0.6)\times10^4 = 1.12\times10^5$ N/C dan $E_y = 3.6\cdot0.8\times10^4 = 2.9\times10^4$ N/C.",
   r"∴ $\vec E = (1.12\times10^5\,\hat i + 2.9\times10^4\,\hat j)$ N/C: besar $\sqrt{E_x^2 + E_y^2} = 1.15\times10^5$ N/C, sudut $\tan^{-1}\frac{E_y}{E_x} = 14^\circ$ di atas $+x$."],
  r"$(1.12\times10^5\,\hat i + 2.9\times10^4\,\hat j)$ N/C, magnitude $1.15\times10^5$ N/C at 14° above $+x$", r"Besar pakai $|q|$, arah dari tanda. Pecah ke $x$ dan $y$ baru dijumlah.",
  [("hypot(9e4+3.6e4*.6, 3.6e4*.8)", 1.15e5), ("9e4+3.6e4*.6", 1.12e5)])
T("P11", r"A −4.00 nC charge (left) and a −9.00 nC charge (right) are 30.0 cm apart. A is between them, 10.0 cm from the −4.00 nC charge. B is 10.0 cm to the left of the −4.00 nC charge. Find the net field at (a) A and (b) B, and (c) the force on an **electron** at A.",
  [r"**Applying** Coulomb's law: $E = \frac{k|q|}{r^2}$ dan the superposition principle. Medan selalu menuju muatan negatif, jadi gambar panahnya dulu.",
   r"(a) **Substituting** $r_1 = 0.10$ m, $r_2 = 0.20$ m: $E_1 = \frac{9\times10^9\cdot4.00\times10^{-9}}{0.10^2} = 3600$ N/C ke kiri, $E_2 = \frac{9\times10^9\cdot9.00\times10^{-9}}{0.20^2} = 2025$ N/C ke kanan.",
   r"∴ $E_A = 3600 - 2025 = 1575$ N/C, ke kiri.",
   r"(b) Di B dua-duanya ke kanan. **Substituting** $r_1 = 0.10$ m, $r_2 = 0.40$ m: $E_1 = 3600$ N/C, $E_2 = \frac{9\times10^9\cdot9.00\times10^{-9}}{0.40^2} = 506$ N/C. ∴ $E_B = 3600 + 506 = 4.11\times10^3$ N/C, ke kanan.",
   r"(c) **Applying** $\vec F = q\vec E$, besarnya $F = eE_A$. **Substituting** $e = 1.60\times10^{-19}$ C, $E_A = 1575$ N/C: $F = 1.60\times10^{-19}\cdot1575$.",
   r"∴ $F = 2.5\times10^{-16}$ N, ke kanan (elektron negatif, jadi berlawanan sama medan)."],
  r"(a) 1575 N/C to the left; (b) $4.11\times10^3$ N/C to the right; (c) $2.5\times10^{-16}$ N to the right", r"Proton searah medan, elektron berlawanan. Jarak B ke muatan jauh = 10 + 30 cm.",
  [("36/.01-81/.04", 1575), ("3600+81/.16", 4.11e3), ("e*1575", 2.5e-16)])
T(59, r"What is the flux of the field $(10\,\hat i + 25\,\hat j + 8\,\hat k)$ N/C through a 3.0 m² portion of the $xz$ plane?",
  [r"Bidang $xz$: arah tegak lurusnya $y$.", r"Jadi cuma $E_y$ yang nembus: $\Phi = 25\cdot3.0 = 75$ N·m²/C."],
  r"75 N·m²/C", r"Pakai huruf yang **gak ada** di nama bidangnya.", [("25*3", 75)])
T(60, r"A charge of 5.31 nC is at the center of a cube. What is the electric flux through one face?",
  [r"Flux total: $\frac{q}{\varepsilon_0} = \frac{5.31\times10^{-9}}{8.85\times10^{-12}} = 600$ N·m²/C.",
   r"Muatan di tengah, jadi 6 sisi dapet sama rata: $\frac{600}{6} = 100$ N·m²/C."],
  r"100 N·m²/C", r"Ukuran kubusnya gak ngaruh. Bagi rata cuma kalau muatannya di **tengah**.", [("5.31e-9/e0/6", 100)])
T(61, r"A conducting shell (inner radius 5.0 cm, outer 6.0 cm) has charge 7.0 nC. A 2.0 nC particle is at the center of the cavity. What is the field in the cavity, 3.0 cm from the center?",
  [r"Bola Gauss radius 3.0 cm cuma ngurung partikel 2.0 nC. Muatan kulit ada di luarnya.",
   r"$E = \frac{kq}{r^2} = \frac{9\times10^9\cdot2.0\times10^{-9}}{0.030^2} = 2.0\times10^4$ N/C."],
  r"$2.0\times10^4$ N/C", r"Yang dihitung cuma muatan **di dalam** bola Gauss.", [("k*2e-9/.03**2", 2e4)])
T(62, r"Which graph shows the electric field of a solid **insulating** sphere of radius $R$ with charge spread uniformly through its volume?",
  [r"Di dalam: muatan yang kekurung $\propto r^3$, jadi $E \propto \frac{r^3}{r^2} = r$, garis lurus naik.",
   r"Di luar: kayak muatan titik, $\frac{1}{r^2}$.", r"Lurus naik sampai $R$, terus turun: grafik C."],
  r"Graph C", r"Isolator: muatan ada di seluruh isi. **Konduktor**: muatan cuma di permukaan, jadi pikirin lagi $E$ di dalamnya.", fig=True)
T(63, r"A conducting sphere of radius 0.02 m has a charge of $8.0\times10^{-9}$ C. What is the field just outside its surface?",
  [r"Di luar, bola = muatan titik di pusat, jaraknya $R$.", r"$E = \frac{kq}{R^2} = \frac{9\times10^9\cdot8.0\times10^{-9}}{0.02^2} = 1.8\times10^5$ N/C."],
  r"$1.8\times10^5$ N/C", r"Tepat di luar ≠ di dalam. Di dalam konduktor baru 0.", [("k*8e-9/.02**2", 1.8e5)])
T(64, r"A long line of charge with +3 nC/m runs along the axis of a conducting cylindrical shell that carries +5 nC/m. What is the charge per unit length on the inner and outer surfaces?",
  [r"Di dalam logam $E = 0$, jadi permukaan dalam = $-3$ nC/m.", r"Total kulit tetap $+5$: luar = $5 - (-3) = +8$ nC/m."],
  r"Inner −3 nC/m, outer +8 nC/m", r"Sama persis kayak kulit bola, cuma sekarang per meter.")
T(65, r"The field 1 cm from a large uniformly charged flat plate is 80 N/C. What is it 5 cm from the plate?",
  [r"Pelat luas: $E = \frac{\sigma}{2\varepsilon_0}$, gak ada $r$ di rumusnya.", r"Jadi tetap 80 N/C."],
  r"80 N/C", r"Titik: $1/r^2$. Garis: $1/r$. Pelat luas: **tetap**.")
T(66, r"Two large parallel sheets both carry the **same positive** charge density $+\sigma$. Points 2 and 3 are between them; points 1, 4 and 5 are outside. Rank the points by field magnitude, least to greatest.",
  [r"Tiap lembar bikin $\frac{\sigma}{2\varepsilon_0}$ ke dua sisi, menjauhi lembarnya.",
   r"Di antara: arahnya berlawanan, saling hapus, 0.", r"Di luar: searah, jadi $\frac{\sigma}{\varepsilon_0}$, sama di semua titik."],
  r"2 and 3 tie (zero), then 1, 4 and 5 tie", r"Kalau muatannya **berlawanan** (+ dan −), gambar ulang panahnya: hasilnya kebalik.")
T(67, r"A conducting shell with outer radius 6.0 cm has charge 7.0 nC, and a 2.0 nC charge is at the center of its cavity. What is the field 30 cm from the center?",
  [r"Bola Gauss 30 cm ngurung semuanya: $7.0 + 2.0 = 9.0$ nC.", r"$E = \frac{9\times10^9\cdot9.0\times10^{-9}}{0.30^2} = 900$ N/C."],
  r"900 N/C", r"Di luar: jumlahin semua muatan, anggap di pusat.", [("k*9e-9/.09", 900)])
T(68, r"Charge $Q$ is spread uniformly through an insulating sphere of radius $R$. What is the field at $R/4$ from the center?",
  [r"Di dalam: $E = \frac{Qr}{4\pi\varepsilon_0R^3}$.", r"$r = \frac R4$: $E = \frac{Q}{4\pi\varepsilon_0R^2}\cdot\frac14 = \frac{Q}{16\pi\varepsilon_0R^2}$."],
  r"$\frac{Q}{16\pi\varepsilon_0R^2}$", r"Di dalam $E \propto r$: seperempat radius = seperempat medan permukaan.")
T(69, r"Charge $Q$ is spread uniformly through an insulating sphere of radius $R$ at the origin. A particle with charge $Q$ is at $x = 3R$. What is the field at $x = R/2$?",
  [r"Dari bola (di dalam): $\frac{kQ(R/2)}{R^3} = 0.50\frac{kQ}{R^2}$ ke $+x$.",
   r"Dari partikel, jaraknya $3R - 0.5R = 2.5R$: $\frac{kQ}{6.25R^2} = 0.16\frac{kQ}{R^2}$ ke $-x$.",
   r"Bersih $0.34\frac{kQ}{R^2} = \frac{0.34\,Q}{4\pi\varepsilon_0R^2} = \frac{17Q}{200\pi\varepsilon_0R^2}$."],
  r"$\frac{17Q}{200\pi\varepsilon_0R^2}$", r"Kerjain dalam satuan $\frac{kQ}{R^2}$, baru di akhir ganti $k = \frac{1}{4\pi\varepsilon_0}$.", [(".5-1/2.5**2", .34), (".34/4", 17/200)])
T(70, r"Charges $q = +25$ pC and $Q = -60$ pC are on the $x$ axis at $x = 0$ and $x = 3.0$ m. What is the net flux through a sphere of radius 2.0 m centered on the origin?",
  [r"$Q$ di 3.0 m, di luar bola 2.0 m: flux-nya masuk lalu keluar lagi, total 0.",
   r"Cuma $q$ yang dihitung: $\Phi = \frac{25\times10^{-12}}{8.85\times10^{-12}} = +2.8$ N·m²/C."],
  r"+2.8 N·m²/C", r"Cek siapa yang di dalam bola, dan tanda flux ikut tanda muatannya.", [("25e-12/e0", 2.8)])
T(71, r"A 3.0 nC point charge is at the center of a nonconducting sphere (radius 4.0 cm) that has −16 nC spread uniformly through its volume. What is the field 2.0 cm from the center?",
  [r"Bagian bola yang kekurung: $\left(\frac{2.0}{4.0}\right)^3 = \frac18$, jadi $-\frac{16}{8} = -2.0$ nC.",
   r"Total di dalam: $3.0 - 2.0 = 1.0$ nC.", r"$E = \frac{9\times10^9\cdot1.0\times10^{-9}}{0.020^2} = 2.25\times10^4$ N/C."],
  r"$2.25\times10^4$ N/C", r"Perbandingan volume pakai pangkat **tiga**.", [("k*(3-16/8)*1e-9/.02**2", 2.25e4)])
T(72, r"A solid conducting sphere (radius 4.0 cm) has a charge of 0.40 nC. What is the potential difference between its center and a point 12 cm from the center?",
  [r"Di dalam konduktor $E = 0$, jadi potensial pusat = potensial permukaan: $\frac{kQ}{R} = \frac{3.6}{0.040} = 90$ V.",
   r"Di 12 cm: $\frac{3.6}{0.12} = 30$ V.", r"Selisihnya 60 V."],
  r"60 V", r"Medan di dalam nol, tapi potensialnya **bukan** nol.", [("k*.4e-9*(1/.04-1/.12)", 60)])
T(73, r"A charged capacitor holds 6 C at 50 V. What is its stored energy?",
  [r"Yang diketahui $Q$ dan $V$: pakai $U = \frac12QV$.", r"$\frac12\cdot6\cdot50 = 150$ J."],
  r"150 J", r"Jangan lupa $\frac12$-nya. $QV$ tanpa $\frac12$ pasti ada di pilihan.", [(".5*300", 150)])
T(74, r"Capacitor A stores 9 J. It is connected in parallel with **two** identical uncharged capacitors. What is the total stored energy now?",
  [r"Muatan dibagi rata ke 3 kapasitor: $\frac Q3$ masing-masing.",
   r"$U = 3\cdot\frac{(Q/3)^2}{2C} = \frac13\cdot\frac{Q^2}{2C}$.", r"$\frac13\cdot9 = 3$ J."],
  r"3 J", r"Muatannya tetap, energinya nggak: sisanya hilang jadi panas.")
T(75, r"A loop with dipole moment $4.0\times10^{-4}$ A·m² makes an angle of **120°** with a 0.50 T field. What is its potential energy?",
  [r"$U = -\mu B\cos\theta$.", r"$\cos120^\circ = -0.5$, jadi $U = -(4.0\times10^{-4})(0.50)(-0.5) = +1.0\times10^{-4}$ J."],
  r"$+1.0\times10^{-4}$ J", r"Sudut di bawah 90° hasilnya negatif, di atas 90° positif.", [("-4e-4*.5*cos(120)", 1e-4)])
T(76, r"A 50 cm wire carrying 20 A makes an angle of 30° with a uniform magnetic field. The force on it is 0.50 N. What is $B$?",
  [r"$F = ILB\sin\theta$, jadi $B = \frac{F}{IL\sin\theta}$.", r"$B = \frac{0.50}{20\cdot0.50\cdot0.5} = 0.10$ T = 100 mT."],
  r"100 mT", r"cm ke m dulu, dan jawabannya sering diminta dalam mT.", [(".5/(20*.5*sin(30))", .1)])
T(77, r"The loop is half in and half out of a field directed into the page, as shown. Which way must you move it to induce a **counterclockwise** current?",
  [r"Arus berlawanan jarum jam bikin medan **keluar** halaman.",
   r"Lenz: itu ngelawan flux masuk yang lagi **bertambah**.", r"Biar flux nambah, dorong loop makin masuk ke medan: arah $-x$."],
  r"In the $-x$ direction (into the field)", r"Urutannya: arah arus → medan induksi → flux harus naik atau turun → geraknya.", fig=True)
T(78, r"The bar moves right on the rails as shown, but suppose the induced current goes the **opposite** way (clockwise). What is the direction of the magnetic field?",
  [r"Bar ke kanan, luas nambah, jadi flux nambah.", r"Arus searah jarum jam bikin medan masuk halaman di dalam loop.",
   r"Induksi harus **melawan** kenaikan flux, jadi medan aslinya kebalikannya: keluar halaman."],
  r"Out of the page", r"Luas nambah: medan asli berlawanan sama medan dari arus induksi.", fig=True)
T(79, r"An electron ($m = 9.11\times10^{-31}$ kg) has a speed of $0.80c$. What is its kinetic energy?",
  [r"$\gamma = \frac{1}{\sqrt{1-0.64}} = 1.67$.", r"$mc^2 = 9.11\times10^{-31}\cdot9\times10^{16} = 8.2\times10^{-14}$ J.",
   r"$K = (\gamma - 1)mc^2 = 0.667\cdot8.2\times10^{-14} = 5.5\times10^{-14}$ J."],
  r"$5.5\times10^{-14}$ J", r"$\gamma mc^2$ itu energi **total**. Kinetik dikurangin 1 dulu.", [("(1/.6-1)*me*c**2", 5.5e-14)])
T(80, r"An electron ($m = 9.11\times10^{-31}$ kg) has a momentum of $5.0\times10^{-22}$ kg·m/s. What is its kinetic energy?",
  [r"$pc = 5.0\times10^{-22}\cdot3\times10^8 = 1.5\times10^{-13}$ J, dan $mc^2 = 8.2\times10^{-14}$ J.",
   r"$E = \sqrt{(pc)^2 + (mc^2)^2} = 1.71\times10^{-13}$ J.", r"$K = E - mc^2 = 8.9\times10^{-14}$ J."],
  r"$8.9\times10^{-14}$ J", r"Jangan pakai $\frac{p^2}{2m}$: $pc$-nya udah lebih besar dari $mc^2$.", [("sqrt((5e-22*c)**2+(me*c**2)**2)-me*c**2", 8.9e-14)])


def check(keys):
    """Every question has a twin, the $ are balanced, and every stated number matches its formula."""
    assert set(TWINS) == set(keys), set(TWINS) ^ set(keys)
    n = 0
    for key, t in TWINS.items():
        for text in [t["q"], t["answer"], t["tip"], *t["steps"]]:
            assert text.count("$") % 2 == 0 and text.count("**") % 2 == 0, (key, text)
        for formula, stated in t["chk"]:
            value = eval(formula, {}, ENV)
            rounded = float(f"{value:.1e}")  # stated with 2 digits, or closer than 0.6%
            assert abs(rounded - stated) < 1e-9 * abs(stated) or abs(value - stated) <= 0.006 * abs(stated), (key, formula, value, stated)
            n += 1
    return n
