"""Physics II draft final exam (chapters 21-25, 28-30, 37-38) as a practice set in college-physics-2/homework.json.

Run: python tools/physics/exam_draft.py

The questions come from a classmate's Study Pages guide (Aleksa Đorović), "Physics II all possible questions".
The answers and worked solutions here were computed for this site. Every question that repeats a homework question
was checked against the teacher's official homework answer (marked "same as HWnn"). The figures are cropped from
screenshots of that guide and live in college-physics-2/homework/img/exam-*.png. Re-running replaces only this set.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "college-physics-2")
SET_ID = "exam-draft"

ITEMS = []


def mcq(n, q, options, answer, why, fig=None, note=None):
    it = {"n": n, "kind": "mcq", "q": q, "options": options, "answer": "ABCDE".index(answer), "why": why, "solution": why}
    if fig:
        it["figure"] = f"homework/img/exam-{fig}.png"
    if note:
        it["note"] = note
    ITEMS.append(it)


def lines(*steps):
    """A calculation written the way the teacher wants it on the exam: the law, the formula, the numbers put in,
    then "therefore" with the unit (an answer alone gets 1 point). The site shows one step per line."""
    return "\n".join(steps)


def problem(n, q, parts, fig=None):
    it = {"n": n, "kind": "problem", "q": q,
          "parts": [{"label": l, "q": pq, "answer": a, "solution": s, "method": m} for l, pq, a, s, m in parts]}
    if fig:
        it["figure"] = f"homework/img/exam-{fig}.png"
    ITEMS.append(it)


# ---------------------------------------------------------------- Ch 21 Coulomb's law
mcq(1, "A conductor is distinguished from an insulator with the same number of atoms by the number of:",
    ["nearly free atoms", "electrons", "nearly free electrons", "protons", "molecules"], "C",
    "Both materials have the same atoms, so the same electrons and protons. A conductor has many *nearly free* "
    "electrons that can move through it. Same as HW01 Q1.")
mcq(2, "A 5.0-C charge is 10 m from a −2.0 C charge. The electrostatic force on the positive charge is:",
    ["$9.0\\times10^{8}$ N toward the negative charge", "$9.0\\times10^{8}$ N away from the negative charge",
     "$9.0\\times10^{9}$ N toward the negative charge", "$9.0\\times10^{9}$ N away from the negative charge",
     "none of these"], "A",
    "$F = k\\frac{|q_1q_2|}{r^2} = 9\\times10^9\\cdot\\frac{5\\cdot2}{10^2} = 9.0\\times10^8$ N. Opposite signs "
    "attract, so the force points toward the negative charge. Same as HW01 Q4.")
mcq(3, "A particle with charge $Q$ is on the $y$ axis a distance $a$ from the origin and a particle with charge $q$ is "
       "on the $x$ axis a distance $d$ from the origin. The value of $d$ for which the $x$ component of the force on "
       "the second particle is the greatest is:",
    ["0", "$a$", "$\\sqrt2\\,a$", "$a/2$", "$a/\\sqrt2$"], "E",
    "$F_x = kQq\\,\\frac{d}{(a^2+d^2)^{3/2}}$. Setting $dF_x/dd = 0$ gives $a^2 + d^2 = 3d^2$, so $d = a/\\sqrt2$. "
    "Same as HW01 Q5.")
mcq(4, "Particle 1 with charge $q_1$ and particle 2 with charge $q_2$ are on the $x$ axis, with particle 1 at $x = a$ "
       "and particle 2 at $x = -2a$. For the net force on a third charged particle, at the origin, to be zero, "
       "$q_1$ and $q_2$ must be related by $q_2 =$",
    ["$2q_1$", "$4q_1$", "$-2q_1$", "$-4q_1$", "$-q_1/4$"], "B",
    "The two charges sit on opposite sides of the origin, so their forces cancel only if they have the same sign. "
    "Equal sizes: $\\frac{q_1}{a^2} = \\frac{q_2}{(2a)^2}$, so $q_2 = 4q_1$. Same as HW01 Q8.")
mcq(5, "A particle with charge 2 μC is placed at the origin. An identical particle, with the same charge, is placed "
       "2 m from the origin on the $x$ axis, and a third identical particle, with the same charge, is placed 2 m from "
       "the origin on the $y$ axis. The magnitude of the force on the particle at the origin is:",
    ["$9.0\\times10^{-3}$ N", "$6.4\\times10^{-3}$ N", "$1.3\\times10^{-2}$ N", "$1.8\\times10^{-2}$ N",
     "$3.6\\times10^{-2}$ N"], "C",
    "Each push: $k\\frac{(2\\times10^{-6})^2}{2^2} = 9.0\\times10^{-3}$ N. They are perpendicular, so "
    "$F = \\sqrt2\\cdot9.0\\times10^{-3} = 1.3\\times10^{-2}$ N. Same as HW01 Q9.")
mcq(6, "Two particles, each with charge $Q$, and a third particle, with a charge $q$, are placed at the vertices of an "
       "equilateral triangle as shown. The total force on the particle with charge $q$ is:",
    ["parallel to the left side of the triangle", "parallel to the right side of the triangle",
     "parallel to the bottom side of the triangle", "perpendicular to the bottom side of the triangle",
     "perpendicular to the left side of the triangle"], "D",
    "The two equal pushes from the bottom corners are mirror images: their sideways parts cancel and the upward parts "
    "add, so the total is perpendicular to the bottom side. Same as HW01 Q10.", fig="q06")
mcq(7, "Charge is distributed uniformly on the surface of a spherical nonconducting shell. A point particle with "
       "charge $q$ is inside. The electrical force on the particle $q$ is least when:",
    ["it is near the inside surface of the shell", "it is at the center of the shell",
     "it is halfway between the shell center and the inside surface", "it is near, but not at, the center of the shell",
     "all of the above (the force is zero everywhere inside)"], "E",
    "Shell theorem: a uniform shell exerts no net force on a charge anywhere inside it. Same as HW01 Q11.")
mcq(8, "Two identical conducting spheres A and B carry equal charge and exert electrostatic forces of magnitude $F$ on "
       "each other. They are separated by a distance much larger than their diameters. A third identical conducting "
       "sphere C is uncharged. Sphere C is first touched to A, then to B, and finally removed. As a result, the "
       "electrostatic force between A and B becomes:",
    ["$F/2$", "$F/4$", "$3F/8$", "$F/16$", "0"], "C",
    "Touching identical spheres shares the charge equally. C with A: both $Q/2$. C with B: $(Q/2 + Q)/2 = 3Q/4$. "
    "New force $\\propto \\frac{Q}{2}\\cdot\\frac{3Q}{4} = \\frac38Q^2$, so $3F/8$. Same as HW01 Q13.")
mcq(9, "Identical point charges $Q$ are placed at each of the four corners of a 3.0 m × 4.0 m rectangle. If "
       "$Q = 40$ μC, what is the magnitude of the electrostatic force on any one of the charges?",
    ["3.0 N", "2.4 N", "1.8 N", "3.7 N", "2.0 N"], "B",
    "$kQ^2 = 14.4$ N·m². Neighbours: $14.4/3^2 = 1.6$ N and $14.4/4^2 = 0.9$ N; diagonal (5 m): 0.576 N along "
    "(0.6, 0.8). Components: $0.9 + 0.576(0.8) = 1.36$ N and $1.6 + 0.576(0.6) = 1.95$ N, so "
    "$F = \\sqrt{1.36^2 + 1.95^2} = 2.4$ N. Same as HW01 Q17.")
mcq(10, "A point charge $Q$ is placed at the origin. A second charge, $2Q$, is placed on the $x$ axis at $x = -3.0$ m. "
        "If $Q = 50$ μC, what is the magnitude of the electrostatic force on a third point charge, $-Q$, placed on the "
        "$y$ axis at $y = +4.0$ m?",
    ["2.5 N", "3.0 N", "3.7 N", "4.4 N", "1.8 N"], "B",
    "From $Q$ (4 m): $k Q^2/16 = 1.41$ N toward the origin ($-y$). From $2Q$ (5 m): $2kQ^2/25 = 1.80$ N toward "
    "(−3, 0), i.e. $(-1.08, -1.44)$ N. Sum $(-1.08, -2.85)$ N, magnitude 3.0 N. Same as HW01 Q19.")

# ---------------------------------------------------------------- Ch 22 electric field
mcq(11, "The diagram shows the electric field lines due to two charged parallel metal plates. We conclude that:",
    ["the upper plate is positive and the lower plate is negative",
     "a proton at X would experience the same force if it were placed at Y",
     "a proton at X experiences a greater force than if it were placed at Z",
     "a proton at X experiences less force than if it were placed at Z",
     "an electron at X could have its weight balanced by the electrical force"], "B",
    "Between the plates the lines are straight, parallel and evenly spaced: the field is uniform, so X and Y "
    "(and Z) feel the same force. Same as HW02 Q2.", fig="q11")
mcq(12, "An isolated charged point particle produces an electric field with magnitude $E$ at a point 2 m away from the "
        "charge. A point at which the field magnitude is $E/4$ is:",
    ["0.5 m away from the charge", "1 m away from the charge", "2 m away from the charge", "4 m away from the charge",
     "8 m away from the charge"], "D",
    "$E \\propto 1/r^2$: a quarter of the field means twice the distance, 4 m. Same as HW02 Q3.")
mcq(13, "An isolated charged point particle produces an electric field with magnitude $E$ at a point 2 m away. At a "
        "point 1 m from the particle the magnitude of the field is:",
    ["$E$", "$2E$", "$4E$", "$E/2$", "$E/4$"], "C",
    "Half the distance, $1/r^2$ gives four times the field. Same as HW02 Q4.")
mcq(14, "A uniform electric field of 300 N/C makes an angle of 25° with the dipole moment of an electric dipole. If the "
        "torque exerted by the field has a magnitude of $2.5\\times10^{-7}$ N·m, the dipole moment must be:",
    ["$8.3\\times10^{-10}$ C·m", "$9.2\\times10^{-10}$ C·m", "$2.0\\times10^{-9}$ C·m", "$8.3\\times10^{-5}$ C·m",
     "$1.8\\times10^{-4}$ C·m"], "C",
    "$\\tau = pE\\sin\\theta$, so $p = \\frac{2.5\\times10^{-7}}{300\\sin25^\\circ} = 2.0\\times10^{-9}$ C·m. "
    "Same as HW02 Q14.")
mcq(15, "The dipole moment of a dipole in a 300 N/C electric field is initially perpendicular to the field, but it "
        "rotates so it is in the same direction as the field. If the moment has a magnitude of $2\\times10^{-9}$ C·m "
        "the work done by the field is:",
    ["$-12\\times10^{-7}$ J", "$-6\\times10^{-7}$ J", "0 J", "$6\\times10^{-7}$ J", "$12\\times10^{-7}$ J"], "D",
    "$U = -pE\\cos\\theta$: from $0$ (perpendicular) to $-pE = -6\\times10^{-7}$ J. "
    "$W_{field} = -\\Delta U = +6\\times10^{-7}$ J. Same as HW02 Q15.")
mcq(16, "Charge $Q$ is distributed uniformly along a semicircle of radius $a$. Which formula below gives the correct "
        "magnitude of the force on a particle of charge $q$ located at the center of the circle?",
    ["$F = \\frac{1}{4\\pi\\varepsilon_0}\\frac{qQ}{\\pi a}$", "$F = \\frac{1}{4\\pi\\varepsilon_0}\\frac{qQ}{\\pi a^2}$",
     "$F = \\frac{1}{4\\pi\\varepsilon_0}\\frac{2qQ}{\\pi a}$", "$F = \\frac{1}{4\\pi\\varepsilon_0}\\frac{2qQ}{\\pi a^2}$",
     "$F = \\frac{1}{4\\pi\\varepsilon_0}\\frac{2qQ}{a^2}$"], "D",
    "Field at the centre of a semicircular arc: $E = \\frac{2k\\lambda}{a}$ with $\\lambda = \\frac{Q}{\\pi a}$, so "
    "$F = qE = \\frac{1}{4\\pi\\varepsilon_0}\\frac{2qQ}{\\pi a^2}$. Same as HW02 Q16.")
mcq(17, "Which one of the diagrams below is not a possible electric field configuration for a region of space which "
        "does not contain any charges?", ["A", "B", "C", "D", "E"], "D",
    "Field lines can never cross: at a crossing the field would point two ways at once. Diagram D has crossing lines. "
    "Same as HW02 Q19.", fig="q17")
mcq(18, "A 24 nC charge is distributed uniformly along the $x$ axis from $x = 2$ m to $x = 6$ m. Which of the following "
        "integrals is correct for the magnitude (in N/C) of the electric field at $x = +8$ m on the $x$ axis?",
    ["$\\int_2^6 54\\,dx/(8-x)^2$", "$\\int_2^6 216\\,dx/(8-x)^2$", "$\\int_2^6 54\\,dx/x^2$",
     "$\\int_2^6 216\\,dx/x^2$", "none of these"], "A",
    "$\\lambda = 24/4 = 6$ nC/m, so $k\\lambda = 9\\times10^9\\cdot6\\times10^{-9} = 54$. A piece at $x$ is "
    "$8 - x$ from the point: $E = \\int_2^6 \\frac{54\\,dx}{(8-x)^2}$. Same as HW02 Q20.")

# ---------------------------------------------------------------- Ch 23 Gauss' law
mcq(19, "The flux of the electric field $(24\\text{ N/C})\\hat i + (30\\text{ N/C})\\hat j + (16\\text{ N/C})\\hat k$ "
        "through a 2.0 m² portion of the $yz$ plane is:",
    ["32 N·m²/C", "34 N·m²/C", "42 N·m²/C", "48 N·m²/C", "60 N·m²/C"], "D",
    "The $yz$ plane has its normal along $x$, so only $E_x$ passes through: $\\Phi = 24 \\times 2.0 = 48$ N·m²/C.")
mcq(20, "A point particle with charge $q$ is at the center of a Gaussian surface in the form of a cube. The electric "
        "flux through any one face of the cube is:",
    ["$q/\\varepsilon_0$", "$q/4\\pi\\varepsilon_0$", "$q/4\\varepsilon_0$", "$q/6\\varepsilon_0$",
     "$q/16\\varepsilon_0$"], "D",
    "Total flux $q/\\varepsilon_0$, shared equally by six identical faces: $q/6\\varepsilon_0$.")
mcq(21, "Positive charge $Q$ is placed on a conducting spherical shell with inner radius $R_1$ and outer radius $R_2$. "
        "A particle with charge $q$ is placed at the center of the cavity. The magnitude of the electric field at a "
        "point in the cavity, a distance $r$ from the center, is:",
    ["$Q/4\\pi\\varepsilon_0R_1^2$", "$Q/4\\pi\\varepsilon_0(R_1^2-r^2)$", "$q/4\\pi\\varepsilon_0r^2$",
     "$(q+Q)/4\\pi\\varepsilon_0r^2$", "$(q+Q)/4\\pi\\varepsilon_0(R_1^2-r^2)$"], "C",
    "A Gaussian sphere of radius $r$ inside the cavity encloses only $q$; the shell's charge is outside it. "
    "$E = q/4\\pi\\varepsilon_0r^2$.")
mcq(22, "A particle with charge $+Q$ is placed outside a large neutral conducting sheet. At any point in the interior "
        "of the sheet the electric field produced by charges on the surface is directed:",
    ["toward the surface", "away from the surface", "toward $Q$", "away from $Q$", "none of the above"], "C",
    "Inside a conductor the total field is zero. $+Q$ makes a field pointing away from $Q$, so the surface charges "
    "must make an equal field pointing toward $Q$.")
mcq(23, "A spherical conducting shell has charge $Q$. A particle with charge $q$ is placed at the center of the cavity. "
        "The charge on the inner surface of the shell and the charge on the outer surface of the shell, respectively, "
        "are:",
    ["0, $Q$", "$q$, $Q - q$", "$Q$, 0", "$-q$, $Q + q$", "$-q$, 0"], "D",
    "Zero field inside the metal means the inner surface cancels $q$: $-q$. The total is still $Q$, so the outer "
    "surface holds $Q + q$.")
mcq(24, "Which of the following graphs represents the magnitude of the electric field as a function of the distance "
        "from the center of a solid charged conducting sphere of radius $R$?", ["A", "B", "C", "D", "E"], "E",
    "Inside a conductor $E = 0$; all the charge is on the surface. Outside it acts like a point charge: a jump at $R$, "
    "then $1/r^2$. That is graph E.", fig="q24")
mcq(25, "A conducting sphere of radius 0.01 m has a charge of $1.0\\times10^{-9}$ C deposited on it. The magnitude of "
        "the electric field just outside the surface of the sphere is:",
    ["0 N/C", "450 N/C", "900 N/C", "4500 N/C", "90,000 N/C"], "E",
    "$E = \\frac{kq}{R^2} = \\frac{9\\times10^9\\cdot1.0\\times10^{-9}}{(0.01)^2} = 9.0\\times10^4$ N/C.")
mcq(26, "A long line of charge with $\\lambda_\\ell$ charge per unit length runs along the cylindrical axis of a "
        "cylindrical conducting shell which carries a charge per unit length of $\\lambda_c$. The charge per unit "
        "length on the inner and outer surfaces of the shell, respectively, are:",
    ["$\\lambda_\\ell$ and $\\lambda_c$", "$-\\lambda_\\ell$ and $\\lambda_c + \\lambda_\\ell$",
     "$-\\lambda_\\ell$ and $\\lambda_c - \\lambda_\\ell$", "$\\lambda_\\ell + \\lambda_c$ and $\\lambda_c - \\lambda_\\ell$",
     "$\\lambda_\\ell - \\lambda_c$ and $\\lambda_c + \\lambda_\\ell$"], "B",
    "Same idea as question 23: the inner surface cancels the line, $-\\lambda_\\ell$; the rest of the shell's charge, "
    "$\\lambda_c + \\lambda_\\ell$, sits on the outer surface.")
mcq(27, "Two large conducting parallel plates carry charge of equal magnitude, one positive and the other negative, "
        "that is distributed uniformly over their inner surfaces. Rank the points 1 through 5 according to the "
        "magnitude of the electric field at the points, least to greatest.",
    ["1, 2, 3, 4, 5", "5, 4, 3, 2, 1", "1 and 4 and 5 tie, then 2 and 3 tie", "2 and 3 tie, then 1 and 4 tie, then 5",
     "2 and 3 tie, then 1 and 4 and 5 tie"], "C",
    "With equal and opposite charge on the inner faces, the field is $\\sigma/\\varepsilon_0$ between the plates "
    "(points 2, 3) and zero outside (points 1, 4, 5).", fig="q27")
mcq(28, "A solid insulating sphere of radius $R$ contains a positive charge that is distributed with a volume charge "
        "density that does not depend on angle but does increase linearly with distance from the sphere center. Which "
        "of the graphs below correctly gives the magnitude $E$ of the electric field as a function of the distance "
        "$r$ from the center of the sphere?", ["A", "B", "C", "D", "E"], "D",
    "With $\\rho = \\alpha r$, the enclosed charge grows like $r^4$, so inside $E \\propto r^4/r^2 = r^2$: a curve "
    "bending upward, then $1/r^2$ outside. A straight rise (graph C) belongs to a uniform sphere.", fig="q28",
    note="In the figure the middle graph of the top row is labelled D by mistake; it is graph B. The answer D is the "
         "curved rise in the bottom row.")
mcq(29, "Positive charge $Q$ is placed on a conducting spherical shell with inner radius $R_1$ and outer radius $R_2$. "
        "A point charge $q$ is placed at the center of the cavity. The magnitude of the electric field at a point "
        "outside the shell, a distance $r$ from the center, is:",
    ["$Q/4\\pi\\varepsilon_0R_1^2$", "$Q/4\\pi\\varepsilon_0(R_1^2-r^2)$", "$q/4\\pi\\varepsilon_0r^2$",
     "$(Q+q)/4\\pi\\varepsilon_0r^2$", "$(q+Q)/4\\pi\\varepsilon_0(R_1^2-r^2)$"], "D",
    "A Gaussian sphere outside the shell encloses everything, $Q + q$: $E = (Q+q)/4\\pi\\varepsilon_0r^2$.")
mcq(30, "Charge $Q$ is distributed uniformly throughout an insulating sphere of radius $R$. The magnitude of the "
        "electric field at a point $R/2$ from the center is:",
    ["$Q/4\\pi\\varepsilon_0R^2$", "$Q/\\pi\\varepsilon_0R^2$", "$3Q/4\\pi\\varepsilon_0R^2$",
     "$Q/8\\pi\\varepsilon_0R^2$", "none of these"], "D",
    "Inside a uniform sphere $E = \\frac{Qr}{4\\pi\\varepsilon_0R^3}$. At $r = R/2$: $\\frac{Q}{8\\pi\\varepsilon_0R^2}$.")
mcq(31, "Positive charge $Q$ is distributed uniformly throughout an insulating sphere of radius $R$, centered at the "
        "origin. A particle with a positive charge $Q$ is placed at $x = 2R$ on the $x$ axis. The magnitude of the "
        "electric field at $x = R/2$ on the $x$ axis is:",
    ["$Q/72\\pi\\varepsilon_0R^2$", "$Q/8\\pi\\varepsilon_0R^2$", "$7Q/18\\pi\\varepsilon_0R^2$",
     "$11Q/18\\pi\\varepsilon_0R^2$", "none of these"], "A",
    "Sphere: $\\frac{kQ}{2R^2}$ in $+x$. Point charge, $1.5R$ away: $\\frac{kQ}{2.25R^2} = \\frac{4kQ}{9R^2}$ in $-x$. "
    "Net $kQ/R^2\\,(\\frac12 - \\frac49) = \\frac{kQ}{18R^2} = \\frac{Q}{72\\pi\\varepsilon_0R^2}$.")
mcq(32, "A constant electric field, $\\vec E = (3\\hat i + 4\\hat j)$ N/C, goes through a surface with area "
        "$\\vec A = (8\\hat i - 6\\hat k)$ m². (This surface can also be expressed as an area of 10 m² with the "
        "direction of the unit vector $(0.8\\hat i - 0.6\\hat k)$.) What is the magnitude of the electric flux "
        "through this area?",
    ["24 N·m²/C", "48 N·m²/C", "0.24 N·m²/C", "0.48 N·m²/C", "0"], "A",
    "$\\Phi = \\vec E\\cdot\\vec A = 3(8) + 4(0) + 0(-6) = 24$ N·m²/C.")
mcq(33, "Charges $q$ and $Q$ are placed on the $x$ axis at $x = 0$ and $x = 2.0$ m, respectively. If $q = -40$ pC and "
        "$Q = +30$ pC, determine the net flux through a spherical surface (radius 1.0 m) centered on the origin.",
    ["−9.6 N·m²/C", "−6.8 N·m²/C", "−8.5 N·m²/C", "−4.5 N·m²/C", "−1.1 N·m²/C"], "D",
    "Only $q$ is inside the 1.0 m sphere ($Q$ at 2.0 m is outside): "
    "$\\Phi = q/\\varepsilon_0 = -40\\times10^{-12}/8.85\\times10^{-12} = -4.5$ N·m²/C.")
mcq(34, "The axis of a long hollow metallic cylinder (inner radius = 1.0 cm, outer radius = 2.0 cm) coincides with a "
        "long wire. The wire has a linear charge density of −8.0 pC/m, and the cylinder has a net charge per unit "
        "length of −4.0 pC/m. Determine the magnitude of the electric field 3.0 cm from the axis.",
    ["5.4 N/C", "7.2 N/C", "4.3 N/C", "3.6 N/C", "2.4 N/C"], "B",
    "At 3.0 cm the Gaussian cylinder encloses the wire and the cylinder: $\\lambda = -8.0 - 4.0 = -12$ pC/m. "
    "$E = \\frac{2k|\\lambda|}{r} = \\frac{2\\cdot9\\times10^9\\cdot12\\times10^{-12}}{0.030} = 7.2$ N/C.")
mcq(35, "A 5.0 nC point charge is embedded at the center of a nonconducting sphere (radius = 2.0 cm) which has a "
        "charge of −8.0 nC distributed uniformly throughout its volume. What is the magnitude of the electric field "
        "at a point that is 1.0 cm from the center of the sphere?",
    ["$1.8\\times10^5$ N/C", "$9.0\\times10^4$ N/C", "$3.6\\times10^5$ N/C", "$2.7\\times10^5$ N/C",
     "$7.2\\times10^5$ N/C"], "C",
    "Enclosed at 1.0 cm: $5.0 - 8.0(1/2)^3 = 4.0$ nC. "
    "$E = \\frac{9\\times10^9\\cdot4.0\\times10^{-9}}{(0.010)^2} = 3.6\\times10^5$ N/C.")

# ---------------------------------------------------------------- Ch 24 potential
mcq(36, "If 500 J of work are required to carry a 40 C charge from one point to another, the potential difference "
        "between these two points is:",
    ["12.5 V", "20,000 V", "0.08 V", "depends on the path", "none of these"], "A",
    "$\\Delta V = W/q = 500/40 = 12.5$ V. Same as HW04 Q1.")
mcq(37, "The graph shows the electric field as a function of position in a particular region of space. If "
        "$E_{xs} = 100$ N/C, what is the potential difference between $x = 3$ m and $x = 6$ m?",
    ["250 V", "50 V", "0 V", "−50 V", "−250 V"], "E",
    "$V(6) - V(3) = -\\int_3^6 E_x\\,dx$ = minus the area: a triangle from 3 to 4 m ($\\frac12\\cdot1\\cdot100 = 50$) "
    "plus a rectangle from 4 to 6 m ($2\\cdot100 = 200$), so $-250$ V. Same as HW04 Q3.", fig="q37")
mcq(38, "A particle with a charge of $5.5\\times10^{-8}$ C is fixed at the origin. A particle with a charge of "
        "$-2.3\\times10^{-8}$ C is moved from $x = 3.5$ cm on the $x$ axis to $y = 4.3$ cm on the $y$ axis. The change "
        "in potential energy of the two-particle system is:",
    ["$3.1\\times10^{-5}$ J", "$-3.1\\times10^{-5}$ J", "$6.0\\times10^{-5}$ J", "$-6.0\\times10^{-5}$ J", "0 J"], "C",
    "$\\Delta U = kq_1q_2\\left(\\frac{1}{r_f} - \\frac{1}{r_i}\\right) = 9\\times10^9(5.5\\times10^{-8})(-2.3\\times10^{-8})"
    "\\left(\\frac{1}{0.043} - \\frac{1}{0.035}\\right) = +6.0\\times10^{-5}$ J. Same as HW04 Q9.")
mcq(39, "Charge of uniform density 50 nC/m³ is distributed throughout the inside of a long nonconducting cylindrical "
        "rod (radius = 5.0 cm). Determine the magnitude of the potential difference of point A (2.0 cm from the axis "
        "of the rod) and point B (4.0 cm from the axis).",
    ["2.7 V", "2.0 V", "2.4 V", "1.7 V", "3.4 V"], "D",
    "Inside the rod $E = \\frac{\\rho r}{2\\varepsilon_0}$, so $|\\Delta V| = \\frac{\\rho}{4\\varepsilon_0}(r_B^2 - r_A^2) "
    "= \\frac{50\\times10^{-9}}{4\\cdot8.85\\times10^{-12}}(0.0016 - 0.0004) = 1.7$ V. Same as HW04 Q19.")
mcq(40, "A solid conducting sphere (radius = 5.0 cm) has a charge of 0.25 nC distributed uniformly on its surface. If "
        "point A is located at the center of the sphere and point B is 15 cm from the center, what is the magnitude "
        "of the electric potential difference between these two points?",
    ["23 V", "30 V", "15 V", "45 V", "60 V"], "B",
    "The whole conductor, centre included, is at $kQ/R = 45$ V. At B: $kQ/0.15 = 15$ V. Difference 30 V. "
    "Same as HW04 Q20.")

# ---------------------------------------------------------------- Ch 25 capacitance
mcq(41, "A parallel-plate capacitor C has a charge $Q$. The actual charges on its plates are:",
    ["$Q$, $Q$", "$Q/2$, $Q/2$", "$Q$, $-Q$", "$Q/2$, $-Q/2$", "$Q$, 0"], "C",
    "\"A capacitor has charge $Q$\" means $+Q$ on one plate and $-Q$ on the other. Same as HW05 Q1.")
mcq(42, "The capacitance of a single isolated spherical conductor with radius $R$ is proportional to:",
    ["$R$", "$R^2$", "$1/R$", "$1/R^2$", "none of these"], "A",
    "$V = \\frac{kQ}{R}$, so $C = Q/V = 4\\pi\\varepsilon_0R$. Same as HW05 Q4.")
mcq(43, "Capacitor $C_1$ is connected alone to a battery and charged until the magnitude of the charge on each plate "
        "is $4.0\\times10^{-8}$ C. Then it is removed from the battery and connected to two other capacitors $C_2$ "
        "and $C_3$, as shown. The charge on the positive plate of $C_1$ is then $1.0\\times10^{-8}$ C. The charges on "
        "the positive plates of $C_2$ and $C_3$ are:",
    ["$q_2 = 3.0\\times10^{-8}$ C and $q_3 = 3.0\\times10^{-8}$ C", "$q_2 = 2.0\\times10^{-8}$ C and $q_3 = 2.0\\times10^{-8}$ C",
     "$q_2 = 5.0\\times10^{-8}$ C and $q_3 = 1.0\\times10^{-8}$ C", "$q_2 = 3.0\\times10^{-8}$ C and $q_3 = 1.0\\times10^{-8}$ C",
     "$q_2 = 1.0\\times10^{-8}$ C and $q_3 = 3.0\\times10^{-8}$ C"], "A",
    "$C_1$ lost $3.0\\times10^{-8}$ C, which flowed onto the branch of $C_2$ and $C_3$. They are in series, so both "
    "hold the same charge: $3.0\\times10^{-8}$ C each. Same as HW05 Q8.", fig="q43")
mcq(44, "A charged capacitor stores 10 C at 40 V. Its stored energy is:", ["400 J", "200 J", "4 J", "2.5 J", "1.25 J"],
    "B", "$U = \\frac12QV = \\frac12\\cdot10\\cdot40 = 200$ J. Same as HW05 Q9.")
mcq(45, "Capacitors A and B are identical. Capacitor A is charged so it stores 4 J of energy and capacitor B is "
        "uncharged. The capacitors are then connected in parallel. The total stored energy in the capacitors is now:",
    ["16 J", "8 J", "4 J", "2 J", "1 J"], "D",
    "The charge splits equally, $Q/2$ each. $U = 2\\cdot\\frac{(Q/2)^2}{2C} = \\frac12\\cdot\\frac{Q^2}{2C} = 2$ J. "
    "Half the energy is lost (as heat and radiation in the wires). Same as HW05 Q10.")
mcq(46, "A parallel-plate capacitor has a plate area of 0.30 m² and a plate separation of 0.10 mm. If the charge on "
        "each plate has a magnitude of $5.0\\times10^{-6}$ C, what is the energy density in its electric field?",
    ["0.16 J/m³", "3.5 J/m³", "7.8 J/m³", "16 J/m³", "24 J/m³"], "D",
    "$u = \\frac{\\varepsilon_0E^2}{2} = \\frac{\\sigma^2}{2\\varepsilon_0}$ with $\\sigma = 5.0\\times10^{-6}/0.30$: "
    "$u = 16$ J/m³. The gap does not matter. Same as HW05 Q13.")
mcq(47, "Determine the energy stored in $C_2$ when $C_1 = 15$ μF, $C_2 = 10$ μF, $C_3 = 20$ μF, and $V_0 = 18$ V.",
    ["0.72 mJ", "0.32 mJ", "0.50 mJ", "0.18 mJ", "1.60 mJ"], "D",
    "$C_2 \\parallel C_3 = 30$ μF, in series with $C_1$: $C = \\frac{15\\cdot30}{45} = 10$ μF, $Q = 180$ μC. "
    "$V_{23} = 180/30 = 6$ V, $U_2 = \\frac12(10\\text{ μF})(6)^2 = 0.18$ mJ. Same as HW05 Q16.", fig="q47")

# ---------------------------------------------------------------- Ch 28 magnetic force
mcq(48, "A uniform magnetic field is directed into the page. A charged particle, moving in the plane of the page, "
        "follows a clockwise spiral of decreasing radius as shown. A reasonable explanation is:",
    ["the charge is positive and slowing down", "the charge is negative and slowing down",
     "the charge is positive and speeding up", "the charge is negative and speeding up", "none of the above"], "B",
    "Moving clockwise with $\\vec B$ into the page, $\\vec v\\times\\vec B$ points outward, so only a negative charge "
    "is pushed toward the centre. $r = mv/|q|B$ shrinks, so $v$ is decreasing.", fig="q48")
mcq(49, "You are facing a loop of wire which carries a clockwise current of 3.0 A and which surrounds an area of "
        "$5.8\\times10^{-2}$ m². The magnetic dipole moment of the loop is:",
    ["3.0 A·m², into the page", "3.0 A·m², out of the page", "0.17 A·m², into the page", "0.17 A·m², out of the page",
     "0.17 A·m², left to right"], "C",
    "$\\mu = IA = 3.0 \\times 0.058 = 0.17$ A·m². Right-hand rule: a clockwise current gives a moment into the page.")
mcq(50, "A loop of current-carrying wire has a magnetic dipole moment of $5.0\\times10^{-4}$ A·m². If the dipole moment "
        "makes an angle of 57° with a magnetic field of 0.35 T, what is its potential energy?",
    ["$-9.5\\times10^{-5}$ J", "$-1.5\\times10^{-4}$ J", "$-1.8\\times10^{-4}$ J", "$+1.5\\times10^{-4}$ J",
     "$+9.5\\times10^{-5}$ J"], "A",
    "$U = -\\mu B\\cos\\theta = -(5.0\\times10^{-4})(0.35)\\cos57^\\circ = -9.5\\times10^{-5}$ J.")
mcq(51, "A loop of current-carrying wire has a magnetic dipole moment of $5.0\\times10^{-4}$ A·m². The moment initially "
        "is aligned with a 0.50 T magnetic field. To rotate the loop so its dipole moment is perpendicular to the "
        "field and hold it in that orientation, you must do work of:",
    ["0 J", "$2.5\\times10^{-4}$ J", "$-2.5\\times10^{-4}$ J", "$1.0\\times10^{-3}$ J", "$-1.0\\times10^{-3}$ J"], "B",
    "$W_{you} = \\Delta U = 0 - (-\\mu B) = \\mu B = 2.5\\times10^{-4}$ J.")
mcq(52, "A velocity selector uses a fixed electric field of magnitude $E$ and the magnetic field is varied to select "
        "particles of various energies. If a magnetic field of magnitude $B$ is used to select a particle of a certain "
        "energy and mass, what magnitude of magnetic field is needed to select a particle of equal mass but twice the "
        "energy?", ["0.50 B", "1.4 B", "2.0 B", "0.71 B", "1.7 B"], "D",
    "Selected speed $v = E/B$. Twice the kinetic energy at the same mass means $v\\sqrt2$, so "
    "$B' = B/\\sqrt2 = 0.71B$.")
mcq(53, "A straight wire of length 70 cm carries a current of 50 A and makes an angle of 60° with a uniform magnetic "
        "field. If the force on the wire is 1.0 N what is the magnitude of $B$?",
    ["41 mT", "33 mT", "55 mT", "87 mT", "57 mT"], "B",
    "$F = ILB\\sin\\theta$, so $B = \\frac{1.0}{50\\cdot0.70\\cdot\\sin60^\\circ} = 0.033$ T = 33 mT.")

# ---------------------------------------------------------------- Ch 29 fields of currents
mcq(54, "Which graph correctly gives the magnitude of the magnetic field outside an infinitely long, very thin, "
        "straight current-carrying wire as a function of the distance $r$ from the wire?",
    ["I", "II", "III", "IV", "V"], "E",
    "$B = \\frac{\\mu_0I}{2\\pi r}$: a $1/r$ curve, graph V.", fig="q54")
mcq(55, "Two parallel long wires carry the same current and repel each other with a force $F$ per unit length. If both "
        "these currents are doubled and the wire separation tripled, the force per unit length becomes:",
    ["$2F/9$", "$4F/9$", "$2F/3$", "$4F/3$", "$6F$"], "D",
    "$F/L = \\frac{\\mu_0I_1I_2}{2\\pi d}$: $\\times2\\times2/3 = 4/3$.")
mcq(56, "Two parallel wires, 4 cm apart, carry currents of 2 A and 4 A respectively, in opposite directions. The force "
        "per unit length of one wire on the other is:",
    ["$1\\times10^{-3}$ N/m, repulsive", "$1\\times10^{-3}$ N/m, attractive", "$4\\times10^{-5}$ N/m, repulsive",
     "$4\\times10^{-5}$ N/m, attractive", "none of these"], "C",
    "$F/L = \\frac{\\mu_0I_1I_2}{2\\pi d} = \\frac{2\\times10^{-7}\\cdot2\\cdot4}{0.04} = 4\\times10^{-5}$ N/m. "
    "Opposite currents repel.")
mcq(57, "A long straight wire carrying a 3.0 A current enters a room through a window 1.5 m high and 1.0 m wide. The "
        "path integral $\\oint\\vec B\\cdot d\\vec s$ around the window frame has the value:",
    ["0.20 T·m", "$2.5\\times10^{-7}$ T·m", "$3.0\\times10^{-7}$ T·m", "$3.8\\times10^{-6}$ T·m", "none of these"], "D",
    "Ampère's law: $\\oint\\vec B\\cdot d\\vec s = \\mu_0I_{enc} = 4\\pi\\times10^{-7}\\cdot3.0 = 3.8\\times10^{-6}$ T·m. "
    "The window size does not matter.")
mcq(58, "In the figure, there are three wires carrying currents in the indicated directions, and an Amperian loop. "
        "The sign of the contribution of the current in each wire to the path integral $\\oint\\vec B\\cdot d\\vec s$ "
        "in Ampère's Law is:",
    ["$i_1$ +, $i_2$ −, $i_3$ 0", "$i_1$ −, $i_2$ +, $i_3$ 0", "$i_1$ +, $i_2$ +, $i_3$ −", "$i_1$ −, $i_2$ −, $i_3$ +",
     "$i_1$ +, $i_2$ −, $i_3$ −"], "A",
    "The loop runs counterclockwise (follow the arrows), so curl your right hand that way: currents out of the page "
    "count +. $i_1$ (out, inside) +, $i_2$ (into the page, inside) −, $i_3$ is outside the loop: 0.", fig="q58")
mcq(59, "Two long straight wires enter a room through a window. One carries a current of 3.0 A into the room while the "
        "other carries a current of 5.0 A out. The magnitude of the path integral $\\oint\\vec B\\cdot d\\vec s$ around "
        "the window frame is:",
    ["$2.5\\times10^{-6}$ T·m", "$3.8\\times10^{-6}$ T·m", "$6.3\\times10^{-6}$ T·m", "$1.0\\times10^{-5}$ T·m",
     "none of these"], "A",
    "Net current through the frame: $5.0 - 3.0 = 2.0$ A. $\\mu_0\\cdot2.0 = 2.5\\times10^{-6}$ T·m.")
mcq(60, "A hollow cylindrical conductor (inner radius = $a$, outer radius = $b$) carries a current $i$ uniformly spread "
        "over its cross section. Which graph below correctly gives $B$ as a function of the distance $r$ from the "
        "center of the cylinder?", ["I", "II", "III", "IV", "V"], "C",
    "$r < a$: no enclosed current, $B = 0$. $a < r < b$: $B$ grows as more current is enclosed. $r > b$: $B \\propto 1/r$. "
    "Zero, rise, then fall is graph III.", fig="q60")
mcq(61, "A conducting hollow cylinder (inner radius = $a$, outer radius = $b$) carries a current of 40 A that is "
        "uniformly distributed over the cross section of the conductor. If $a = 3.0$ mm and $b = 6.0$ mm, what is "
        "the magnitude of the (line) integral $\\oint\\vec B\\cdot d\\vec s$ around a circular path (radius = 5.0 mm) "
        "centered on the axis of the cylinder and in a plane perpendicular to that axis?",
    ["50 μT·m", "30 μT·m", "22 μT·m", "37 μT·m", "47 μT·m"], "B",
    "$I_{enc} = 40\\cdot\\frac{5^2 - 3^2}{6^2 - 3^2} = 23.7$ A, so $\\oint\\vec B\\cdot d\\vec s = \\mu_0I_{enc} = "
    "3.0\\times10^{-5}$ T·m = 30 μT·m.")

# ---------------------------------------------------------------- Ch 30 induction
mcq(62, "A circular loop of wire is positioned half in and half out of a square region of constant uniform magnetic "
        "field directed into the page, as shown. To induce a clockwise current in this loop:",
    ["move it in +x direction", "move it in +y direction", "move it in −x direction", "move it in −y direction",
     "increase the strength of the magnetic field"], "A",
    "A clockwise current makes a field into the page inside the loop, which is what Lenz's law produces when the "
    "into-page flux is decreasing. Pull the loop out of the field: $+x$. Moving in $-x$ or increasing $B$ would "
    "give a counterclockwise current; moving along $y$ changes nothing.", fig="q62")
mcq(63, "The figure shows a bar moving to the right on two conducting rails. To make an induced current $i$ in the "
        "direction indicated, a constant magnetic field between the rails should be in what direction?",
    ["Right", "Left", "Into the page", "Out of the page", "Impossible, cannot be done with a constant magnetic field"],
    "C",
    "The arrows show $i$ going counterclockwise, which makes a field out of the page inside the circuit. The area grows "
    "as the bar moves right, so Lenz's law says the induced field opposes an increasing flux: the applied field is "
    "into the page.", fig="q63")
mcq(64, "A square loop of wire moves with a constant speed $v$ from a field-free region into a region of uniform $B$ "
        "field, as shown. Which of the five graphs correctly shows the induced current $i$ in the loop as a function "
        "of time $t$?", ["I", "II", "III", "IV", "V"], "C",
    "At constant speed the flux changes at a constant rate while the loop enters, so the current is constant (a flat "
    "pulse). Fully inside: no change, $i = 0$. Leaving: the flux decreases, so the current reverses. That is graph III.",
    fig="q64",
    note="This assumes the loop passes all the way through the field region, as the drawing suggests. If it only "
         "enters, there is just the first flat pulse.")
mcq(65, "A 3.5 mH inductor and a 4.5 mH inductor are connected in parallel. The equivalent inductance is:",
    ["0.13 mH", "0.51 mH", "1.0 mH", "2.0 mH", "8.0 mH"], "D",
    "Inductors combine like resistors: $\\frac{1}{L} = \\frac{1}{3.5} + \\frac{1}{4.5}$, $L = 1.97$ mH ≈ 2.0 mH.")
mcq(66, "A copper rod of mass $m$ slides under gravity on two smooth parallel rails $l$ distance apart and set at an "
        "angle $\\theta$ to the horizontal. At the bottom, the rails are joined by a resistance $R$. There is a uniform "
        "magnetic field perpendicular to the plane of the rails. The terminal velocity of the rod is:",
    ["$mgR\\cos\\theta/(B^2l^2)$", "$mgR\\sin\\theta/(B^2l^2)$", "$mgR\\tan\\theta/(B^2l^2)$",
     "$mgR\\cot\\theta/(B^2l^2)$"], "B",
    "emf $Blv$, current $Blv/R$, magnetic drag $\\frac{B^2l^2v}{R}$ along the rails. Terminal speed when it equals the "
    "gravity component $mg\\sin\\theta$: $v_T = \\frac{mgR\\sin\\theta}{B^2l^2}$.", fig="q66")
mcq(67, "A long straight wire is parallel to one edge and is in the plane of a single-turn rectangular loop as shown. "
        "If the loop is moving in the plane shown so that the distance $x$ changes at a constant rate of 20 cm/s, what "
        "is the magnitude of the emf induced in the loop at the instant $x = 5.0$ cm? Let $I = 50$ A, $a = 50$ cm, "
        "$b = 6.0$ cm.",
    ["11 μV", "22 μV", "27 μV", "16 μV", "34 μV"], "A",
    "$\\Phi = \\frac{\\mu_0Ia}{2\\pi}\\ln\\frac{x+b}{x}$, so "
    "$|\\mathcal E| = \\frac{\\mu_0Ia}{2\\pi}\\,v\\left(\\frac1x - \\frac{1}{x+b}\\right) = "
    "(2\\times10^{-7})(50)(0.50)(0.20)\\left(\\frac{1}{0.05} - \\frac{1}{0.11}\\right) = 1.1\\times10^{-5}$ V = 11 μV.",
    fig="q67")

# ---------------------------------------------------------------- Ch 37 relativity
mcq(68, "At speeds approaching the speed of light, the kinetic energy of a moving object is equal to",
    ["$\\frac12m_0v^2$", "$\\frac12m_0c^2$", "$m_0c^2/\\sqrt{1-(v/c)^2}$", "$m_0c^2/\\sqrt{1-(v/c)^2} - m_0c^2$"], "D",
    "Kinetic energy is total energy minus rest energy: $K = \\gamma m_0c^2 - m_0c^2$.")
mcq(69, "An electron ($m = 9.11\\times10^{-31}$ kg) has a speed of $0.95c$. The magnitude of its momentum is:",
    ["$2.6\\times10^{-22}$ kg·m/s", "$2.9\\times10^{-22}$ kg·m/s", "$6.0\\times10^{-22}$ kg·m/s",
     "$8.3\\times10^{-22}$ kg·m/s", "$8.8\\times10^{-22}$ kg·m/s"], "D",
    "$\\gamma = 1/\\sqrt{1 - 0.95^2} = 3.20$; $p = \\gamma mv = 3.20(9.11\\times10^{-31})(0.95)(3\\times10^8) = "
    "8.3\\times10^{-22}$ kg·m/s. (A is the classical $mv$, the trap.)")
mcq(70, "An electron ($m = 9.11\\times10^{-31}$ kg) has a speed of $0.95c$. Its kinetic energy is:",
    ["$8.2\\times10^{-14}$ J", "$1.8\\times10^{-13}$ J", "$2.0\\times10^{-13}$ J", "$2.2\\times10^{-13}$ J",
     "$2.6\\times10^{-13}$ J"], "B",
    "$K = (\\gamma - 1)mc^2 = 2.20 \\times 8.20\\times10^{-14} = 1.8\\times10^{-13}$ J.")
mcq(71, "The mass of a particle is $m$. In order for its total energy to be twice its rest energy, its momentum must be:",
    ["$mc/2$", "$mc/\\sqrt2$", "$mc$", "$\\sqrt3\\,mc$", "$2mc$"], "D",
    "$E^2 = (pc)^2 + (mc^2)^2$ with $E = 2mc^2$: $(pc)^2 = 3(mc^2)^2$, so $p = \\sqrt3\\,mc$.")
mcq(72, "If the kinetic energy of a particle is equal to its rest energy then its speed must be:",
    ["$0.25c$", "$0.50c$", "$0.87c$", "$c$", "unknown unless its mass is given"], "C",
    "$K = mc^2$ means $\\gamma = 2$, so $v = c\\sqrt{1 - 1/4} = 0.87c$.")
mcq(73, "An electron ($m = 9.11\\times10^{-31}$ kg) has a momentum of $1.3\\times10^{-21}$ kg·m/s. Its kinetic energy is:",
    ["$6.3\\times10^{-14}$ J", "$8.2\\times10^{-14}$ J", "$1.5\\times10^{-13}$ J", "$3.2\\times10^{-13}$ J",
     "$4.0\\times10^{-13}$ J"], "D",
    "$pc = 3.9\\times10^{-13}$ J and $mc^2 = 8.2\\times10^{-14}$ J. $E = \\sqrt{(pc)^2 + (mc^2)^2} = 3.99\\times10^{-13}$ J, "
    "$K = E - mc^2 = 3.2\\times10^{-13}$ J.")
mcq(74, "A certain particle has a kinetic energy of $3.2\\times10^{-10}$ J and a momentum of $1.7\\times10^{-18}$ kg·m/s. "
        "Its mass is:",
    ["$9.1\\times10^{-31}$ kg", "$2.7\\times10^{-27}$ kg", "$4.5\\times10^{-27}$ kg", "$6.3\\times10^{-27}$ kg",
     "$8.6\\times10^{-27}$ kg"], "B",
    "$(K + mc^2)^2 = (pc)^2 + (mc^2)^2$ gives $mc^2 = \\frac{(pc)^2 - K^2}{2K} = \\frac{(5.1\\times10^{-10})^2 - "
    "(3.2\\times10^{-10})^2}{6.4\\times10^{-10}} = 2.46\\times10^{-10}$ J, so $m = 2.7\\times10^{-27}$ kg.")

# ---------------------------------------------------------------- Ch 38 photons and matter waves
mcq(75, "Consider the following three particles: 1. a free electron with kinetic energy $K_0$; 2. a free proton with "
        "kinetic energy $K_0$; 3. a free proton with kinetic energy $2K_0$. Rank them according to the wavelengths of "
        "their waves, least to greatest.",
    ["1, 2, 3", "3, 2, 1", "2, 3, 1", "1, 3, 2", "1, then 2 and 3 tied"], "B",
    "$\\lambda = h/p$ with $p = \\sqrt{2mK}$: bigger mass or energy means bigger $p$ and a shorter wavelength. "
    "Proton $2K_0$ (3) is shortest, then proton $K_0$ (2), then the electron (1).")
mcq(76, "The frequency and wavelength of the matter wave associated with a 10 eV free electron are:",
    ["$1.5\\times10^{34}$ Hz, $3.9\\times10^{-10}$ m", "$1.5\\times10^{34}$ Hz, $1.3\\times10^{-34}$ m",
     "$2.4\\times10^{15}$ Hz, $1.2\\times10^{-9}$ m", "$2.4\\times10^{15}$ Hz, $3.9\\times10^{-10}$ m",
     "$4.8\\times10^{15}$ Hz, $1.9\\times10^{-10}$ m"], "D",
    "$f = E/h = \\frac{10\\cdot1.6\\times10^{-19}}{6.63\\times10^{-34}} = 2.4\\times10^{15}$ Hz. "
    "$p = \\sqrt{2mK} = 1.7\\times10^{-24}$ kg·m/s, $\\lambda = h/p = 3.9\\times10^{-10}$ m.")
mcq(77, "A free electron and a free proton have the same speed. This means that, compared to the matter wave "
        "associated with the proton, the matter wave associated with the electron has:",
    ["a shorter wavelength and a greater frequency", "a longer wavelength and a greater frequency",
     "a shorter wavelength and a smaller frequency", "the same wavelength and a greater frequency",
     "a longer wavelength and a smaller frequency"], "E",
    "Same speed, much smaller mass: smaller $p$, so longer $\\lambda = h/p$; smaller energy, so smaller $f = E/h$.")
mcq(78, "Identical particles, each with energy $E$, are incident on the following four potential energy barriers: "
        "1. height $5E$, width $2L$; 2. height $10E$, width $L$; 3. height $17E$, width $L/2$; 4. height $26E$, width "
        "$L/3$. Rank the barriers in terms of the probability that the particles tunnel through them, from least "
        "probability to greatest probability.",
    ["1, 2, 3, 4", "4, 3, 2, 1", "1 and 2 tied, then 3, then 4", "1, then 2 and 3 tied, then 4", "3, 2, 1, 4"], "A",
    "$T \\approx e^{-2bL}$ with $b \\propto \\sqrt{U - E}$. Compare $\\sqrt{U/E - 1}\\times$width: "
    "$\\sqrt4\\cdot2L = 4L$, $\\sqrt9\\cdot L = 3L$, $\\sqrt{16}\\cdot\\frac L2 = 2L$, $\\sqrt{25}\\cdot\\frac L3 = 1.67L$. "
    "The biggest exponent tunnels least: 1, 2, 3, 4.")
mcq(79, "A photon whose wavelength is $5.0\\times10^{-11}$ m is scattered straight backward. What is the wavelength of "
        "the scattered wave?",
    ["$5.0\\times10^{-11}$ m", "$4.5\\times10^{-11}$ m", "$5.5\\times10^{-11}$ m", "$6.0\\times10^{-11}$ m",
     "$6.5\\times10^{-11}$ m"], "C",
    "Compton shift at 180°: $\\Delta\\lambda = \\frac{h}{mc}(1 - \\cos180^\\circ) = 2(2.43\\times10^{-12}) = "
    "4.9\\times10^{-12}$ m, so $\\lambda' = 5.5\\times10^{-11}$ m.")

# ---------------------------------------------------------------- Section II: calculation problems
problem(80, "Problem 1 [HW02]. Given the two charged particles (5.00 nC and −20.00 nC respectively) shown in the "
            "figure, find the electric field at the origin. $k = 9.0\\times10^9$ N·m²/C².", [
    ("", "", "$\\vec E \\approx (1.30\\times10^5\\,\\hat i + 4.0\\times10^4\\,\\hat j)$ N/C, magnitude "
             "$1.37\\times10^5$ N/C at 17° above $+x$",
     lines(
         r"**Applying** Coulomb's law: $E = \frac{k|q|}{r^2}$, then the superposition principle: $\vec E = \vec E_1 + \vec E_2$.",
         r"**Substituting** $q_1 = 5.00\times10^{-9}$ C at $(-3.0, 0)$ cm, $r_1 = 0.030$ m: $E_1 = \frac{9\times10^9\cdot5\times10^{-9}}{0.030^2} = 5.0\times10^4$ N/C, away from the + charge, so along $+x$.",
         r"**Substituting** $|q_2| = 20.00\times10^{-9}$ C at $(4.0, 2.0)$ cm, $r_2^2 = 0.04^2 + 0.02^2 = 0.002$ m²: $E_2 = \frac{9\times10^9\cdot20\times10^{-9}}{0.002} = 9.0\times10^4$ N/C, toward the − charge, along $(0.894, 0.447)$.",
         r"By components: $E_x = (5.0 + 9.0\cdot0.894)\times10^4 = 1.30\times10^5$ N/C and $E_y = 9.0\cdot0.447\times10^4 = 4.0\times10^4$ N/C.",
         r"∴ $\vec E = (1.30\times10^5\,\hat i + 4.0\times10^4\,\hat j)$ N/C: magnitude $\sqrt{E_x^2 + E_y^2} = 1.37\times10^5$ N/C, angle $\tan^{-1}\frac{E_y}{E_x} = 17^\circ$ above $+x$."),
     "Field of each point charge separately (size from $kq/r^2$, direction away from + and toward −), then add the "
     "components.")], fig="p01")
problem(81, "Problem 2 [HW02]. Two point charges (−6.25 nC and −12.5 nC) are separated by 25.0 cm (figure). Find the net "
            "electric field these charges produce at (a) point A and (b) point B. (c) What would be the magnitude and "
            "direction of the electric force this combination of charges would produce on a proton at A? "
            "$k = 9.0\\times10^9$ N·m²/C².", [
    ("(a)", "", "8750 N/C, to the right (toward the −12.5 nC charge)",
     lines(
         r"**Applying** Coulomb's law: $E = \frac{k|q|}{r^2}$, and the superposition principle. Each field points toward its (negative) charge.",
         r"**Substituting** $r_1 = 0.15$ m (to −6.25 nC), $r_2 = 0.10$ m (to −12.5 nC): $E_1 = \frac{9\times10^9\cdot6.25\times10^{-9}}{0.15^2} = 2500$ N/C to the left, $E_2 = \frac{9\times10^9\cdot12.5\times10^{-9}}{0.10^2} = 11250$ N/C to the right.",
         r"∴ $E_A = 11250 - 2500 = 8750$ N/C, to the right."),
     "Draw both arrows first (toward a negative charge), then subtract opposite ones."),
    ("(b)", "", "6540 N/C, to the right",
     lines(
         r"**Applying** the same formula at B; both fields point right, so $E_B = E_1 + E_2$.",
         r"**Substituting** $r_1 = 0.10$ m, $r_2 = 0.35$ m: $E_1 = \frac{9\times10^9\cdot6.25\times10^{-9}}{0.10^2} = 5625$ N/C, $E_2 = \frac{9\times10^9\cdot12.5\times10^{-9}}{0.35^2} = 918$ N/C.",
         r"∴ $E_B = 5625 + 918 = 6.54\times10^3$ N/C, to the right."),
     "Same as (a): both charges are on the same side, so the fields add."),
    ("(c)", "", "$1.4\\times10^{-15}$ N, to the right",
     lines(
         r"**Applying** $\vec F = q\vec E$, with magnitude $F = eE_A$.",
         r"**Substituting** $e = 1.60\times10^{-19}$ C, $E_A = 8750$ N/C: $F = 1.60\times10^{-19}\cdot8750$.",
         r"∴ $F = 1.4\times10^{-15}$ N, to the right (a proton is positive, so along $\vec E$)."),
     "$\\vec F = q\\vec E$.")], fig="p02")
problem(82, "Problem 3 [HW02]. Two particles having charges $q_1 = 0.500$ nC and $q_2 = 8.00$ nC are separated by a "
            "distance of $x = 1.20$ m. At what point along the line connecting the two charges is the total electric "
            "field due to the two charges equal to zero?", [
    ("", "", "0.240 m from $q_1$ (0.960 m from $q_2$)",
     lines(
         r"Both charges are positive, so between them their fields point in opposite directions. The zero point is there, closer to the smaller $q_1$.",
         r"**Applying** the superposition principle, at the point a distance $d$ from $q_1$: $E = \frac{kq_1}{d^2} - \frac{kq_2}{(x-d)^2} = 0$.",
         r"Take the root of both sides: $\frac{x-d}{d} = \sqrt{\frac{q_2}{q_1}}$, so $d = \frac{x}{1+\sqrt{q_2/q_1}}$.",
         r"**Substituting** $x = 1.20$ m, $q_1 = 0.500$ nC, $q_2 = 8.00$ nC: $d = \frac{1.20}{1+\sqrt{8.00/0.500}} = \frac{1.20}{5}$.",
         r"∴ $d = 0.240$ m from $q_1$ (0.960 m from $q_2$)."),
     "Same-sign charges: zero point between them. Set the two magnitudes equal and take square roots.")])
problem(83, "Problem 4 [HW02]. A positively charged rod of length $L = 0.250$ m with linear charge density "
            "$\\lambda = 2.33$ μC/m lies along the $x$ axis (figure). Find the electric field at the position P a "
            "distance 0.375 m away from the origin.", [
    ("", "", "$1.12\\times10^5$ N/C in the $+x$ direction",
     lines(
         r"Cut the rod into small pieces: $dq = \lambda\,dr$, each at a distance $x - r$ from P.",
         r"**Applying** Coulomb's law to each piece and integrating: $E = \int_0^L \frac{k\lambda\,dr}{(x - r)^2} = k\lambda\left(\frac{1}{x - L} - \frac1x\right)$.",
         r"**Substituting** $\lambda = 2.33\times10^{-6}$ C/m, $L = 0.250$ m, $x = 0.375$ m: $E = 9\times10^9(2.33\times10^{-6})\left(\frac{1}{0.125} - \frac{1}{0.375}\right)$.",
         r"∴ $E = 1.12\times10^5$ N/C, in the $+x$ direction (the rod is positive and P is to its right)."),
     "Cut the rod into pieces $dq = \\lambda\\,dr$, each a point charge at distance $x - r$, and integrate.")],
    fig="p04")
problem(84, "Problem 5 [HW04]. In the figure a dust particle with mass $m = 5.0\\times10^{-9}$ kg and charge "
            "$q_0 = 2.0$ nC starts from rest and moves in a straight line from point a to point b. What is its speed "
            "$v$ at point b?", [
    ("", "", "46 m/s",
     lines(
         r"**Applying** superposition of potentials: $V = \frac{kq}{r_1} - \frac{kq}{r_2}$ ($r_1$ = distance to the +3.0 nC charge, $r_2$ = distance to the −3.0 nC charge).",
         r"**Substituting** $q = 3.0\times10^{-9}$ C, at a $r_1 = 0.010$ m and $r_2 = 0.020$ m: $V_a = 9\times10^9(3.0\times10^{-9})\left(\frac{1}{0.010} - \frac{1}{0.020}\right) = 1350$ V. At b the distances are swapped: $V_b = -1350$ V.",
         r"**Applying** conservation of energy: $\frac12mv^2 = q_0(V_a - V_b)$, so $v = \sqrt{\frac{2q_0(V_a - V_b)}{m}}$.",
         r"**Substituting** $q_0 = 2.0\times10^{-9}$ C, $V_a - V_b = 2700$ V, $m = 5.0\times10^{-9}$ kg: $v = \sqrt{\frac{2(2.0\times10^{-9})(2700)}{5.0\times10^{-9}}}$.",
         r"∴ $v = 46$ m/s."),
     "Energy conservation: the potential energy lost, $q\\Delta V$, becomes kinetic energy.")], fig="p05")
problem(85, "Problem 6 [HW05]. In the figure, let $C_1 = 6.0$ μF, $C_2 = 3.0$ μF and $V_{ab} = 18$ V. Find (a) the "
            "equivalent capacitance and (b) the charge and potential difference for each capacitor when the "
            "capacitors are connected in series.", [
    ("(a)", "", "2.0 μF", lines(
         r"**Applying** the series rule: $\frac1C = \frac{1}{C_1} + \frac{1}{C_2}$, so $C = \frac{C_1C_2}{C_1+C_2}$.",
         r"**Substituting** $C_1 = 6.0$ μF, $C_2 = 3.0$ μF: $C = \frac{6.0\cdot3.0}{6.0+3.0}$.",
         r"∴ $C = 2.0$ μF."), "Series: add reciprocals."),
    ("(b)", "", "$Q_1 = Q_2 = 36$ μC; $V_1 = 6.0$ V, $V_2 = 12$ V",
     lines(
         r"**Applying** $Q = CV$. In series the charge is the same: $Q_1 = Q_2 = CV_{ab}$, then $V_1 = \frac{Q}{C_1}$ and $V_2 = \frac{Q}{C_2}$.",
         r"**Substituting** $C = 2.0$ μF, $V_{ab} = 18$ V: $Q = 2.0\cdot18 = 36$ μC, $V_1 = \frac{36}{6.0}$, $V_2 = \frac{36}{3.0}$.",
         r"∴ $Q_1 = Q_2 = 36$ μC, $V_1 = 6.0$ V, $V_2 = 12$ V. Check: $6 + 12 = 18$ V ✓"),
     "Series: same charge, voltages add.")], fig="p06")
problem(86, "Problem 7 [HW05]. In the figure, let $C_1 = 6.0$ μF, $C_2 = 3.0$ μF and $V_{ab} = 18$ V. Find (a) the "
            "equivalent capacitance and (b) the charge and potential difference for each capacitor when the "
            "capacitors are connected in parallel.", [
    ("(a)", "", "9.0 μF", lines(
         r"**Applying** the parallel rule: $C = C_1 + C_2$.",
         r"**Substituting** $C_1 = 6.0$ μF, $C_2 = 3.0$ μF: $C = 6.0 + 3.0$.",
         r"∴ $C = 9.0$ μF."), "Parallel: capacitances add."),
    ("(b)", "", "$V_1 = V_2 = 18$ V; $Q_1 = 108$ μC, $Q_2 = 54$ μC",
     lines(
         r"**Applying** $Q = CV$. In parallel the voltage is the same: $V_1 = V_2 = V_{ab}$, then $Q_1 = C_1V_{ab}$ and $Q_2 = C_2V_{ab}$.",
         r"**Substituting** $V_{ab} = 18$ V: $Q_1 = 6.0\cdot18$, $Q_2 = 3.0\cdot18$.",
         r"∴ $V_1 = V_2 = 18$ V, $Q_1 = 108$ μC, $Q_2 = 54$ μC."),
     "Parallel: same voltage, charges add.")], fig="p07")
problem(87, "Problem 8 [HW06]. An electron ($q = -1.60\\times10^{-19}$ C, $m = 9.11\\times10^{-31}$ kg) at point A in "
            "the figure has a speed $v_0 = 1.41\\times10^6$ m/s. Find (a) the magnitude and direction of the magnetic "
            "field that will cause the electron to follow the semicircular path from A to B and (b) the time required "
            "for the electron to move from A to B.", [
    ("(a)", "", "$1.60\\times10^{-4}$ T, into the page",
     lines(
         r"The diameter is 10.0 cm, so $r = 0.050$ m.",
         r"**Applying** Newton's second law, magnetic force = centripetal force: $|q|vB = \frac{mv^2}{r}$, so $B = \frac{mv}{|q|r}$.",
         r"**Substituting** $m = 9.11\times10^{-31}$ kg, $v = 1.41\times10^6$ m/s, $|q| = 1.60\times10^{-19}$ C, $r = 0.050$ m: $B = \frac{9.11\times10^{-31}\cdot1.41\times10^6}{1.60\times10^{-19}\cdot0.050}$.",
         r"Direction: at A the electron moves up and must be pushed right (toward the centre). For a negative charge $\vec F = -e\,\vec v\times\vec B$, so $\vec v\times\vec B$ must point left: $\hat j\times(-\hat k) = -\hat i$, so $\vec B$ is into the page.",
         r"∴ $B = 1.60\times10^{-4}$ T, into the page."),
     "Circular motion: $|q|vB = mv^2/r$. For the direction use the right-hand rule, then flip it for an electron."),
    ("(b)", "", "$1.11\\times10^{-7}$ s",
     lines(
         r"**Applying** constant speed along half a circle: $t = \frac{\pi r}{v}$.",
         r"**Substituting** $r = 0.050$ m, $v = 1.41\times10^6$ m/s: $t = \frac{\pi\cdot0.050}{1.41\times10^6}$.",
         r"∴ $t = 1.11\times10^{-7}$ s."), "The magnetic force does no work, so the speed stays $v_0$.")], fig="p08")
problem(88, "Problem 9 [HW07]. The figure shows a cross section across a diameter of a long cylindrical conductor of "
            "radius $a = 2.00$ cm carrying uniform current 170 A. What is the magnitude of the current's magnetic "
            "field at radial distance (a) 0, (b) 1.00 cm, (c) 2.00 cm (wire's surface), and (d) 4.00 cm?", [
    ("(a)", "", "0", lines(
         r"**Applying** Ampère's law: $\oint\vec B\cdot d\vec s = \mu_0I_{enc}$, so $B\cdot2\pi r = \mu_0I_{enc}$.",
         r"At $r = 0$ no current is enclosed, $I_{enc} = 0$.",
         r"∴ $B = 0$."), "Ampère's law with $I_{enc}$."),
    ("(b)", "", "$8.50\\times10^{-4}$ T",
     lines(
         r"**Applying** Ampère's law inside the wire, where $I_{enc} = I\frac{r^2}{a^2}$: $B = \frac{\mu_0Ir}{2\pi a^2}$.",
         r"**Substituting** $\frac{\mu_0}{2\pi} = 2\times10^{-7}$ T·m/A, $I = 170$ A, $r = 0.0100$ m, $a = 0.0200$ m: $B = \frac{(2\times10^{-7})(170)(0.0100)}{(0.0200)^2}$.",
         r"∴ $B = 8.50\times10^{-4}$ T."),
     "Inside a uniform wire $I_{enc} = I\\,r^2/a^2$, so $B \\propto r$."),
    ("(c)", "", "$1.70\\times10^{-3}$ T",
     lines(
         r"**Applying** Ampère's law at the surface, where $I_{enc} = I$ and $r = a$: $B = \frac{\mu_0I}{2\pi a}$.",
         r"**Substituting** $I = 170$ A, $a = 0.0200$ m: $B = \frac{(2\times10^{-7})(170)}{0.0200}$.",
         r"∴ $B = 1.70\times10^{-3}$ T (the maximum)."),
     "At the surface both formulas agree."),
    ("(d)", "", "$8.50\\times10^{-4}$ T",
     lines(
         r"**Applying** Ampère's law outside, where $I_{enc} = I$: $B = \frac{\mu_0I}{2\pi r}$.",
         r"**Substituting** $I = 170$ A, $r = 0.0400$ m: $B = \frac{(2\times10^{-7})(170)}{0.0400}$.",
         r"∴ $B = 8.50\times10^{-4}$ T."),
     "Outside the wire it acts like a thin wire: $B \\propto 1/r$.")], fig="p09")
problem(89, "Problem 10 [HW09]. Observer S reports that an event occurred on the $x$ axis of his reference frame at "
            "$x = 3.00\\times10^8$ m at time $t = 2.50$ s. Observer S′ and her frame are moving in the positive "
            "direction of the $x$ axis at a speed of $0.400c$. Further, $x = x' = 0$ at $t = t' = 0$. What are the "
            "(a) spatial and (b) temporal coordinate of the event according to S′? If S′ were, instead, moving in the "
            "negative direction of the $x$ axis, what would be the (c) spatial and (d) temporal coordinate of the "
            "event according to S′?", [
    ("(a)", "", "$x' = 2.7\\times10^5$ m (official answer)",
     lines(
         r"**Applying** the Lorentz transformation: $x' = \gamma(x - vt)$ with $\gamma = \frac{1}{\sqrt{1-v^2/c^2}}$.",
         r"**Substituting** $v = 0.400c = 1.199\times10^8$ m/s: $\gamma = \frac{1}{\sqrt{1-0.400^2}} = 1.091$.",
         r"**Substituting** $x = 3.00\times10^8$ m, $t = 2.50$ s: $x' = 1.091(3.00\times10^8 - 1.199\times10^8\cdot2.50) = 1.091\cdot2.5\times10^5$.",
         r"∴ $x' = 2.7\times10^5$ m.",
         r"**[NOTE]** $x - vt$ is a tiny difference of two big numbers: with $c = 3.00\times10^8$ you get $x' = 0$. Compared with $3\times10^8$ m both mean the event is at the origin of S′."),
     "Lorentz transformation $x' = \\gamma(x - vt)$."),
    ("(b)", "", "$t' = 2.29$ s",
     lines(
         r"**Applying** the Lorentz transformation: $t' = \gamma\left(t - \frac{vx}{c^2}\right)$.",
         r"**Substituting** $t = 2.50$ s, $\frac vc = 0.400$, $\frac xc = 1.00$ s: $t' = 1.091(2.50 - 0.400\cdot1.00)$.",
         r"∴ $t' = 2.29$ s."),
     "$t' = \\gamma(t - vx/c^2)$; here $x/c = 1.00$ s."),
    ("(c)", "", "$x' = 6.55\\times10^8$ m",
     lines(
         r"**Applying** the Lorentz transformation with $v$ replaced by $-v$: $x' = \gamma(x + vt)$.",
         r"**Substituting** the same values: $x' = 1.091(3.00 + 3.00)\times10^8$.",
         r"∴ $x' = 6.55\times10^8$ m."),
     "Flip the sign of $v$."),
    ("(d)", "", "$t' = 3.16$ s", lines(
         r"**Applying** the Lorentz transformation with $v$ replaced by $-v$: $t' = \gamma\left(t + \frac{vx}{c^2}\right)$.",
         r"**Substituting** the same values: $t' = 1.091(2.50 + 0.400)$.",
         r"∴ $t' = 3.16$ s."), "Flip the sign of $v$.")])
problem(90, "Problem 11 [HW10]. An X-ray photon with $\\lambda = 0.6500$ nm scatters from an electron, giving the "
            "electron a kinetic energy of 7.750 eV. Find the scattering angle. Tip: $h/mc = 2.42\\times10^{-12}$ m "
            "$= 2.42\\times10^{-3}$ nm.", [
    ("", "", "$\\phi \\approx 94^\\circ$ (official answer; 95.5° with more digits)",
     lines(
         r"**Applying** conservation of energy: $\frac{hc}{\lambda'} = \frac{hc}{\lambda} - K$, so $\lambda' = \frac{hc}{hc/\lambda - K}$.",
         r"**Substituting** $hc = 1240$ eV·nm, $\lambda = 0.6500$ nm, $K = 7.750$ eV: $\lambda' = \frac{1240}{1907.7 - 7.750} = 0.65265$ nm.",
         r"**Applying** the Compton shift formula: $\lambda' - \lambda = \frac{h}{mc}(1 - \cos\phi)$, so $\cos\phi = 1 - \frac{\lambda' - \lambda}{h/mc}$.",
         r"**Substituting** $\lambda' - \lambda = 2.65\times10^{-3}$ nm, $\frac{h}{mc} = 2.42\times10^{-3}$ nm: $\cos\phi = 1 - \frac{2.65\times10^{-3}}{2.42\times10^{-3}} = -0.096$.",
         r"∴ $\phi = 95.5^\circ$ (the official answer, with more rounding, is $94^\circ$)."),
     "Energy conservation gives the new wavelength; the Compton formula gives the angle. Keep 4-5 digits in "
     "$\\lambda'$, because $\\Delta\\lambda$ is a small difference. **[NOTE]** The official solution rounds "
     "($E = 1912.5$ eV, $\\lambda' = 0.6526$ nm) and gets $94^\\circ$; on the exam either should be accepted.")])


SET = {
    "id": SET_ID,
    "title": "Exam draft · Ch 21–25, 28–30, 37–38 (79 MC + 11 problems)",
    "source": "Physics II draft final exam from a classmate's Study Pages guide (Aleksa Đorović)",
    "intro": "**[NOTE] Source:** the questions are the draft final exam (\"Physics II all possible questions\") from a "
             "classmate's Study Pages guide by Aleksa Đorović, built from Homework 01–10. The answers and worked "
             "solutions were computed for this site and checked in Python, then compared with the guide's \"Physics II "
             "solutions for questions\" page (the teacher's homework solutions): all 79 multiple-choice answers and "
             "Problems 1–9 match. Problems 10(a) and 11 show the official answer, with a note on the rounding. Real exam: 100 minutes, 3 points per multiple-choice question, 10 per problem.",
    "items": ITEMS,
}


def main():
    assert [it["n"] for it in ITEMS] == list(range(1, 91)), "items must be numbered 1..90"
    for it in ITEMS:
        if it["kind"] == "mcq":
            assert 0 <= it["answer"] < len(it["options"]), it["n"]
        if "figure" in it:
            assert os.path.exists(os.path.join(ROOT, it["figure"])), it["figure"]
        for text in [it["q"], it.get("why", "")] + it.get("options", []):
            assert text.count("$") % 2 == 0, (it["n"], text)
    path = os.path.join(ROOT, "homework.json")
    with open(path, encoding="utf-8") as f:
        hw = json.load(f)
    hw = [s for s in hw if s["id"] != SET_ID] + [SET]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(hw, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{SET_ID}: {len(ITEMS)} items, {sum(it['kind'] == 'mcq' for it in ITEMS)} multiple choice")


if __name__ == "__main__":
    main()
