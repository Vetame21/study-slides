"""Physics II: the 11 essay (calculation) problems in a short form to memorise.

Writes college-physics-2/essay.json (the "Essay: short version" page) and college-physics-2/homework/essay-short.pdf.
Run: python3 tools/physics/essay.py

Every problem has one set of formulas and two short solutions: the real question (from the potential-questions set) and
its twin with other numbers (twins.py). check() recomputes every number that is printed here.
"""
import base64
import json
import os
import re
import subprocess
import tempfile
from math import acos, atan, degrees, hypot, pi, sqrt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "college-physics-2")
IMG = "homework/img/"
CHROME = next(p for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",  # prints the PDF
                          r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                          r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                          "/opt/pw-browsers/chromium") if os.path.exists(p))

# number, title, figure of the real question, formulas, real, twin (question, given, substitute lines, answer), trap (en, id)
PROBLEMS = [
    (1,'Where is E = 0?',None,
     ['E₁ = E₂  →  kq₁/d² = kq₂/(x − d)²','**d = x / (1 + √(q₂/q₁))**'],
     ('q₁ = 0.500 nC and q₂ = 8.00 nC are 1.20 m apart. Where is the total E = 0?','x = 1.20 m, q₁ = 0.500 nC, q₂ = 8.00 nC',['d = 1.20 / (1 + √(8.00/0.500)) = 1.20/5'],'d = 0.240 m from q₁ (0.960 m from q₂)'),
     ('q₁ = 2.00 nC and q₂ = 18.0 nC are 0.800 m apart. Where is the total E = 0?','x = 0.800 m, q₁ = 2.00 nC, q₂ = 18.0 nC',['d = 0.800 / (1 + √(18.0/2.00)) = 0.800/4'],'d = 0.200 m from q₁ (0.600 m from q₂)'),
     ('The point is between the two charges, closer to the SMALLER one. This formula is only for two charges of the same sign.',
      'Titiknya di antara dua muatan, lebih dekat ke muatan yang KECIL. Rumus ini cuma buat dua muatan yang tandanya sama.')),
    (2,'E of a charged rod','exam-p04.png',
     ['E = ∫₀ᴸ kλ dr/(x − r)²','**E = kλ [1/(x − L) − 1/x]**'],
     ('Rod L = 0.250 m, λ = 2.33 μC/m on the x axis. Find E at P, 0.375 m from the origin.','λ = 2.33×10⁻⁶ C/m, L = 0.250 m, x = 0.375 m',['E = (9×10⁹)(2.33×10⁻⁶)(1/0.125 − 1/0.375)'],'E = 1.12×10⁵ N/C, +x direction'),
     ('Rod L = 0.300 m, λ = 4.00 μC/m on the x axis. Find E at P, 0.500 m from the origin.','λ = 4.00×10⁻⁶ C/m, L = 0.300 m, x = 0.500 m',['E = (9×10⁹)(4.00×10⁻⁶)(1/0.200 − 1/0.500)'],'E = 1.08×10⁵ N/C, +x direction'),
     ("Work out x − L first. Don't forget the direction: +x.",
      'Hitung x − L dulu. Jangan lupa tulis arahnya: +x.')),
    (3,'Speed from potential','exam-p05.png',
     ['V = kq/r₁ − kq/r₂','½mv² = q₀(Vₐ − V_b)  →  **v = √[2q₀(Vₐ − V_b)/m]**'],
     ('Dust particle m = 5.0×10⁻⁹ kg, q₀ = 2.0 nC, from rest at a to b between +3.0 nC and −3.0 nC. Find v at b.','q = 3.0×10⁻⁹ C, q₀ = 2.0×10⁻⁹ C, m = 5.0×10⁻⁹ kg; at a: r₁ = 0.010 m, r₂ = 0.020 m (at b: swapped)',['Vₐ = (9×10⁹)(3.0×10⁻⁹)(1/0.010 − 1/0.020) = 1350 V, V_b = −1350 V','v = √[2(2.0×10⁻⁹)(2700)/(5.0×10⁻⁹)]'],'v = 46 m/s'),
     ('+5.0 nC at 0, −5.0 nC at 3.0 cm. Dust particle m = 2.0×10⁻⁹ kg, q₀ = 1.0 nC, from rest at a (1.0 cm) to b (2.0 cm). Find v at b.','q = 5.0×10⁻⁹ C, q₀ = 1.0×10⁻⁹ C, m = 2.0×10⁻⁹ kg; at a: r₁ = 0.010 m, r₂ = 0.020 m (at b: swapped)',['Vₐ = (9×10⁹)(5.0×10⁻⁹)(1/0.010 − 1/0.020) = 2250 V, V_b = −2250 V','v = √[2(1.0×10⁻⁹)(4500)/(2.0×10⁻⁹)]'],'v = 67 m/s'),
     ('Vₐ − V_b subtracts a negative number, so it doubles; it is not 0.',
      'Vₐ − V_b itu dikurangi angka minus, jadi hasilnya dobel, bukan 0.')),
    (4,'Capacitors in SERIES','exam-p06.png',
     ['**C = C₁C₂/(C₁ + C₂)**','**Q₁ = Q₂ = CV**,  V₁ = Q/C₁,  V₂ = Q/C₂'],
     ('C₁ = 6.0 μF, C₂ = 3.0 μF, V = 18 V in series. Find (a) C, (b) Q and V of each.','C₁ = 6.0 μF, C₂ = 3.0 μF, V = 18 V',['(a) C = (6.0×3.0)/(6.0 + 3.0)','(b) Q = 2.0×18,  V₁ = 36/6.0,  V₂ = 36/3.0'],'(a) C = 2.0 μF  (b) Q₁ = Q₂ = 36 μC, V₁ = 6.0 V, V₂ = 12 V'),
     ('C₁ = 4.0 μF, C₂ = 12 μF, V = 24 V in series. Find (a) C, (b) Q and V of each.','C₁ = 4.0 μF, C₂ = 12 μF, V = 24 V',['(a) C = (4.0×12)/(4.0 + 12)','(b) Q = 3.0×24,  V₁ = 72/4.0,  V₂ = 72/12'],'(a) C = 3.0 μF  (b) Q₁ = Q₂ = 72 μC, V₁ = 18 V, V₂ = 6.0 V'),
     ('Series = same Q. Check: V₁ + V₂ must equal the total V.',
      'Seri = Q sama. Cek: V₁ + V₂ harus sama dengan V total.')),
    (5,'Capacitors in PARALLEL','exam-p07.png',
     ['**C = C₁ + C₂**','**V₁ = V₂ = V**,  Q₁ = C₁V,  Q₂ = C₂V'],
     ('C₁ = 6.0 μF, C₂ = 3.0 μF, V = 18 V in parallel. Find (a) C, (b) Q and V of each.','C₁ = 6.0 μF, C₂ = 3.0 μF, V = 18 V',['(a) C = 6.0 + 3.0','(b) Q₁ = 6.0×18,  Q₂ = 3.0×18'],'(a) C = 9.0 μF  (b) V₁ = V₂ = 18 V, Q₁ = 108 μC, Q₂ = 54 μC'),
     ('C₁ = 4.0 μF, C₂ = 12 μF, V = 24 V in parallel. Find (a) C, (b) Q and V of each.','C₁ = 4.0 μF, C₂ = 12 μF, V = 24 V',['(a) C = 4.0 + 12','(b) Q₁ = 4.0×24,  Q₂ = 12×24'],'(a) C = 16 μF  (b) V₁ = V₂ = 24 V, Q₁ = 96 μC, Q₂ = 288 μC'),
     ('Parallel = same V. The opposite of series.',
      'Paralel = V sama. Kebalikan dari seri.')),
    (6,'Charge in a semicircle','exam-p08.png',
     ['qvB = mv²/r  →  **B = mv/(qr)**','**t = πr/v**'],
     ('Electron at A, v = 1.41×10⁶ m/s, semicircle to B, 10.0 cm away. Find (a) B and its direction, (b) the time.','m = 9.11×10⁻³¹ kg, q = 1.60×10⁻¹⁹ C, v = 1.41×10⁶ m/s, r = 0.050 m',['(a) B = (9.11×10⁻³¹)(1.41×10⁶)/[(1.60×10⁻¹⁹)(0.050)]','(b) t = π(0.050)/(1.41×10⁶)'],'(a) B = 1.60×10⁻⁴ T, into the page  (b) t = 1.11×10⁻⁷ s'),
     ('Proton at A moves up at 2.0×10⁵ m/s, semicircle to B, 8.0 cm to the right. Find (a) B and its direction, (b) the time.','m = 1.67×10⁻²⁷ kg, q = 1.60×10⁻¹⁹ C, v = 2.0×10⁵ m/s, r = 0.040 m',['(a) B = (1.67×10⁻²⁷)(2.0×10⁵)/[(1.60×10⁻¹⁹)(0.040)]','(b) t = π(0.040)/(2.0×10⁵)'],'(a) B = 5.2×10⁻² T, out of the page  (b) t = 6.3×10⁻⁷ s'),
     ('The distance A to B is the DIAMETER, so r is half of it. Moving up, then curving right: electron = into the page, proton = out of the page.',
      'Jarak A ke B itu DIAMETER, jadi r = setengahnya. Naik lalu belok kanan: elektron = into the page, proton = out of the page.')),
    (7,'B of a thick wire','exam-p09.png',
     ['∮B·ds = μ₀I_enc','Inside: **B = μ₀Ir/(2πa²)**   Surface and outside: **B = μ₀I/(2πr)**'],
     ('Cylinder a = 2.00 cm, I = 170 A. Find B at r = (a) 0, (b) 1.00 cm, (c) 2.00 cm, (d) 4.00 cm.','μ₀/2π = 2×10⁻⁷ T·m/A, I = 170 A, a = 0.0200 m',['(a) I_enc = 0','(b) B = (2×10⁻⁷)(170)(0.0100)/(0.0200)²','(c) B = (2×10⁻⁷)(170)/0.0200','(d) B = (2×10⁻⁷)(170)/0.0400'],'(a) 0  (b) 8.50×10⁻⁴ T  (c) 1.70×10⁻³ T  (d) 8.50×10⁻⁴ T'),
     ('Cylinder a = 1.50 cm, I = 90 A. Find B at r = (a) 0, (b) 0.50 cm, (c) 1.50 cm, (d) 3.00 cm.','μ₀/2π = 2×10⁻⁷ T·m/A, I = 90 A, a = 0.0150 m',['(a) I_enc = 0','(b) B = (2×10⁻⁷)(90)(0.0050)/(0.0150)²','(c) B = (2×10⁻⁷)(90)/0.0150','(d) B = (2×10⁻⁷)(90)/0.0300'],'(a) 0  (b) 4.0×10⁻⁴ T  (c) 1.2×10⁻³ T  (d) 6.0×10⁻⁴ T'),
     ('Inside: r on TOP. Outside: r on the BOTTOM. The largest value is at the surface.',
      'Di dalam: r di ATAS. Di luar: r di BAWAH. Paling besar di permukaan.')),
    (8,'Lorentz transformation',None,
     ['γ = 1/√(1 − v²/c²)','**x′ = γ(x − vt)**,  **t′ = γ(t − vx/c²)**   (S′ moves in −x: change − to +)'],
     ('x = 3.00×10⁸ m, t = 2.50 s, v = 0.400c. Find x′ and t′ if S′ moves in (a, b) +x, (c, d) −x.','v = 0.400c = 1.199×10⁸ m/s, x/c = 1.00 s, γ = 1/√(1 − 0.400²) = 1.091',['(a) x′ = 1.091(3.00×10⁸ − 1.199×10⁸×2.50)','(b) t′ = 1.091(2.50 − 0.400×1.00)','(c) x′ = 1.091(3.00 + 3.00)×10⁸','(d) t′ = 1.091(2.50 + 0.400×1.00)'],'(a) 2.7×10⁵ m  (b) 2.29 s  (c) 6.55×10⁸ m  (d) 3.16 s'),
     ('x = 6.00×10⁸ m, t = 4.00 s, v = 0.600c. Find x′ and t′ if S′ moves in (a, b) +x, (c, d) −x.','v = 0.600c = 1.80×10⁸ m/s, x/c = 2.00 s, γ = 1/√(1 − 0.600²) = 1.25',['(a) x′ = 1.25(6.00 − 7.20)×10⁸','(b) t′ = 1.25(4.00 − 0.600×2.00)','(c) x′ = 1.25(6.00 + 7.20)×10⁸','(d) t′ = 1.25(4.00 + 0.600×2.00)'],'(a) −1.50×10⁸ m  (b) 3.50 s  (c) 1.65×10⁹ m  (d) 6.50 s'),
     ('In the real question (a), use v = 1.199×10⁸. Rounded to 1.20×10⁸ you get 0, not 2.7×10⁵ m (the official answer).',
      'Di soal asli (a), pakai v = 1.199×10⁸. Kalau dibulatkan jadi 1.20×10⁸, hasilnya 0, bukan 2.7×10⁵ m (jawaban resmi).')),
    (9,'Compton scattering angle',None,
     ['**λ′ = hc/(hc/λ − K)**','**cos φ = 1 − (λ′ − λ)/(h/mc)**'],
     ('X-ray λ = 0.6500 nm gives an electron K = 7.750 eV. Find the scattering angle.','hc = 1240 eV·nm, h/mc = 2.42×10⁻³ nm, λ = 0.6500 nm, K = 7.750 eV',['λ′ = 1240/(1240/0.6500 − 7.750) = 0.65265 nm','cos φ = 1 − (2.65×10⁻³)/(2.42×10⁻³) = −0.096'],'φ ≈ 95.5° (official answer: 94°)'),
     ('X-ray λ = 0.5000 nm gives an electron K = 10.00 eV. Find the scattering angle.','hc = 1240 eV·nm, h/mc = 2.42×10⁻³ nm, λ = 0.5000 nm, K = 10.00 eV',['λ′ = 1240/(1240/0.5000 − 10.00) = 0.50202 nm','cos φ = 1 − (2.02×10⁻³)/(2.42×10⁻³) = 0.164'],'φ ≈ 81°'),
     ('Keep 5 decimals for λ′, because the difference is tiny. 94° and 95.5° differ only by rounding.',
      'Simpan 5 angka di belakang koma buat λ′, karena selisihnya kecil banget. Beda 94° dan 95.5° cuma dari pembulatan.')),
    (10,'E of two charges (components)','exam-p01.png',
     ['E₁ = k|q₁|/r₁²,  E₂ = k|q₂|/r₂²,  r₂² = x² + y²','**Eₓ = E₁ + E₂(x/r₂)**,  **E_y = E₂(y/r₂)**,  E = √(Eₓ² + E_y²),  tan θ = E_y/Eₓ'],
     ('+5.00 nC at (−3.0, 0) cm, −20.00 nC at (4.0, 2.0) cm. Find E at the origin.','r₁ = 0.030 m, r₂² = 0.04² + 0.02² = 0.002 m², x/r₂ = 0.894, y/r₂ = 0.447',['E₁ = (9×10⁹)(5.00×10⁻⁹)/0.030² = 5.0×10⁴ N/C','E₂ = (9×10⁹)(20.00×10⁻⁹)/0.002 = 9.0×10⁴ N/C','Eₓ = (5.0 + 9.0×0.894)×10⁴ = 1.30×10⁵,  E_y = 9.0×0.447×10⁴ = 4.0×10⁴'],'E = 1.37×10⁵ N/C, 17° above +x'),
     ('+4.00 nC at (−2.0, 0) cm, −10.0 nC at (3.0, 4.0) cm. Find E at the origin.','r₁ = 0.020 m, r₂² = 0.03² + 0.04² = 0.0025 m², x/r₂ = 0.6, y/r₂ = 0.8',['E₁ = (9×10⁹)(4.00×10⁻⁹)/0.020² = 9.0×10⁴ N/C','E₂ = (9×10⁹)(10.0×10⁻⁹)/0.0025 = 3.6×10⁴ N/C','Eₓ = (9.0 + 3.6×0.6)×10⁴ = 1.12×10⁵,  E_y = 3.6×0.8×10⁴ = 2.9×10⁴'],'E = 1.15×10⁵ N/C, 14° above +x'),
     ('E points away from a + charge and toward a − charge. Here both point right, so the Eₓ parts add up.',
      'E menjauhi muatan +, menuju muatan −. Di sini dua-duanya ke kanan, jadi Eₓ dijumlah.')),
    (11,'E and force on a line','exam-p02.png',
     ['E = k|q|/r²  (toward a − charge)','A, between: **E = big − small**   B, outside: **E = E₁ + E₂**   **F = eE**'],
     ('−6.25 nC (left) and −12.5 nC (right), 25.0 cm apart. Find E at (a) A, (b) B, (c) the force on a proton at A.','at A: r₁ = 0.15 m, r₂ = 0.10 m; at B: r₁ = 0.10 m, r₂ = 0.35 m; e = 1.60×10⁻¹⁹ C',['(a) E₁ = (9×10⁹)(6.25×10⁻⁹)/0.15² = 2500,  E₂ = (9×10⁹)(12.5×10⁻⁹)/0.10² = 11250','(b) E₁ = (9×10⁹)(6.25×10⁻⁹)/0.10² = 5625,  E₂ = (9×10⁹)(12.5×10⁻⁹)/0.35² = 918','(c) F = (1.60×10⁻¹⁹)(8750)'],'(a) 8750 N/C, right  (b) 6540 N/C, right  (c) 1.4×10⁻¹⁵ N, right'),
     ('−4.00 nC (left) and −9.00 nC (right), 30.0 cm apart. A is between, 10.0 cm from −4.00 nC. B is 10.0 cm left of −4.00 nC. Find E at (a) A, (b) B, (c) the force on an electron at A.','at A: r₁ = 0.10 m, r₂ = 0.20 m; at B: r₁ = 0.10 m, r₂ = 0.40 m; e = 1.60×10⁻¹⁹ C',['(a) E₁ = (9×10⁹)(4.00×10⁻⁹)/0.10² = 3600,  E₂ = (9×10⁹)(9.00×10⁻⁹)/0.20² = 2025','(b) E₁ = 3600,  E₂ = (9×10⁹)(9.00×10⁻⁹)/0.40² = 506','(c) F = (1.60×10⁻¹⁹)(1575)'],'(a) 1575 N/C, left  (b) 4110 N/C, right  (c) 2.5×10⁻¹⁶ N, right'),
     ('Proton: force along E. Electron: force OPPOSITE to E.',
      'Proton searah E, elektron KEBALIKAN arah E.')),
]


def html(s):
    """Plain text with Unicode powers, **bold** and V_b-style names -> small HTML."""
    s=s.replace('&','&amp;').replace('<','&lt;')
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=s.replace('V_b','V<sub>b</sub>').replace('Vₐ','V<sub>a</sub>').replace('E_y','E<sub>y</sub>').replace('Eₓ','E<sub>x</sub>').replace('I_enc','I<sub>enc</sub>').replace('∫₀ᴸ','∫<sub>0</sub><sup>L</sup>')
    t=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789−')
    s=re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+',lambda m:'<sup>'+m[0].translate(t)+'</sup>',s)
    s=re.sub('[₀₁₂]',lambda m:'<sub>'+str('₀₁₂'.index(m[0]))+'</sub>',s)
    s=re.sub(r'\(([a-d])\)',r'<i>(\1)</i>',s)
    return s.replace('  ',' &nbsp; ')


CSS = """*{box-sizing:border-box}body{margin:0;background:#f4f5f7;color:#1b2330;font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}main{max-width:820px;margin:auto;padding:14px}h1{font-size:1.35rem;margin:6px 0}header p{margin:0 0 10px;color:#556}
section{background:#fff;border:1px solid #dde1e8;border-radius:12px;padding:14px;margin:0 0 14px}h2{font-size:1.1rem;margin:0 0 8px;display:flex;gap:8px;align-items:center}h2 em{font-style:normal;background:#1b2330;color:#fff;border-radius:8px;min-width:30px;text-align:center;padding:1px 7px}
img{display:block;width:260px;max-width:100%;margin:0 0 10px;background:#fff}.f{background:#e8f6ee;border-left:4px solid #1f9d5c;border-radius:6px;padding:8px 12px;margin-bottom:10px;font-size:1.05rem}.f>span{display:block;font-size:.75rem;font-weight:700;color:#177346}
.v{border-top:1px solid #e6e9ee;padding:10px 0 4px}.tag{font-size:.75rem;font-weight:700}.real .tag{color:#1d5fc4}.mock .tag{color:#8a4bc0}.q{margin:2px 0 8px;color:#445}.r{display:grid;grid-template-columns:86px 1fr;gap:8px;margin:3px 0}.r>span{font-size:.8rem;font-weight:700;color:#667;padding-top:2px}.a>div{font-weight:700}i{font-style:normal;color:#667}
.trap{margin:8px 0 0;font-size:.92rem;background:#fff6df;border-radius:6px;padding:6px 10px}sub,sup{line-height:0;font-size:.72em}
@media(max-width:480px){.r{grid-template-columns:1fr;gap:0}}
@media print{body{background:#fff;font-size:10.5pt}section{break-inside:avoid;padding:8px 10px;margin-bottom:8px}main{padding:0;max-width:none}img{width:190px}}"""


def near(shown, value, tol=0.006):
    assert abs(value - shown) <= tol * abs(shown), (shown, value)


def check():
    k, u, e = 9e9, 2e-7, 1.6e-19
    near(0.240, 1.2 / (1 + sqrt(8 / .5))); near(0.200, .8 / (1 + sqrt(9)))
    rod = lambda lam, L, x: k * lam * (1 / (x - L) - 1 / x)
    near(1.12e5, rod(2.33e-6, .25, .375)); near(1.08e5, rod(4e-6, .3, .5))
    for q, q0, m, V, v in ((3e-9, 2e-9, 5e-9, 1350, 46), (5e-9, 1e-9, 2e-9, 2250, 67)):
        near(V, k * q * 50); near(v, sqrt(2 * q0 * 2 * V / m), .011)
    for a, b, V, C, Q, V1, V2, Q1, Q2 in ((6, 3, 18, 2, 36, 6, 12, 108, 54), (4, 12, 24, 3, 72, 18, 6, 96, 288)):
        assert (a * b / (a + b), C * V, Q / a, Q / b, a * V, b * V) == (C, Q, V1, V2, Q1, Q2)
    near(1.60e-4, 9.11e-31 * 1.41e6 / e / .05); near(1.11e-7, pi * .05 / 1.41e6)
    near(5.2e-2, 1.67e-27 * 2e5 / e / .04); near(6.3e-7, pi * .04 / 2e5)
    for I, a, r, R, b, c, d in ((170, .02, .01, .04, 8.5e-4, 1.7e-3, 8.5e-4), (90, .015, .005, .03, 4e-4, 1.2e-3, 6e-4)):
        near(b, u * I * r / a ** 2); near(c, u * I / a); near(d, u * I / R)
    g = 1 / sqrt(1 - .16)
    near(1.091, g); near(2.7e5, g * (3e8 - 1.199e8 * 2.5), .02); near(2.29, g * 2.1); near(6.55e8, g * 6e8); near(3.16, g * 2.9)
    for lam, K, L, c, phi in ((.65, 7.75, .65265, -.096, 95.5), (.5, 10, .50202, .164, 81)):
        L2 = 1240 / (1240 / lam - K)
        near(L, L2, 1e-5); near(c, 1 - (L2 - lam) / 2.42e-3); near(phi, degrees(acos(1 - (L2 - lam) / 2.42e-3)))
    for q1, r1, q2, x, y, X, Y, E, th in ((5e-9, .03, 20e-9, .04, .02, 1.3e5, 4e4, 1.37e5, 17), (4e-9, .02, 10e-9, .03, .04, 1.12e5, 2.9e4, 1.15e5, 14)):
        A, B, r = k * q1 / r1 ** 2, k * q2 / (x * x + y * y), hypot(x, y)
        ex, ey = A + B * x / r, B * y / r
        near(X, ex); near(Y, ey, .01); near(E, hypot(ex, ey)); near(th, degrees(atan(ey / ex)), .04)
    f = lambda q, r: k * q / r ** 2
    near(8750, f(12.5e-9, .1) - f(6.25e-9, .15)); near(6540, f(6.25e-9, .1) + f(12.5e-9, .35)); near(1.4e-15, e * 8750)
    near(1575, f(4e-9, .1) - f(9e-9, .2)); near(4110, f(4e-9, .1) + f(9e-9, .4)); near(2.5e-16, e * 1575, .01)


def solution(s):
    q, given, sub, answer = s
    return {"q": html(q), "given": html(given), "sub": [html(x) for x in sub], "answer": html(answer)}


def page(items):
    """The printable version (Indonesian notes, English solutions)."""
    row = lambda name, body, c="": f'<div class="r {c}"><span>{name}</span><div>{body}</div></div>'
    out = ""
    for it in items:
        img = ""
        if it["figure"]:
            with open(os.path.join(ROOT, it["figure"]), "rb") as f:
                img = f'<img src="data:image/png;base64,{base64.b64encode(f.read()).decode()}">'
        out += f'<section><h2><em>{it["n"]}</em>{it["title"]}</h2>{img}<div class="f"><span>Formula</span>'
        out += "".join(f"<div>{x}</div>" for x in it["formula"]) + "</div>"
        for key, tag in (("real", "REAL · asli"), ("mock", "MOCK · latihan")):
            s = it[key]
            out += (f'<div class="v {key}"><div class="tag">{tag}</div><p class="q">{s["q"]}</p>' + row("Given", s["given"])
                    + row("Substitute", "".join(f"<div>{x}</div>" for x in s["sub"])) + row("Answer", s["answer"], "a") + "</div>")
        out += f'<p class="trap">⚠️ {it["trap"]["id"]}</p></section>'
    return ('<!doctype html><meta charset="utf-8"><title>Physics II: essay problems, short version</title>'
            f"<style>@page{{size:A4;margin:10mm}}{CSS}</style><main><h1>Physics II: 11 essay problems, short version</h1>{out}</main>")


def main():
    check()
    items = [{"n": n, "title": html(t), "figure": IMG + fig if fig else None, "formula": [html(x) for x in formula],
              "real": solution(real), "mock": solution(mock), "trap": {"en": html(trap[0]), "id": html(trap[1])}}
             for n, t, fig, formula, real, mock, trap in PROBLEMS]
    with open(os.path.join(ROOT, "essay.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "essay.html")
        with open(src, "w", encoding="utf-8") as f:
            f.write(page(items))
        subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        "--print-to-pdf=" + os.path.abspath(os.path.join(ROOT, "homework", "essay-short.pdf")), src],
                       check=True, capture_output=True)
    print(f"essay.json: {len(items)} problems, numbers recomputed")


if __name__ == "__main__":
    main()
