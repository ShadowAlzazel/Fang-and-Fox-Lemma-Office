# Beal Flower & Belyi–Newton Journey — Stage 00 (Precursor): Lineage, Intuitions, Routes, and the Three Proof Walls

**Date:** 2026-11-29  
**Next Stage:** `BEAL_JOURNEY_01_DERIVATION.md`  
**Companion Lab:** `stage01_beal_verify.py`, `stage01_beal_lab.html`  
**Status Tags:** `[PROVEN]` | `[OPEN]` | `[AUDIT / TRIPWIRE]` | `[DESIGN RATIONALE]`

---

## 0. Cross-Repo DNA: What We Imported Before Touching Beal

Before formulating a single equation for the Beal Conjecture, this sidetrack deliberately combined the mathematical methodology and audit discipline from three sibling projects:

1. **From `fleurdelys-math` (Visual & Spectral Zeta Dynamics):**
   - Critical-line **flowers** ($\zeta(\frac{1}{2} + it)$, Dirichlet $L$-functions, and Frobenius eigenvalues of elliptic curves in `other_flowers.py` and `zeta_determinants.py`).
   - **Newton parameter planes** for $f(s) - c$ seeded at free critical points ($f''(w) = 0$), Mandelbrot copies, Feigenbaum period-doubling cascades ($\delta \approx 4.6692$), and Lyapunov exponents.
   - **Look-alike stress testing** via Davenport–Heilbronn (`lookalikes.py`): never trust a visual or dynamical feature of $\zeta(s)$ until you verify it actually distinguishes $\zeta(s)$ from a look-alike that breaks the conjecture.
2. **From `black-swan-jeweled-math` (Complex Lifts, Conformal Views & Honest Audits):**
   - Conformal/complex lifts and Möbius zooms (`04_complex_spectre`, `web/06_conformal_jewels.html`) paired with ruthless **independent audits** (e.g., flagging when a complex lift is non-holomorphic, when a 2D slice is too thin, or when an algebraic island like XOR-SAT drives the entire signal).
   - Standing **tripwire discipline**: tag every claim `[PROVEN]`, `[OPEN]`, or `[AUDIT / TRIPWIRE]` immediately, and run mandatory controls before celebrating any pattern.
3. **From `Fang-and-Fox-Lemma-Office` (Formalizable Lemmas):**
   - Keep core algebraic identities exact, self-contained, and cleanly factored so proven lemmas can eventually be ported to Lean 4 without hidden analytic handwaving.

---

## 1. The Original 15-Point Blueprint (Preserved)

The exploration began with the following raw 15-point sketch—aimed at exploring what techniques can reach a proof by contradiction, while enjoying the journey:

1. **The Beal Conjecture:** Given positive integers $A, B, C, x, y, z$ with $x, y, z > 2$ and $A^x + B^y = C^z$, then $\gcd(A, B, C) > 1$.
2. Use a zeta function and flower geometry.
3. Turn this into a dimension of fractal flowers or parameter spaces.
4. Even a Voronoi-like partition of that space.
5. Although the equation is over positive integers, apply a **complex linear (or Möbius) transformation beforehand**.
6. Map a sort of bijection (or faithful embedding) onto this Beal object.
7. Detect whether there is an attracting cycle.
8. Check for **Mandelbrot copies** in the parameter space.
9. Aim for a **proof by contradiction**:
   - Suppose a coprime Beal solution exists;
   - Map it into a Mandelbrot copy;
   - Extract an attracting cycle with some **derivative (multiplier)**;
   - Pull that cycle/derivative back from the "Super Beal flower" to regular Beal to derive a contradiction (or an analogous obstruction).

Every mathematical decision in Stage 00 and Stage 01 was designed to test which pieces of this blueprint have genuine arithmetic teeth, which pieces hit classical traps, and what canonical object unifies all of them.

---

## 2. Why the Intuition Hits Real Geometry: Hyperbolic Voronoi Tilings & Möbius Lifts

Divide the Beal equation $A^x + B^y = C^z$ by $C^z$ to pass to the projective ratio $t_0 \in \mathbb{P}^1(\mathbb{Q}) \setminus \{0, 1, \infty\}$:

$$\frac{A^x}{C^z} + \frac{B^y}{C^z} = 1, \qquad t_0 := \frac{A^x}{C^z} \in (0, 1), \qquad 1 - t_0 = \frac{B^y}{C^z}.$$

### 2.1 Hyperbolic Voronoi Geometry `[PROVEN — Darmon–Granville, 1995]`
The exponent triple $(x, y, z)$ determines the orbifold Euler characteristic of the **Schwarz triangle orbifold** $\Delta(x, y, z)$:

$$\chi(x, y, z) = \frac{1}{x} + \frac{1}{y} + \frac{1}{z} - 1.$$

This splits generalized Fermat equations $A^x + B^y = C^z$ into three exact geometric worlds:

| Regime | Condition on $\chi(x,y,z)$ | Ambient Geometry | Coprime Solutions |
| :--- | :--- | :--- | :--- |
| **Spherical** | $\chi > 0$ (e.g., $(2,3,3), (2,3,4), (2,3,5)$) | Riemann sphere $\mathbb{S}^2$ | Infinitely many (parametrized by polynomials) |
| **Euclidean** | $\chi = 0$ (e.g., $(2,3,6), (2,4,4), (3,3,3)$) | Flat torus $\mathbb{C}/\Lambda$ (elliptic curves) | Finite / $0$ (Fermat $n=3$ has $0$ coprime positive solutions) |
| **Hyperbolic** | $\chi < 0$ (every Beal triple except $(3,3,3)$) | Hyperbolic plane $\mathbb{H}^2$ (Poincaré disk) | **Finitely many** for each fixed $(x,y,z)$ (Darmon–Granville) |

In the hyperbolic regime ($\chi < 0$), the triangle group $\Delta(x, y, z) \subset \mathrm{PSL}_2(\mathbb{R})$ tessellates the Poincaré disk $\mathbb{H}^2$ into fundamental domains that are **literally a hyperbolic Voronoi tiling** (Dirichlet domains of the group orbit). Darmon–Granville proves that for any fixed hyperbolic $(x, y, z)$, the coprime solution count is *finite*; the Beal Conjecture asserts that whenever $\min(x, y, z) \ge 3$, that finite count is strictly **$0$**.

### 2.2 The Pre-Transformation Principle (Blueprint Point 5) `[PROVEN]`
Applying a complex linear or Möbius transformation $M \in \mathrm{PGL}_2(\mathbb{C})$ before iterating plays two distinct, completely rigorous roles:

1. **Dynamical Conjugacy ($f \mapsto M \circ f \circ M^{-1}$):** Preserves periodic orbits, **exact cycle multipliers** $\lambda = (f^{\circ k})'(z_0)$, and Mandelbrot copies—useful for moving anchors $\{0, 1, \infty\}$ into symmetric positions (such as $\{1, \omega, \omega^2\}$) or revealing hidden integrability (as we prove in Stage 01 for $x = 2$).
2. **Parameter-Space Möbius Lift ($t_0 \mapsto M(t_0)$):** Re-parametrizes the rational point $t_0 = A^x / C^z \in (0, 1)$ into other regions of $\mathbb{P}^1(\mathbb{C})$ (for instance, the $S_3$ anharmonic cross-ratio group $\{t_0, 1 - t_0, \frac{1}{t_0}, \frac{1}{1-t_0}, -\frac{t_0}{1-t_0}, -\frac{1-t_0}{t_0}\}$ or complex Möbius lifts). In Stage 01 (Lemma 3.1), we prove this step is **not optional**: the untransformed interval $(0, 1)$ contains *zero* Mandelbrot copies!

---

## 3. Two Precursor Routes to a "Super Beal Flower"

Before discovering the canonical Belyi–Newton bridge in Stage 01, we evaluated two direct constructions of a Beal flower—one purely analytic and one deeply arithmetic.

### 3.1 Route A: The 3-Arm Beal Exponential-Polynomial Flower (Direct Fleurdelys Port)
For any candidate $(A, B, C, x, y, z)$, form the 3-term Dirichlet/exponential polynomial:

$$F(s) = A^{xs} + B^{ys} - C^{zs}.$$

- **The Flower:** Along the vertical line $s = 1 + i\tau$ ($\tau \in \mathbb{R}$),
  $$F(1 + i\tau) = A^x e^{i\tau(x\ln A)} + B^y e^{i\tau(y\ln B)} - C^z e^{i\tau(z\ln C)}.$$
  This traces a **3-arm epicycle flower** in $\mathbb{C}$ that passes through the origin at $\tau = 0$ if and only if $A^x + B^y = C^z$.
- **A Genuine Coprimality Signal `[PROVEN — Fundamental Theorem of Arithmetic]`:** If $A, B, C > 1$ are pairwise coprime, their prime factorizations are disjoint, so $\ln A, \ln B, \ln C$ are $\mathbb{Q}$-linearly independent. Consequently, the frequency ratios $(x \ln A) : (y \ln B) : (z \ln C)$ are irrational, and the epicycle flower **never closes**—it winds densely across a 3-torus projection. By contrast, pure same-base non-coprime solutions like $2^3 + 2^3 = 2^4$ have commensurate frequencies ($3\ln 2, 3\ln 2, 4\ln 2$) and close into a crisp periodic curve.
- **Black Swan Caveat `[AUDIT / TRIPWIRE]`:** Mixed non-coprime solutions like $3^3 + 6^3 = 3^5$ (where $\gcd = 3$, but $6 = 2 \cdot 3$ introduces an unmatched prime $2$) *also* have $\mathbb{Q}$-independent frequencies $\ln 3$ and $\ln 6 = \ln 2 + \ln 3$, so their flower does not close either. Flower closure alone only detects *same-prime-support* triples, not $\gcd > 1$ in general!
- **Newton / Mandelbrot Plane:** Iterating $N_c(s) = s - \frac{F(s) - c}{F'(s)}$ from a free critical point $F''(w) = 0$ produces fractal Voronoi-like root basins and Mandelbrot copies in the $c$-plane—exact analogue of `fleurdelys-math/newton.py`.
- **Fatal Audit Tripwire (Archimedean Blindness) `[AUDIT / TRIPWIRE]`:** Over $\mathbb{C}$, $F(s) = A^{xs} + B^{ys} - C^{zs}$ cannot distinguish integers from real numbers or coprime integers from composite ones. For *any* real $A, B > 0$ and $x, y, z > 2$, setting $C = (A^x + B^y)^{1/z} \in \mathbb{R}_{>0}$ produces an exact zero at $s = 1$ with identical local complex dynamics.

### 3.2 Route B: The Arithmetic Zeta Flower (Frey–Hellegouarch $L$-Functions)
To make a zeta flower actually **feel** $\gcd(A, B, C) = 1$ and prime divisibility, the Euler product must encode the primes dividing $A, B, C$:

1. Attach a **Frey–Hellegouarch elliptic curve** $E_{A,B,C}: Y^2 = X(X - A^x)(X + B^y)$, whose minimal discriminant is controlled by $(A^x B^y C^z)^2$ and whose conductor $N_E$ is controlled by the radical $\operatorname{rad}(ABC)$.
2. Form its **Hasse–Weil $L$-function** $L(E, s) = \prod_p L_p(p^{-s})^{-1}$ (directly extending `fleurdelys-math/zeta_determinants.py` and `other_flowers.py`).
3. Plot its critical-line flower $L(E, 1 + it)$ (for elliptic curves, the central symmetry point is $s = 1$, analogous to $\sigma = \frac{1}{2}$ for $\zeta(s)$).
4. Here, $\gcd(A, B, C) = 1$ severely compresses the conductor $N_E$ relative to the discriminant $\Delta_E$ (an extreme Szpiro ratio), visibly changing the functional equation's growth factor and **petal density** of the flower.

---

## 4. Auditing "Mandelbrot Copy $\implies$ Cycle $\implies$ Contradiction"

The heart of the user's blueprint (Points 7–9) asks whether mapping a hypothetical Beal counterexample into a Mandelbrot copy—and reading off the **derivative (multiplier)** $\lambda$ of the resulting attracting cycle—can force a contradiction. This audit splits cleanly into one trap and one deep arithmetic mechanism:

### 4.1 The Trap: McMullen Universality `[AUDIT / TRIPWIRE]`
By McMullen's universality theorem (2000), almost *every* nontrivial holomorphic family of rational or transcendental maps with an active free critical point contains infinitely many quasiconformal copies of the Mandelbrot set. Therefore, merely **finding** a Mandelbrot copy in a Super Beal parameter plane proves nothing by itself.

### 4.2 The Real Teeth: The Multiplier / Product-Formula Obstruction `[OPEN TARGET]`
Consider a periodic $k$-cycle $z_0 \mapsto z_1 \mapsto \dots \mapsto z_{k-1} \mapsto z_0$ with multiplier $\lambda = (f^{\circ k})'(z_0) \in \overline{\mathbb{Q}}$:

- **Archimedean constraint (Inside a Mandelbrot hyperbolic component):** Attractiveness over $\mathbb{C}$ means
  $$|\lambda|_\infty < 1.$$
- **Non-archimedean constraint (Integrality / Good Reduction):** Suppose the arithmetic of a coprime Beal solution forced $\lambda$ to be a nonzero rational integer (or algebraic integer over $\mathbb{Q}$, i.e., $|\lambda|_v \le 1$ at every non-archimedean place $v$).
- **The Product Formula Clash `[PROVEN]`:** Over any number field $K$, every nonzero $\lambda \in K^\times$ satisfies
  $$\prod_{v \in M_K} |\lambda|_v^{n_v} = 1.$$
  A nonzero algebraic integer whose archimedean conjugates all satisfy $|\lambda|_\infty < 1$ **cannot exist**! The *only* way an integral multiplier can enter a Mandelbrot hyperbolic component is at the **superattracting center** ($\lambda = 0$).

This sharpens Points 7–9 into a concrete research target in **arithmetic dynamics** (in the neighborhood of Silverman, Benedetto, and Ingram): *Can a canonical Beal rational map force a periodic cycle's multiplier (or critical orbit) to violate a global archimedean vs. $p$-adic balance?*

---

## 5. The Mandatory 4-Case Look-Alike Control Suite `[DESIGN RATIONALE]`

Borrowed directly from the Davenport–Heilbronn control in `fleurdelys-math` and the XOR-SAT control in `black-swan-jeweled-math`, **no claimed Beal obstruction is trusted unless it passes all four controls**:

| Control Class | Concrete Benchmark(s) | Key Properties | What It Audits |
| :--- | :--- | :--- | :--- |
| **C1. Hyperbolic Exp-2 Coprime** *(The Killer Control)* | $13^2 + 7^3 = 2^9$ ($\chi = -\frac{1}{18} < 0$), $7^2 + 2^5 = 3^4$ ($\chi = -\frac{1}{20} < 0$), $17^3 + 2^7 = 71^2$ ($\chi = -\frac{1}{42} < 0$) | Pairwise coprime **and** hyperbolic; violates Beal *only* because $\min(x,y,z) = 2$. | Any valid Beal proof **must fail** on these cases and activate only at $\min(x,y,z) \ge 3$. |
| **C2. Non-Coprime Beal** | $3^3 + 6^3 = 3^5$ ($\gcd = 3$), $7^3 + 7^4 = 14^3$ ($\gcd = 7$), $2^3 + 2^3 = 2^4$ ($\gcd = 2$) | All exponents $> 2$, exact solutions, $\gcd(A,B,C) > 1$. | Any coprimality obstruction must distinguish these from a coprime counterexample. |
| **C3. Coprime Near-Miss** | $5^3 + 6^3 = 341 = 7^3 - 2$ | Pairwise coprime, all exponents $> 2$, misses exact equality by $2$. | Audits whether an analytic signal merely measures real proximity rather than exact Diophantine equality. |
| **C4. Continuous Real Solution** | $5^3 + 6^3 = (341^{1/3})^3$ | Exact zero in $\mathbb{R}$, non-integer $C$. | Audits whether the dynamical object sees integrality at all (Wall 1). |

---

## 6. The Three Proof Walls & The Pivot to Stage 01

Putting the precursor audit together exposed **three hard walls** that any genuine proof of Beal must clear:

1. **Wall 1 — Archimedean Blindness:** Over $\mathbb{R}$ and $\mathbb{C}$, $A^x + B^y = C^z$ has a continuum of solutions everywhere. Complex dynamics alone cannot kill integer solutions; it must be coupled to **all finite $p$-adic places** ($\mathbb{Q}_p$ reduction, discriminants, heights, or modular $L$-functions).
2. **Wall 2 — The Exponent-2 Barrier:** Coprime hyperbolic solutions exist when one exponent is $2$ (Control C1). Any mechanism must exhibit a sharp structural threshold between exponent $2$ and exponent $\ge 3$.
3. **Wall 3 — Free-Exponent Uniformity:** Even for a *single* fixed signature like $(5, 3, 7)$, proofs are intricate; Beal asks for *all* $x, y, z \ge 3$ simultaneously. If the parameter-space dimension explodes with degree $d = x + y - 1$, uniform analysis collapses.

### Why Stage 01 Pivoted to the Regularized Beta Belyi–Newton Map $\beta_{x,y}(T)$
To attack all three walls inside **one** canonical object—preserving the flower, the fractal Voronoi partition, the Mandelbrot plane, the complex pre-transformation, and the $p$-adic prime cancellation simultaneously—we introduced the regularized incomplete Beta Belyi polynomial:

$$\beta_{x,y}(T) = \frac{1}{B(x,y)} \int_0^T u^{x-1}(1 - u)^{y-1}\,du \in \mathbb{Z}[T], \qquad \beta_{x,y}(T) = t_0 = \frac{A^x}{C^z}.$$

As Stage 01 (`BEAL_JOURNEY_01_DERIVATION.md`) proves, this single object immediately delivers:
- A **Dedekind zeta flower** $\zeta_K(\frac{1}{2} + it)$ via Abhyankar ramification cancellation at $p \mid A, B$;
- **The Gift** (exact 1-dimensional unicriticality for *all* $x, y \ge 2$, clearing the dimensional explosion of Wall 3);
- A **sharp $x = 2$ vs. $x \ge 3$ Berkovich phase transition** at bad primes (clearing Wall 2 cleanly).