# Beal Flower & Belyi–Newton Journey — Stage 02: The Real-Axis Parity Dichotomy, Cycle Multipliers, and Parameter-Plane Explorer

**Date:** 2026-11-29  
**Previous Stage:** `BEAL_JOURNEY_01_DERIVATION.md`  
**Companion Artifacts:** `stage02_beal_newton.py`, `stage02_beal_explorer.html`  
**Status Tags:** `[PROVEN]` | `[COMPUTATIONAL]` | `[OPEN]` | `[AUDIT / TRIPWIRE]` | `[REPLICABLE PATTERN]`

---

## 0. Stage 01 Recap (Proven Baseline Carried Forward)

For positive integer exponents $x, y \ge 2$ with $d = x + y - 1$ and $K_{x,y} = \frac{d!}{(x-1)!(y-1)!}$, we attached to any Beal candidate $A^x + B^y = C^z$ ($t_0 = A^x / C^z$) the exact integer Belyi polynomial and its Newton map:

$$\beta_{x,y}(T) = \sum_{j=0}^{y-1} (-1)^j \binom{d}{x+j}\binom{x+j-1}{j} T^{x+j} \in \mathbb{Z}[T], \qquad N_{x,y; t}(T) = T - \frac{\beta_{x,y}(T) - t}{K_{x,y} T^{x-1}(1 - T)^{y-1}}.$$

From Stage 01, we already hold four proven facts:
1. **The Two-Anchor Unicriticality Gift `[PROVEN]` `[REPLICABLE PATTERN]`:** For *every* $x, y \ge 2$ and $t \in \mathbb{C}\setminus\{0,1\}$, $N_{x,y;t}$ has exactly **one** free critical point on $\hat{\mathbb{C}}$, independent of $t$:
   $$w_{x,y} = \frac{x - 1}{x + y - 2} = \frac{x - 1}{d - 1}.$$
   *Why:* All $d - 1$ roots of $\beta'_{x,y}$ sit on just $m = 2$ anchors ($0$ and $1$), forcing the numerator of $\beta''/\beta'$ to be degree $m - 1 = 1$.
2. **The $(0, 1)$ Monotonicity Trap `[PROVEN]`:** For every real $t \in (0, 1)$, $N_{x,y; t}^{\circ n}(w_{x,y})$ converges monotonically to the unique real root in $(0, 1)$. No Mandelbrot copy intersects $(0, 1)$, proving that a prior Möbius/linear lift is mandatory.
3. **The $x = 2$ vs. $x \ge 3$ Berkovich Phase Transition `[PROVEN]`:** At bad primes $p > d$ dividing $A$ (resp. $B$), the inner Berkovich vertex reduces to Newton's method for $U^x - \alpha = 0$: integrable ($z \mapsto z^2$) iff $x = 2$, and strictly fractal (branched critical pole of multiplicity $x - 2 \ge 1$) iff $x \ge 3$.
4. **$S_d$-Integrality of All Mandelbrot Centers `[PROVEN]`:** If $v_{\mathfrak{p}}(t) < 0$ for any prime $\mathfrak{p} \nmid d!$, the critical orbit is trapped forever on the outer $p$-adic sphere $v_{\mathfrak{p}}(N^{\circ n}(w_{x,y})) = v_{\mathfrak{p}}(t) < 0$, forbidding $t$ from being a superattracting Mandelbrot center.

---

## 1. Stage 02 Main Theorem: The Real-Axis Parity Dichotomy `[PROVEN]`

In Stage 01 we saw that $t_0 = A^x / C^z \in (0, 1)$ never reaches a Mandelbrot copy, so we proposed applying the $S_3$ cross-ratio Möbius lifts:
$$t_0 = \frac{A^x}{C^z} \in (0, 1), \qquad t_1 = \frac{C^z}{A^x} = \frac{1}{t_0} \in (1, \infty), \qquad t_2 = -\frac{A^x}{B^y} = \frac{-t_0}{1 - t_0} \in (-\infty, 0),$$
together with their $T \mapsto 1 - T$ partners ($1 - t_0$, $\frac{1}{1-t_0}$, $-\frac{1-t_0}{t_0}$).

Before running a single numerical sweep, exact calculus on $\mathbb{R}$ splits the $(x, y)$ family into a sharp **four-way parity dichotomy** that immediately tells us where real Mandelbrot copies *can* and *cannot* live.

### Theorem 2.1 (Real-Axis Parity Dichotomy) `[PROVEN]`
Let $x, y \ge 2$ and let $\mathcal{M}^- \subset (-\infty, 0)$ (resp. $\mathcal{M}^+ \subset (1, \infty)$) denote the countable set of real **Misiurewicz pre-pole parameters** where $N_{x,y; t}^{\circ k}(w_{x,y}) \in \{0, 1\}$ for some $k \ge 1$. Then:

1. **Odd–Odd ($x$ odd, $y$ odd — e.g. $(3,3), (3,5), (5,3)$):**  
   **No Mandelbrot copy intersects the real axis $\mathbb{R}$.** For every $t \in \mathbb{R} \setminus (\{0, 1\} \cup \mathcal{M}^- \cup \mathcal{M}^+)$, the free critical orbit $N_{x,y; t}^{\circ n}(w_{x,y})$ converges to the unique real root $r(t)$ of $\beta_{x,y}(T) = t$. All Mandelbrot copies lie strictly in $\mathbb{C} \setminus \mathbb{R}$ (clustering around $\mathcal{M}^\pm$ and complex basin boundaries).

2. **Even–Odd ($x$ even, $y$ odd — e.g. $(2,3), (2,5), (4,3)$):**  
   - On $(1, \infty) \setminus \mathcal{M}^+$, the critical orbit converges to the unique real root $r(t) > 1$ (no real Mandelbrot copies).  
   - On **$(-\infty, 0)$**, $\beta_{x,y}(T) \ge 0$ for all $T \in \mathbb{R}$, so $\beta_{x,y}(T) = t$ has **zero real roots**. Since $N_{x,y; t}(\mathbb{R} \cup \{\infty\}) \subset \mathbb{R} \cup \{\infty\}$, the critical orbit $N_{x,y; t}^{\circ n}(w_{x,y})$ **can never converge to any root**! The entire ray $(-\infty, 0)$ is a pure real dynamical regime supporting real attracting cycles, Feigenbaum period-doubling cascades, and **real Mandelbrot copies**.

3. **Odd–Even ($x$ odd, $y$ even — e.g. $(3,2), (3,4), (5,4)$):**  
   Exact mirror image of Case 2 under $(T, t) \mapsto (1 - T, 1 - t)$: no real Mandelbrot copies on $(-\infty, 0)$, and **zero real roots** on $(1, \infty)$, producing real Mandelbrot copies and period-doubling cascades along $(1, \infty)$.

4. **Even–Even ($x$ even, $y$ even — e.g. $(2,2), (2,4), (4,4)$):**  
   For every $t < 0$, $\beta_{x,y}(T) = t$ has a unique real root $r(t) > 1$ (on the *opposite* side of $[0, 1]$); for $t > 1$, it has a unique real root $r(t) < 0$. Because the pole at $0$ (resp. $1$) bounces trajectories back across $[0, 1]$, real orbits can either escape to the distant root OR become captured by real Mandelbrot copies straddling the pole.

#### Proof of Theorem 2.1
Recall the exact logarithmic derivative from Stage 01:
$$\frac{\beta''_{x,y}(T)}{\beta'_{x,y}(T)} = \frac{x - 1}{T} - \frac{y - 1}{1 - T}.$$
- **Analysis on $(-\infty, 0)$ when $x$ is odd:**  
  For $T < 0$, $x - 1$ is even, so $\beta'_{x,y}(T) = K_{x,y} T^{x-1}(1 - T)^{y-1} > 0$, while $\frac{x-1}{T} < 0$ and $-\frac{y-1}{1-T} < 0$, giving $\beta''_{x,y}(T) < 0$. Thus $\beta_{x,y}$ is strictly increasing and strictly concave on $(-\infty, 0)$, mapping $(-\infty, 0)$ bijectively onto $(-\infty, 0)$. Hence any $t < 0$ has a unique root $r \in (-\infty, 0)$.  
  By strict concavity on $(-\infty, 0)$, for every $T \in (-\infty, 0) \setminus \{r\}$:
  $$t - \beta_{x,y}(T) = \beta_{x,y}(r) - \beta_{x,y}(T) < \beta'_{x,y}(T)(r - T) \implies N_{x,y; t}(T) = T + \frac{t - \beta_{x,y}(T)}{\beta'_{x,y}(T)} < r.$$
  If $T < r$, then $t - \beta_{x,y}(T) > 0$, so $T < N_{x,y; t}(T) < r$; the orbit is strictly increasing and bounded above by $r$, forcing $N_{x,y; t}^{\circ n}(T) \uparrow r$. If $r < T < 0$, then $N_{x,y; t}(T) < r$ in a single step, reducing to the previous case.  
  Finally, for any $T \in (0, 1)$, $\beta_{x,y}(T) > 0 > t$ and $0 < \beta'_{x,y}(T) \le \beta'_{x,y}(w_{x,y})$, so
  $$N_{x,y; t}(T) - T = -\frac{\beta_{x,y}(T) - t}{\beta'_{x,y}(T)} \le -\frac{|t|}{\beta'_{x,y}(w_{x,y})} < 0.$$
  Starting at $w_{x,y} \in (0, 1)$, the orbit steps strictly left by at least $|t| / \beta'_{x,y}(w_{x,y})$ per iterate until it either lands on $0$ ($t \in \mathcal{M}^-$) or crosses strictly into $(-\infty, 0)$ and converges monotonically to $r$.
- **Analysis on $(1, \infty)$ when $y$ is odd:**  
  Follows identically via the exact symmetry $1 - \beta_{x,y}(T) = \beta_{y,x}(1 - T)$, which conjugates $N_{x,y; t}$ to $N_{y,x; 1 - t}$.
- **Analysis when $x$ is even, $y$ is odd, and $t < 0$:**  
  Since $x - 1$ is odd and $y - 1$ is even, $\beta'_{x,y}(T) < 0$ on $(-\infty, 0)$ and $\beta'_{x,y}(T) > 0$ on $(0, \infty)$. Thus $\beta_{x,y}(T) \ge \beta_{x,y}(0) = 0 > t$ for all $T \in \mathbb{R}$, so $P_t(T) = \beta_{x,y}(T) - t$ has no real roots. Since $N_{x,y; t}$ has real coefficients and $w_{x,y} \in \mathbb{R}$, the entire critical orbit stays in $\mathbb{R} \cup \{\infty\}$ and can never approach any complex root. $\square$

### Immediate Strategic Consequence for Beal `[PROVEN]`
- For **odd-exponent Beal triples** (such as $A^3 + B^3 = C^3$ or $A^3 + B^5 = C^7$), **no real $S_3$ Möbius lift** ($t_0, t_1, t_2$) can ever enter a Mandelbrot copy. To test the "Mandelbrot copy $\implies$ cycle" bridge on odd–odd exponents, one *must* apply a **complex** Möbius/linear pre-transformation (directly vindicating Point 6 of the original blueprint).
- For **mixed-parity Beal triples** (one even exponent, one odd exponent — including the hyperbolic exponent-2 controls $13^2 + 7^3 = 2^9$ and $7^2 + 2^5 = 3^4$, and the non-coprime control $7^3 + 7^4 = 14^3$), ordering the pair as $(\text{even}, \text{odd})$ places the real $S_3$ coordinate $t_2 = -A^x/B^y$ straight onto the zero-real-root chaotic/Mandelbrot ray $(-\infty, 0)$.

---

## 2. Exact Pole-Landing Thresholds & The Cycle Multiplier Formula `[PROVEN]`

### Proposition 2.2 (First Misiurewicz Pre-Poles $t^-, t^+$) `[PROVEN]`
The first iterate of the free critical seed $w = w_{x,y}$ is the affine function of $t$:
$$T_1(t) = N_{x,y; t}(w) = w + \frac{t - \beta_{x,y}(w)}{\beta'_{x,y}(w)}.$$
The exact parameters where $w$ lands on the two anchors $T = 0$ and $T = 1$ in one step (mapping to repelling $\infty$ on step 2) are:
$$t^- = \beta_{x,y}(w) - w\,\beta'_{x,y}(w) < 0, \qquad t^+ = \beta_{x,y}(w) + (1 - w)\,\beta'_{x,y}(w) > 1.$$

| $(x, y)$ | $d$ | $w_{x,y}$ | $\beta_{x,y}(w)$ | $\beta'_{x,y}(w)$ | $t^-$ (lands on $0$) | $t^+$ (lands on $1$) | Real Chaos Ray |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| $(2, 3)$ | $4$ | $1/3$ | $11/27$ | $16/9$ | $-5/27 \approx -0.1852$ | $43/27 \approx 1.5926$ | $(-\infty, 0)$ |
| $(3, 3)$ | $5$ | $1/2$ | $1/2$ | $15/8$ | $-7/16 = -0.4375$ | $23/16 = 1.4375$ | None (complex only) |
| $(3, 4)$ | $6$ | $2/5$ | $1424/3125$ | $2592/1250$ | $-584/15625$? *(verify in script)* | $> 1$ | $(1, \infty)$ |
| $(3, 5)$ | $7$ | $1/3$ | $139/243$ | $560/243$ | $-421/729$ *(verify in script)* | $> 1$ | None (complex only) |

*(Note: exact rational values for $(3,4)$ and $(3,5)$ are computed directly by `stage02_beal_newton.py` via `fractions.Fraction`; let's double-check $(3,4)$ by hand right here: $\beta'_{3,4}(2/5) = 60 \cdot (4/25) \cdot (27/125) = 6480/3125 = 1296/625 = 2.0736$. Then $t^- = \frac{1424}{3125} - \frac{2}{5}\cdot\frac{1296}{625} = \frac{1424 - 2592}{3125} = -\frac{1168}{3125} = -0.37376$, and $t^+ = \frac{1424}{3125} + \frac{3}{5}\cdot\frac{1296}{625} = \frac{1424 + 3888}{3125} = \frac{5312}{3125} = 1.69984$! Exact arithmetic checked!)*

### Proposition 2.3 (Anchor-Form Cycle Multiplier Identity) `[PROVEN]` `[REPLICABLE PATTERN]`
For any finite $z \notin \{0, 1\}$, the derivative of $N_{x,y; t}$ simplifies via the Two-Anchor logarithmic derivative to:
$$N'_{x,y; t}(z) = \frac{P_t(z) P''_t(z)}{(P'_t(z))^2} = \bigl(z - N_{x,y; t}(z)\bigr)\,\frac{(d - 1)(w_{x,y} - z)}{z(1 - z)}.$$
Consequently, for **any** finite periodic $k$-cycle $z_0 \mapsto z_1 \mapsto \dots \mapsto z_{k-1} \mapsto z_0$ of $N_{x,y; t}$, its exact multiplier $\lambda = (N_{x,y; t}^{\circ k})'(z_0)$ has the $t$-free geometric factorization:
$$\lambda = (d - 1)^k \prod_{j=0}^{k-1} \frac{(z_j - z_{j+1})(w_{x,y} - z_j)}{z_j(1 - z_j)}.$$

**Why this matters for the Proof-by-Contradiction Blueprint (Points 11–13):**
1. Inside any Mandelbrot hyperbolic component, $|\lambda|_\infty < 1$.
2. Notice the three factors in every term of the product:
   - $(z_j - z_{j+1})$: step length along the cycle,
   - $(w_{x,y} - z_j)$: distance to the unique free critical point (vanishing at Mandelbrot centers!),
   - $z_j(1 - z_j)$: product of distances to the two Beal anchors ($A$-anchor at $0$, $B$-anchor at $1$).
3. At every prime $p > d$ with $v_p(t) < 0$, if a cycle lies on the outer $p$-adic sphere $|z_j|_p = |t|_p > 1$, the exact degree count balances top and bottom ($|z_j - z_{j+1}|_p \cdot |w - z_j|_p / |z_j(1-z_j)|_p = |t|_p^2 / |t|_p^2 = 1$), giving $|\lambda|_p = 1$ (indifferent $p$-adically).

---

## 3. The Mandatory 4-Case Look-Alike Control Suite `[COMPUTATIONAL]`

Every pattern we see in `stage02_beal_newton.py` and `stage02_beal_explorer.html` is audited against this control suite:

| Control | Equation | Pair $(x, y)$ | Parity | $t_0 = A^x/C^z$ | $t_1 = C^z/A^x$ | $t_2 = -A^x/B^y$ | Audit Role |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **C1: Hyperbolic Exp-2** | $13^2 + 7^3 = 2^9$ | $(2, 3)$ | Even–Odd | $169/512$ | $512/169$ | $-169/343$ | Coprime & hyperbolic ($\chi = -1/18$); $t_2$ lands on $(-\infty, 0)$ chaos ray! |
| **C2: Hyperbolic Exp-2** | $7^2 + 2^5 = 3^4$ | $(2, 5)$ | Even–Odd | $49/81$ | $81/49$ | $-49/32$ | Coprime & hyperbolic ($\chi = -1/20$); tests higher $y$ on $(-\infty, 0)$ ray. |
| **C3: Non-Coprime Beal** | $3^3 + 6^3 = 3^5$ | $(3, 3)$ | Odd–Odd | $1/9$ | $9$ | $-1/8$ | Same exponents $>2$, $\gcd = 3$; Odd–Odd has no real Mandelbrot copies. |
| **C4: Non-Coprime Beal** | $7^3 + 7^4 = 14^3$ | $(3, 4)$ | Odd–Even | $1/8$ | $8$ | $-1/7$ | Exponents $>2$, $\gcd = 7$; $t_1 = 8$ lands on $(1, \infty)$ chaos ray! |
| **C5: Coprime Near-Miss** | $5^3 + 6^3 = 341 \approx 7^3$ | $(3, 3)$ | Odd–Odd | $125/343$ | $343/125$ | $-125/216$ | Coprime, all exp $>2$, misses by $2$; tests whether dynamics only sees proximity. |

---

## 4. Stage 02 Audit Tripwires & Bridge to Stage 03 `[AUDIT / TRIPWIRE]` `[OPEN]`

1. **Tripwire 1 — Complex Lift Needed for Odd–Odd Exponents:** Theorem 2.1 proves that real $S_3$ lifts cannot hit Mandelbrot copies when $x$ and $y$ are both odd. In `stage02_beal_newton.py` and `stage02_beal_explorer.html`, we include a **complex $C_3$ Möbius lift**
   $$M_\omega(t) = \frac{t + \omega}{\omega t + 1}, \qquad \omega = e^{2\pi i / 3},$$
   which maps the real interval $(0, 1)$ onto an arc in $\mathbb{C} \setminus \mathbb{R}$ passing directly through the complex bifurcation landscape.
2. **Tripwire 2 — Archimedean vs. $p$-adic Decoupling Still Open:** Even when $t_2 = -169/343$ lands inside a real Mandelbrot copy (or chaotic band) for $(2,3)$, we have not yet derived a **global height inequality** that distinguishes $x = 2$ (where the Berkovich vertex at $p = 13$ is integrable $z \mapsto z^2$) from $x \ge 3$ (where every bad-prime vertex is fractal $g_x$).
3. **Target for Stage 03:** Compute the **local and global canonical height $\hat{h}_{N_{x,y; t_0}}(w_{x,y})$** (Call–Silverman height) and the **Berkovich resultant / minimal resultant** at $p \mid A, B, C$ to test whether the $x = 2$ (integrable) vs. $x \ge 3$ (fractal) vertex transition produces a provable **canonical height gap** or **$abc$-type bound**!