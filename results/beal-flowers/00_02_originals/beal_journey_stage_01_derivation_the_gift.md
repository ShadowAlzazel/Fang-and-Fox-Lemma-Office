# Beal Flower & Belyi–Newton Journey — Stage 01: Complete Algebraic Derivation, The Unicriticality Gift, and $p$-adic Berkovich Structure

**Date:** 2026-11-29  
**Previous Stage:** `BEAL_JOURNEY_00_PRECURSOR.md`  
**Next Stage:** `BEAL_JOURNEY_02_PARAMETER_PLANE.md`  
**Companion Lab:** `stage01_beal_verify.py`, `stage01_beal_lab.html`  
**Status Tags:** `[PROVEN]` | `[OPEN]` | `[AUDIT / TRIPWIRE]` | `[REPLICABLE PATTERN]`

---

## 1. The Canonical Object: Conservative Dynamical Belyi Polynomials `[PROVEN]`

Let $A^x + B^y = C^z$ be a Beal candidate with positive integers $A, B, C$ and exponents $x, y, z \ge 2$. Normalize by $C^z$ to form the rational parameter:

$$t_0 = \frac{A^x}{C^z} \in (0, 1), \qquad 1 - t_0 = \frac{B^y}{C^z}.$$

Set the degree $d := x + y - 1$ and define the regularized incomplete Beta polynomial (equivalently, the conservative dynamical Belyi polynomial $B_{d, y-1}(T)$):

$$\beta_{x,y}(T) := \frac{1}{B(x,y)} \int_0^T u^{x-1}(1 - u)^{y-1}\,du, \qquad K_{x,y} := \frac{1}{B(x,y)} = \frac{d!}{(x - 1)!(y - 1)!} = d\binom{d - 1}{y - 1}.$$

### Proposition 1.1 (Exact Integer Polynomial Formula) `[PROVEN]`
For all integers $x, y \ge 1$, $\beta_{x,y}(T)$ lies in $\mathbb{Z}[T]$ and has the exact closed form:

$$\beta_{x,y}(T) = \sum_{j=0}^{y-1} (-1)^j \binom{d}{x + j}\binom{x + j - 1}{j} T^{x + j}.$$

*Proof.* Expand $(1 - u)^{y-1} = \sum_{j=0}^{y-1} (-1)^j \binom{y-1}{j} u^j$ and integrate term-by-term from $0$ to $T$:

$$\beta_{x,y}(T) = \sum_{j=0}^{y-1} (-1)^j \frac{d!}{(x - 1)!(y - 1)!} \cdot \frac{(y - 1)!}{j!(y - 1 - j)!} \cdot \frac{T^{x+j}}{x + j}.$$

Since $y - 1 - j = d - x - j$, multiplying numerator and denominator by $(x + j - 1)!$ rewrites the $j$-th coefficient as:

$$(-1)^j \frac{d!}{(x + j)!(d - x - j)!} \cdot \frac{(x + j - 1)!}{(x - 1)!\,j!} = (-1)^j \binom{d}{x + j}\binom{x + j - 1}{j} \in \mathbb{Z}. \qquad \square$$

### Immediate Structural Identities `[PROVEN]`
1. **Leading term ($j = y - 1$):** $a_d = (-1)^{y-1}\binom{d - 1}{y - 1}$, satisfying $d a_d = (-1)^{y-1} K_{x,y}$.
2. **Lowest term ($j = 0$):** $c_x = \binom{d}{x} = \frac{K_{x,y}}{x}$.
3. **Derivative:** $\beta'_{x,y}(T) = K_{x,y} T^{x-1}(1 - T)^{y-1} = (d a_d) T^{x-1}(T - 1)^{y-1}$.
4. **Boundary values & involution symmetry:** $\beta_{x,y}(0) = 0$, $\beta_{x,y}(1) = 1$, and $1 - \beta_{x,y}(T) = \beta_{y,x}(1 - T)$.
5. **Explicit low-degree examples:**
   - $\beta_{2,2}(T) = 3T^2 - 2T^3$ ($d = 3$)
   - $\beta_{2,3}(T) = 6T^2 - 8T^3 + 3T^4$ ($d = 4$, our hyperbolic exp-2 control $13^2 + 7^3 = 2^9$)
   - $\beta_{3,3}(T) = 10T^3 - 15T^4 + 6T^5$ ($d = 5$)
   - $\beta_{3,4}(T) = 20T^3 - 45T^4 + 36T^5 - 10T^6$ ($d = 6$)
   - $\beta_{5,3}(T) = 21T^5 - 35T^6 + 15T^7$ ($d = 7$, exact Dahmen–Siksek Belyi map for $x^5 + y^3 = z^7$).

Attach to any $t \in \mathbb{C} \setminus \{0, 1\}$ the Beal polynomial, its algebraic number field (with Dedekind zeta flower $\zeta_K(\frac{1}{2} + it)$), and its Newton rational map:

$$P_t(T) := \beta_{x,y}(T) - t, \qquad K_{A,B,C} := \mathbb{Q}[T]/(P_{t_0}(T)), \qquad N_{x,y; t}(T) := T - \frac{\beta_{x,y}(T) - t}{K_{x,y} T^{x-1}(1 - T)^{y-1}}.$$

The Fatou basins of the $d$ roots of $P_t(T)$ partition $\hat{\mathbb{C}}$ into a **fractal Voronoi diagram** whose centers are the $d$ Galois conjugates of $K_{A,B,C}$.

---

## 2. The Gift: Exact Unicriticality Across All Degrees `[PROVEN]` `[REPLICABLE PATTERN]`

### Theorem 2.1 (Exact Unicriticality — "The Gift") `[PROVEN]`
For every pair of integers $x, y \ge 2$ and every $t \in \mathbb{C} \setminus \{0, 1\}$, the degree-$d$ Newton map $N_{x,y; t}: \hat{\mathbb{C}} \to \hat{\mathbb{C}}$ has **exactly one free critical point**, independent of $t$:

$$w_{x,y} = \frac{x - 1}{x + y - 2} = \frac{x - 1}{d - 1}.$$

*Proof.* First check that $N_{x,y; t}$ has exact degree $d = x + y - 1$: writing $N_{x,y; t}(T) = \frac{U_t(T)}{\beta'_{x,y}(T)}$ with $U_t(T) = T\beta'_{x,y}(T) - \beta_{x,y}(T) + t$, the numerator has leading term $(d - 1)a_d T^d$ while the denominator has degree $d - 1$. Because $U_t(0) = t \ne 0$ and $U_t(1) = t - 1 \ne 0$, the numerator and denominator share no roots at the anchors $0, 1$ (the only roots of $\beta'_{x,y}$), so no cancellation occurs and $\deg(N_{x,y; t}) = d$.

By Riemann–Hurwitz, a degree-$d$ rational map on $\hat{\mathbb{C}}$ has exactly $2d - 2$ critical points counted with multiplicity. We account for every one of them:

1. **The $d$ roots of $P_t(T)$:** Since $t \notin \{0, 1\}$, $P_t(T)$ is separable (its only critical values are $\beta(0) = 0$ and $\beta(1) = 1$). Each of the $d$ simple roots $r_1, \dots, r_d$ is a superattracting fixed point of $N_{x,y; t}$ with $N'(r_i) = 0$ and $N''(r_i) \ne 0$, contributing **$d$** simple critical points.
2. **Infinity ($\infty$):** As $T \to \infty$, $N_{x,y; t}(T) = \frac{d-1}{d} T + O(1)$. Conjugating by $u = 1/T$ gives multiplier $N'(\infty) = \frac{d}{d-1} > 1$, so $\infty$ is a repelling fixed point with critical multiplicity **$0$**.
3. **The pole at $T = 0$:** Because $T = 0$ is a pole of exact order $x - 1$, it contributes critical multiplicity **$(x - 1) - 1 = x - 2$** and maps in one step to the repelling fixed point $\infty$.
4. **The pole at $T = 1$:** Because $T = 1$ is a pole of exact order $y - 1$, it contributes critical multiplicity **$(y - 1) - 1 = y - 2$** and maps in one step to $\infty$.
5. **The unique free critical point $w_{x,y}$:** For finite $T \notin \{0, 1\}$, the Newton derivative is
   $$N'_{x,y; t}(T) = \frac{P_t(T)\, \beta''_{x,y}(T)}{(\beta'_{x,y}(T))^2}.$$
   Taking the logarithmic derivative of $\beta'_{x,y}(T) = K_{x,y} T^{x-1}(1 - T)^{y-1}$ yields:
   $$\frac{\beta''_{x,y}(T)}{\beta'_{x,y}(T)} = \frac{x - 1}{T} - \frac{y - 1}{1 - T} = \frac{(x - 1) - (x + y - 2)T}{T(1 - T)}.$$
   The numerator vanishes at the single point $T = w_{x,y} = \frac{x - 1}{d - 1} \in (0, 1)$, contributing **$1$** free critical point.

Check the complete Riemann–Hurwitz ledger:

$$d + 0 + (x - 2) + (y - 2) + 1 = d + (x + y - 3) = d + (d - 2) = 2d - 2. \qquad \square$$

### Why The Gift Happens — And How to Replicate It (`The m-Anchor Rule`) `[REPLICABLE PATTERN]`
For a generic polynomial $P(T)$ of degree $d$, $P''(T)$ has $d - 2$ distinct roots, so the Newton parameter space explodes into $(d - 2)$ complex dimensions full of colliding critical orbits.

**Why $\beta_{x,y}$ avoids this collapse:** $\beta'_{x,y}(T) = K_{x,y} T^{x-1}(1 - T)^{y-1}$ compresses all $d - 1$ roots of the derivative onto just **$m = 2$ anchors** ($0$ and $1$). In general, whenever you construct a map $f(T)$ whose derivative factors over $m$ distinct anchors with *arbitrary* multiplicities $e_1, \dots, e_m \ge 1$,

$$f'(T) = C \prod_{i=1}^{m} (T - a_i)^{e_i} \implies \frac{f''(T)}{f'(T)} = \sum_{i=1}^{m} \frac{e_i}{T - a_i} = \frac{\text{degree }(m - 1)\text{ polynomial}}{\prod_{i=1}^{m}(T - a_i)},$$

the Newton family $N_{f - t}$ has **at most $m - 1$ free critical points regardless of how large the exponents $e_i$ become!**

#### Where This Pattern Replicates Immediately
| Problem Domain | Anchor Choice ($m$) | Free Critical Seeds ($m - 1$) | Payoff |
| :--- | :---: | :---: | :--- |
| **Beal / Generalized Fermat / $abc$ ($A + B = C$)** | $0, 1$ ($m = 2$) | $1$ ($w_{x,y} = \frac{x-1}{d-1}$) | Uniform 1D Mandelbrot plane for *all* $(x,y)$ — clears Wall 3's dimensional explosion. |
| **Catalan / Pillai ($A^x - B^y = k$)** | $0, 1$ ($m = 2$) | $1$ ($w_{x,y}$) | Same $\beta_{x,y}$, evaluated at $t_0 = A^x / k \notin (0, 1)$ — lands outside the monotonic trap immediately! |
| **4-Term Diophantine Equations ($A^x + B^y + C^z = D^w$)** | $a_1, a_2, a_3$ ($m = 3$) | $2$ (bicritical) | Fixed 2D complex parameter space even as $(x,y,z) \to \infty$. |
| **Black Swan SAT Energy Polynomials** | $\pm 1$ symmetry anchors ($m = 2$) | $1$ | Compresses high-degree clause-energy Newton landscapes (Experiment 07) into a 1D slice. |
| **Contrast with `fleurdelys-math` ($\zeta(s)$)** | $\infty$ zeros of $\zeta'$ | $\infty$ | $\zeta''(s)$ has infinitely many zeros, requiring a hand-picked `SEED`; Two-Anchor Belyi maps give a **unique canonical seed** with zero hidden critical orbits. |

---

## 3. Lemma 3.1: The $(0, 1)$ Monotonicity Trap & $S_3$ Möbius Escape `[PROVEN]`

### Lemma 3.1 (No Mandelbrot Copies on $(0, 1)$) `[PROVEN]`
For every $x, y \ge 2$ and every real parameter $t \in (0, 1)$, the free critical orbit $N_{x,y; t}^{\circ n}(w_{x,y})$ converges monotonically to the unique real root $r \in (0, 1)$ of $\beta_{x,y}(T) = t$. Consequently, **no Mandelbrot copy intersects $(0, 1)$**.

*Proof.* On $(0, 1)$, $\beta'_{x,y}(T) = K_{x,y} T^{x-1}(1 - T)^{y-1} > 0$, so $\beta_{x,y}$ maps $[0, 1]$ strictly increasingly onto $[0, 1]$, giving a unique root $r \in (0, 1)$ of $\beta_{x,y}(T) = t$. Moreover, $\beta''_{x,y}(T) > 0$ on $(0, w_{x,y})$ (strictly convex) and $\beta''_{x,y}(T) < 0$ on $(w_{x,y}, 1)$ (strictly concave), so $\beta'_{x,y}$ attains its strict global maximum on $[0, 1]$ at $w := w_{x,y}$.

- **Case 1 ($r = w$):** Then $P_t(w) = 0$, so $N_{x,y; t}(w) = w = r$ in $0$ steps (the central hub $t = \beta_{x,y}(w)$).
- **Case 2 ($r < w$):** By the Mean Value Theorem, $\beta_{x,y}(w) - t = \beta_{x,y}(w) - \beta_{x,y}(r) = \beta'_{x,y}(\xi)(w - r)$ for some $\xi \in (r, w)$. Because $0 < \beta'_{x,y}(\xi) < \beta'_{x,y}(w)$,
  $$0 < \frac{\beta_{x,y}(w) - t}{\beta'_{x,y}(w)} < w - r \implies r < N_{x,y; t}(w) < w.$$
  Now on $[r, w]$, $\beta_{x,y}$ is strictly increasing and strictly convex. For any $T \in (r, w)$, strict convexity gives $\beta_{x,y}(T) - \beta_{x,y}(r) < \beta'_{x,y}(T)(T - r)$, so $r < N_{x,y; t}(T) < T$. Thus $N_{x,y; t}^{\circ n}(w)$ is strictly decreasing and bounded below by $r$, forcing $N_{x,y; t}^{\circ n}(w) \downarrow r$.
- **Case 3 ($r > w$):** Identical by strict concavity on $[w, r]$ (or via the involution $(T, t) \mapsto (1 - T, 1 - t)$), forcing $N_{x,y; t}^{\circ n}(w) \uparrow r$. $\square$

### Strategic Meaning (Vindicating Blueprint Point 5)
Because $t_0 = A^x / C^z$ always sits in $(0, 1)$, naive Newton iteration on $t_0$ never leaves the monotone basin of the real root. To reach attracting cycles and Mandelbrot copies, one **must** apply a Möbius pre-transformation to $t_0$:
- **Real $S_3$ anharmonic lifts:** $t_1 = \frac{1}{t_0} = \frac{C^z}{A^x} \in (1, \infty)$ and $t_2 = \frac{-t_0}{1 - t_0} = -\frac{A^x}{B^y} \in (-\infty, 0)$ (plus their $1 - t$ mirrors), where $w_{x,y}$ can overshoot the poles at $0$ and $1$.
- **Complex Möbius lifts:** e.g., $M_\omega(t) = \frac{t + \omega}{\omega t + 1}$ ($\omega = e^{2\pi i / 3}$), mapping real parameters straight into $\mathbb{C} \setminus \mathbb{R}$ (proved mandatory for Odd–Odd exponents in Stage 02).

---

## 4. Exact Polynomial Discriminant & Ramification Cancellation `[PROVEN]`

### Theorem 4.1 (Exact Discriminant of $\beta_{x,y}(T) - t$) `[PROVEN]`
For all integers $x, y \ge 2$ with $d = x + y - 1$:

$$\operatorname{Disc}\bigl(\beta_{x,y}(T) - t\bigr) = \varepsilon(x,y)\, d^d \binom{d - 1}{y - 1}^{d - 1} t^{x - 1}(1 - t)^{y - 1}, \qquad \varepsilon(x,y) = (-1)^{\frac{d(d-1)}{2} + (x - 1) + (y - 1)(d - 1)}.$$

*Proof.* Write $P_t(T) = \beta_{x,y}(T) - t$ with leading coefficient $a_d = (-1)^{y-1}\binom{d-1}{y-1}$ and derivative $P'_t(T) = (d a_d) T^{x-1}(T - 1)^{y-1}$. Because $d(d - 1)$ is always even, $\operatorname{Res}(P_t, P'_t) = \operatorname{Res}(P'_t, P_t)$, and the root-product formula for the resultant evaluates at the roots $0$ (multiplicity $x - 1$) and $1$ (multiplicity $y - 1$) of $P'_t$:

$$\operatorname{Res}(P_t, P'_t) = (d a_d)^d \, P_t(0)^{x-1} P_t(1)^{y-1} = (d a_d)^d (-t)^{x-1}(1 - t)^{y-1}.$$

Substituting into $\operatorname{Disc}(P_t) = \frac{(-1)^{d(d-1)/2}}{a_d}\operatorname{Res}(P_t, P'_t)$ yields:

$$\operatorname{Disc}(P_t) = (-1)^{\frac{d(d-1)}{2} + (x-1)} d^d a_d^{d-1} t^{x-1}(1 - t)^{y-1} = \varepsilon(x,y)\, d^d \binom{d - 1}{y - 1}^{d - 1} t^{x - 1}(1 - t)^{y - 1}. \qquad \square$$

*(Exact sanity checks: for $(2,2)$, $d = 3$, $\varepsilon = (-1)^{3+1+2} = +1$ gives $+108\,t(1 - t)$, matching $\operatorname{Disc}(-2T^3 + 3T^2 - t)$. For $(2,3)$, $d = 4$, $\varepsilon = (-1)^{6+1+6} = -1$ gives $-6912\,t(1 - t)^2$, negative at $t = \frac{1}{2}$ where $P_{1/2}$ has $2$ real roots and $1$ complex conjugate pair.)*

Now clear denominators for a Beal triple $t_0 = A^x / C^z$ by setting $Q_{A,B,C}(T) := C^z \beta_{x,y}(T) - A^x \in \mathbb{Z}[T]$. Scaling a degree-$d$ polynomial by $C^z$ multiplies its discriminant by $(C^z)^{2d - 2}$. Since $(x - 1) + (y - 1) = d - 1$, half the denominator power cancels:

$$\operatorname{Disc}\bigl(Q_{A,B,C}\bigr) = \varepsilon(x,y)\, d^d \binom{d - 1}{y - 1}^{d - 1} A^{x(x - 1)} B^{y(y - 1)} C^{z(x + y - 2)}.$$

### Theorem 4.2 (Abhyankar Ramification Cancellation in $K_{A,B,C}$) `[PROVEN]`
Assume $\gcd(A, B, C) = 1$ and let $p > d = x + y - 1$ be any prime. Consider the number field $K_{A,B,C} = \mathbb{Q}[T]/(Q_{A,B,C}(T))$ with field discriminant $\Delta_K$:

1. **Primes $p \mid A$ cancel completely:** Write $\beta_{x,y}(T) = T^x R(T)$ with $R(0) = \binom{d}{x} \not\equiv 0 \pmod{p}$. Substituting $T = A U$ gives
   $$Q_{A,B,C}(AU) = A^x\bigl(C^z U^x R(AU) - 1\bigr).$$
   Define $f_A(U) := C^z U^x R(AU) - 1 \in \mathbb{Z}[U]$. Modulo $p$, $f_A(U) \equiv C^z \binom{d}{x} U^x - 1 \pmod{p}$, whose derivative $x C^z \binom{d}{x} U^{x-1}$ has no common root with $f_A$ because $p > d > x$ and $p \nmid C$. Hence $f_A(U)$ is separable mod $p$, so **$p \mid A$ is completely unramified in $K_{A,B,C}$**; the entire factor $A^{x(x-1)}$ in $\operatorname{Disc}(Q_{A,B,C})$ is absorbed into the index square $[\mathcal{O}_K : \mathbb{Z}[\theta]]^2$.
2. **Primes $p \mid B$ cancel completely:** By the exact symmetry $1 - \beta_{x,y}(T) = \beta_{y,x}(1 - T)$ and substitution $1 - T = B V$, **$p \mid B$ is completely unramified in $K_{A,B,C}$**; $B^{y(y-1)}$ cancels completely out of $\Delta_K$.
3. **Primes $p \mid C$ ($v_p(C) = m \ge 1$):** For $Q_{A,B,C}(T) = C^z \beta_{x,y}(T) - A^x$, the constant term $-A^x$ has $v_p = 0$, the leading term $C^z a_d T^d$ has $v_p = zm$ (since $p > d \implies p \nmid a_d$), and every intermediate term has $v_p \ge zm$. Its $p$-adic Newton polygon is therefore a single straight segment from $(0, 0)$ to $(d, zm)$ of slope $zm / d$. Thus every prime ideal above $p$ is tamely ramified with exact ramification index and discriminant valuation:
   $$e_p = \frac{d}{\gcd(d, zm)}, \qquad v_p(\Delta_K) = d - \gcd(d, zm).$$
   In particular, when $d \mid z$ (e.g., Dahmen–Siksek $(5, 3, 7)$ where $d = 7 = z$), **$p \mid C$ cancels completely as well**, leaving $K_{A,B,C}$ unramified outside $p \le d$! $\square$

> **`[AUDIT / TRIPWIRE]`:** When $d \nmid z$, the field discriminant $\Delta_K$ still retains factors up to $\operatorname{rad}(C)^{d-1}$. Hence Hermite–Minkowski finiteness on $K_{A,B,C}$ alone cannot close general $(x,y,z)$ without an $abc$-level bound on $\operatorname{rad}(C)$.

---

## 5. Exact $p$-adic / Berkovich Dynamics & The $x = 2$ vs. $x \ge 3$ Phase Transition `[PROVEN]`

Now apply the exact same $p$-adic rescalings ($T = AU$, $1 - T = BV$, $T = p^{-zm/d} W$) directly to the **Newton map $N_{x,y; t_0}(T)$** for any prime $p > d = x + y - 1$ with $\gcd(A, B, C) = 1$.

### Theorem 5.1 (Berkovich Reduction Stratification of $N_{x,y; t_0}$) `[PROVEN]`

1. **Good Primes ($p \nmid ABC$, $p > d$):**  
   The numerator $U_{t_0}(T) = T\beta'_{x,y}(T) - \beta_{x,y}(T) + t_0$ satisfies $U_{t_0}(0) = t_0 \in \mathbb{Z}_p^\times$ and $U_{t_0}(1) = -(1 - t_0) \in \mathbb{Z}_p^\times$, while $\beta'_{x,y}$ has leading unit $K_{x,y}$ and roots only at $0, 1$. Thus the numerator and denominator remain coprime modulo $p$, so **$N_{x,y; t_0}$ has good reduction at every prime $p > d$ not dividing $ABC$**.

2. **Inner Berkovich Vertex at $p \mid A$ ($v_p(A) = m \ge 1$, so $v_p(t_0) = xm$):**  
   Because $v_p(t_0) = xm$ is an **exact multiple of $x$** (a direct arithmetic fingerprint of $A^x$ being an $x$-th power), the $\mathbb{Q}_p$-rational affine conjugacy $T = A U$ cancels $A^x$ identically from numerator and denominator. Using $\beta_{x,y}(T) = \frac{K_{x,y}}{x} T^x (1 + O(T))$ and $\beta'_{x,y}(T) = K_{x,y} T^{x-1}(1 + O(T))$:
   $$\widetilde{N}_A(U) := \frac{1}{A} N_{x,y; t_0}(AU) = U - \frac{\frac{K_{x,y}}{x} A^x U^x(1 + O(AU)) - \frac{A^x}{C^z}}{K_{x,y} A^x U^{x-1}(1 + O(AU))} \equiv \frac{(x - 1) U^x + \alpha}{x U^{x-1}} \pmod{p^m},$$
   where $\alpha := \frac{x}{K_{x,y} C^z} \in \mathbb{Z}_p^\times$. That inner Type II Berkovich vertex reduction is **literally Newton's method for the pure power equation $U^x - \alpha = 0$**:
   $$g_x(U) := \frac{(x - 1) U^x + \alpha}{x U^{x-1}}, \qquad g'_x(U) = \frac{x - 1}{x}\left(1 - \frac{\alpha}{U^x}\right).$$
   By exact $T \mapsto 1 - T$ symmetry, the inner vertex at $p \mid B$ ($1 - T = BV$) reduces to $g_y(V)$.

3. **The Sharp $x = 2$ vs. $x \ge 3$ Dynamical Phase Transition (Clearing Wall 2):**
   - **When $x = 2$ (e.g., hyperbolic control $13^2 + 7^3 = 2^9$ at $p = 13$):** The inner vertex reduction $g_2(U) = \frac{U^2 + \alpha}{2U}$ is **explicitly Möbius-conjugate to the integrable squaring map $z \mapsto z^2$** via $M(U) = \frac{U - \sqrt{\alpha}}{U + \sqrt{\alpha}}$:
     $$M\bigl(g_2(U)\bigr) = \frac{\frac{U^2 + \alpha}{2U} - \sqrt{\alpha}}{\frac{U^2 + \alpha}{2U} + \sqrt{\alpha}} = \frac{(U - \sqrt{\alpha})^2}{(U + \sqrt{\alpha})^2} = \bigl(M(U)\bigr)^2.$$
     Here $U = 0$ is a simple (non-critical) pole, and its Julia set is a smooth circle/line—**zero fractal branching**.
   - **When $x \ge 3$ (Beal regime):** $U = 0$ is a **branched critical pole of multiplicity $x - 2 \ge 1$** mapping directly to the repelling fixed point $\infty$ (multiplier $\frac{x}{x-1}$). The inner vertex reduction $g_x$ is a **non-integrable fractal rational map** (with a true fractal Julia set partitioning the $x$ roots of $\alpha$).
   - **Wall-2 Separation:** Every hyperbolic exponent-2 control (such as $13^2 + 7^3 = 2^9$ or $7^2 + 2^5 = 3^4$) retains an **integrable $z^2$-conjugate inner Berkovich vertex** at primes dividing the squared base, whereas Beal ($x, y, z \ge 3$) forces **all three** bad-prime strata ($p \mid A$, $p \mid B$, $p \mid C$, reducing to $g_x$, $g_y$, $g_d$) to be strictly fractal!

4. **Outer Vertex & The $p$-adic Critical-Orbit Sphere Trap at $p \mid C$ ($v_p(C) = m$, $v_p(t_0) = -zm < 0$):**  
   At scale $|T|_p = p^{zm/d}$, $N_{x,y; t_0}$ reduces to $g_d(W)$ of degree $d = x + y - 1$. Now track the unique free critical seed $w_{x,y} = \frac{x-1}{d-1}$:
   - **Step 0:** Since $p > d$, $v_p(w_{x,y}) = 0$, $v_p(1 - w_{x,y}) = 0$, and $v_p(\beta'_{x,y}(w_{x,y})) = 0$.
   - **Step 1:** $T_1 = N_{x,y; t_0}(w_{x,y}) = w_{x,y} - \frac{\beta_{x,y}(w_{x,y}) - t_0}{\beta'_{x,y}(w_{x,y})}$, so $v_p(T_1) = v_p(t_0) = -zm < 0$.
   - **Exact Laurent expansion for any $T$ with $v_p(T) = -zm < 0$:** Factoring $d a_d T^{d-1}$ out of $\beta'_{x,y}(T)$ gives
     $$N_{x,y; t_0}(T) = \frac{d - 1}{d} T - \frac{a_{d-1}}{d^2 a_d} + O(p^{zm}), \qquad N'_{x,y; t_0}(T) = \frac{d - 1}{d} + O(p^{2zm}),$$
     because $v_p\left(\frac{t_0}{d a_d T^{d-1}}\right) = (d - 2)zm \ge zm > 0$ (as $d \ge 3$).
   - **Induction:** Because $p > d$, $\frac{d-1}{d} \in \mathbb{Z}_p^\times$ and $\frac{a_{d-1}}{d^2 a_d} \in \mathbb{Z}_p$. By the ultrametric triangle inequality, for **every $n \ge 1$**:
     $$v_p\bigl(N_{x,y; t_0}^{\circ n}(w_{x,y})\bigr) = -zm = v_p(t_0) < 0, \qquad \bigl|N'_{x,y; t_0}(T_n)\bigr|_p = \left|\frac{d - 1}{d}\right|_p = 1.$$
   The critical orbit is permanently locked on the $p$-adic isometry sphere $|T|_p = |t_0|_p$, strictly outside the root sphere $|T|_p = |t_0|_p^{1/d}$! $\square$

### Corollary 5.2 ($S_d$-Integrality of ALL Mandelbrot Centers) `[PROVEN]`
Every Mandelbrot center $t \in \overline{\mathbb{Q}}$ (every root of $N_{x,y; t}^{\circ k}(w_{x,y}) = w_{x,y}$ for any period $k \ge 1$) satisfies $v_{\mathfrak{p}}(t) \ge 0$ for every prime $\mathfrak{p}$ not dividing $d!$. In particular, **no Beal $S_3$-coordinate** ($A^x/C^z$, $C^z/A^x$, $-A^x/B^y$) whose denominator has any prime factor $p > d$ can ever be a superattracting Mandelbrot center.

*Proof.* If $v_{\mathfrak{p}}(t) < 0$ for some $\mathfrak{p} \nmid d!$, Theorem 5.1(4) forces $v_{\mathfrak{p}}(N_{x,y; t}^{\circ k}(w_{x,y})) = v_{\mathfrak{p}}(t) < 0 \ne 0 = v_{\mathfrak{p}}(w_{x,y})$ for all $k \ge 1$, contradicting periodicity of $w_{x,y}$. $\square$

---

## 6. Honest Stage 01 Audit & Handoff to Stage 02 `[AUDIT / TRIPWIRE]`

- **What Stage 01 genuinely proved:**
  1. Exact integer Belyi formula $\beta_{x,y}(T) \in \mathbb{Z}[T]$ and exact discriminant $\operatorname{Disc}(Q_{A,B,C})$.
  2. **The Gift:** Exact 1D unicriticality $w_{x,y} = \frac{x-1}{d-1}$ for all degrees (plus the general $m$-Anchor Rule for replication).
  3. **The $(0, 1)$ Monotonicity Trap:** Proving a prior Möbius transformation is mathematically mandatory to reach Mandelbrot copies.
  4. **Abhyankar cancellation** at $p \mid A, B$ and tame ramification $e_p = d / \gcd(d, zm)$ at $p \mid C$.
  5. **The $x = 2$ vs. $x \ge 3$ Berkovich phase transition** ($g_2 \cong z^2$ integrable vs. $g_x$ branched fractal).
  6. **$S_d$-integrality of all Mandelbrot centers** via the $p$-adic sphere trap.
- **What remains open (Stage 02 handoff):**
  Corollary 5.2 rules out hitting a *superattracting center* ($\lambda = 0$), **not** landing in the *interior* of a Mandelbrot bulb over $\mathbb{C}$ ($0 < |\lambda|_\infty < 1$), because complex convergence and $p$-adic sphere trapping can coexist. Stage 02 maps the actual complex/real parameter plane of $N_{x,y; t}$, proves the **Real-Axis Parity Dichotomy**, and tests all Look-Alike Controls under $S_3$ and complex $C_3$ Möbius lifts.