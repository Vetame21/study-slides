"""English steps and tips for the worked twins in twins.py (which holds the Indonesian ones), same keys.

None = that step is only a formula, so twins.py's own line is used. merge() stops if a key, a step or a formula
differs between the two languages, so a number changed in one file cannot be forgotten in the other.
"""
import re

EN = {}


def E(key, steps, tip):
    EN[key] = (steps, tip)


# ---------- Exact matches ----------
E(1, [r"Coulomb's law: $F = k\frac{|q_1q_2|}{r^2}$. Use the minus sign only for the direction; don't put it in the formula.",
      r"Put in the numbers: $F = 9\times10^9\cdot\frac{4.0\cdot3.0}{20^2} = 2.7\times10^8$ N.",
      r"Direction: opposite signs attract, so the force points **toward** the positive charge."],
  r"Don't forget to square the distance.")
E(2, [r"The total number of electrons decides nothing: glass has plenty too, but they are tightly bound to their atoms.",
      r"In copper, some outer electrons leave their atoms and move freely through the whole metal.",
      r"Protons never move along; they stay in the nucleus."],
  r"Keep “electrons” (all of them) apart from “nearly free electrons” (the ones that can move).")
E(3, [r"Work out $kQ^2$ just once: $9\times10^9(60\times10^{-6})^2 = 32.4$ N·m².",
      r"The two neighbors: $32.4/6^2 = 0.90$ N and $32.4/8^2 = 0.506$ N, perpendicular to each other.",
      r"The diagonal is $\sqrt{6^2+8^2} = 10$ m: $32.4/10^2 = 0.324$ N. Split it: $0.324\cdot0.8 = 0.259$ N (along the 8 m side) and $0.324\cdot0.6 = 0.194$ N (along the 6 m side).",
      r"Add per direction: $0.506 + 0.259 = 0.765$ N and $0.90 + 0.194 = 1.094$ N.",
      None],
  r"Three other charges = three forces. Split the diagonal one first; you can't just add it on.")
E(4, [None,
      r"From $Q$ (8 m away): $57.6/64 = 0.90$ N, pulled toward the origin, so along $-y$.",
      r"From $3Q$: distance $\sqrt{6^2+8^2} = 10$ m, $3\cdot57.6/100 = 1.73$ N toward $(6, 0)$. Split it: $x$: $1.73\cdot0.6 = +1.04$; $y$: $-1.73\cdot0.8 = -1.38$.",
      r"Total: $(+1.04,\ -0.90-1.38) = (1.04,\ -2.28)$ N, so $F = \sqrt{1.04^2+2.28^2} = 2.5$ N."],
  r"Draw the arrows first. The charge in question is negative, so both others **attract** it.")
E(5, [r"Force from one charge: $F_1 = 9\times10^9\frac{(4\times10^{-6})^2}{3^2} = 1.6\times10^{-2}$ N. The other one is just as large.",
      r"One pushes along $x$, the other along $y$: they are perpendicular, so use Pythagoras.",
      None],
  r"Two equal, perpendicular forces: multiply by $\sqrt2$, not by 2.")
E(6, [r"$-q$ is pulled to the bottom left corner **and** to the bottom right corner, equally hard.",
      r"The left and right parts cancel by symmetry.",
      r"Only the downward part is left."],
  r"Look for the symmetry first: opposite parts cancel, parts in the same direction add.")
E(7, [r"Outside: treat the shell as a point charge at its center. 2× the distance makes the force $\frac{1}{2^2}$: $F/4$.",
      r"5 cm is **inside** the shell (radius 10 cm). Shell theorem: inside, the pulls from all sides cancel.",
      r"So the force inside is 0 at every point, not only at the center."],
  r"First check whether the point is inside or outside the shell.")
E(8, [r"Torque on a dipole: $\tau = pE\sin\theta$.",
      r"Rearrange it: $p = \frac{\tau}{E\sin\theta}$.",
      None],
  r"Torque uses **sin**, energy uses **cos**. Set your calculator to degrees.")
E(9, [r"Field of a point charge: $E \propto \frac{1}{r^2}$.",
      r"The distance becomes $\frac13$, so the field becomes $3^2 = 9$ times as large."],
  r"Closer means stronger, and the ratio gets squared.")
E(10, [r"The semicircle has length $\pi a$, so $\lambda = \frac{Q}{\pi a}$.",
       r"Each small piece makes a field $\frac{k\lambda\,d\theta}{a}$. The sideways parts cancel, which leaves $\int_0^\pi \sin\theta\,d\theta = 2$.",
       r"So $E = \frac{2k\lambda}{a} = \frac{2kQ}{\pi a^2}$, and $F = qE$.",
       None],
  r"The 2 comes from the sine integral, the $\pi$ from the arc length. The units must give $1/a^2$.")
E(11, [r"Between two plates the lines are straight, parallel and evenly spaced: the field is **uniform**.",
       r"$F = qE$. $q$ is the same and $E$ is the same, so the force has the same size at X and Y.",
       r"The field arrows point up. An electron is negative, so its force is the opposite way: down."],
  r"Dense lines = strong field. Evenly spaced lines = the same field everywhere.")
E("P1", [r"Both are positive, so between them their fields point in opposite directions. The zero point is there, closer to the smaller $q_1$.",
         r"**Applying** the superposition principle, at the point a distance $d$ from $q_1$: $E = \frac{kq_1}{d^2} - \frac{kq_2}{(x-d)^2} = 0$.",
         r"Take the root of both sides: $\frac{x-d}{d} = \sqrt{\frac{q_2}{q_1}}$, so $d = \frac{x}{1+\sqrt{q_2/q_1}}$.",
         None,
         r"∴ $d = 0.200$ m from $q_1$ (0.600 m from $q_2$)."],
  r"Take the root right away; no need to expand a quadratic.")
E("P2", [r"Cut the rod into small pieces: $dq = \lambda\,dr$, each at a distance $x - r$ from P.",
         r"**Applying** Coulomb's law to each piece and integrating: $E = \int_0^L \frac{k\lambda\,dr}{(x-r)^2} = k\lambda\left(\frac{1}{x-L} - \frac1x\right)$.",
         None,
         r"∴ $E = 1.08\times10^5$ N/C, in the $+x$ direction (the rod is positive and P is to its right)."],
  r"$x - L$ = distance from P to the near end of the rod, $x$ = distance to the far end.")
E(12, [r"Flux of a constant field = dot product: $\Phi = \vec E\cdot\vec A$.",
       r"Multiply matching components: $\hat i$: $2\cdot0$; $\hat j$: $5\cdot6$; $\hat k$: $0\cdot3$.",
       None],
  r"A component without a partner gives 0. No need to find an angle.")
E(13, [r"Inside a conductor the **total** field is 0.",
       r"The field of $-Q$ points **toward** $Q$.",
       r"To make the total zero, the field of the surface charges must be the opposite: **away from** $Q$."],
  r"The question asks for the field of the surface charges only, not the total field (which is zero).")
E(14, [r"4.0 cm is outside the cylinder, so the Gaussian cylinder encloses **both** charges.",
       None,
       r"Field of a long line: $E = \frac{2k|\lambda|}{r} = \frac{2\cdot9\times10^9\cdot10.0\times10^{-12}}{0.040} = 4.5$ N/C."],
  r"A long line uses $1/r$, not $1/r^2$. Keep the signs when you add up $\lambda$.")
E(15, [r"Inside the metal $E = 0$, so the inner surface must cancel the charge in the middle: $+2$ nC.",
       r"The shell's total stays +6 nC: outer = $6 - 2 = +4$ nC."],
  r"Inner = opposite of the charge in the middle. Outer = total − inner.")
E(16, [r"Both points are **inside** the rod: $E = \frac{\rho r}{2\varepsilon_0}$ (from Gauss' law).",
       r"Integrate: $|\Delta V| = \int_{r_A}^{r_B} E\,dr = \frac{\rho}{4\varepsilon_0}(r_B^2 - r_A^2)$.",
       None],
  r"Square first, then subtract. The rod's radius is only there to check that the points are inside.")
E(17, [r"Potential difference = work per charge: $\Delta V = \frac{W}{q}$.",
       None],
  r"Volt = joule per coulomb. The path doesn't matter.")
E(18, [r"$\Delta V = -\int E_x\,dx$ = minus the area under the graph.",
       r"From 0 to 3 m the graph is a triangle **below** the axis: base 3 m, height 80. Area = $-\frac12\cdot3\cdot80 = -120$.",
       None],
  r"Area below the axis is negative, and then the formula adds another minus.")
E(19, [r"$U = \frac{kq_1q_2}{r}$. Only the **distance** to the origin counts; which axis it is on doesn't matter.",
       None, None],
  r"Check the sign: opposite charges attract, moving them apart takes energy, so $\Delta U$ is positive.")
E("P3", [r"**Applying** superposition of potentials: $V = \frac{kq}{r_1} - \frac{kq}{r_2}$ ($r_1$ = distance to the + charge, $r_2$ = distance to the − charge).",
         r"**Substituting** $q = 5.0\times10^{-9}$ C, at a $r_1 = 0.010$ m and $r_2 = 0.020$ m: $V_a = 9\times10^9(5.0\times10^{-9})\left(\frac{1}{0.010} - \frac{1}{0.020}\right) = 2250$ V. At b the distances are swapped: $V_b = -2250$ V.",
         r"**Applying** conservation of energy: $\frac12mv^2 = q_0(V_a - V_b)$, so $v = \sqrt{\frac{2q_0(V_a - V_b)}{m}}$.",
         None,
         None],
  r"Potential is a plain number (not a vector): just add the values with their signs.")
E(20, [r"$C_2$ and $C_3$ are in parallel: $6 + 14 = 20$ μF.",
       r"In series with $C_1$: $C = \frac{20\cdot20}{20+20} = 10$ μF. Total charge $Q = 10\cdot24 = 240$ μC.",
       r"Voltage across $C_2$ (and $C_3$): $V = \frac{240}{20} = 12$ V.",
       None],
  r"Don't use $V_0$ directly. First find the voltage across $C_2$ itself.")
E(21, [r"Potential of a sphere: $V = \frac{kQ}{R}$.",
       None,
       r"$R$ becomes 3×, so $C$ becomes 3× too."],
  r"Capacitance depends only on shape and size, not on $Q$ or $V$.")
E(22, [None,
       r"$E = \frac{\sigma}{\varepsilon_0}$, so $u = \frac12\varepsilon_0E^2 = \frac{\sigma^2}{2\varepsilon_0}$.",
       None],
  r"The plate separation is a trap: you don't need it.")
E(23, [r"The battery has been disconnected, so the total charge stays the same.",
       r"What moved away from $C_1$: $6.0 - 2.5 = 3.5$ (in $10^{-8}$ C).",
       r"$C_2$ and $C_3$ are in **series**, so they hold the same charge: $3.5\times10^{-8}$ C each, not split in half."],
  r"Series = same charge. Only in parallel is the charge shared.")
E("P4", [r"(a) **Applying** the series rule: $\frac1C = \frac{1}{C_1} + \frac{1}{C_2}$, so $C = \frac{C_1C_2}{C_1+C_2}$.",
         None,
         r"(b) **Applying** $Q = CV$. In series the charge is the same: $Q_1 = Q_2 = CV_{ab}$, then $V_1 = \frac{Q}{C_1}$ and $V_2 = \frac{Q}{C_2}$.",
         None,
         r"∴ $Q_1 = Q_2 = 72$ μC, $V_1 = 18$ V, $V_2 = 6.0$ V. Check: $18 + 6 = 24$ V ✓"],
  r"Series: same $Q$, $V$ is shared. The smaller $C$ gets the larger $V$.")
E("P5", [None,
         None,
         r"(b) **Applying** $Q = CV$. In parallel the voltage is the same: $V_1 = V_2 = V_{ab}$, then $Q_1 = C_1V_{ab}$ and $Q_2 = C_2V_{ab}$.",
         None,
         None],
  r"Parallel: same $V$, $Q$ is shared. The reverse of series.")
E(24, [r"Test with a positive charge: $\vec B$ into the page, $\vec v$ to the right. $\vec v\times\vec B$ points up, which is to the **left** of the motion.",
       r"Always turning left = counterclockwise. That matches, so the charge is positive.",
       r"$r = \frac{mv}{|q|B}$: the radius shrinks, so $v$ shrinks."],
  r"The direction of rotation tells you the sign of the charge. The radius tells you the speed.")
E(25, [None,
       r"Start (0°): $U = -\mu B$. End (180°): $U = +\mu B$.",
       None],
  r"Always end − start. Perpendicular means $\cos90^\circ = 0$, so $U = 0$ there.")
E(26, [r"The ones that get through: electric force = magnetic force, $qE = qvB$, so $v = \frac{E}{B}$.",
       r"$K = \frac12mv^2$: 3× the energy means $v$ becomes $\sqrt3$×.",
       r"$B = \frac{E}{v}$, so $B' = \frac{B}{\sqrt3} = 0.58B$."],
  r"The faster the particle, the **smaller** the $B$ you need.")
E(27, [None,
       r"Direction: curl the fingers of your right hand along the current. For counterclockwise, the thumb points at you: out of the page."],
  r"Clockwise = into the page, counterclockwise = out of it.")
E("P6", [r"8.0 cm is the diameter, so $r = 0.040$ m.",
         r"(a) **Applying** Newton's second law, magnetic force = centripetal force: $|q|vB = \frac{mv^2}{r}$, so $B = \frac{mv}{|q|r}$.",
         None,
         r"Direction: at A it moves up and must be pushed to the right. For a positive charge, $\vec v\times\vec B$ points right when $\vec B$ is **out of** the page.",
         r"∴ $B = 5.2\times10^{-2}$ T, out of the page.",
         r"(b) **Applying** constant speed along half a circle: $t = \frac{\pi r}{v}$.",
         None],
  r"If the particle is an **electron**, reverse the direction of $\vec B$.")
E(28, [r"$\frac FL = \frac{\mu_0I_1I_2}{2\pi d}$: proportional to $I_1I_2$, inversely proportional to $d$.",
       r"Currents: $2\cdot3 = 6$×. Half the distance: 2×.",
       None],
  r"The distance is to the **first** power, not squared as in Coulomb's law.")
E(29, [r"$\frac{\mu_0}{2\pi} = 2\times10^{-7}$, so $\frac FL = \frac{2\times10^{-7}\cdot3\cdot5}{0.06} = 5\times10^{-5}$ N/m.",
       r"Currents in the same direction attract."],
  r"The reverse of charges: **parallel** currents attract, **opposite** currents repel.")
E(30, [r"Ampère's law: $\oint\vec B\cdot d\vec s = \mu_0I_{enc}$. Find the current **inside** the circle.",
       r"The current is spread evenly over the area: $I_{enc} = 60\cdot\frac{3^2-2^2}{4^2-2^2} = 60\cdot\frac{5}{12} = 25$ A.",
       None],
  r"Use the ratio of areas (radius squared), and subtract the hole both on top and at the bottom.")
E(31, [r"Inside the wire: $I_{enc} = I\frac{r^2}{a^2}$.",
       r"$B\cdot2\pi r = \mu_0I_{enc}$, so $B = \frac{\mu_0Ir}{2\pi a^2}$.",
       r"$B \propto r$: a straight line from zero, graph II."],
  r"Write the formula for $B$ first, then match the shape. Check whether you are inside the thick wire or outside it.")
E(32, [r"Inside ($r < b$): the enclosed current grows, $B \propto r$, a straight line rising from zero.",
       r"At the surface ($r = b$): $B$ is largest.",
       r"Outside ($r > b$): all the current is enclosed, $B \propto \frac1r$, falling."],
  r"If the middle is **hollow**, first ask: is any current enclosed in the hole? Work region by region.")
E(33, [r"Ampère's law: the result depends only on the current passing through the frame.",
       None],
  r"The size of the door is a trap; you don't need it.")
E(34, [r"Right hand: fingers follow the loop, thumb = the positive direction of current. The loop is clockwise, so the thumb points into the page.",
       r"$i_1$ comes out of the page (dot) and is inside the loop: −.",
       r"$i_2$ goes into the page (cross) and is inside the loop: +.",
       r"$i_3$ is outside the loop: 0."],
  r"Look at the loop's arrow first. If the loop is reversed, all the signs flip.")
E(35, [r"They run in opposite directions, so subtract: $I_{enc} = 6.0 - 2.0 = 4.0$ A.",
       None],
  r"**Net** current: subtract opposite directions, add equal ones.")
E("P7", [r"**Applying** Ampère's law: $\oint\vec B\cdot d\vec s = \mu_0I_{enc}$, so $B\cdot2\pi r = \mu_0I_{enc}$.",
         r"(a) At $r = 0$ no current is enclosed, $I_{enc} = 0$. ∴ $B = 0$.",
         r"(b) Inside the wire $I_{enc} = I\frac{r^2}{a^2}$, so $B = \frac{\mu_0Ir}{2\pi a^2}$.",
         None,
         r"(c) At the surface $I_{enc} = I$ and $r = a$, so $B = \frac{\mu_0I}{2\pi a}$.",
         None,
         r"(d) Outside $I_{enc} = I$, so $B = \frac{\mu_0I}{2\pi r}$.",
         None],
  r"For each point ask first: inside ($\propto r$) or outside ($\propto 1/r$)? Convert cm to m.")
E(36, [r"Inductors combine like **resistors**: in parallel, add the reciprocals.",
       r"$\frac1L = \frac{1}{6.0} + \frac{1}{12} = \frac{3}{12}$, so $L = 4.0$ mH."],
  r"A parallel result must be smaller than the smallest one. Only capacitors have the rule the other way round.")
E(37, [r"The rod moves, so there is an emf $Blv$ and a current $I = \frac{Blv}{R}$.",
       r"That current makes a braking force $F = BIl = \frac{B^2l^2v}{R}$, which grows with speed.",
       r"Terminal velocity: braking force = the pull of gravity **along the rails**, $mg\sin30^\circ = 0.49$ N.",
       r"$\frac{(1.0)^2(0.50)^2v}{2.0} = 0.125v = 0.49$, so $v = 3.9$ m/s."],
  r"Along an incline use $\sin\theta$. Check the extreme case: flat rails ($\theta = 0$) must give $v = 0$.")
E(38, [r"The wire's field $B = \frac{\mu_0I}{2\pi r}$ is not uniform, so the near side and the far side differ.",
       r"Emf of the near side minus that of the far side: $\mathcal E = \frac{\mu_0Iav}{2\pi}\left(\frac1x - \frac{1}{x+b}\right)$.",
       r"$2\times10^{-7}\cdot30\cdot0.40\cdot0.10 = 2.4\times10^{-7}$ and $\frac{1}{0.050} - \frac{1}{0.100} = 10$.",
       None],
  r"$a$ is the side parallel to the wire. Convert every cm to m first.")
E(39, [r"(a) Entering: the flux grows at a steady rate. $\mathcal E = Blv = 0.50\cdot0.10\cdot2.0 = 0.10$ V, $i = \frac{0.10}{0.20} = 0.50$ A, **constant**.",
       r"(b) Completely inside: the flux doesn't change, $i = 0$.",
       r"(c) Leaving: the flux drops at the same rate, 0.50 A but in the **opposite** direction (Lenz)."],
  r"The current follows the **change** in flux, not the size of the flux.")
E(40, [r"$K = (\gamma - 1)mc^2 = 2mc^2$, so $\gamma = 3$.",
       None],
  r"Find $\gamma$ first. $K$ goes with $\gamma - 1$, not $\gamma$. You don't need the mass.")
E(41, [None, None],
  r"There is usually a trap option $mv$ without the $\gamma$.")
E(42, [r"$E^2 = (pc)^2 + (mc^2)^2$ with $E = 3mc^2$.",
       None, None],
  r"Square first, subtract 1, then take the root.")
E(43, [r"Total energy $E = K + mc^2$; put it into $E^2 = (pc)^2 + (mc^2)^2$.",
       r"Expand the square, $(mc^2)^2$ cancels: $mc^2 = \frac{(pc)^2 - K^2}{2K}$.",
       None, None, None],
  r"Memorize $mc^2 = \frac{(pc)^2-K^2}{2K}$; it saves time.")
E(44, [r"Total energy: $E = \gamma m_0c^2 = 1.5\,m_0c^2$.",
       r"Rest energy: $m_0c^2$.",
       r"Kinetic = total − rest = $0.5\,m_0c^2$."],
  r"$\frac12mv^2$ only works when $v$ is much smaller than $c$.")
E("P8", [r"**Applying** the Lorentz transformation: $x' = \gamma(x - vt)$ and $t' = \gamma\left(t - \frac{vx}{c^2}\right)$ with $\gamma = \frac{1}{\sqrt{1-v^2/c^2}}$.",
         None,
         None,
         None,
         r"(c) S′ moves along $-x$, so replace $v$ with $-v$: $x' = \gamma(x + vt) = 1.25(6.00 + 7.20)\times10^8$. ∴ $x' = 1.65\times10^9$ m.",
         None],
  r"Work out $\frac xc$ first, so that $\frac{vx}{c^2}$ is simply $0.600\cdot\frac xc$.")
E(45, [r"Compton shift: $\Delta\lambda = \frac{h}{mc}(1 - \cos\phi)$ with $\frac{h}{mc} = 2.43\times10^{-12}$ m.",
       r"$\cos90^\circ = 0$, so $\Delta\lambda = 2.43\times10^{-12}$ m.",
       None],
  r"Straight back = 180°, $\cos = -1$, so $1 - \cos\phi = 2$. The wavelength always gets **longer**.")
E(46, [r"$\lambda = \frac hp$ and $p = \sqrt{2mK}$: the larger $mK$, the shorter $\lambda$.",
       r"A proton is about 1836× heavier, so its $p$ is the largest: 3 is the shortest.",
       r"The two electrons: $2K_0$ has the larger $p$, so 1 is shorter than 2."],
  r"Look at the mass first (it differs by a factor of thousands), then the energy.")
E(47, [r"$T \approx e^{-2bL}$ with $b \propto \sqrt{U - E}$. Compare $\sqrt{\frac UE - 1}\times$ width.",
       None,
       r"Largest number = hardest to tunnel through: 2, then 3, then 1."],
  r"Don't forget to subtract $E$ first. The width stays outside the root.")
E(48, [None, None, None, None],
  r"For an electron don't use $\lambda = c/f$; that is only for light.")
E(49, [r"$\lambda = \frac hp$: the same wavelength means the same momentum.",
       r"$v = \frac pm$: the electron is much lighter, so it is faster.",
       r"$K = \frac{p^2}{2m}$: also larger for the electron, so its frequency ($f = \frac Eh$) is higher."],
  r"Use two formulas: $\lambda = h/p$ and $f = E/h$. Look for what is **the same** in the question.")
E("P9", [r"**Applying** conservation of energy: $\frac{hc}{\lambda'} = \frac{hc}{\lambda} - K$, so $\lambda' = \frac{hc}{hc/\lambda - K}$.",
         None,
         r"**Applying** the Compton shift formula: $\lambda' - \lambda = \frac{h}{mc}(1 - \cos\phi)$, so $\cos\phi = 1 - \frac{\lambda' - \lambda}{h/mc}$.",
         None,
         None],
  r"$\Delta\lambda$ is tiny, so keep 5 digits in $\lambda'$.")

# ---------- Approximate matches ----------
E(50, [None,
       r"Charges: $3\cdot3 = 9$×. Distance 2×: divide by $2^2 = 4$.",
       None],
  r"Both charges change, so the factor comes in twice.")
E(51, [r"The distance squared is $a^2 + d^2$, and the $x$ part = times $\frac{d}{\sqrt{a^2+d^2}}$: $F_x = kQq\frac{d}{(a^2+d^2)^{3/2}}$.",
       r"Differentiate and set to zero: $(a^2+d^2) - 3d^2 = 0$.",
       r"$2d^2 = a^2$, so $d = \frac{a}{\sqrt2} = \frac{6.0}{\sqrt2} = 4.2$ cm."],
  r"Too close: the force is almost along $y$. Too far: the force is weak. The maximum is in between.")
E(52, [r"A proton pulls the electron: $p_1$ on the left pulls it ←, $p_2$ on the right pulls it →.",
       r"The closer one is stronger: $p_2$ wins.",
       r"The total is →."],
  r"Get the direction from attract/repel, and the winner from the distance.")
E(53, [r"The two charges are on opposite sides, so to cancel they must have the **same** sign.",
       r"$\frac{q_1}{a^2} = \frac{q_2}{(3a)^2}$, so $q_2 = 9q_1$."],
  r"3× the distance needs $3^2 = 9$× the charge.")
E(54, [r"Identical spheres that touch share their charge equally.",
       r"C–A: both get $\frac Q2$.",
       r"C–B: $\frac{Q/2 + Q}{2} = \frac{3Q}{4}$. B ends with $\frac{3Q}{4}$.",
       r"C–A again: $\frac{3Q/4 + Q/2}{2} = \frac{5Q}{8}$. A ends with $\frac{5Q}{8}$.",
       None],
  r"Make a table for A, B and C and update it after every touch.")
E(55, [r"$E \propto \frac{1}{r^2}$. A field of $\frac19$ means $r^2$ becomes 9×.",
       r"$r$ becomes 3×: $3\cdot3 = 9$ m."],
  r"Take the root of the ratio first, then multiply by the original distance.")
E(56, [r"$U = -pE\cos\theta$. Start (180°): $+pE$. End (0°): $-pE$.",
       r"$W_{field} = U_{start} - U_{end} = 2pE$.",
       None],
  r"A dipole turns toward the field by itself, so the field does **positive** work.")
E(57, [r"Dense lines = strong field, so it is stronger on the right.",
       r"Lines may start or end only **on charges**. There is no charge here, so they must pass straight through.",
       r"Lines may not cross: at the crossing the field would have two directions."],
  r"To check a drawing, look for lines that cross or break off in empty space.")
E(58, [r"$\lambda = \frac{20}{5-1} = 5$ nC/m, so $k\lambda = 9\times10^9\cdot5\times10^{-9} = 45$.",
       r"The piece at $x$ is $9 - x$ away from the point.",
       r"$E = \int_1^5\frac{45\,dx}{(9-x)^2}$ (the result is 5.6 N/C)."],
  r"Use $\lambda$ (charge per length), not the total charge. The distance is to the **point**, not to the origin.")
E("P10", [r"**Applying** Coulomb's law: $E = \frac{k|q|}{r^2}$, then the superposition principle: $\vec E = \vec E_1 + \vec E_2$.",
          r"**Substituting** $q_1 = 4.00\times10^{-9}$ C, $r_1 = 0.020$ m: $E_1 = \frac{9\times10^9\cdot4.00\times10^{-9}}{0.020^2} = 9.0\times10^4$ N/C, away from the + charge, so along $+x$.",
          r"**Substituting** $|q_2| = 10.0\times10^{-9}$ C, $r_2^2 = 0.03^2 + 0.04^2 = 0.0025$ m²: $E_2 = \frac{9\times10^9\cdot10.0\times10^{-9}}{0.0025} = 3.6\times10^4$ N/C, **toward** the − charge, along $(0.6, 0.8)$.",
          r"By components: $E_x = (9.0 + 3.6\cdot0.6)\times10^4 = 1.12\times10^5$ N/C and $E_y = 3.6\cdot0.8\times10^4 = 2.9\times10^4$ N/C.",
          r"∴ $\vec E = (1.12\times10^5\,\hat i + 2.9\times10^4\,\hat j)$ N/C: magnitude $\sqrt{E_x^2 + E_y^2} = 1.15\times10^5$ N/C, angle $\tan^{-1}\frac{E_y}{E_x} = 14^\circ$ above $+x$."],
  r"Magnitude from $|q|$, direction from the sign. Split into $x$ and $y$, then add.")
E("P11", [r"**Applying** Coulomb's law: $E = \frac{k|q|}{r^2}$ and the superposition principle. The field always points toward a negative charge, so draw the arrows first.",
          r"(a) **Substituting** $r_1 = 0.10$ m, $r_2 = 0.20$ m: $E_1 = \frac{9\times10^9\cdot4.00\times10^{-9}}{0.10^2} = 3600$ N/C to the left, $E_2 = \frac{9\times10^9\cdot9.00\times10^{-9}}{0.20^2} = 2025$ N/C to the right.",
          r"∴ $E_A = 3600 - 2025 = 1575$ N/C, to the left.",
          r"(b) At B both point right. **Substituting** $r_1 = 0.10$ m, $r_2 = 0.40$ m: $E_1 = 3600$ N/C, $E_2 = \frac{9\times10^9\cdot9.00\times10^{-9}}{0.40^2} = 506$ N/C. ∴ $E_B = 3600 + 506 = 4.11\times10^3$ N/C, to the right.",
          r"(c) **Applying** $\vec F = q\vec E$, with magnitude $F = eE_A$. **Substituting** $e = 1.60\times10^{-19}$ C, $E_A = 1575$ N/C: $F = 1.60\times10^{-19}\cdot1575$.",
          r"∴ $F = 2.5\times10^{-16}$ N, to the right (an electron is negative, so opposite to the field)."],
  r"Protons go with the field, electrons against it. Distance from B to the far charge = 10 + 30 cm.")
E(59, [r"The $xz$ plane: its normal is along $y$.",
       r"So only $E_y$ passes through: $\Phi = 25\cdot3.0 = 75$ N·m²/C."],
  r"Use the letter that is **missing** from the plane's name.")
E(60, [r"Total flux: $\frac{q}{\varepsilon_0} = \frac{5.31\times10^{-9}}{8.85\times10^{-12}} = 600$ N·m²/C.",
       r"The charge is at the center, so the 6 faces get equal shares: $\frac{600}{6} = 100$ N·m²/C."],
  r"The size of the cube doesn't matter. Equal shares only work if the charge is at the **center**.")
E(61, [r"A Gaussian sphere of radius 3.0 cm encloses only the 2.0 nC particle. The shell's charge is outside it.",
       None],
  r"Only the charge **inside** the Gaussian sphere counts.")
E(62, [r"Inside: the enclosed charge $\propto r^3$, so $E \propto \frac{r^3}{r^2} = r$, a rising straight line.",
       r"Outside: like a point charge, $\frac{1}{r^2}$.",
       r"Straight up to $R$, then falling: graph C."],
  r"Insulator: the charge fills the whole volume. **Conductor**: the charge is only on the surface, so think again about $E$ inside.")
E(63, [r"Outside, a sphere = a point charge at its center, at a distance $R$.",
       None],
  r"Just outside ≠ inside. Only inside a conductor is it 0.")
E(64, [r"Inside the metal $E = 0$, so the inner surface = $-3$ nC/m.",
       r"The shell's total stays $+5$: outer = $5 - (-3) = +8$ nC/m."],
  r"Exactly like a spherical shell, only now per meter.")
E(65, [r"Large plate: $E = \frac{\sigma}{2\varepsilon_0}$, there is no $r$ in the formula.",
       r"So it is still 80 N/C."],
  r"Point: $1/r^2$. Line: $1/r$. Large plate: **constant**.")
E(66, [r"Each sheet makes $\frac{\sigma}{2\varepsilon_0}$ on both sides, pointing away from the sheet.",
       r"Between them: opposite directions, they cancel, 0.",
       r"Outside: same direction, so $\frac{\sigma}{\varepsilon_0}$, equal at every point."],
  r"If the charges are **opposite** (+ and −), redraw the arrows: the result is reversed.")
E(67, [r"A 30 cm Gaussian sphere encloses everything: $7.0 + 2.0 = 9.0$ nC.",
       None],
  r"Outside: add up all the charge and treat it as if it were at the center.")
E(68, [r"Inside: $E = \frac{Qr}{4\pi\varepsilon_0R^3}$.",
       None],
  r"Inside $E \propto r$: a quarter of the radius = a quarter of the surface field.")
E(69, [r"From the sphere (inside it): $\frac{kQ(R/2)}{R^3} = 0.50\frac{kQ}{R^2}$ along $+x$.",
       r"From the particle, at a distance $3R - 0.5R = 2.5R$: $\frac{kQ}{6.25R^2} = 0.16\frac{kQ}{R^2}$ along $-x$.",
       r"Net $0.34\frac{kQ}{R^2} = \frac{0.34\,Q}{4\pi\varepsilon_0R^2} = \frac{17Q}{200\pi\varepsilon_0R^2}$."],
  r"Work in units of $\frac{kQ}{R^2}$ and replace $k = \frac{1}{4\pi\varepsilon_0}$ only at the end.")
E(70, [r"$Q$ is at 3.0 m, outside the 2.0 m sphere: its flux goes in and comes out again, total 0.",
       r"Only $q$ counts: $\Phi = \frac{25\times10^{-12}}{8.85\times10^{-12}} = +2.8$ N·m²/C."],
  r"Check who is inside the sphere; the flux has the same sign as that charge.")
E(71, [r"Enclosed part of the sphere: $\left(\frac{2.0}{4.0}\right)^3 = \frac18$, so $-\frac{16}{8} = -2.0$ nC.",
       r"Total inside: $3.0 - 2.0 = 1.0$ nC.",
       None],
  r"A ratio of volumes uses the **third** power.")
E(72, [r"Inside a conductor $E = 0$, so the potential at the center = the potential at the surface: $\frac{kQ}{R} = \frac{3.6}{0.040} = 90$ V.",
       r"At 12 cm: $\frac{3.6}{0.12} = 30$ V.",
       r"The difference is 60 V."],
  r"The field inside is zero, but the potential is **not**.")
E(73, [r"You know $Q$ and $V$: use $U = \frac12QV$.",
       None],
  r"Don't forget the $\frac12$. $QV$ without the $\frac12$ is sure to be among the options.")
E(74, [r"The charge is shared equally by 3 capacitors: $\frac Q3$ each.",
       None, None],
  r"The charge is conserved, the energy is not: the rest is lost as heat.")
E(75, [None,
       r"$\cos120^\circ = -0.5$, so $U = -(4.0\times10^{-4})(0.50)(-0.5) = +1.0\times10^{-4}$ J."],
  r"Angles below 90° give a negative result, above 90° a positive one.")
E(76, [r"$F = ILB\sin\theta$, so $B = \frac{F}{IL\sin\theta}$.",
       None],
  r"Convert cm to m first; the answer is often asked for in mT.")
E(77, [r"A counterclockwise current makes a field **out of** the page.",
       r"Lenz: that opposes an inward flux that is **increasing**.",
       r"To increase the flux, push the loop further into the field: along $-x$."],
  r"The order: current direction → induced field → must the flux rise or fall → the motion.")
E(78, [r"The bar moves right, the area grows, so the flux grows.",
       r"A clockwise current makes a field into the page inside the loop.",
       r"Induction must **oppose** the growing flux, so the original field is the other way: out of the page."],
  r"Growing area: the original field is opposite to the field of the induced current.")
E(79, [None, None, None],
  r"$\gamma mc^2$ is the **total** energy. For kinetic energy subtract 1 first.")
E(80, [r"$pc = 5.0\times10^{-22}\cdot3\times10^8 = 1.5\times10^{-13}$ J, and $mc^2 = 8.2\times10^{-14}$ J.",
       None, None],
  r"Don't use $\frac{p^2}{2m}$: $pc$ is already larger than $mc^2$.")


LATEX = re.compile(r"\$[^$]+\$")
formulas = lambda s: sorted(LATEX.findall(re.sub(r"_\{(awal|start|akhir|end)\}", "_*", s)))
digits = lambda s: sorted(re.findall(r"\d+(?:\.\d+)?", LATEX.sub("", s)))


def merge(key, steps, tip):
    """The twin's steps and tip as {"en": ..., "id": ...}, which the site picks from with the EN/ID button."""
    en_steps, en_tip = EN[key]
    assert len(en_steps) == len(steps), f"twin {key}: {len(en_steps)} English steps, {len(steps)} Indonesian"
    en_steps = [b if a is None else a for a, b in zip(en_steps, steps)]
    for a, b in zip([*en_steps, en_tip], [*steps, tip]):
        assert formulas(a) == formulas(b), f"twin {key}: formulas differ\n  {a}\n  {b}"
        assert digits(a) == digits(b), f"twin {key}: numbers differ\n  {a}\n  {b}"
        assert a.count("**") == b.count("**"), f"twin {key}: bold differs\n  {a}\n  {b}"
    return {"en": en_steps, "id": steps}, {"en": en_tip, "id": tip}
