"""Physics II "potential questions" as a practice set in college-physics-2/homework.json.

Run: python tools/physics/potential.py

The order comes from a Word file shared on WeChat ("Physics II Potential Questions.docx"). For every homework it
lists hint topics and homework questions marked "exact match" or "approx. match" for those hints. Almost all of them
are already in exam_draft.py, so they are taken from there by number, answers and solutions included; only the three
in NEW are written here. Re-running replaces only this set.
"""
import json
import os
import re

import exam_draft
import twins
import twins_en

SET_ID = "potential"

NEW = {
    "repel": {"kind": "mcq",
              "q": "Two small charged objects repel each other with a force $F$ when separated by a distance $d$. If the "
                   "charge on each object is reduced to one-fourth of its original value and the distance between them is "
                   "reduced to $d/2$, the force becomes:",
              "options": ["$F/16$", "$F/8$", "$F/4$", "$F/2$", "$F$"], "answer": 2,
              "why": "$F \\propto q_1q_2/r^2$. The charges give $\\frac14\\cdot\\frac14 = \\frac1{16}$ and halving $r$ gives "
                     "$\\times4$, so the force is $\\frac{4}{16}F = F/4$. Same as HW01 Q3."},
    "protons": {"kind": "mcq",
                "q": "Two protons ($p_1$ and $p_2$) and an electron ($e$) lie on a straight line, as shown. The directions of "
                     "the force of $p_1$ on $e$, the force of $p_2$ on $e$, and the total force on $e$, respectively, are:",
                "options": ["→, ←, →", "←, →, →", "→, ←, ←", "←, →, ←", "←, ←, ←"], "answer": 3,
                "why": "Opposite charges attract, so each proton pulls the electron toward itself: $p_1$ to the left (←), $p_2$ "
                       "to the right (→). $p_1$ is closer, so its pull is stronger and the total points left (←). Same as HW01 Q7.",
                "figure": "homework/img/potential-protons.png"},
    "plate": {"kind": "mcq",
              "q": "Charge is distributed uniformly on the surface of a large flat plate. The electric field 2 cm from the "
                   "plate is 30 N/C. The electric field 4 cm from the plate is:",
              "options": ["120 N/C", "60 N/C", "30 N/C", "15 N/C", "7.5 N/C"], "answer": 2,
              "why": "Near a large flat sheet $E = \\frac{\\sigma}{2\\varepsilon_0}$. There is no distance in the formula, so the "
                     "field is still 30 N/C."},
}

# (homework, the file's hint topics, exact matches, approx. matches); numbers are exam_draft.py's.
# The file gives no exact/approx labels for HW07 and HW10, so all of theirs are in the first list.
# Repeats inside the file are listed once.
HW = [
    ("HW01 · Ch 21 Coulomb's Law",
     "force on the positive charge · an insulator · magnitude of the electrostatic force · force on the particle",
     [2, 1, 9, 10, 5, 6, 7], ["repel", 3, "protons", 4, 8]),
    ("HW02 · Ch 22 Electric Field",
     "dipole moment · magnitude of the field · correct magnitude of the force · electric field lines. "
     "**Calculation:** the total electric field; the electric field at the position",
     [14, 13, 16, 11, 82, 83], [12, 15, 17, 18, 80, 81]),
    ("HW03 · Ch 23 Gauss' Law",
     "magnitude of the electric flux · field produced by charges · magnitude of the electric field · on the inner surface",
     [32, 22, 34, 23], [19, 20, 21, 24, 25, 26, "plate", 27, 29, 30, 31, 33, 35]),
    ("HW04 · Ch 24 Electric Potential",
     "magnitude of the potential difference · potential difference (twice) · change in potential energy. "
     "**Calculation:** its speed $v$ at a point",
     [39, 36, 37, 38, 84], [40]),
    ("HW05 · Ch 25 Capacitance",
     "energy stored · isolated spherical conductor · energy density in the field · charges on the positive plates. "
     "**Calculation:** charge and potential difference for each capacitor",
     [47, 42, 46, 43, 85, 86], [44, 45]),
    ("HW06 · Ch 28 Magnetic Fields",
     "a clockwise spiral · to rotate the loop · magnitude of the magnetic field · magnetic dipole moment. "
     "**Calculation:** magnitude and direction of the magnetic field",
     [48, 51, 52, 49, 87], [50, 53]),
    ("HW07 · Ch 29 Magnetic Fields Due to Currents",
     "force per unit length · magnitude of the line integral · function of the distance · $\\oint\\vec B\\cdot d\\vec s$. "
     "**Calculation:** the current's magnetic field",
     [55, 56, 61, 54, 60, 57, 58, 59, 88], []),
    ("HW08 · Ch 30 Induction and Inductance",
     "equivalent inductance · terminal velocity · magnitude of the induced emf · induced current",
     [65, 66, 67, 64], [62, 63]),
    ("HW09 · Ch 37 Relativity",
     "its speed · its momentum · its mass · kinetic energy of a moving object. **Calculation:** coordinates of the event",
     [72, 69, 71, 74, 68, 89], [70, 73]),
    ("HW10 · Ch 38 Photons and Matter Waves",
     "wavelength of the scattered wave · wavelengths of their waves · rank the barriers · the matter wave. "
     "**Calculation:** find the scattering angle",
     [79, 75, 78, 76, 77, 90], []),
]


def build():
    draft = {it["n"]: it for it in exam_draft.ITEMS}
    items, count = [], {"mcq": 0, "problem": 0}
    for label, col in (("⭐ Exact match", 2), ("Approx. match", 3)):
        for hw in HW:
            for k, ref in enumerate(hw[col]):
                it = dict(NEW[ref] if isinstance(ref, str) else draft[ref])
                count[it["kind"]] += 1
                it["n"] = count[it["kind"]]
                if it["kind"] == "problem":  # drop the draft's own "Problem 3 [HW02]. "
                    it["q"] = re.sub(r"^Problem \d+ \[HW\d+\]\. ", "", it["q"])
                if "why" in it:
                    it["why"] = it["why"].replace("question 23", "question 15")  # the draft's number for it
                t = twins.TWINS[it["n"] if it["kind"] == "mcq" else f"P{it['n']}"]
                steps, tip = twins_en.merge(it["n"] if it["kind"] == "mcq" else f"P{it['n']}", t["steps"], t["tip"])
                it["twin"] = {"q": t["q"], "steps": steps, "answer": t["answer"], "tip": tip}
                if t["fig"]:
                    it["twin"]["figure"] = it["figure"]
                if k == 0:  # the first question of a group carries its heading
                    it["group"] = {"title": f"{label} · {hw[0]}", "hint": "**Hint topics:** " + hw[1] if col == 2 else ""}
                items.append(it)
    return items, count


def main():
    items, count = build()
    checked = twins.check([it["n"] if it["kind"] == "mcq" else f"P{it['n']}" for it in items])
    first = sum(len(hw[2]) for hw in HW)
    path = os.path.join(exam_draft.ROOT, "homework.json")
    with open(path, encoding="utf-8") as f:
        hw = json.load(f)
    new = {
        "id": SET_ID,
        "title": f"⭐ Potential questions · HW01–HW10 ({count['mcq']} MC + {count['problem']} problems)",
        "source": "Physics II Potential Questions.docx, shared on WeChat",
        "intro": f"**How to use this:** the first {first} questions are the ones the file marks as an **exact match** for its "
                 "hint topics, homework by homework. Do those first. The approximate matches come after them.\n\n"
                 "**[NOTE]** The questions and the hint topics come from \"Physics II Potential Questions.docx\", shared on "
                 "WeChat. It is a prediction, not an official list, and it has no answers. The answers are the ones from the "
                 "exam draft set on this site. The file gives no exact/approx labels for HW07 and HW10, so all of theirs are in the first part.",
        "items": items,
    }
    hw = [s for s in hw if s["id"] != SET_ID] + [new]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(hw, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{SET_ID}: {count}, first part {first}; {len(items)} twins, {checked} numbers recomputed")


if __name__ == "__main__":
    main()
