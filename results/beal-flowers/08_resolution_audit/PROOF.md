# Beal's conjecture: a paper proof that follows OpenAI's Lean proof

Fang & Fox Lemma Office · Beal Stage 08 · 2026-12-17

**Credit.** The proof belongs to OpenAI. It was released on December 14, 2026 as the Lean development `OAI.NumberTheory.Beal` in the [openai/math](https://github.com/openai/math) repository (commit `d8a83e95`, Lean v4.34.1, Mathlib `d13f23b7`), with the paper *Beal's conjecture and primes of order three* and three companion preprints. Andrew Sutherland reports independent kernel checks of that Lean proof on his [MIT page](https://math.mit.edu/~drew/beal/). This document is an exposition written by the Office. It is **not a new or independent proof**. It retells, in ordinary mathematical prose, what the Lean files prove and in what order, so that a person can read the argument without reading 176,000 lines of Lean.

**How to read the labels.** Every statement carries its Lean name and file:line. Each proof ends with a *Trace* line:

- **[follows Lean, read]** means we read the Lean proof body and the prose follows it.
- **[statement only]** means we read the statement, or only its top layer. The proof behind it is OpenAI's, Mathlib's, or a kernel computation we did not replay.

Results taken from Mathlib are named as Mathlib names them (for example `fermatLastTheoremThree`, `fermatLastTheoremFour`, `NumberField.prod_abs_eq_one`). Classical results that the Lean files re-prove for themselves (Euler's cube descent, Bruin's quartic cases, Edwards's icosahedral case) appear in Lean comments only. Each one has its own Lean proof, which is the one followed here.

**What the Office checked.** We did not build the Lean. We read it, scanned its 924-file import closure for anything that could bypass the kernel (none found, see [LEAN_MAP.md](leanmap/LEAN_MAP.md)), audited the statement against Formal Conjectures (identical, see [STATEMENT_AUDIT.md](statement/STATEMENT_AUDIT.md)), replayed the paper's finite searches with our own code (all match, see [FINITE_REPLAY.md](finite/FINITE_REPLAY.md)), and rechecked 51 numerical constants of Part II exactly (`paperproof/scripts/checks.py`). A human review of the paper and of the deep spectral core is still missing. See [README.md](README.md) for what this does and does not establish.

**Map of the argument.**

1. **Part I** reduces Beal to sorted signatures of reduced exponents (i, j, k) and settles the small signatures: (3,3,3) by Mathlib's FLT for cubes, (3,3,4) and (3,4,4) by descent in the Eisenstein integers, and (3,3,p), (3,4,5), (3,4,p) by finite descents with explicit height ceilings (2^177, 2^270, 2^240).
2. **Part II** takes the global height property `Global` as input and derives the effective bounds `rationalBounds` (three coprime 4-full numbers with a + b = c are all below 2^74), the degree-six and degree-twelve bounds, and `Pair.exclude`, which closes every signature with i ≥ 4 or j ≥ 5.
3. **Part III** proves `Global` from the spectral height inequality `Spectral.inequality` through the cyclic bridge `Cyclic.global_of_spectral` and `localBridge`.

The three parts were written separately and keep their own numbering.

---

# Beal's conjecture after the OpenAI Lean proof — Part I: reduction and small signatures

*Fang & Fox Lemma Office, Beal Stage 08. This is an exposition of a proof that someone else wrote and checked. It is not a new proof.*

**Scope.** This part follows the Lean development in `lean/OAI/NumberTheory/Beal/` (all paths below are relative to that folder). It covers three things:

- how Beal's conjecture reduces to sorted signatures of reduced exponents;
- the four hypotheses of the signature split;
- the cases settled by algebraic descent ((3,3,3), (3,3,4), (3,4,4)) and by finite descent ((3,3,p), (3,4,5), (3,4,p)).

The height inequalities are treated here as black boxes, and Parts II and III cover them. These are `Global`, `rationalBounds`, `degreeSix_of_global` and `degreeTwelve_of_global`. Every result below carries its Lean name and file:line. Each proof ends with a *Trace* line that ends in one of two tags:

- [follows Lean, read]: I read the Lean proof body and the prose follows it;
- [statement only]: I read only the statement, or only the top layer of the proof.

Nothing was built or run.

**Notation.**

- $\mathbb Z[\omega]$ is the ring of Eisenstein integers. In Lean it is `Eisenstein := QuadraticAlgebra ℤ (-1) (-1)` (`Eisenstein/Basic.lean:22`), with $\omega^2+\omega+1=0$.
- $\bar z$ is the conjugate, $N(z)=z\bar z$ the norm, and $\operatorname{tr}(z)=2\,\mathrm{re}\,z-\mathrm{im}\,z = z+\bar z$ the trace (in the basis $1,\omega$).
- $\sqrt{-3}:=1+2\omega$ (`sqrtm3`).
- The Lean file proves that $\mathbb Z[\omega]$ is Euclidean. It also proves that its units are $\pm1,\pm\omega,\pm\omega^2$ (`unit_cases`, `Basic.lean:94`).

---

## 1. Definitions

**Definition 1.1 (primitive sum)** [`PrimitiveSum`, PrimitiveSum.lean:16]. For $a,b,c\in\mathbb N$, $\mathrm{PS}(a,b,c)$ means:

- $a,b,c>0$;
- $a,b,c$ are pairwise coprime;
- one of them is the sum of the other two: $a=b+c$, $b=a+c$ or $c=a+b$.

**Definition 1.2 (k-full)** [`Full`, PrimitiveSum.lean:25]. $\mathrm{Full}(k,n)$ means that $v_p(n)\ge k$ for every prime $p\mid n$. If $a>0$ then $\mathrm{Full}(k,a^k)$ holds (`Full.pow`, line 35). Also, $\mathrm{Full}(k,n)$ implies $\mathrm{Full}(m,n)$ for $m\le k$ (`Full.mono`, line 32).

**Definition 1.3 (exclusion)** [`Exclude`, ReducedPowers.lean:10]. $\mathrm{Excl}(i,j,k)$ means: for all $a,b,c\in\mathbb N$, $\neg\,\mathrm{PS}(a^i,b^j,c^k)$. Because Definition 1.1 allows any one term to be the sum of the other two, this excludes all sign patterns $\pm a^i\pm b^j=\pm c^k$ at once.

**Definition 1.4 (reduced exponent)** [`ReducedExponent`, ReducedPowers.lean:14]. $\mathrm{Red}(i)$ means $3\le i$ and ($i$ is prime or $i=4$). Equivalently, $i$ is 4 or an odd prime.

**Black-box inputs.** These are produced in Parts II and III. Here only their statements are used.

- `Global Shape.Local` (`Cyclic/Global.lean:38`). This is an effective upper bound on a prime-weighted sum for algebraic numbers $a_i,b_i$ whose ratios lie in an inverse-stable set avoiding $0,\pm1$. The main theorem gets it from `global_of_spectral Spectral.inequality localBridge` (Main.lean:36).
- `RationalBounds` (`Cyclic/RationalBounds.lean:14`), produced by `rationalBounds` (`Cyclic/Rational.lean:179`). It has three fields:
  - `c4_lt`: three 4-full numbers in a primitive sum have maximum $<2^{74}$;
  - `c6`: a logarithmic inequality for (3,5,6)-full triples;
  - `c3_lt`: if $\mathrm{PS}(T,U,V)$ with $T$ 7-full, $U,V$ 3-full and $\max(U,V)\le 2T$, then $\max<2^{112}$.
- `DegreeSix` (`Cyclic/DegreeSix.lean:25`), produced by `degreeSix_of_global` (`Cyclic/DegreeSixBound.lean:316`). Suppose $\mathrm{PS}(A,J,C)$ with $A$ $a$-full, $J$ $b$-full and $C$ 3-full. Then
  $$\iota\log A+\lambda\log J\le\max(\tfrac13\log\max(A,J,C),\,10)+2.333.$$
  The weights depend on the exponent:

  | Exponent | Short weight $\iota$ | Long weight $\lambda$ |
  |---|---|---|
  | 4 | 0.22362 | 0.08986 |
  | 5 | 0.25609 | 0.11453 |
  | 7 | 0.28297 | 0.13496 |
  | 11 | 0.29906 | 0.14718 |

- `DegreeTwelve` (`Cyclic/DegreeTwelve.lean:14`), produced by `degreeTwelve_of_global` (`Cyclic/DegreeTwelveEstimate.lean:45`). It applies when $\mathrm{PS}(T,N,Q)$ with $T$ 3-full and $N,Q$ 4-full, and has three fields:
  - `bound`: if $\log\max\ge 60$ then $0.2001\log T\le 4.39+\tfrac13\log(\sqrt N+\sqrt Q)$;
  - `lt`: if $\max(N,Q)\le 2T$ then $\max<2^{206}$;
  - `sharp`: if $256N\le Q$ then $\max<2^{191}$.

---

## 2. Reduction to sorted reduced signatures

**Lemma 2.1 (shrinking an exponent)** [`shrink`, Signatures.lean:6]. *Let $x\ge 3$ and $a\in\mathbb N$. Then there are $i,b$ with $\mathrm{Red}(i)$ and $a^x=b^i$.*

*Proof.* By Mathlib's `Nat.four_dvd_or_exists_odd_prime_and_dvd_of_two_lt`, either $4\mid x$ or some odd prime $p$ divides $x$. In the first case take $i=4$. In the second take $i=p$, and note that $p\ge3$. Write $x=iq$ and put $b=a^q$. Then $a^x=(a^q)^i$. $\square$

*Trace:* `shrink`, `Nat.four_dvd_or_exists_odd_prime_and_dvd_of_two_lt` (Mathlib). [follows Lean, read]

**Lemma 2.2 (permutations)** [`PrimitiveSum.bac`, `acb`, `bca`, `cab`, `cba`, PrimitiveSum.lean:43–51]. *$\mathrm{PS}(a,b,c)$ is invariant under every permutation of $(a,b,c)$.*

*Proof.* Definition 1.1 is symmetric. Coprimality is symmetric, and the three-way disjunction is permuted. In Lean, `bac` and `acb` are checked directly (with `omega` for the disjunction), and the other three are compositions of these two. $\square$

*Trace:* `bac`, `acb`, `bca`, `cab`, `cba`. [follows Lean, read]

**Theorem 2.3 (sorted reduced exclusions suffice)** [`conjecture_of_sorted_exclusions`, Signatures.lean:17]. *Suppose $\mathrm{Excl}(i,j,k)$ holds for all $i\le j\le k$ with $\mathrm{Red}(i),\mathrm{Red}(j),\mathrm{Red}(k)$. Let $a,b,c>0$ and $x,y,z\ge3$ satisfy $a^x+b^y=c^z$. Then some prime divides $a$, $b$ and $c$.*

*Proof.* Suppose no prime divides all three.

*Step 1: the powers are pairwise coprime.* Let $p$ be a prime dividing both $a^x$ and $b^y$. Then $p\mid a^x+b^y=c^z$, so $p$ divides $a$, $b$ and $c$, which is a contradiction. So $\gcd(a^x,b^y)=1$. From this, $\gcd(b^y,c^z)=\gcd(b^y,a^x+b^y)=1$, and likewise $\gcd(a^x,c^z)=1$ (Mathlib `Nat.coprime_add_self_right`). Therefore $\mathrm{PS}(a^x,b^y,c^z)$ holds, with $c^z=a^x+b^y$.

*Step 2: reduce the exponents.* Lemma 2.1 rewrites the three powers as $a'^i$, $b'^j$, $c'^k$ with reduced $i,j,k$.

*Step 3: sort.* Compare $i,j,k$ with `le_total` in each of the six orders. In each order, apply the hypothesis to the sorted triple, after first permuting by Lemma 2.2. This contradicts Step 1. $\square$

*Trace:* `conjecture_of_sorted_exclusions`, `shrink`, `PrimitiveSum.{acb,cab,bac,bca,cba}`, `Nat.coprime_of_dvd`, `Nat.coprime_add_self_right`. [follows Lean, read]

---

## 3. The signature split

**Theorem 3.1 (signature split)** [`conjecture_of_signature_families`, Signatures.lean:56]. *Assume the following four statements:*

- **(H1)** $\mathrm{Excl}(i,j,k)$ for all reduced $i\le j\le k$ with $i\ge4$ or $j\ge5$.
- **(H2)** $\mathrm{Excl}(3,3,k)$ for every prime $k\ge5$.
- **(H3)** $\mathrm{Excl}(3,4,5)$.
- **(H4)** $\mathrm{Excl}(3,4,k)$ for every prime $k\ge7$.

*Then Beal's conjecture holds, in the form of Theorem 2.3's conclusion.*

*Proof.* By Theorem 2.3 it is enough to prove $\mathrm{Excl}(i,j,k)$ for reduced $i\le j\le k$.

- If $i\ge4$ or $j\ge5$, use (H1).
- Otherwise $i=3$, since $i\ge3$ and $i<4$, and $j\in\{3,4\}$.

*Case $j=3$.*
- $k=3$: Proposition 3.2.
- $k=4$: Proposition 3.3.
- $k\ge5$: $k$ is reduced and $k\neq4$, so $k$ is prime, and (H2) applies.

*Case $j=4$.*
- $k=4$: Proposition 3.6.
- $k=5$: (H3).
- $k=6$: this cannot occur. $\mathrm{Red}(6)$ would require 6 to be prime or equal to 4. In Lean, `hk.2.resolve_right` reduces this to "6 is prime", which `decide` refutes.
- $k\ge7$: $k$ is prime, and (H4) applies. $\square$

*Trace:* `conjecture_of_signature_families`, `exclude333`, `exclude334`, `exclude344`, `Nat.Prime` decided at 6. [follows Lean, read]

In the main theorem `conjecture` (Main.lean:31), the four hypotheses are filled as follows:

| Hypothesis | Lean term | Inputs it consumes |
|---|---|---|
| (H1) | `Pair.exclude` (Pair.lean:220) | `rationalBounds`, `degreeSix_of_global`, `degreeTwelve_of_global` |
| (H2) | `exclude33k` | `Global` |
| (H3) | `Edwards.exclude345` | DegreeSix, DegreeTwelve |
| (H4) | `Mordell.exclude34` | RationalBounds, DegreeSix, DegreeTwelve, `Klein.finite347` |

(H1) is outside this part. I read only its statement and its case split (Pair.lean:220). It separates $i\ge4$, (3,5,5), (3,5,$k\ge7$) and (3,$j\ge7$,$k$).

### 3.2 Signature (3,3,3)

**Proposition 3.2** [`exclude333`, SmallSignatures.lean:18]. *$\mathrm{Excl}(3,3,3)$.*

*Proof.* A positive power has a nonzero base, so $a,b,c\ne0$. Each of the three cases of the sum equation is an instance of $u^3+v^3=w^3$ in nonzero naturals, which Mathlib's `fermatLastTheoremThree : FermatLastTheoremFor 3` (`Mathlib.NumberTheory.FLT.Three`) excludes. $\square$

*Trace:* `exclude333`, `fermatLastTheoremThree`. [follows Lean, read]

### 3.3 Signature (3,3,4)

**Proposition 3.3** [`exclude334`, SmallSignatures.lean:37]. *$\mathrm{Excl}(3,3,4)$.*

*Proof.* Cast to $\mathbb Z$. Coprimality of $a^3,b^3$ gives $\gcd(a,b)=1$. Each case of the sum equation then becomes $x^3+y^3=z^4$, with $x,y$ coprime and nonzero and $z>0$:

- $a^3+b^3=c^4$ directly;
- $a^3+(-b)^3=c^4$ when $a^3=b^3+c^4$;
- similarly with $a,b$ swapped.

`Eisenstein.no_334` (Theorem 3.5) excludes each of these. $\square$

*Trace:* `exclude334`, `Eisenstein.no_334`. [follows Lean, read]

The Lean header credits Bruin as prior work. The argument below is self-contained, and its only outside input is Mathlib's `not_fermat_42`.

**Lemma 3.4 (Eisenstein splitting)** [`Eisenstein.split_pm`, Eisenstein/TwoCube.lean:151]. *Let $x,y\in\mathbb Z$ be coprime, $z>0$, $3\nmid n$, and $x^3+y^3=z^n$. Then there are $e\in\{0,1\}$, $s>0$ and $\beta\in\mathbb Z[\omega]$ with the following properties:*

- *$e=1\iff 3\mid x+y\iff 3\mid z$;*
- *$x+y=3^{e(n-1)}s^n$;*
- *$x^2-xy+y^2=3^e N(\beta)^n$;*
- *$z=3^e s N(\beta)$;*
- *$\beta$ is coprime to $\bar\beta$, and $N(\beta)$ is coprime to $3$ and to $x+y$;*
- *$\omega x+\omega^2y=\pm(\sqrt{-3})^e\beta^n$, where the minus sign can only occur when $n$ is even.*

*Proof.*

1. `pair` (line 25) writes $\omega x+\omega^2y=(\sqrt{-3})^e\alpha$. Here $e=1$ exactly when $3\mid x+y$, in which case $\alpha=(2k-y)+k\omega$ with $x+y=3k$. $N(\alpha)$ is coprime to $x+y$ and to 3.
2. Since $N(\omega x+\omega^2 y)=x^2-xy+y^2$, we get $N(\alpha)\cdot 3^e(x+y)=x^3+y^3=z^n$.
3. `pair_coprime` (line 75) shows that $\alpha$ and $\bar\alpha$ are coprime. It tests against the trace $\overline{\omega x+\omega^2y}+(\omega x+\omega^2y)=-(x+y)$.
4. So $\alpha\cdot(\bar\alpha\cdot 3^e(x+y))=z^n$ is a product of coprime factors. Mathlib's `exists_associated_pow_of_mul_eq_pow'` makes $\alpha$ associated to an $n$-th power.
5. `absorb` (line 63) absorbs the unit. Every unit $u$ satisfies $u^3=\pm1$, and $n^2\equiv1\pmod 3$, so $u=(u^n)^n$ up to sign.
6. `splitRest` (line 124) divides out $N(\beta)$ and $3^e$ to get $s$. `three_z` (line 144) links $3\mid x+y$ with $3\mid z$, using $(x+y)^3=z^n+3xy(x+y)$. $\square$

*Trace:* `pair`, `pair_coprime`, `splitElem`, `absorb`, `splitRest`, `three_z`, `split_pm`; Mathlib `exists_associated_pow_of_mul_eq_pow'`. [follows Lean, read]

**Theorem 3.5** [`Eisenstein.no_334`, Eisenstein/Case334.lean:63]. *If $x,y\in\mathbb Z$ are nonzero and coprime and $z>0$, then $x^3+y^3\ne z^4$.*

*Proof.* Apply Lemma 3.4 with $n=4$.

**Case $e=0$.** Here $x+y=s^4$, $x^2-xy+y^2=N(\beta)^4$ and $\omega x+\omega^2y=\pm\beta^4$. Take traces. On the left, $\operatorname{tr}(\omega x+\omega^2 y)=-(x+y)=-s^4$. On the right, with $r=\operatorname{tr}\beta$ and $v=r^2-N(\beta)$, the identity $\operatorname{tr}(\beta^4)=2v^2-r^4$ holds (`tr_pow`).

*Sign $+$.* We get $r^4=s^4+2v^2$. If $v\neq0$, then
$$(rs)^4+v^4=(s^4+v^2)^2,$$
which Mathlib's `not_fermat_42` forbids (`fermat_two`). So $v=0$. Then $N(\beta)^2=r^4=s^4=x+y$, and
$$x^2-xy+y^2=N(\beta)^4=(x+y)^2,$$
which forces $xy=0$, a contradiction.

*Sign $-$.* We get $s^4+r^4=2v^2$. Here $3\mid v$, because $r^2-N(\beta)=3(\beta_0^2-\beta_0\beta_1)$, so $s^4+r^4\equiv0\pmod 3$. Fourth powers are $0$ or $1\bmod 3$, and $3\nmid s$ because $e=0$. So $s^4\equiv1$, which would need $r^4\equiv2$. This is impossible.

**Case $e=1$.** Here $x+y=27s^4$ and $x^2-xy+y^2=3t^4$ with $t=N(\beta)$. Put $d=x-y$. The identity $4(x^2-xy+y^2)=(x+y)^2+3(x-y)^2$ gives
$$d^2+243s^8=4t^4,$$
and $t$ is coprime to $243s^8$. Lemma 3.5a excludes this. $\square$

*Trace:* `no_334`, `first`, `fermat_two`, `tr_pow`, `split_pm`, `no_second`; Mathlib `not_fermat_42` (`Mathlib.NumberTheory.FLT.Four`). [follows Lean, read]

**Lemma 3.5a** [`Descent334.no_second`, Eisenstein/Descent334.lean:282]. *There are no $t,s,d\in\mathbb Z$ with $s\ne0$, $\gcd(t,243s^8)=1$ and $d^2+243s^8=4t^4$.*

*Proof.* Call an integer *of shape $c$* if it equals $\pm4^k c\,\tau^8$ for some $k\ge0$ and some $\tau$ (`Shape`, line 43). Call $(X,Y)$ a *pair* (`Pair`, line 205) if:

- $XY\neq0$;
- $\gcd(X+Y,XY)=1$;
- $XY$ is of shape 243;
- $X+Y$ is a square.

*Getting a pair from a solution.* Factor $(2t^2+d)(2t^2-d)=243s^8$.
- If $s$ is odd, then $(2t^2+d,\ 2t^2-d)$ is a pair with sum $(2t)^2$.
- If $s$ is even, then $t$ is odd and $d\equiv2\pmod4$. Dividing both factors by 4 gives a pair with sum $t^2$, and `divFour` keeps the shape.

*No pair exists* (`impossible`, line 262). The proof is strong induction on $|XY|$, using `smaller_oriented` (line 222). Swap if needed so that $3\nmid X$. Then:

1. `Shape.split` gives $X$ of shape 1 and $Y$ of shape 243.
2. `classify` (line 176) narrows $X$ in three steps:
   - *Not both odd.* Odd 8th powers are $\equiv1\pmod{32}$, so odd values are $\equiv\pm1$ (for $X$) and $\pm243\equiv\pm19$ (for $Y$) mod 32. None of $\pm1\pm19$ is a square mod 32. So $X+Y$ is odd.
   - *$8\nmid X$.* Otherwise $X+Y\equiv\pm19\pmod 8$, which is not a square.
   - *Sign.* Squares mod 3 then force $X\equiv1\pmod3$. With the above, $X=\tau^8$ or $X=4\tau^8$, with $\tau$ odd.
3. Build a smaller pair:
   - If $X=\tau^8$, set $a=(\tau^4+w)/2$ and $b=(\tau^4-w)/2$, where $w^2=X+Y$. Then $-Y=4ab$ and $a+b=(\tau^2)^2$.
   - If $X=4\tau^8$, set $a=2\tau^4+w$ and $b=2\tau^4-w$. Then $ab=-Y$ and $a+b=(2\tau^2)^2$.

   In both cases $(a,b)$ is a pair with $|ab|<|XY|$. $\square$

*Trace:* `no_second`, `impossible`, `smaller_oriented`, `classify`, `not_both_odd`, `Shape.split`, `Shape.divFour`, `Shape.mod32`. [follows Lean, read]

### 3.4 Signature (3,4,4)

**Proposition 3.6** [`exclude344`, SmallSignatures.lean:50]. *$\mathrm{Excl}(3,4,4)$.*

*Proof.* There are three cases of the sum equation:

- $a^3=b^4+c^4$: excluded by `QuarticCube.plus` (Theorem 3.7).
- $b^4=a^3+c^4$: this is $b^4-c^4=a^3$, excluded by `QuarticCube.minus` (Theorem 3.8).
- $c^4=a^3+b^4$: the same, with $b,c$ exchanged.

In each case the inputs are nonzero, and $\gcd(b,c)=1$. $\square$

*Trace:* `exclude344`, `QuarticCube.plus`, `QuarticCube.minus`. [follows Lean, read]

**Theorem 3.7** [`QuarticCube.plus`, QuarticCube/Plus.lean:83]. *If $x,y$ are nonzero and coprime, then $x^4+y^4\ne z^3$.*

*Proof.*

1. *$x^2+y^2$ is odd.* If $x,y$ were both odd, then $x^4+y^4\equiv2\pmod 8$, but cubes are $\equiv0$ or odd mod 4. So exactly one of $x,y$ is odd.
2. *Gaussian factorisation.* `gaussian` (Gaussian.lean:57) applies to $x^2+iy^2$, whose norm is $z^3$. Since $x^2,y^2$ are coprime with odd sum, the element is coprime to its conjugate. Every Gaussian unit is a cube of a unit, because $u^4=1$ and $(u^3)^3=u$. So $x^2+iy^2=(a+bi)^3$ with $\gcd(a,b)=1$.
3. *Real and imaginary parts.* With $b'=-b$ these give
   $$a(a^2-3b'^2)=x^2,\qquad b'(b'^2-3a^2)=y^2.$$
4. *Apply `finish` (line 52).* Swap roles if needed so that $3\nmid a$. Then:
   - $a$ and $a^2-3b'^2$ are coprime, and $a^2-3b'^2\equiv1\pmod 3$. So the second factor is a positive square, not minus a square, and $a=u^2$ with $u>0$ (`extract`, which calls `extract_pow`). In particular $a^2-3b'^2>0$.
   - If $3\nmid b'$, the same reasoning gives $b'^2-3a^2>0$. Adding the two inequalities gives a contradiction, so $3\mid b'$.
   - Write $b'=-3c$ and $y=3t$. Then $c(a^2-3c^2)=t^2$, and the same extraction gives $c=v^2$ and $a^2-3c^2=w^2$.
5. *Conclusion.* So $u^4-3v^4=w^2$ with $u,v>0$, $3\nmid u$ and $\gcd(u,v)=1$. Lemma 3.7a forbids this. $\square$

*Trace:* `plus`, `gaussian`, `finish`, `first`, `extract`, `extract_pow`, `descent`; Mathlib `exists_associated_pow_of_mul_eq_pow'`, `Int.sq_of_isCoprime`. [follows Lean, read]

**Lemma 3.7a** [`QuarticCube.descent`, QuarticCube/Descent.lean:140]. *There are no $u,v>0$ with $3\nmid u$, $\gcd(u,v)=1$ and $u^4-3v^4=w^2$.*

*Proof.* Take $u$ minimal (`Nat.find`). Then construct a smaller solution, as follows.

*`first_step` (line 91).*
1. Mod 8 forces $v=2z$. So $(u^2)^2-w^2=4\cdot12z^4$.
2. `halves` gives coprime $a,b>0$ with $ab=12z^4$, $a+b=u^2$ and $2\mid b$.
3. `first_orientation` shows $12\mid b$. Otherwise $a=3p^4$ and $b=4q^4$ with $p$ odd, and then $u^2\equiv3$ or $7\pmod 8$.
4. So $a=p^4$, $b=12q^4$ and $u^2=p^4+12q^4$.

*`step` (line 116).*
1. Factor $u^2-(p^2)^2=4\cdot3q^4$ the same way, to get $a'b'=3q^4$ and $a'+b'=u$, with $a'=r^4$, $b'=3s^4$ and $\pm p^2=r^4-3s^4$.
2. The minus sign fails mod 3.
3. So $r^4-3s^4=p^2$, with $0<r<u$, $3\nmid r$ and $\gcd(r,s)=1$. This contradicts the minimality of $u$. $\square$

*Trace:* `descent`, `step`, `first_step`, `first_orientation`, `halves`, `extract_scaled`. [follows Lean, read]

**Theorem 3.8** [`QuarticCube.minus`, QuarticCube/Minus.lean:59]. *If $x,y,z$ are nonzero and $x,y$ are coprime, then $x^4-y^4\ne z^3$.*

*Proof.* There are two cases, according to the parity of $x+y$.

**Case $x+y$ even.** Write $x=u+v$ and $y=u-v$. Then $8\,uv(u^2+v^2)=z^3$, so $z=2t$ and $uv(u^2+v^2)=t^3$. The three factors are pairwise coprime, so each is a cube: $u=a^3$, $v=b^3$, $u^2+v^2=c^3$ (Mathlib `Int.eq_pow_of_mul_eq_pow_odd`). This gives $(a^2)^3+(b^2)^3=c^3$ with all terms nonzero, which `fermatLastTheoremThree` excludes, via `fermatLastTheoremFor_iff_int`.

**Case $x+y$ odd** (`opposite`, line 30). Here $x+y$, $x-y$ and $x^2+y^2$ are pairwise coprime, and $(x+y)^2+(x-y)^2=2(x^2+y^2)$. So they are cubes $a^3,b^3,c^3$, and $(a^2)^3+(b^2)^3=2c^3$. Moreover:

- $a^2\neq b^2$, because otherwise $xy=0$;
- $a^2+b^2\equiv2\pmod4$, because $a,b$ are odd;
- $3\nmid a^2+b^2$, by coprimality.

Lemma 3.8a forbids this. $\square$

*Trace:* `minus`, `opposite`, `extract`, `AP.descent`; Mathlib `Int.eq_pow_of_mul_eq_pow_odd`, `fermatLastTheoremThree`, `fermatLastTheoremFor_iff_int`. [follows Lean, read]

**Lemma 3.8a (three cubes in progression)** [`QuarticCube.AP.descent`, QuarticCube/Progression.lean:145]. *There are no coprime $x\ne y$ with $x+y\equiv2\pmod 4$, $3\nmid x+y$ and $x^3+y^3=2z^3$.*

*Proof.* Put $t=-(x+y)/2$. Then $t$ is odd and coprime to 3. Descend on $|t|$.

*`param` (line 65).*
1. In $\mathbb Z[\omega]$, $\alpha=\omega x+\omega^2y$ satisfies $N(\alpha)\,t=(-z)^3$, with $N(\alpha)$ coprime to $t$. So $t=s^3$ and $\alpha\bar\alpha$ is a cube.
2. Since $\alpha,\bar\alpha$ are coprime, $\alpha$ is a unit times a cube. `absorb` uses the parity of the coordinates to remove the unit, giving $\alpha=\beta^3$ with $\mathrm{im}\,\beta=2v$ even.
3. Writing $\beta=u+v\sqrt{-3}$ and taking the trace gives $t=u(u+3v)(u-3v)$, with $v\neq0$ and $\gcd(u,v)=1$.

*`step` (line 105).* The three factors are pairwise coprime, and their product $t=s^3$ is a cube. So $u=z'^3$, $u+3v=x'^3$ and $u-3v=y'^3$. Then $x'^3+y'^3=2z'^3$ with $x'\ne y'$, and $|t'|<|t|$ because $x'^3$ and $y'^3$ both divide $t$. Infinite descent finishes the proof. $\square$

*Trace:* `AP.descent`, `step`, `param`, `absorb`, `rotate`, `Eisenstein.pair`, `pair_coprime`. [follows Lean, read]

---

## 4. The signatures closed by finite descent

### 4.1 Signature (3,3,p), p ≥ 5

**Proposition 4.1** [`exclude33k`, TwoCubes/Main.lean:25]. *Assume `Global Shape.Local`. Then $\mathrm{Excl}(3,3,k)$ for every prime $k\ge5$.*

*Input consumed:* `Solution.bound_norm` (TwoCubes/Height.lean:281), which says $N(\alpha)^n\le 2^{177}$. This is the only place `Global` enters this case. It is applied with the hexagonal shape ($\omega^2+\omega+1=0$), and the numerical constants are checked by `beal_num`.

*Proof.*

*Orientation (Main.lean:25).* As in Proposition 3.3, every case becomes $x^3+y^3=z^n$, with $x,y$ nonzero and coprime, $z>0$ and $n$ prime $\ge5$.

*Data (`exists_solution`, TwoCubes/Data.lean:160).* Lemma 3.4 applies, since $3\nmid n$ and $n$ is odd, so the sign is $+$. Write $\alpha$ for $\beta$. Conjugating $\omega x+\omega^2y=(\sqrt{-3})^e\alpha^n$ and adding gives the structure `Solution` (Data.lean:22):
$$(\sqrt{-3})^e\big(\alpha^n+(-1)^e\bar\alpha^n\big)=-3^{e(n-1)}s^n .$$
Two further facts hold:

- $N(\alpha)\ne1$, by `not_isUnit` (line 123): if $N(\alpha)=1$ then $(x+y)^2\le4\cdot3^e$, which is incompatible with $x+y=3^{e(n-1)}s^n$ unless $xy=0$.
- $N(\alpha)\ge7$, by `seven` (line 150): $N(\alpha)$ is coprime to 3, $\alpha$ has coprime coordinates, and a finite check over $|a|,|b|\le2$ handles small norms.

*Coordinates.* Put $A=\operatorname{tr}\alpha$ and $B=\mathrm{im}\,\alpha$. Then $A^2+3B^2=4N(\alpha)$ (`circle`), and $A\ne B$ (`off_diag`). Replacing $\alpha$ by $-\alpha$ or by $\bar\alpha$ makes $A,B\ge0$ (`normalized`, line 108).

*Height.* `bound_norm` gives $N(\alpha)^n\le 2^{177}$.

*Exponent range (`Sieve.impossible`, Finite.lean:180).* Since $7^n\le N(\alpha)^n\le2^{177}<7^{64}$, we get $n<64$, so $n$ is one of 5, 7, …, 61.

*Sparse coordinate (`sparse`, Factor.lean:76).* Let $y_0=-(-1)^e\bar\alpha$, which is coprime to $\alpha$. In any commutative ring,
$$\alpha^n-y_0^n=(\alpha-y_0)\,g,\qquad a(\alpha-y_0)+b\,g=n$$
for suitable $g,a,b$ (`factor`). Projecting to $\mathbb Z$ and comparing with the equation, the "sparse" coordinate ($|A|$ if $e=0$, $|B|$ if $e=1$) equals
$$3^{e(n-2)}\,n^i\,d^n,\qquad d>0 .$$

*Finite check (`Sieve.verified`, Sieve.lean:95, `decide +kernel`).* For each prime $5\le n\le61$ and the tabulated $(L,\text{moduli})=$ `params n`, the kernel evaluates `check n L qs`. This asserts:

- $4^n2^{177}\le L^{2n}$, which gives $|A|,|B|\le L$;
- $L<n^9$ and $L<16^n$, which force $i<9$ and $d<16$;
- every modulus $(p,w)$ has $p\mid w^2+w+1$.

For every $e\in\{0,1\}$, $i<9$ and $d\le15$, a bit sieve then runs:

1. Reduce the identity $(\sqrt{-3})^e\big((A+B\sqrt{-3})^n+(-1)^e(A-B\sqrt{-3})^n\big)=-3^{e(n-1)}(2s)^n$ (`doubled`) through $\omega\mapsto w$ modulo $p$.
2. This marks the residues of the free coordinate that are compatible with some $n$-th power on the right.
3. AND-ing over the moduli leaves no value $\le L$ other than the sparse value itself.
4. Since $A\ne B$, this is a contradiction (`reject`, `reject_check`). $\square$

*Trace:* `exclude33k`, `exists_solution`, `split`, `not_isUnit`, `seven`, `normalized`, `off_diag`, `bound_norm` [statement only], `sparse`, `factor`, `extract`, `Sieve.impossible`, `reject_check`, `reject`, `verified`. [follows Lean, read], except `bound_norm`.

### 4.2 Signature (3,4,5)

**Proposition 4.2** [`Edwards.exclude345`, Edwards/Main.lean:15]. *Assume DegreeSix and DegreeTwelve. Then $\mathrm{Excl}(3,4,5)$.*

*Input consumed:* `bound` (Edwards/Bridge.lean:39). If $\mathrm{PS}(T,N,Q)$ with $T$ 3-full, $N$ 4-full and $Q$ 5-full, then $\max(T,N,Q)\le2^{270}$. Its proof (read) splits on $M=\max$:

- If $M\le32T$: DegreeTwelve.`bound` and $\log(\sqrt N+\sqrt Q)\le\log2+\tfrac12\log M$ give $\log M<187$.
- Otherwise $N,Q\ge\tfrac{31}{32}M$, and DegreeSix.`bound` with weights $(0.25609, 0.08986)$ gives the same.

Since $270\log2>187$, $M\le2^{270}$ in both cases.

*Proof.*

*Step 1: the `Bad` predicate (`via_bad`, Bridge.lean:79).* Any primitive (3,4,5) sum becomes integers $z,y$ with:
- $z^5+y^3+u^4=0$ for some $u>0$;
- $\gcd(z,y)=1$ and $z,y\ne0$;
- $\max(|z|^5,|y|^3)\le2^{270}$.

This is `Bad z y` (Spec.lean:27).

*Step 2: descent (`descent`, Descent.lean:342).* The argument uses Klein's icosahedral binary forms on $\mathbb R^2$: $Z$ (degree 12), $Y$ (degree 20) and $X$ (degree 30). These satisfy $Z^5+Y^3+X^2=0$, together with polar, Hessian, Jacobian and transvectant identities (Edwards/Klein.lean:120–136, each proved by the `klein_ident` ring tactic).

1. `lift_real` (Lift.lean:44) finds $P$ with $Z(P)=z$, $Y(P)=y$ and $X(P)=-u^2$, by the intermediate value theorem.
2. Bézout $az+by=1$ gives a partner $Q$ with $\det(P,Q)=1$. The binary form $Z(mP+nQ)$ has integral (modified) polar coefficients (`good_partner`, `integral_of_scales`). Call such a $(P,Q)$ a good frame.
3. `almost` (line 166) takes a good frame whose $|P|^2$ is within $10^{-4}$ of the infimum. `center` normalises it.
4. The bounds of `ShortPair` then give $|z'|\le768$ and $|y'|\le90000$, plus the coefficient bounds (Bounds.lean:209–239), for the new invariants $z'=Z(P)$, $y'=Y(P)$, $x'=\det\cdot X(P)$.
5. `last` (Descent.lean:201) shows that the original solution is $(Z,Y)(mP+nQ)$ for some $|m|\le25$, $0\le n\le15$.

The result is an `Obstruction` (Spec.lean:44).

*Step 3: finite search (`Search.impossible`, Sound.lean:286).*
- If $z'=0$: `zero_impossible` reduces to the kernel check `zero_verified` (Verify.lean:18, `decide +kernel`, $b\le300$).
- If $z'\ne0$: for each $|z'|\le768$, a sieve over 22 moduli leaves the $|y'|\le90000$ with $-(z'^5+y'^3)$ a square. For each survivor the form is reconstructed from the chart and checked against `Last`. This is `nonzero_verified` (Verify.lean:20, `decide +kernel`). $\square$

*Trace:* `exclude345`, `via_bad`, `bound`, `descent`, `exists_good`, `good_partner`, `almost`, `obstruct`, `last`, `Search.impossible`, `zero_impossible` [follows Lean, read]. `ShortPair` bounds and `Sound` lemmas other than `impossible`, `via_sieve`, `zero_impossible`: [statement only].

*Literature.* Edwards/Form.lean credits J. Edwards (2004) and Siksek–Stoll (2012). The Lean does **not** import Edwards' list of forms or any result from either paper. It re-proves the following:

- the covariant identities, by ring normalisation;
- integrality of the reduced frame;
- the reduction bounds;
- the finite search, by kernel evaluation.

### 4.3 Signature (3,4,p), p ≥ 7

**Proposition 4.3** [`Mordell.exclude34`, Mordell/Signature34.lean:94]. *Assume RationalBounds, DegreeSix, DegreeTwelve and `Klein.HeightExclusion`. Then $\mathrm{Excl}(3,4,k)$ for every prime $k\ge7$.*

*Input consumed:* `bounds` (Signature34.lean:36, read). Write $C=a^3$, $A=b^4$, $J=c^k$, with $J$ 7-full. Then $\max\le2^{191}$, and if $J$ is 11-full then $J\le2^{167}$. The proof splits into cases:

1. If $\max(C,A)\le2J$: `c3_lt` gives $<2^{112}$.
2. If $\tfrac13\log M\le10$: then $M\le2^{167}$.
3. Otherwise $M\le2A$:
   - if $256J\le A$: DegreeTwelve.`sharp` gives $<2^{191}$;
   - otherwise $\log J\ge\log M-9\log2$, and DegreeSix.`bound` with weights $(0.22362, 0.13496)$ gives $\log M\le191\log2$;
   - in the 11-full case, weight $0.14718$ gives $\log J\le167\log2$.

*Proof.* `signs` (line 77) writes the equation as $b^4+v^3=z^k$, with $|v|=a$ and $|z|=c$.

**If $k=7$ or $c=1$.** Then $z^k=z^7$. All three terms are $\le2^{191}\le2^{240}$, and $\gcd(b,v)=1$. `Klein.finite347` (Proposition 4.5) excludes this.

**Otherwise $k\ge11$.** Here $k=2m+1$ with $m\ge5$. Put $x=-v$ and $y=b^2$, so that
$$y^2=x^3+z^{2m+1}.$$
The bounds give:
- $x\le2^{64}$, since $a^3<2^{191}$;
- $|z|^{2m+1}\le2^{167}$;
- $|z|\ge2$ and $\gcd(x,z)=1$.

`Mordell.finite` (Proposition 4.4) excludes this. $\square$

*Trace:* `exclude34`, `bounds`, `signs`, `finite`. [follows Lean, read]

**Proposition 4.4** [`Mordell.finite : Problem`, Signature34.lean:17; `Problem`, Equations.lean:17]. *There is no solution of $y^2=x^3+z^{2m+1}$ with $|z|\ge2$, $m\ge5$, $|z|^{2m+1}\le2^{167}$, $x\le2^{64}$ and $\gcd(x,z)=1$.*

*Proof sketch* (`descent`, Mordell/Descent.lean:52, read).

1. *Change of form.* Rewrite the equation as $y^2=x^3+zT^2$ with $T=|z|^m$.
2. *Lift to a cubic (`lift`).* Build an integral binary cubic $f$ with leading coefficient $T$, Hessian leading coefficient $x$, normalised discriminant $z$ and $g$-covariant $y$. The cubic syzygy forces $\mathrm{disc}=z$.
3. *Reduce (`Valid.reduce`, Reduction.lean:177).* Find a unimodular change of basis to a cubic satisfying:
   - $g\ge0$;
   - $3A^2\le4|z|$;
   - $27a^4\le256|z|$;
   - a shear normalisation.

   This uses a Julia-type positive form and the two-dimensional Hermite bound, taken from Mathlib's `ModularGroup.exists_smul_mem_fd` and `ModularGroup.three_le_four_mul_im_sq_of_mem_fd`.
4. *Pull back.* The pulled-back vector $t$ satisfies $f(t)=|z|^m$, $H(t)=x\le2^{64}$ and $\gcd(H(t),z)=1$. This is `Case f m t` (Equations.lean:29).
5. *Exclusion.* `Exclusion` (no `Case`) is the theorem `exclusion` (Certificate.lean:3121). `Case.steps` (Key.lean:79) shows that:
   - $|z|<37170$, from $|z|^{11}\le2^{167}$;
   - $a<25$ and $|A|<223$;
   - an enumeration key lies in $[0, 93{,}750{,}000{,}000)$ (`Chunk.all`, Key.lean:178).

   The interval is covered by 936 `Chunk` pieces. Each piece is `Check.sound` (Sound.lean:331) applied to a kernel reflexivity proof (`inline_nat_rfl`) that the checker returns 1 on that interval and witness tape. The tapes are untrusted data. The Python that generated them sits in a comment and is not used. $\square$

*Trace:* `finite`, `descent`, `lift`, `inverse`, `Valid.reduce` [follows Lean, read], `Case.steps` (partly read), `Chunk.all`, `exclusion`, `certify`; `Check.sound` and the checker internals: [statement only].

*Literature.* The file says only "the classical binary cubic approach to Mordell's equation" and cites no paper. Everything is proved in the Lean, with the Hermite step taken from Mathlib.

**Proposition 4.5** [`Klein.finite347 : HeightExclusion`, Klein/Signature347.lean:18; `HeightExclusion`, Klein/HeightExclusion.lean:6]. *There is no solution of $u^4+v^3=z^7$ with $u,v,z\ne0$, $\gcd(u,v)=1$, and $|u^4|,|v^3|,|z^7|\le2^{240}$.*

*Proof sketch* (top layer read).

*Invariants.* The argument uses the Klein quartic $K=x^3y+y^3z+z^3x$ on $\mathbb R^3$ and its invariants $q=-K/3$, $h$, $t$, $j$ (degrees 4, 6, 14, 21). These satisfy $j^2=\mathrm{rhs}(q,h,t)$, and $\mathrm{rhs}(0,h,t)=h^7-t^3$ (Definitions.lean:233). A solution is therefore realised by a real vector with invariants $(0,z,v,u^2)$ and $|v|\le78$ (`Lifted`, Theory.lean:134).

*Two proved theories.* The analytic and lattice facts are packaged as the Prop-classes `PhysicalTheory` and `GeometryTheory` (Theory.lean:97, 153). Both are **proved**, as `physicalTheory` (Physical.lean:41) and `geometryTheory` (Geometry.lean:25). Neither is assumed.

*Three kernel-checked stages.*

1. *Candidates.* A lattice of volume 1 carrying an integral model of the quartic, plus local checks (`Initial.checked`, InitialRun.lean, `decide +kernel`) and the syzygy sieve (`Sieve.siftGoal`), show that some lattice vector realises one of 2,491 integer invariant tuples (`candidates`, Params.lean:121; count from the table).
2. *Certificates.* Each candidate has a certificate: a good prime, an obstruction or a box. These are verified by `decide +kernel` in batches (`Elimination.verified`, Verify.lean:332).
3. *Boxes.* Box cases close with `Sieve.boxGoal` and `Box.exclude`.

`Elimination.conclude` (Conclude.lean:254) combines these. $\square$

*Trace:* `finite347`, `HeightExclusion`, `conclude` (statement), `physicalTheory`, `geometryTheory` (statements), `candidateGoal`, `siftGoal`, `boxGoal`, `verified`: [statement only]. No literature is cited in the Klein folder.

---

## 5. Assembly

**Theorem 5.1 (Beal)** [`conjecture`, Main.lean:31]. *Let $a,b,c>0$ and $x,y,z\ge3$ satisfy $a^x+b^y=c^z$. Then some prime divides $a$, $b$ and $c$.*

*Proof.* Let `height` be `global_of_spectral Spectral.inequality localBridge`, which is Global (Parts II and III). From it, form `rationalBounds height`, `degreeSix_of_global height` and `degreeTwelve_of_global height`. Then apply Theorem 3.1 with:

- (H1) = `Pair.exclude …`;
- (H2) = Proposition 4.1;
- (H3) = Proposition 4.2;
- (H4) = Proposition 4.3, which uses Proposition 4.5. $\square$

*Trace:* `conjecture`. [follows Lean, read]

**What is assumed from outside.** Within this part, nothing beyond Mathlib and the four height inputs. The Mathlib theorems used are:

- `fermatLastTheoremThree`;
- `not_fermat_42`;
- `exists_associated_pow_of_mul_eq_pow'`;
- `Int.sq_of_isCoprime`;
- `Int.eq_pow_of_mul_eq_pow_odd`;
- `Nat.four_dvd_or_exists_odd_prime_and_dvd_of_two_lt`;
- the modular-group fundamental domain lemmas.

The cited literature (Bruin; Lucas and a math.SE thread; Darmon; Rozanski; Edwards; Siksek–Stoll) appears only in comments. Each needed fact is re-proved, either by an elementary descent or by a finite, kernel-checked certificate.


---

# Part II. From the global height bound to effective bounds, and the exclusion of the "large" signatures

*An exposition of OpenAI's Lean proof of Beal's conjecture (repo `openai/math`, Lean under `lean/OAI/NumberTheory/Beal/`). Every statement below is a Lean declaration; file:line references are relative to that folder. This part takes the abstract height inequality `Global` (proved in Part III) as an input and ends with `Pair.exclude`, the exclusion of all sorted reduced signatures $(i,j,k)$ with $i\ge 4$ or $j\ge 5$. Nothing here goes beyond what the Lean proves.*

Trace tags: **[follows Lean, read]** = I read the Lean proof and the prose follows it; **[statement only]** = only the statement is used or summarised here (the proof lives elsewhere, or is Mathlib, or is a kernel computation I did not replay). Numerical rechecks are my own (exact `Fraction`s and certified interval bounds for $\log,\exp,\sqrt{\ }$; scripts in `08_resolution_audit/paperproof/scripts/`, all 51 checks pass); they confirm the constants, they are not part of the Lean proof.

---

## 0. Conventions

**Definition 0.1** (`PrimitiveSum`, PrimitiveSum.lean:16; `Full`, :25; `logHt`, :28). $\mathrm{PS}(a,b,c)$ means $a,b,c\in\mathbb Z_{>0}$ are pairwise coprime and one of them is the sum of the other two. $\mathrm{Full}_k(n)$ means $p\mid n\Rightarrow v_p(n)\ge k$ for every prime $p$ (so $1$ is $k$-full). $\mathrm{logHt}(a,b,c)=\log\max(a,b,c)$. `Full.pow` (:35): $x>0\Rightarrow \mathrm{Full}_k(x^k)$. `a_le` etc. (:53): $a\le b+c$.

**Definition 0.2** (`ReducedExponent`, ReducedPowers.lean:14; `Exclude`, :10). $i$ is *reduced* if $i\ge 3$ and $i$ is prime or $i=4$. $\mathrm{Exclude}(i,j,k)$: there are no $a,b,c$ with $\mathrm{PS}(a^i,b^j,c^k)$.

**Definition 0.3** (`primeSum`, Cyclic/Global.lean:17; `HasPrimeSum`, Cyclic/PrimeSum.lean:16). For finitely supported $g:\{\text{primes}\}\to\mathbb R$, $\mathrm{primeSum}(g)=\sum_p g(p)\log p$. Key instance (`HasPrimeSum.factorization`, PrimeSum.lean:57): $\sum_p v_p(n)\log p=\log n$; also $\sum_p [p=2]\log p=\log 2$ (`two`, :87) and similarly for 3.

Throughout, $\bar{\mathbb Q}$ = `AlgebraicClosure ℚ` (Global.lean:15), and for a prime $p$, $\overline{\mathbb Q}_p$ = Mathlib's `PadicAlgCl p` (an algebraic closure of $\mathbb Q_p$ with its absolute value). $v_p(x)=-\log\|x\|/\log p$ (`padVal`, Global.lean:32).

---

## 1. The input: the property `Global`

**Definition 1.1** (`Shape`, Cyclic/Cover.lean:14–44). A *shape* is `square` ($n=2$, $e=0$) or `hex` ($n=3$, $e=1$). $w$ is a *root* of $s$ if $w^2+ew+1=0$ (`Root`, :30): a primitive 4th root of unity for `square`, a primitive cube root of unity for `hex`. Put $\delta_s=\log\sqrt{4-e^2}$ (`delta`, :36), i.e. $\delta_{\rm square}=\log 2$, $\delta_{\rm hex}=\tfrac12\log 3$, and
$$\mathrm{weightLog}(\text{square},\text{short/long})=0,\ \tfrac12\log2;\qquad \mathrm{weightLog}(\text{hex},\text{short/long})=\tfrac14\log\tfrac43,\ \tfrac14\log 12$$
(`weightLog`, :40).

**Definition 1.2** (Global.lean:22–36).
* $\mathrm{budget}(q)=2\log q+2\big(\tfrac{q}{q-1}\log q-\log(q-1)\big)-4.83$ for $q>1$.
* A finite $R\subset\bar{\mathbb Q}$ is *inverse-stable for $w$* (`inverseStable`) if for every $t\in R$ and every ring map $\sigma:\bar{\mathbb Q}\to\bar{\mathbb Q}$: $\sigma w=w\Rightarrow\sigma t\in R$, and $\sigma w\ne w\Rightarrow(\sigma t)^{-1}\in R$. (So complex conjugation on $\mathbb Q(w)$ is paired with inversion.)
* $\mathrm{padMin}_s(a,b)=\tfrac2n\min(v_p(a),v_p(b))$ for $a,b\in\overline{\mathbb Q}_p$.

**Definition 1.3** (local gains; Cyclic/Local.lean:15–55). For a shape $s$, prime $p$, $q>1$, $x\in\overline{\mathbb Q}_p$ and $\gamma\in\mathbb R$, $\mathrm{Local}_s(p,q,x,\gamma)$ is an inductive predicate with three constructors (`inactive`, `active`, `light`). Each asserts *jet estimates* on $x$ (resp. on $x\mp1$): `JExact x c d` / `JBound x c d` (Jets.lean:29–37) mean $v_p(x)=c$ (resp. $\ge c$) and $v_p(Dx)\ge d$ for every "approximate derivation" $D$ (`Jet`, Jets.lean:15). Then $\gamma$ is bounded by an explicit expression in the depth of the estimate, the local constants $\mathrm{wild}_s(p)=[p=n]$, $\mathrm{vd}_s(p)$ ($=[p=2]$ for square, $[p=3]/2$ for hex), and the function
$$\mathrm{score}(q,\sigma,c,d)=\frac{2\big(e^{-\sigma/2}\sqrt q\,\sqrt{d(2c-d)}-c\big)}{q-1}.$$
`Local.mono` (:57) lets one lower $\gamma$. The meaning of `Local` (flags, credibility) is Part III's business; here it is only produced and consumed.

**Definition 1.4** (`Global`, Cyclic/Global.lean:38). `Global Local` is the statement: for every shape $s$, root $w$ of $s$, finite $R\subset\bar{\mathbb Q}$ that is inverse-stable for $w$ with $0,1,-1\notin R$, every finite nonempty index type $\iota$, families $a,b:\iota\to\bar{\mathbb Q}$ with $a_i/b_i\in R$, reals $q>1$ and $A$, and finitely supported $g,\mathrm{cap}:\{\text{primes}\}\to\mathbb R$, if

1. (archimedean) $\log\big(|\sigma a_i|^{2/n}+|\sigma b_i|^{2/n}\big)\le A$ for all $i$ and all $\sigma:\bar{\mathbb Q}\to\mathbb C$;
2. (local) for every prime $p$ and $\sigma:\bar{\mathbb Q}\to\overline{\mathbb Q}_p$ there are $d:\iota\to\mathbb R$ with $\mathrm{Local}_s(p,q,\sigma a_i/\sigma b_i,d_i)$ and $\mathrm{padMin}_s(\sigma a_i,\sigma b_i)\le\mathrm{cap}(p)$ for all $i$, and $|\iota|\,g(p)\le\sum_i\big(d_i+\mathrm{padMin}_s(\sigma a_i,\sigma b_i)\big)$;
3. (size) $9+\mathrm{primeSum}(\mathrm{cap})\le A$;

then
$$\mathrm{primeSum}(g)\ \le\ A+\delta_s+\max\Big(0,\ \log\tfrac{n|R|}{2}+\mathrm{budget}(q)\Big).$$

**Theorem 1.5** (`global_of_spectral`, Cyclic/Bridge.lean:35). `SpectralInequality → LocalBridge → Global Shape.Local`. In `Main.lean:36` it is applied to `Spectral.inequality` and `localBridge`, giving the hypothesis `height : Global Shape.Local` used for the rest of this part.

*Remark.* Inside the proof the number field is built explicitly: $K$ = the finite Galois closure over $\mathbb Q$ of $\{w\}\cup\{a_i\}\cup\{b_i\}\cup\{z_i\}$ with $z_i^n=a_i/b_i$ (`exists_field`, Bridge.lean:18, via `FiniteGaloisIntermediateField.adjoin`); it is totally complex because it contains $w$ (`totally_complex`, :28). So the "cyclic field" of each application below is whatever field these generators produce.

Trace: `global_of_spectral` [statement only; proved in Part III]; Definitions 1.1–1.4 [follows Lean, read].

---

## 2. Rational bounds (`rationalBounds`)

### 2.1 The fibre machinery

**Definition 2.1** (`Fiber`, Cyclic/FiberLocal.lean:15–60; FiberGlobal.lean:16–22). Three fibres, with shape $s$, root degree $k$, $d=kn$, frequency $q$, cap, and loss:

| fibre | $s$ | $k$ | $d$ | $q$ | cap | `same` | minM | $\mathrm{loss}(p)$ | totalLoss |
|---|---|---|---|---|---|---|---|---|---|
| three | hex | 1 | 3 | 15/8 | 1 | true | 3 | $[p=3]/2$ | $\tfrac12\log3$ |
| four | square | 2 | 4 | 21/8 | 5/6 | false | 4 | $[p=2]$ | $\log 2$ |
| six | hex | 2 | 6 | 31/8 | 2/3 | false | 3 | $[p=3]/2+[p=2]$ | $\tfrac12\log3+\log2$ |

$\mathrm{unitGain}(M,\beta)=\mathrm{score}(q,\mathrm{weightLog}(s,\beta),1,\tfrac{M-1}{M})$. $(M,j)$ is **Valid** for $F$ (`Valid`, :56) if $\mathrm{minM}\le M$, $j\le\mathrm{cap}\cdot\frac{M-1}M$ and $2j\le\mathrm{unitGain}(M,\text{short})+\mathrm{unitGain}(M,\mathrm{same})$. Finally
$$\mathrm{expense}(F,c)=\delta_s+\max\big(0,\log(dc)+\mathrm{budget}(q)\big)+\mathrm{totalLoss}.$$

**Lemma 2.2** (FiberNumbers.lean:13–36). $\mathrm{expense}(\text{four},1)\le 2.020$, $\mathrm{expense}(\text{three},1)\le1.586$, $\mathrm{expense}(\text{six},1)\le 3.002$; $(4,0.54638)$ is Valid for four, $(7,0.70260)$ for three, $(3,0.40026)$ for six; $d=4,3,6$.

*Proof.* Unfold and evaluate with the `beal_num` interval tactic. ∎
*Recheck (mine):* expenses $=2.0196885\ldots,\ 1.5855418\ldots,\ 3.0018889\ldots$; tame sums $1.0927795>1.09276$, $1.4052213>1.40520$, $0.8005239>0.80052$; cap conditions $0.625,\ 0.857,\ 0.444$. Note the very small margins in `valid_four` ($\approx 2\cdot10^{-5}$) and `valid_six` ($4\cdot 10^{-6}$).
Trace: `expense_*`, `valid_*`, `d_*` [follows Lean, read; numerics by `beal_num`, statement only].

**Lemma 2.3** (`Fiber.bound`, Cyclic/FiberGlobal.lean:144). Let $F$ be a fibre, $(M,j)$ Valid, $X,Y:\iota\to\bar{\mathbb Q}$ a *Family* (`Family`, :35: $X_i,Y_i\ne0$, $X_i\ne Y_i$, $X_i\ne -Y_i$ if $F=$ three, and every $\sigma$ maps each $X_i/Y_i$ to some $X_{i'}/Y_{i'}$). Let $g$ have prime sum $G$, $A\ge 9$, $\mathrm{arch}_F(\sigma X_i,\sigma Y_i):=\log(|\sigma X_i|^{2/d}+|\sigma Y_i|^{2/d})\le A$ for all complex $\sigma$, and for every $p,\sigma$ suppose there are $u_i$ with $\mathrm{Input}_F(M,j,\sigma X_i,\sigma Y_i,u_i)$ and $|\iota|g(p)\le\sum u_i$. Then $G\le A+\mathrm{expense}(F,|\iota|)$.

Here `Input` (FiberLocal.lean:89) packages: valuations $x=v_p(X)$, $y=v_p(Y)$ with $\min(x,y)=0$; "Pays" jet estimates on $X$ and $Y$ with a tax $\ge0$; an exact jet estimate $v_p(X-Y)=t$ with $t=0$ or $t\ge M$; and $u\le jt-\mathrm{tax}$.

*Proof.* For each $i$ choose $k$-th roots $a_i$ of $X_i$ and $b_i$ of $Y_i$, and use the two pairs $(a_i,b_i)$, $(\mathrm{mate}\,a_i,b_i)$ where $\mathrm{mate}\,a=-a$ if $k=2$ and $=a$ if $k=1$ (`roots`, :113); the index type becomes $\iota\times\mathrm{Bool}$. Let $R$ be the set of all $k$-th roots of all $X_i/Y_i$ together with their inverses (`envelope`, :61); $|R|\le 2|\iota|k$. No $r\in R$ is $0,\pm1$: $r=0$ forces $X_i=0$, $r=1$ forces $X_i=Y_i$, and $r=-1$ forces $X_i=-Y_i$ ($k=1$) or $X_i=Y_i$ ($k=2$) (`Family.avoids`, :50). $R$ is closed under inversion and, by `Family.map`, under every $\sigma$, so it is inverse-stable for any $w$. Fix a root $w$ of $s$ (`exists_root`, Shape.lean:27). Apply `Global` with $g'=g-\mathrm{loss}_F$ (prime sum $G-\mathrm{totalLoss}$, `sum_loss`, :24) and $\mathrm{cap}=0$:
(1) since $|\sigma a|^{2/n}=|\sigma a^k|^{2/(kn)}=|\sigma X|^{2/d}$ (`arch_pow`, :100), the archimedean hypothesis is exactly $\mathrm{arch}_F\le A$;
(2) at $p,\sigma$, `localPair` (:120), built on `Input.gain` (FiberLocal.lean:215), produces gains $f_{\rm true},f_{\rm false}$ for the two roots with $\mathrm{Local}$, $\mathrm{padMin}=0$ (because $\min(x,y)=0$, `Input.padMin`, :95) and $2(u_i-\mathrm{loss})\le f_{\rm true}+f_{\rm false}$; summing over $i$ gives $2|\iota|(g(p)-\mathrm{loss}(p))\le\sum$;
(3) $9+\mathrm{primeSum}(0)=9\le A$.
The conclusion is $G-\mathrm{totalLoss}\le A+\delta_s+\max(0,\log\frac{n|R|}2+\mathrm{budget}(q))$, and $\frac{n|R|}{2}\le nk|\iota|=d|\iota|$. ∎

*What `Input.gain` does* (FiberLocal.lean:137–262, summarised): if $t=0$ both roots are `inactive` with gain $-\mathrm{tax}-\mathrm{loss}$; if $t\ge M$ then $X,Y$ are units, $r^k\equiv1$ to depth $t$, so $r$ (and, for $k=2$, after "peeling the square", one of $\pm r$) is near $+1$ ("short flag") or $-1$ ("long flag"), and the `active` constructor applies with the score tests rescaled by $z=t-\mathrm{offset}/(1-1/M)$; the inequalities in `Valid` and a small per-prime table `Safe` (:119, checked by case split at :128) make the average gain at least $jt-\mathrm{tax}-\mathrm{loss}$.

Trace: `envelope`, `Family.avoids`, `arch_pow`, `roots`, `localPair`, `sum_loss`, `Fiber.bound` [follows Lean, read]; `Input.gain`, `active_scale`, `inactive`, `safe` [follows Lean, read in outline; their jet/peel lemmas from `Jets/` statement only]; `Global` [statement only].

**Lemma 2.4** (`on_PrimSum`, Cyclic/Rational.lean:67). Let $\mathrm{PS}(T,U,V)$, $\mathrm{Full}_m(T)$, $\mathrm{Full}_u(U)$, $\mathrm{Full}_v(V)$, $(m,j)$ Valid for $F$, $r\ge0$, $1\le ru+u/d$, $d\le v$, $A\ge9$ and $\log(U^{2/d}+V^{2/d})\le A$. Then
$$j\log T-r\log U\ \le\ A+\mathrm{expense}(F,1).$$

*Proof.* `signed` (:53): there are integers $X,Y$ with $|X|=U$, $|Y|=V$, $X-Y=T$, $X\ne-Y$ (the last because $U=V$ would force $U=V=1$, $T=2$, contradicting $\mathrm{Full}_m(T)$, $m\ge2$). The one-element family $(X,Y)$ is a Family (rational, so Galois-fixed). Take $g(p)=j\,v_p(T)-r\,v_p(U)$, with prime sum $j\log T-r\log U$. At $p$: $t=v_p(T)$, $x=v_p(U)$, $y=v_p(V)$, $\mathrm{tax}=r\,v_p(U)$. Then $\min(x,y)=0$ by coprimality (`ν_min`, :32); $t=0$ or $t\ge m$ by fullness (`ν_order`, :26); integers carry the exact jet estimate $v_p(DX)\ge v_p(X)-1$ (`JExact.intCast`); and "Pays" needs $\mathrm{tax}+x/d\ge1$ whenever $x>0$, which follows from $x\ge u$ and $1\le ru+u/d$ (for $U$) and from $y\ge v\ge d$ with tax $0$ (for $V$) (`pays_int`, :40). Apply Lemma 2.3 with $|\iota|=1$. ∎
Trace: `signed`, `ν_min`, `ν_order`, `pays_int`, `on_PrimSum` [follows Lean, read]; `JExact.intCast` [statement only].

### 2.2 The three bounds

**Theorem 2.5** (`rationalBounds`, Cyclic/Rational.lean:179; structure `RationalBounds`, RationalBounds.lean:14). From `Global Shape.Local`:
* **(c4_lt)** $\mathrm{PS}(T,U,V)$, all three 4-full $\Rightarrow\max(T,U,V)<2^{74}$.
* **(c6)** $\mathrm{PS}(T,U,V)$, $\mathrm{Full}_3(T)$, $\mathrm{Full}_5(U)$, $\mathrm{Full}_6(V)$ $\Rightarrow 0.40026\log T\le\log(U^{1/3}+V^{1/3})+3.002+\tfrac1{30}\log U$.
* **(c3_lt)** $\mathrm{PS}(T,U,V)$, $\mathrm{Full}_7(T)$, $\mathrm{Full}_3(U)$, $\mathrm{Full}_3(V)$, $\max(U,V)\le2T$ $\Rightarrow\max(T,U,V)<2^{112}$.

*Proof of c4* (`Fiber.c4`, :127). By symmetry (three permutations of `PrimitiveSum`) assume $T=U+V$, so $\max=T$. Suppose $T\ge2^{74}$. Fibre four, $m=u=v=4$, $j=0.54638$, $r=0$: rate conditions $1\le 0+4/4$, $4\le4$ hold. Take $A=\frac12(\log2+\log T)$: since $\sqrt U+\sqrt V\le\sqrt{2(U+V)}=\sqrt{2T}$, the archimedean bound holds, and $A\ge\frac{75}{2}\log 2\ge 9$. Lemma 2.4 and 2.2 give $0.54638\log T\le\frac12\log2+\frac12\log T+2.020$, i.e. $0.04638\log T\le \frac12\log 2+2.020$, contradicting $\log T\ge 74\log2$. ∎
*Recheck:* $0.04638\cdot74\log2-(\tfrac12\log2+2.020)=0.01239>0$.

*Proof of c3* (`Fiber.c3`, :149). Suppose $\max\ge 2^{112}$; then $2T\ge2^{112}$, i.e. $L:=\log2+\log T\ge112\log2$. Fibre three ($k=1$, so $a_i,b_i$ are the integers themselves and the field is generated by $\omega$ and $(X/Y)^{1/3}$), $m=7$, $u=v=3$, $j=0.70260$, $r=0$. $U^{2/3}+V^{2/3}\le 2(2T)^{2/3}$ gives $A=\log2+\frac23L\ge9$. Lemma 2.4: $0.7026(L-\log2)\le\log2+\frac23L+1.586$, contradiction. ∎
*Recheck:* margin $(0.7026-\tfrac23)112\log2-(1.7026\log2+1.586)=0.02344$.

*Proof of c6* (`Fiber.c6`, :101). Fibre six, $m=3$, $u=5$, $v=6$, $j=0.40026$, $r=1/30$ ($1\le\frac5{30}+\frac56$, $6\le6$), $2/d=1/3$, $A=\log(U^{1/3}+V^{1/3})$. If $A\ge9$, Lemma 2.4 with expense $\le3.002$ is the claim. If $A<9$: $T\le U+V$ and $(U+V)^{1/3}\le U^{1/3}+V^{1/3}$ (Mathlib `rpow_add_le_add_rpow`) give $\frac13\log T\le A$, so $0.40026\log T\le1.20078A\le A+0.20078\cdot9\le A+3.002$. ∎

How "prime sum" relates to radical/fullness: the left side $\sum_p(j\,v_p(T)-r\,v_p(U))\log p$ is the weighted height of $T$; fullness enters only locally, guaranteeing that every prime dividing $T$ does so to depth $\ge m$ (so the active local gain applies) and that the "Pays" condition holds at primes of $U,V$.

Trace: `c4`, `c3`, `c6`, `bitlog`, `rationalBounds` [follows Lean, read]; `rpow_add_le_add_rpow`, `Real.log_two_gt_d9` [statement only, Mathlib].

---

## 3. Degree six and degree twelve

**Theorem 3.1** (`degreeSix_of_global`, Cyclic/DegreeSixBound.lean:316; structure `DegreeSix`, DegreeSix.lean:25). Weights (DegreeSix.lean:13–23): short $i_4,i_5,i_7,i_{11}=0.22362,0.25609,0.28297,0.29906$; long $j_4,j_5,j_7,j_{11}=0.08986,0.11453,0.13496,0.14718$. If $\mathrm{PS}(A,J,C)$, $\mathrm{Full}_a(A)$, $\mathrm{Full}_b(J)$, $\mathrm{Full}_3(C)$ with $a,b\in\{4,5,7,11\}$, then
$$i_a\log A+j_b\log J\ \le\ \max\big(\tfrac13\mathrm{logHt}(A,J,C),10\big)+2.333.$$

*Proof.* `signed` (:300): integers $X,Y$ with $|X|=A$, $|Y|=J$, $Y-X=C$. Take $x^2=X$, $y^2=Y$ in $\bar{\mathbb Q}$, a cube root of unity $\omega$, shape hex, $q=4$, one pair $a=y+x$, $b=y-x$ (so $ab=C$), and $R=\{t,t^{-1}\}$, $t=(y+x)/(y-x)$ (`envelope`, :261: any $\sigma$ sends $x\mapsto\pm x$, $y\mapsto\pm y$, hence $t\mapsto t^{\pm1}$; $t\ne t^{-1}$ since $xy\ne0$; $|R|=2$). Let $L=\max(\mathrm{logHt}/3,10)$, $g(p)=i\,v_p(A)+j\,v_p(J)-\mathrm{vd}_{\rm hex}(p)$ (prime sum $i\log A+j\log J-\frac12\log3$), $\mathrm{cap}(p)=\frac23[p=2]$ (prime sum $\frac23\log2$).
*Archimedean* (`arch`, :230): $|y+x||y-x|=C$ and, by the parallelogram law, $\big(\frac{|y+x|+|y-x|}2\big)^2=\max(A,J,C)$; concavity of $r\mapsto r^{2/3}$ (Mathlib `concaveOn_rpow`) gives $\log(|y+x|^{2/3}+|y-x|^{2/3})\le\log2+\frac13\mathrm{logHt}\le\log2+L$.
*Local* (`local_estimate`, :180): four cases — $p\mid C$: inactive with gain $0$ (`at_C`, using $\mathrm{Full}_3(C)$); $p\mid A$: $t-1=2x/(y-x)$ is small, short active flag via `active` with `Rate` (:40); $p\mid J$: $t+1=2y/(y-x)$, long active flag; otherwise inactive with gain $0$. `Rate`$(\beta,M,i)$: $4\le M$, $2i\le1-2/M$, $2i\le\mathrm{score}(4,\mathrm{weightLog}(\mathrm{hex},\beta),1,1-2/M)$; `short`/`long` (:43–48) check the table.
*Size:* $9+\frac23\log 2\le\log2+L$ since $L\ge10$.
`Global` gives $i\log A+j\log J-\frac12\log3\le\log2+L+\delta_{\rm hex}+\max(0,\log3+\mathrm{budget}(4))$, and `overhead` (:307): $\log2+\frac12\log3+\max(0,\log3+\mathrm{budget}4)+\frac12\log3\le2.333$. ∎
*Recheck:* overhead $=2.3325209$; all eight `Rate` checks pass (e.g. $2i_5=0.51218\le0.5121901$, tight).
Trace: `signed`, `envelope`, `arch`, `overhead`, `degreeSix_of_global` [follows Lean, read]; `local_estimate`, `active`, `inactive`, `at_C` [follows Lean, read in outline; jet lemmas statement only]; `short`/`long` numerics [statement only].

**Theorem 3.2** (`degreeTwelve_of_global`, Cyclic/DegreeTwelveEstimate.lean:45; structure `DegreeTwelve`, DegreeTwelve.lean:14). If $\mathrm{PS}(T,N,Q)$, $\mathrm{Full}_3(T)$, $\mathrm{Full}_4(N)$, $\mathrm{Full}_4(Q)$:
* **(bound)** $\mathrm{logHt}\ge60\Rightarrow 0.2001\log T\le4.39+\frac13\log(\sqrt N+\sqrt Q)$;
* **(lt)** $\max(N,Q)\le2T\Rightarrow\max(T,N,Q)<2^{206}$;
* **(sharp)** $256N\le Q\Rightarrow\max(T,N,Q)<2^{191}$.

*Proof of (bound)* (`via_global`, DegreeTwelveBound.lean:192). Integers $X-Y=T$, $|X|=N$, $|Y|=Q$; $u^4=X$, $v^4=Y$, $i^2=-1$, $\omega$ a cube root of unity; shape hex, $q=31/8$. Four pairs indexed by $j\in\mathbb Z/4$: $a_j=i(\rho_j+v)$, $b_j=\rho_j-v$ with $\rho_j\in\{u,iu,-u,-iu\}$ (`rot`, DegreeTwelveLocal.lean:23). $R$ = all $i'(r+1)/(r-1)$ with $i'^2=-1$, $r^4=X/Y$ (`envelope`, :145), $|R|\le8$, avoiding $0,\pm1$ because $X\ne Y$ (`avoids`, :124), inverse-stable by `inv_ratio` (:138). $g(p)=0.2001\,v_p(T)-\mathrm{fee}(p)$ with $\mathrm{fee}=[p=2]+\frac12[p=3]$; $\mathrm{cap}=\frac23[p=2]$; $A=\mathrm{upper}=\log2+\frac13\log(\sqrt N+\sqrt Q)$ (`arch`, :77, again parallelogram law plus concavity of $r^{1/3}$, using $|i|=1$); size: `tall` (:103), $\mathrm{logHt}\ge60\Rightarrow9+\frac23\log2\le\mathrm{upper}$; local: `packet` (:52) via `packet_marked` ($p\mid T$, using $\mathrm{Full}_3(T)$) and `packet_unmarked` (DegreeTwelveLocal.lean:243, :297). `Global` plus `cost` (:188: $\log2+\delta_{\rm hex}+\max(0,\log12+\mathrm{budget}(31/8))+\log2+\frac12\log3\le4.39$, using $\frac{3\cdot 8}2=12$) gives the claim. ∎

*Proof of (lt), (sharp)* (`bits`, DegreeTwelveEstimate.lean:13). Let $M=\max$ and suppose $M\ge2^k$, $k\log2\ge60$. If $M\le rT$ and $N\le s^2M$, then $\sqrt N+\sqrt Q\le(s+1)\sqrt M$, $\log T\ge\log M-\log r$, and (bound) gives $(0.2001-\frac16)\log M\le4.39+0.2001\log r+\frac13\log(s+1)$, false if this is $<(0.2001-\frac16)k\log2$. (lt): $r=2,s=1,k=206$. (sharp): $r=256/255$ (from $255M\le256T$, using $Q\le T+N$ — `c_le` — and $256N\le Q$), $s=1/16$, $k=191$. ∎
*Recheck:* cost $=4.3881832$; (lt) $4.75975<4.77389$; (sharp) $4.41099<4.42628$.
Trace: `via_global`, `envelope`, `avoids`, `inv_ratio`, `arch`, `tall`, `cost`, `bits`, `degreeTwelve_of_global` [follows Lean, read]; `packet_marked`, `packet_unmarked`, `Packet.to_fin` [statement only]; `parallelogram_law_with_norm`, `concaveOn_rpow` [statement only, Mathlib].

---

## 4. `Pair.exclude`

**Theorem 4.1** (`Pair.exclude`, Pair.lean:220). Given `RationalBounds`, `DegreeSix`, `DegreeTwelve`: for reduced $i\le j\le k$ with $i\ge4$ or $j\ge5$, $\mathrm{Exclude}(i,j,k)$.

The proof splits (Pair.lean:223–231): $i\ge4$ → `allFour`; else $i=3$ and, since a reduced $j\ge5$ is an odd prime, $j=5$ or $j\ge7$ (`five_or_more`, :211); $(3,5,5)$ → `twoFifth`; $(3,5,k\ge7)$ → `oneFifth`; $(3,j\ge7,k)$ → `twoSeven`.

### 4.1 Height lemmas (Pair/Height.lean)

Write $H=\mathrm{logHt}(X,Y,Z)$; all use only $\log2>0.6931471803$ (Mathlib `Real.log_two_gt_d9`). Helpers: `half` (:29) $Z\le Y\Rightarrow H\le\log2+\log Y$; `gap_add` (:17) $\log x\le H',\ \log y\le H'-n\log2\Rightarrow\log(x+y)\le H'+2^{-n}$; `close` (:39) if $\log Z\le H-15\log2$ then $\log X,\log Y\ge H-0.001$; `root_bound` (:54) if $\log Z\le H-3n\log2$ then $\log(Y^{1/3}+Z^{1/3})\le H/3+2^{-n}$; `combo` (:66) is `DegreeSix` applied to $\mathrm{PS}(Y,Z,X)$ when $H\ge30$: $i_a\log Y+j_b\log Z\le H/3+2.333$.

**Lemma 4.2** (`bound357`, Height.lean:75). $\mathrm{PS}(X,Y,Z)$, $\mathrm{Full}_3(X),\mathrm{Full}_5(Y),\mathrm{Full}_7(Z)$, $Z\le Y\Rightarrow Y<2^{129}$, $Z<2^{99}$.
*Proof.* If $H<99\log2$ done. Else `combo` with $(i_5,j_7)$; with `half` this gives $\log Z\le H-15\log2$, so `close` applies. If $H\ge129\log2$, the same estimate (now with $\log Y\ge H-0.001$) gives $\log Z\le H-30\log2$, `root_bound` with $n=10$, and `c6` on $(X,Y,Z)$ gives $0.40026(H-0.001)\le\frac H3+2^{-10}+3.002+\frac H{30}$, contradiction. So $H<129\log2$, and `combo` then gives $\log Z<99\log 2$. ∎
*Recheck:* margins $0.347,\ 0.157,\ 0.000404,\ 0.0211$ (the $129$-bit step is very tight: $H\le 89.404$ vs $129\log2=89.416$).

**Lemma 4.3** (`bound375`, :92). Same with $\mathrm{Full}_7(Y),\mathrm{Full}_5(Z)$: $Y<2^{99}$, or $Y<2^{102}$ and $Z<2^{75}$.
*Proof.* If $H\ge99\log2$: `combo` $(i_7,j_5)$ + `half` give $\log Z\le H-21\log2$; `close`, `root_bound` ($n=7$) and `c6` on $(X,Z,Y)$ (with $\frac1{30}\log Z$ bounded by `combo`) give $H<102\log2$, then $\log Z<75\log2$. ∎
*Recheck:* margins $1.807,\ 0.00615,\ 0.0599$.

**Lemma 4.4** (`bound355`, :112). $\mathrm{Full}_3(X),\mathrm{Full}_5(Y),\mathrm{Full}_5(Z)$, $Z\le Y\Rightarrow Y<2^{191}$, $Z<2^{165}$.
*Proof.* If $H\ge165\log2$: `combo` $(i_5,j_5)$ + `half` give $2^8Z\le Y$; then `DegreeTwelve.sharp` on $\mathrm{PS}(X,Z,Y)$ (3-, 4-, 4-full) gives $H<191\log2$, and `combo` gives $\log Z<165\log2$. ∎
*Recheck:* margins $1.039,\ 0.362$.
Trace (4.2–4.4): all helpers [follows Lean, read]; `c6`, `DegreeSix.bound`, `DegreeTwelve.sharp` [statement only, from §§2–3].

### 4.2 The case $i\ge4$ (`allFour`, Pair.lean:105)

If $k=4$ then $i=j=k=4$ and `four` (:95) applies Mathlib's **`fermatLastTheoremFour`** (`Mathlib.NumberTheory.FLT.Four`) to whichever of the three equations holds. Otherwise $k\ge5$. `c4_lt` (with $\mathrm{Full}_4$ of $x^i,y^j,z^k$) gives all three $<2^{74}$. `cap` (:76): if $x^e<2^{m+1}$ and $e>m$ then $x=1$, so $x^e=x^{\min(e,73)}$; $73$ is prime, so the capped exponents are reduced (`capReduced`), still sorted, and lie in `exps` (`mem_exps`, :64; `exps lo hi` = $4,5,7$ and the numbers in $[lo,hi]$ prime to $2,3,5,7$, Ranges.lean:83). `rectFour` (Rectangles.lean:104) then excludes the point (`liftFour`, :54: if $x^4=y^4+z^k$, swap $x,y$ so the $j=4$ coordinate is nonnegative).

### 4.3 The sieve (`Pair/Ranges`, `Sieve`, `Verify`, `Rectangles`)

**Definition 4.5** (`Point`, SieveProof.lean:12; `Rect`, Rectangles.lean:79). $\mathrm{Point}(i,j,Z,y)$: $y\ne0$, $\gcd(Z,|y|)=1$, $|Z-y^j|=x^i$ with $x>0$. $\mathrm{Rect}(i,j,k,Y_0,Z_0)$: no Point$(i,j,z^k,y)$ with $z>0$, $|y|^j<Y_0$, $z^k<Z_0$ (and $y\ge0$ if $j=4$). `liftPoint` (Pair.lean:28) turns a primitive solution into such a Point (taking $y\to-y$ with $j$ odd when $x^i=y^j+z^k$).

**Proposition 4.6** (`verified : Run`, Verify.lean:19; `Run`, Ranges.lean:90). The kernel checks, by `decide +kernel` on each leaf, the conjunction of:
1. $\mathrm{Job}(i,j,\mathrm{exps}(\max(j,5),73),2^{74},2^{74})$ for $i\in\mathrm{exps}(4,73)$, $j\in\mathrm{exps}(i,73)$;
2. $\mathrm{Job}(3,j,\mathrm{exps}(j,103),2^{102},2^{102})$ for $j\in\mathrm{exps}(7,103)$;
3. $\mathrm{Job}(3,5,\mathrm{exps}(7,103),2^{75},2^{102})$;
4. `Wheel.check`$(z^k)$ for $k\in\mathrm{exps}(7,103)$ and all $z$ with $z^k<2^{99}$.

A `Job` (:72) fixes $(i,j)$, computes $\rho$ = integer $j$-th root guess of $Y_0$, checks $Y_0\le(\rho+1)^j$ (so $|y|\le\rho$), and for each $k$ and each $z$ with $z^k<Z_0$ (the leaf also checks $Z_0\le (2^{15})^k$, so $z<2^{15}$), runs `direct` (Sieve.lean:101) on the row $y\in[-\rho,\rho]$ (or $[0,\rho]$ for $j=4$): start from the bitmask with $y=0$ and $y=z$ removed (`initial`), intersect with the masks of $t$ for which $Z-y^j$ is a *signed* $i$-th power residue mod $q$ for each $q$ in `mods i` (e.g. $i=3$: $63,13,19,\dots,127$; `dots`, `table`, `basic`), then test each survivor exactly (`reject`: $y=0$, $Z=y^j$, $\gcd\ne1$, or $|Z-y^j|$ strictly between consecutive $i$-th powers). Soundness: `direct_ok` (SieveProof.lean:273) — a Point's bit survives every mask (`basic_bit`, `sift_bit`) and then fails `reject` (`reject_ok`); `job_rect` (Rectangles.lean:85) converts a `Job` into `Rect`.

**The wheel** (Wheel.lean; WheelProof.lean:220 `check_ok`). For the large $(3,5,k)$ rectangle ($|y|^5<2^{129}$, so $|y|\le M\cdot3755$ with $M=7\cdot9\cdot13\cdot19=15561$), $y$ is written as $y=Mt-\mathrm{bias}+d_{13}+d_9+d_7+d_{19}$ with $720\le t<8235$, $\mathrm{bias}=4479M$, using the Bézout identity $\frac M{13}+\frac M9+2\frac M7-9\frac M{19}=1$ (`wheel_decomp`, :83). Each digit $d_p=\frac Mp\,s$ ($s<p$) is restricted to `choices p Z`: those for which $Z-y^5$ is a signed cube mod $p$ and the gcd condition holds (`get_digit`, :50). The packed block is then sieved by the primes $31,\dots,181$ (`sieves`) with shifts implementing "add $d$" mod $q$ (`shift_spec`, :111), and survivors are tested exactly. `rectFiveLarge` (Rectangles.lean:118) = Rect$(3,5,k,2^{129},2^{99})$.
*Recheck:* $M=15561$, Bézout sum $=1$, $2^{129}\le(3755M)^5$, $2^{74}\le2^{75}$ and $2^{102}\le 2^{105}$.
Trace: `Rect`, `job_rect`, `batches_get`, `scan_get`, `split_get`, `each_get`, `rectFour/Seven/FiveSmall/FiveLarge`, `direct_ok`, `wheel_decomp`, `get_digit`, `check_ok` [follows Lean, read]; bit-level lemmas `row_bit`, `basic_bit`, `sift_bit`, `allBits_ok`, `extend_holds`, `first_holds` [statement only]; `verified` [statement only — kernel computation not replayed].

### 4.4 The signature $(3,5,5)$ and `Fifth.lower`

**Theorem 4.7** (`Fifth.lower`, Pair/Fifth.lean:14). If $x,y,z\in\mathbb Z\setminus\{0\}$, $x,y$ coprime and $x^5+y^5=z^3$, then $6954^3\le|x|+|y|$.

*Step 1: descent* (`descent`, FifthDescent.lean:236). There are $b\in\mathbb Z$, $d\in\{0,1\}$, $u\in\{0,1,2\}$ with **Conditions**$(x,y,b,d,u)$ (FifthBase.lean:15): $x+y=25^d b^3$, and for *every* commutative ring $R$ and $r\in R$ with $\phi(r):=1+r+r^2+r^3+r^4=0$ there is $a\in R$ with $x+ry=(r-1)^d(1+r)^u a^3$.
*Proof.* `sum_descent` (:38): if $5\nmid x+y$, $x^5+y^5=(x+y)c$ with $\gcd(x+y,c)=1$ (`factor`), so $x+y=b^3$ by Mathlib `Int.eq_pow_of_mul_eq_pow_odd_left`; if $5\mid x+y$, the cofactor has exactly one factor 5 and $x+y=25b^3$. In $K=\mathbb Q(\zeta_5)$ (`CyclotomicField 5 ℚ`), $\mathcal O_K$ is a PID (Mathlib `IsCyclotomicExtension.Rat.five_pid`); `ramified` (:71) removes the power of $\zeta-1$, `factor` shows the remaining factor of $x+\zeta y$ is coprime to its cofactor, and `exists_associated_pow_of_mul_eq_pow'` gives $x+\zeta y=(\zeta-1)^d v a^3$, $v$ a unit (`twist_assoc`, :104). Unit group: rank $1$, torsion order $10$ (Mathlib `NumberField.Units` Dirichlet unit theorem, `torsionOrder_eq`, `nrComplexPlaces_eq_totient_div_two`), so every unit is $g^m w^3$ (`generator`, :156); $1+\zeta$ is a unit that is not a cube, since under $\zeta\mapsto2\in\mathbb F_{31}$ it maps to $3$, a non-cube mod 31 (`noncube`, checked by `decide +kernel`), hence $v=(1+\zeta)^u w^3$ (`use_noncube`, :182). Finally $\mathbb Z[\zeta]$ maps to any $R$ with a root of $\phi$ (`universal`, :132). ∎

*Step 2: local obstructions.* `FifthSplit.lean`: for a prime $q\equiv1\pmod{15}$ and a primitive 5th root $r_0$ mod $q$, `check` (:39) enumerates $b\in\{0,1\}$ (scaling) and all $y\in\mathbb F_q$, and compares cubic characters ($a\mapsto a^{(q-1)/3}$) of $x+r y$ and $(r-1)^d(1+r)^u$ for $r=r_0,\dots,r_0^4$. `check_ok` (:71) shows $q$ divides a target ($xy$ if $d=u=0$; $b$ if $d+u=1$; $1$ if $u=2$). Results: `split00` (:130) $2607646983940621856686351\mid xy$ (product of $q\in\{31,61,181,211,241,421,571,691,751,1201\}$); `split01` $61\mid b$; `split10` $8401=31\cdot271\mid b$; `split02`, `split12`: impossible. `Divisibility.lean`: taking the relative norm to $\mathbb Z[\tau]$, $\tau^2+\tau-1=0$, gives $x^2+\tau xy+y^2=(2-\tau)^d(2+\tau)a^3$ (`norm_condition`, :31); exhaustive checks over $\mathbb Z/2,\mathbb Z/9,\mathbb Z/19$ give `other01` ($2,3,19\mid b$) and `other11` (impossible).

*Step 3* (`lower`). $b\ne0$ (else $y=-x$ and $z=0$). Cases $(d,u)$: $(0,0)$: if $|x|+|y|<6954^3$ then $0<|xy|\le6954^6<2.6\cdot10^{24}$, contradicting `split00`; $(0,1)$: $6954=2\cdot3\cdot19\cdot61\mid b$, so $|x+y|=|b|^3\ge6954^3$; $(1,0)$: $8401\mid b$, $|x+y|=25|b|^3\ge6954^3$; $(0,2),(1,1),(1,2)$: impossible. ∎
*Recheck:* the ten primes and $271$ are $\equiv1\pmod{15}$ with $\phi(\text{root})\equiv0$; their product is as stated; $6954^6=1.13\cdot10^{23}<2.61\cdot10^{24}$; $3$ is not a cube mod $31$.
Trace: `sum_descent`, `factor`, `ramified`, `twist_assoc`, `universal`, `generator`, `use_noncube`, `conclusion`, `descent`, `check_ok`, `bundle_ok`, `norm_condition`, `apply_checked`, `lower` [follows Lean, read]; `wheel_pass`, `split*`, `ck2/9/19`, `noncube` table [statement only — `decide +kernel`]; Mathlib results named above [statement only].

**Proposition 4.8** (`twoFifth`, Pair.lean:158; `twoFifth_sorted`, :129). $\mathrm{Exclude}(3,5,5)$.
*Proof.* WLOG $z^5\le y^5$. `bound355` gives $y^5<2^{191}$, $z^5<2^{165}$, hence $y<316\,000\,000\,000$ (as $2^{191}\le 316000000000^5$), $z<2^{33}$, so $y+z<6954^3=336282338664$. Each of the three equations becomes $X^5+Y^5=x^3$ with $\{|X|,|Y|\}=\{y,z\}$ (signs absorbed by odd 5th powers), contradicting `Fifth.lower`. ∎

### 4.5 The signatures $(3,5,k\ge7)$ and $(3,j\ge7,k)$

**Proposition 4.9** (`oneFifth`, Pair.lean:168). For reduced $k\ge7$, $\mathrm{Exclude}(3,5,k)$.
*Proof.* If $z^k\le y^5$: `bound357` → $y^5<2^{129}$, $z^k<2^{99}$. If $y^5\le z^k$: `bound375` on $\mathrm{PS}(x^3,z^k,y^5)$ → $z^k<2^{99}$ (so $y^5<2^{129}$ too) or $z^k<2^{102}$, $y^5<2^{75}$. Cap $k$ at $103$ (`cap`, $103$ prime), then `rectFiveLarge` or `rectFiveSmall`. ∎

**Proposition 4.10** (`twoSeven`, :189). For reduced $7\le j\le k$, $\mathrm{Exclude}(3,j,k)$.
*Proof.* `bound375` in either order (the larger term is $7$-full, the smaller $5$-full) gives $y^j,z^k<2^{102}$; cap both exponents at $103$; `rectSeven`. ∎
Trace (4.8–4.10, 4.1): `pos`, `liftPoint`, `liftFour`, `cap`, `capReduced`, `mem_exps`, `four`, `allFour`, `twoFifth*`, `oneFifth`, `twoSeven`, `five_or_more`, `exclude` [follows Lean, read]; `fermatLastTheoremFour` [statement only, Mathlib].

---

## Appendix: what each finite computation enumerates

| Lean | Enumerates | Bound |
|---|---|---|
| `Pair.Ranges.verified` part 1 | reduced $4\le i\le j\le k\le73$ ($k\ge5$), all $z$ with $z^k<2^{74}$, all $y$ with $\lvert y\rvert^j<2^{74}$ | terms $<2^{74}$ |
| part 2 | $i=3$, $7\le j\le k\le103$, $z^k<2^{102}$, $\lvert y\rvert^j<2^{102}$ | $2^{102}$ |
| part 3 | $(3,5,k)$, $7\le k\le103$, $z^k<2^{102}$, $\lvert y\rvert^5<2^{75}$ | — |
| part 4 (wheel) | $(3,5,k)$, $z^k<2^{99}$, $\lvert y\rvert\le 3755M$ via digits mod $13,9,7,19$ and sieve primes $31$–$181$ | $\lvert y\rvert^5<2^{129}$ |
| `FifthSplit` | $b\in\{0,1\}$, all $y\in\mathbb F_q$, $q\in\{31,\dots,1201\}$ and $271$ | — |
| `Divisibility` `ck2/9/19` | all $a,c,b\in\mathbb Z/q$ and $y$, $q=2,9,19$ | — |
| `noncube` | cubes in $\mathbb F_{31}$ | — |


---

# Part III. The spectral inequality and the cyclic bridge

*Fang & Fox Lemma Office. This is an exposition of OpenAI's Lean proof of Beal's conjecture (lean/OAI/NumberTheory/Beal, December 14, 2026). It is not a new proof. Every statement is traced to the Lean declaration it comes from. Paths are relative to `lean/OAI/NumberTheory/Beal/` unless they start with `Transcendence/` or `ExtendedRiemannHypothesis/` (both relative to `lean/OAI/NumberTheory/`). Nothing was built or run; I read source files and ran my own grep and import-closure scripts (`08_resolution_audit/paperproof/scripts/imp.py`).*

**Trace tags.**
- **[follows Lean, read]**: I read the proof body and the prose follows it step by step.
- **[outline from statements]**: I read the statements of the lemmas used and the top-level proof script, but not the lower proofs.
- **[summarized]**: I give the role of a component from its statement, docstring or import names only.

**Where Part III sits.** Part III covers three theorems, which are steps 2–4 of the proof map:
- `Spectral.inequality`, which proves the interface `SpectralInequality`.
- `Cyclic.localBridge`, which proves the interface `LocalBridge`.
- `Cyclic.global_of_spectral`, which derives the prime-sum bound `Global Shape.Local` from the first two.

The import closure of `SpectralBound/Inequality.lean` has 774 local files and 150,400 lines:

| Part of the closure | Lines |
|---|---|
| Beal | 72,310 |
| `Transcendence/` (214 files) | 69,513 |
| `ExtendedRiemannHypothesis/Price` | 7,230 |

By contrast, `Cyclic/Bridge.lean` takes `SpectralInequality` as a hypothesis, and its closure has only 23 files and 4,166 lines. So Sections 3–4 below are short and fully readable. Section 2 can only be a layered outline.

---

## 1. The statement

### Notation

- **Field and places.** $K$ is a number field with $d=[K:\mathbb Q]$. A finite place $v$ is a nonzero prime of $\mathcal O_K$ (`FinPlace K`, Transcendence/Arith/Place/Defs.lean:42). We write $p=p_v$ for the rational prime below $v$ (`resPrime`).
- **Weights and absolute values.** The weight of $v$ is $n_v=e_vf_v/d$ (`Place.weight`, Defs.lean:186). The absolute value $|\cdot|_v$ (`FinPlace.abv`, Defs.lean:110) extends $|\cdot|_p$, so $|p|_v=1/p$. A fixed embedding $\iota_v:K\to\overline{\mathbb Q}_p$ (`FinPlace.embedding`, Transcendence/Arith/Place/FixedEmbedding.lean:21) satisfies $|\iota_v x|=|x|_v$. Here $\overline{\mathbb Q}_p$ is Mathlib's `PadicAlgCl p` and $\mathbb C_p$ is `ℂ_[p]`.
- **Averages.** $\mathbb E_\sigma$ is the average over the $d$ ring maps $\sigma:K\to\mathbb C$.

**Definition 1.1 (jets; `Jet`, `VBound`, `JBound`, `JExact`; Jets.lean:15,21,29,34).**
- A *jet* is a map $D:\overline{\mathbb Q}_p\to\mathbb C_p$ with $|D(x+y)-Dx-Dy|\le\max(|x|,|y|)$ and $|D(xy)-xDy-yDx|\le|x||y|$. So a jet is a derivation up to an error of size one.
- $\mathrm{JBound}(x,c,d)$ means $|x|\le p^{-c}$ and $|Dx|\le p^{-d}$ for every jet $D$.
- $\mathrm{JExact}$ is the same, except that $|x|=p^{-c}$ exactly.

These encode the "two layers" of the companion paper: an ordinary valuation and a first-order lift.

**Definition 1.2 (band; `Band`, Band.lean:10).** A band is $I=[\ell,h)$ with $0<\ell<h$. Its quantities are:
- $\mathrm{len}\,I=\log(h/\ell)$, the mass of $du/u$ (line 48);
- $\mathrm{width}\,I=1/\ell-1/h$, the mass of $du/u^2$ (line 59).

**Definition 1.3 (flag; `Flag`, Spectral.lean:23).** A flag $F$ consists of:
- a matrix $\binom{\alpha}{\beta}\in SL_2(\mathbb Z)$ with rows $\alpha,\beta$;
- reals $w\ge0$ (the weight), $c\ge0$ and $d\le c$, all in units of $\log$.

For $z\in R^2$ the flag defines (lines 41–48):
- $\mathrm{cross}(z)=\alpha_0z_1-\alpha_1z_0$;
- $\mathrm{pivot}(z)=z_0\beta_1-z_1\beta_0$;
- $\mathrm{slope}=\mathrm{cross}/\mathrm{pivot}$.

Then $z=\mathrm{pivot}(z)\,\alpha+\mathrm{cross}(z)\,\beta$ (`Flag.coords`, Spectral/Basic.lean:61). So $[z]=[\alpha+t\beta]$ with $t=\mathrm{slope}(z)$, and $\mathrm{cross}(z)=0$ iff $z$ lies on the line $K\alpha$.

Three further notions (Spectral.lean:53, 59–61, 64–66, 68):
- **Fits.** $F$ *fits* $z\in K^2$ at $v$ if $\mathrm{pivot}(z)\neq0$ and $\mathrm{JBound}(\iota_v\,\mathrm{slope}(z),\,c/\log p,\,d/\log p)$. That is, $|t|_v\le e^{-c}$ and every jet of $\iota_v t$ is at most $e^{-d}$: $z$ is $v$-adically close to the line $[\alpha]$, to first order.
- **Local gain.** $\psi_F(I)=\int_I\min\{w,\;2c/u-w,\;d/u\}\,\frac{du}{u}$. The Lean measure is `volume.map exp`, which is $du/u$ on $(0,\infty)$.
- **Flag fee.** For an invertible $2\times2$ complex matrix $M$, $\mathrm{fee}_F(M)=\tfrac14\log|\det M|+\tfrac12\log|\alpha M^{-1}\alpha^{T}|$. When $\det M=1$, this is the log-length of $\alpha$ in the metric $\operatorname{adj}M$.
- **Null.** $F$ is null if $w=c=d=0$.

**Definition 1.4 (stability, $\delta$, $\theta$; Spectral.lean:72, 77, 81).** Let $I$ be a band and $v\mapsto F_v$ a family of flags.
- $\mathrm{Stable}(I,F)$: there is $\rho>\mathrm{width}\,I$ such that for every nonzero $z\in K^2$,
$$\rho\le\textstyle\sum_v n_v\,\epsilon_v(z)\,w_v/2,\qquad \epsilon_v(z)=-1\text{ if }\mathrm{cross}_{F_v}(z)=0,\ +1\text{ otherwise}.$$
Equivalently, the flag mass $\sum_{v:[\alpha_v]=\ell}n_vw_v$ on every line $\ell$ is at most $\tfrac12\sum_vn_vw_v-\rho$.
- $\delta_v(z)=-\log\max(|z_0|_v,|z_1|_v)$.
- With $q=h/\ell$,
$$\theta(I)=\tfrac12\Bigl(1-\gamma+\tfrac{q}{q-1}\log q-\log(q-1)\Bigr)-\tfrac12\log(2\pi e)=\tfrac12\bigl(\mathcal H(q)-\gamma-\log 2\pi\bigr),$$
where $\mathcal H(q)=\frac{q\log q}{q-1}-\log(q-1)$ and $\gamma$ is Euler's constant. (The second form is my algebra. It matches the diagonal term $\mathcal H(T_I)-\Gamma_0$ of the companion paper's $C_P$.)

**Definition 1.5 (spectral input; `Input K`, Spectral.lean:88).** An input $s$ consists of:
1. a band $I$;
2. a nonzero $x\in\mathcal O_K^2$;
3. flags $F_v$ that fit $x$ at every $v$, form a stable family, and are null for all but finitely many $v$;
4. $m\in\mathbb N$ and a matrix $L\in M_{(m+2)\times 2}(\mathcal O_K)$, together with $\mathrm{slot}:\mathrm{Gal}(K/\mathbb Q)\to\text{rows}$ such that $L_{\mathrm{slot}\,\tau}=\tau(x)$, and whose last two rows are zero.

So $L$ contains every Galois conjugate of the row $x$, plus arbitrary padding. Since $L_{\mathrm{slot}\,\tau}=\tau(x)\neq0$, slots land in the first block (`slot_ne_zero`, Spectral/Basic.lean:203). From $s$ one defines (Spectral.lean:108–119):
$$\Xi_\sigma=I_2+T_\sigma^{*}T_\sigma\ (T_\sigma=\sigma(L)),\qquad j=\mathbb E_\sigma\tfrac12\log\det\Xi_\sigma,\qquad S_v=\mathbb E_\sigma\,\mathrm{fee}_{F_v}(\Xi_\sigma),\qquad \delta_v=\delta_v(x).$$

What these quantities mean:
- $\Xi_\sigma$ is the Gram matrix of the conjugate rows, shifted by the identity.
- $j$ is an archimedean log-volume of the whole Galois orbit of $x$.
- $S_v$ is the archimedean height of the flag line $\alpha_v$, measured in the metrics $\Xi_\sigma$.
- $\delta_v\ge0$ (`δ_nonneg`, Spectral/Basic.lean:210) measures how far $x$ is from primitive at $v$.

**Definition 1.6 (`SpectralInequality`, Spectral.lean:121–131).** `SpectralInequality` states: for every number field $K$ that is Galois over $\mathbb Q$ and totally complex, and every input $s$,
$$\boxed{\ \sum_v n_v\bigl(\psi_{F_v}(I)+2\,\mathrm{width}(I)\,\delta_v-w_vS_v\bigr)\;\le\;\mathrm{width}(I)\,\bigl(j+2\,\mathrm{len}(I)+4\,\theta(I)\bigr).\ }$$
The sum has finite support (`finite_psi`, `finite_δ`, `finite_w`, Spectral/Basic.lean:224–230).

*Interpretation (not used by Lean).* This is a specialization of Theorem 2.1 ("Absolute spectral height inequality") of the companion paper:
- There is a single band of constant order one.
- The mark is $[x]$, with its Galois conjugates.
- The flag height $h(\alpha_v)$ is replaced by $S_v$.
- Both sides are doubled.

The Lean docs state that the Lean proof differs from the Beal paper, so the dictionary is heuristic only.

Trace: `Spectral.lean:23–131`, `Band.lean`, `Jets.lean`, `Transcendence/Arith/Place/Defs.lean`, `Spectral/Basic.lean` [follows Lean, read].

---

## 2. Architecture of `Spectral.inequality`

**Theorem 2.0 (`Spectral.inequality`, SpectralBound/Inequality.lean:21).** `SpectralInequality` holds.

*Proof script (read in full).* The script introduces $K$ and $s$. It then installs proved "law" instances:
- `Cone.costs`;
- `bose` and `univBose`;
- `profiles`;
- `Degree.penaltyTheory`.

It then:
1. obtains a pricing system `P : System K` from `WindowPrice.from_inputs Gauss.existence WindowPrice.sensorFormula K`;
2. installs `Jets.jets K : JetAPI K`;
3. forms `SpectralBound.source P s (NeutralSubstitution.rule PrimeEstimate.result P s)`;
4. closes with `SpectralBound.bound PrimeEstimate.result h (Calibration.calibrate s P)`.

**The totally complex hypothesis is unused.** The `IsTotallyComplex K` instance is introduced as `_`, and no lemma called needs it. By grep, under `Beal/` the word appears only in Spectral.lean and in Cyclic/. So the proof actually works for every Galois $K$.

Trace: `Inequality.lean:21–31` [follows Lean, read].

### The objects of the proof

The proof never speaks of $x$ directly. Instead it compares *prices of measurement tests*. Each object below is [summarized] from its definition and docstring.

- **Test** (`WindowPrice/Test.lean`). A finite multiset of weighted commands, each one of two kinds:
  - a *tap*: ask for an integral signal modulo $m$, or exactly;
  - a *window*: a jet reading on a frequency band.
- **TestPrice** (`WindowPrice/TestPrice.lean:22`). An oracle $t\mapsto\mathrm{cost}(t)\in\mathbb R$. Its docstring says it is "emphatically not additive."
- **System** (`WindowPrice/System.lean:18`). A cold price $C$ and warm prices $W_{v,\kappa}$, one for each place $v$ and temperature $\kappa>0$, satisfying:
  - transfer: $C$ is simulated by temperature-0 labs, and $W_{v,\kappa}$ by labs at $v$ and temperature $\kappa$;
  - homogeneity: $C(\lambda t)=\lambda C(t)$;
  - domination: $W_{v,\kappa}(t)\le C(t)$ for pure tests;
  - the **product formula** (line 138):
$$\sum_{v\in s}n_v\bigl(C(t)-W_{v,\kappa}(t)\bigr)\le C(t^{\text{disc},\kappa})-C(t)+\kappa\,\mathrm{fee}(t).$$
- **ScaledModel** (`ScaledModel.lean:18`). A "lab": an ultraproduct of $p$-adic local models in which $K$ is embedded with $|x|\mapsto|x|_v^{t_i}$, where $b_it_i\to\kappa$.

The architecture is the classical local–global pattern:
- local lower bounds say that the gain at $v$ shows up as a warm saving $C-W_v$;
- the product formula bounds the total saving;
- a calibration computes the cold costs in terms of $j$, $\mathrm{len}$ and $\theta$.

### Level 1: the closing argument

**Lemma 2.1 (`bound_iff`, SpectralBound/Discriminant.lean:59; `Scene.sum_charge`, :72).** Define:
- $\mathrm{summand}_v=\psi_v+2\,\mathrm{width}\,\delta_v-w_vS_v$;
- $\mathrm{charge}_v=d\cdot\mathrm{summand}_v-2\,\mathrm{width}\log|\mathrm{disc}_K|_v$;
- $T_L=d\sum_vn_v\,\mathrm{summand}_v+2\,\mathrm{width}\cdot d\cdot\mathrm{lrd}$;
- $T_R=d\,\mathrm{width}(j+2\mathrm{len}+4\theta)+2\,\mathrm{width}\cdot d\cdot\mathrm{lrd}$.

Here $\mathrm{lrd}=\log|\mathrm{disc}_K|/d$ is the log root discriminant. Then:
1. $s.\mathrm{Bound}\iff T_L\le T_R$.
2. For any finite set of places outside of which the flags are null, $\delta=0$ and $|\mathrm{disc}|_v=1$, one has $\sum_{v\text{ in the set}}n_v\,\mathrm{charge}_v=T_L$.

*Proof.* Part 1: multiply by $d>0$ and add the same term to both sides. Part 2: the product formula $\sum_vn_v\log|\mathrm{disc}|_v=-d\cdot\mathrm{lrd}$ (`total_log`, Weighted.lean:107, which rests on Mathlib's `NumberField.prod_abs_eq_one` through `Place.product_formula`). Such a set exists by `exists_covers` (Discriminant.lean:126). ∎

Trace: `bound_iff`, `Scene.sum_charge`, `total_disc`, `total_log`, `exists_covers` [follows Lean, read].

**Theorem 2.2 (`SpectralBound.bound`, SpectralBound/GlobalEstimate.lean:99).** Assume:
- `PrimeEstimate.Result`;
- `Source s C`: a scene $z$ such that every "ready" calibration state admits warm prices $W$ with a comparison `Record`;
- `Calibrated s C`.

Then $s.\mathrm{Bound}$ holds.

*Proof.*
1. By Lemma 2.1 it suffices to show $T_L\le T_R+\mathrm{pen}(z)\,r^{-500}$ for all large rates $r$. Here a `Rate` is an integer base $\ge e^{10^{30}}$ together with its powers (`Rate.lean:31`). Then let $r\to\infty$.
2. For each $r$, calibration supplies a rate $g$ and a state $S$ that is `Good` with accuracy $\varepsilon=r^{-500}$ (`Calibration/Calibrated.lean:43,70`).
3. `eventually_ready` (GlobalEstimate.lean:20) makes $S$ `Ready`, so the source gives $W$ and a `Record`.
4. `eventually_balanced` (:84) supplies the error and solvency bounds. These use the PNT through `Echo.eventually_clear`, together with the fee bounds `State.eventually_fee` and `eventually_old_fee` (Calibration/Fee.lean:17,27). Those fee bounds are where $\theta$ and $\mathrm{lrd}$ enter.
5. The resulting `Settled` record yields Theorem 2.3. ∎

Trace: `bound`, `eventually_ready`, `eventually_margin`, `eventually_solvent`, `eventually_balanced` [follows Lean, read]; the `rates` arithmetic [outline from statements].

**Theorem 2.3 (`Settled.bound`, SpectralBound/TotalCost.lean:128).** $T_L\le T_R+\mathrm{pen}\cdot\varepsilon$.

*Proof (read).* Write $\Delta_v(\cdot)=\mathrm{cost}_C(\cdot)-\mathrm{cost}_{W_v}(\cdot)$, normalized by `denom`. Three inequalities combine:
- **Small places** (`near_lower`, :106). For each $v$ in the small set,
$$n_v\,\mathrm{charge}_v-(3n_v+1)\varepsilon\le n_v\bigl(\mathrm{cost}_C(\text{pure})-\mathrm{cost}_{W_v}(\text{flag}_v)\bigr).$$
  This is a linear combination of five facts: the calibrated reserve `good.sharp`, `record.archive`, `record.archivePlus` with `balanced.oldFee`, `record.exchange`, and `mixed_lower`. The last uses the *recession* step `recede` (:72), which lowers marker depth along a convex path.
- **Large primes** (`far_lower`, :87, with `balanced.solvency`). Above a finite set $P$ of large primes, disjoint from the small set,
$$\text{backlog}-\varepsilon\le\sum_{v\mid P}n_v\,\Delta_v(\text{pure}).$$
- **Global** (`record.neutral` with `neutral_rhs`, :119). The sum of the two left sides is at most
$$\mathrm{cost}_C(\text{pure}_{t-\mathrm{width}})-\mathrm{cost}_C(\text{pure}_t)+\kappa\,\mathrm{fee}/\mathrm{denom}\le T_R+\text{backlog}+(2+4d\,\mathrm{width})\varepsilon.$$
  The first step is the product formula with flag substitution. The second uses the calibration estimate `good.pure`, which yields $\mathrm{width}\cdot d(j+2\mathrm{len})$ and $-2\,\mathrm{width}\cdot b$, and `balanced.fee`, which yields $4d\,\mathrm{width}(\mathrm{width}_S+\mathrm{lrd}/2+\theta)$.

Adding the three and using Lemma 2.1 gives the claim. ∎

Trace: `Settled.bound`, `near_lower`, `far_lower`, `mixed_lower`, `recede`, `neutral_rhs`, `margin_identity` [follows Lean, read]; their inputs `Good`, `Balanced`, `Record` [outline from statements].

### Level 2: the four inputs to Theorem 2.2

**Theorem 2.4 (`SpectralBound.source`, SpectralBound/WarmComparisons.lean:218).** Given a system $P$ and a neutral-substitution rule for $(P,s)$, with `JetAPI K` and `Profiles` available, `Source s P.C` holds.

*Outline.*
- `exists_prepared` (Setup.lean:29) chooses the scene: the small set, $t$, $U$, a marker depth, local losses and a modulus $M$. It uses `JetAPI.flagOverlap`.
- `record` (:178) then fills each field of `Record` from a different source:

| Field of `Record` | Comes from |
|---|---|
| `neutral` | the Rule (Thm 2.5) |
| `archive` | system domination |
| `archivePlus` | the product formula on a pure test |
| `recession` | `P.recession_add` |
| `near`, `far`, `exchange` | lab estimates `near_lab`, `far_lab`, `exchange_lab` (Markers.lean:48,99; Exchange.lean:44), transported to $W_v$ by `transfer_price` |

Trace: `source`, `record`, `supply`, `slot_request` [follows Lean, read]; `near_lab`, `far_lab`, `exchange_lab`, `exists_prepared` [outline from statements].

**Theorem 2.5 (`NeutralSubstitution.rule`, NeutralSubstitution.lean:44; definition `Rule`, NeutralSubstitution/Rule.lean:29).** Assume `PrimeEstimate.Result` and $K$ Galois. Then for every pure test $T$, large signal family $Y$, $\kappa,\delta>0$ with local supply at almost all $v$, and disjoint finite sets $S\supseteq\{w_v\neq0\}$ and $H$:
$$\sum_{v\in S}n_v\bigl(C(T+Y_0)-W_{v,\kappa}(T+Y^{\text{flag}}_v)\bigr)+\sum_{v\in H}n_v\bigl(C(T+Y_0)-W_{v,\kappa}(T+Y_0)\bigr)\le C(T+Y_{\mathrm{width}})-C(T+Y_0)+\kappa\,\mathrm{fee}(T).$$
This is the product formula in which exact taps can be replaced locally by flag taps.

*Outline.* By continuity of $d\mapsto C(T+Y_d)$, it suffices to prove the inequality at discount $d<\mathrm{width}$. For such $d$, `selection` (NeutralSubstitution/Balance.lean:26) uses the PNT and Frobenius elements to choose a large prime $p$ and auxiliary data whose fee is at most $\varepsilon$. Then the system product formula applies.

Trace: [outline from statements]; the Balance/LocalBoxes files [summarized].

**Theorem 2.6 (`Calibration.calibrate`, Calibration/Calibrate.lean:22).** `Calibrated s P.C` holds. That is, for $\mathrm{width}<t<U$ with $w_v/2<t$ and $t+w_v/2<U$, and for every finite set and modulus $M$, eventually in the rates $r,g$ there is a packet state $S$ that is `Good` with accuracy $r^{-500}$.

The key clause of `Good` is
$$\mathrm{cost}(\text{pure}_{t-\mathrm{width}})\le\mathrm{cost}(\text{pure}_t)-\mathrm{width}\bigl(2b-d(j+2\mathrm{len})\bigr)+\varepsilon .$$
This is where the archimedean quantity $j$ enters.

*Outline.* The proof is `Tree.calibrate` (TreeSelect.lean:291), applied to:
- `Width.of_saturated` (through `Segre.saturated`);
- `sweepUpper`, `movesAPI`, `polar` and `taper`.

Trace: [summarized] (Calibration/ 6.0k lines, Width/ 2.9k, Segre/ 1.9k not expanded).

**Theorem 2.7 (`WindowPrice.from_inputs`, WindowPrice/Existence.lean:185).** Assume the law classes, `Gauss.Existence` and `SensorFormula`. Then every number field $K$ has a `System K`. The base place is a place over 2.

*Outline.*
1. Apply `Gauss.Existence` to $K\to\overline K$ to get a Gauss system $S$.
2. Build a zoom (`Gauss.exists_zoom`).
3. Build a sheet and then a system (`exists_system_of_sheet`, ProtocolBounds.lean:141).

A Gauss system (`Gauss/System.lean:65`) is an "arena" of generic variables $x_{r,n}$ with $|x_{r,n}|=e^{-r}$. It carries a cold price with trivial absolute value on the image of $K$, and thermal labs with $|i(x)|=|x|_v^{t}$. Its validity (`Gauss/Valid.lean:66`) includes a polynomial product formula `pf`.

Trace: `from_inputs` [follows Lean, read]; the zoom and sheet construction [summarized].

### Level 3: where `Transcendence/` is used

**Theorem 2.8 (`Gauss.existence`, Gauss/Existence.lean:111).** The proof is `exists_core` (Gauss/ConstantTensors.lean:14) followed by a validity check. The check combines concentration (`Costs.concentration`) with the stage limit. `exists_core` rests on:

> **Theorem 2.9 (`ColdPrice.exists_pf`, ExtendedRiemannHypothesis/Price/Global.lean:20).** For every algebraic extension $A$ of $\mathbb Q$ of characteristic 0, there is one cold price $H$ on tensors over $A$ with the product formula (`ProductFormula`, ExtendedRiemannHypothesis/Price/ProductFormula.lean:74–85), stated as follows.
>
> Let $F\subset A$ be a number field and $T\ne0$ an integral tensor over $F$ in a planar layout. Then for every finite set $s$ of places and every $t>0$, there are thermal samples $P_v$. Each $P_v$ is a "plane price" with $|i(x)|=|x|_v^t$ that is bounded above by $H$ on locally integral tensors. They satisfy
> $$0\le\sum_{v\in s}n_v\bigl(P_v(T)-H(T)\bigr)+t\sum_{w\mid\infty}n_w\log\|T\|_w .$$

A **price** (`Price`, ExtendedRiemannHypothesis/Price/Defs.lean:40–72) is a log-norm on tensors placed at sites in the plane, with these properties:
- it is additive under tensor product;
- it shifts by $\log|c|$ under scaling by $c$;
- it is monotone under contraction by kernels of norm at most 1;
- on block sums it obeys a LogSumExp law at the "width" $W(s)$ of the site set (`Transcendence/Tensor/Flat`).

This is the "simultaneous adelic comparison" of the companion paper.

Its proof chain is `Price.localProductFormula` ← `Envelope.localProductFormula_of_height` ← `Height.exists_price` ← `TensorHeight.heightObstruction` (ExtendedRiemannHypothesis/Price/TensorHeight.lean:47). The last of these assembles results from:
- Transcendence/Tensor/{Diagonal, WireGeometry, Tropical, Robust} (crossing and price-geometry estimates);
- Transcendence/Arith/Geometry/Transference;
- Transcendence/Schanuel/{TensorPrice, TensorHeight, Cube} ("cube amplification").

The closure of `ColdPrice.exists_pf` contains about 63.6k of the 69.5k Transcendence lines: Tensor 37.4k, Schanuel 10.4k, Arith 9.1k, Shared 6.0k. Transcendence is also used directly in three places:
- Cone/ and Gauss/ import `Tensor.Flat.Geometry` and `Tensor.Layout.Restrictions`;
- Jets/PrismTensor imports `Curves.Cover.Splitting`;
- Degree/ imports `MatrixApprox` and `Shared.PolyAction`.

Trace: `Gauss.existence`, `exists_core`, `exists_pf`, `exists_price`, `heightObstruction` [outline from statements]; everything below them [summarized].

**Remaining laws (all [summarized]).** Each of the following is a `Prop` class or structure, proved by a named theorem:

| Law | Proved by | Content |
|---|---|---|
| `Costs` | `Cone.costs` (Cone.lean:11) | 27 laws of cone prices: ordinary price, rear limits, tap and copy costs, slides, wires, concentration |
| `Bose` | `bose` (Bose/Existence.lean:15) | radial measures and the seed law |
| `UnivBose` | `univBose` (Bose/Existence.lean:20) | |
| `Profiles` | `profiles` (Profile/Existence.lean:10) | |
| `PenaltyTheory` | `penaltyTheory` (Degree/Penalty.lean:68) | |
| `SensorFormula` | `sensorFormula` (Sensor/Main.lean:17) | asymptotic cost of the archimedean sensors; where $\theta$ originates |
| `JetAPI K` | `Jets.jets` (JetBounds/LocalJets.lean:16) | taper, sweep, flag overlap and Frobenius laws; built from prisms over Fontaine's $A_{\inf}$ (`Jets/Prism*`, `FontaineWitt`) |
| `PrimeEstimate.Result` | `PrimeEstimate.result` (PrimeEstimate/Main.lean:220) | see below |

`PrimeEstimate.Result` gives three estimates:
- $|\vartheta(e^x)-e^x|\le e^{x-c\sqrt x}$;
- Mertens on short log-intervals with error $e^{-c\sqrt x}$;
- a prime with $\log p\in(x,x+e^{-c\sqrt x})$.

It is proved from scratch with contour integration, Borel–Carathéodory and Fourier inversion from Mathlib.

---

## 3. The local bridge

**Notation (`Shape`, Cyclic/Cover.lean:14–44).** There are two shapes:

| Shape | $n$ | $e$ | Root equation | $\delta_s=\log\sqrt{4-e^2}$ |
|---|---|---|---|---|
| square | 2 | 0 | $\omega^2+1=0$ | $\log2$ |
| hex | 3 | 1 | $\omega^2+\omega+1=0$ | $\log\sqrt3$ |

For a root $\omega$ (`Root`), define
$$\mathrm{row}(\omega,z)=(1-z,\;\omega+(\omega+e)z).$$
Note that $-\omega-e=\omega^{-1}$ is the other root.

Local valuation data (Cyclic/Local.lean:88–110):
- $\mathrm{wild}(p)=[p=n]$;
- $v_d(p)$ is $\mathrm{wild}(p)$ for the square and $\mathrm{wild}(p)/2$ for hex. It is the valuation of $\det=2\omega+e$, since $(2\omega+e)^2=e^2-4$.
- $v_f(p,\text{short})$ is $v_d$ if short; if long, it is $v_d/2$ for the square and $0$ for hex.
- $\mathrm{depth}(p,b,m)=m-\mathrm{wild}+v_d-2v_f$.
- $\varepsilon_b=+1$ if $b$ is short and $-1$ if long.
- $\mathrm{score}(q,\sigma,c,d)=2\bigl(e^{-\sigma/2}\sqrt q\sqrt{d(2c-d)}-c\bigr)/(q-1)$.
- $\mathrm{weightLog}$ takes four values: square short $0$, square long $\tfrac12\log2$, hex short $\tfrac14\log\frac43$, hex long $\tfrac14\log12$.

Flag data (Cyclic/LocalBridge.lean:14–35):
- The penalty of a flag with $\alpha=(a,b)$ is $\mathrm{pen}(F)=\tfrac12(\log(a^2+eab+b^2)+\log2-\delta_s)$.
- $\mathrm{corr}(\omega,z)=\log\max(1,|z|)-\log\max(|\mathrm{row}_0|,|\mathrm{row}_1|)$.
- The frequency band is $\mathrm{freq}(q)=[q^{-1},1)$, with $\mathrm{len}=\log q$ and $\mathrm{width}=q-1$.

**Definition 3.1 (`Credible`, LocalBridge.lean:22).** $\mathrm{Credible}(F,\sigma,q,g)$ means:
1. $(q-1)g\le\psi_F(\mathrm{freq}\,q)-w\sigma$;
2. $w>0\Rightarrow\sigma\ge0$;
3. $w\le\sqrt q\,e^{-\sigma/2}c$;
4. $(q-1)g\le2(1-q^{-1/2})w$.

**Definition 3.2 (`Shape.Local`, Cyclic/Local.lean:113).** $\mathrm{Local}(s,p,q,x,\text{gain})$ holds in one of three cases:
- *inactive.* $\mathrm{JExact}(x,m,m-D)$ with $D\ge0$, and gain $\le\min(-v_d,\;v_d-\mathrm{wild}-D+|m|/n)$.
- *active (b,c,d).* $\mathrm{JBound}(x-\varepsilon_b,m,m-1)$ with $v_d<m-\mathrm{wild}$, $c\le\mathrm{depth}$, $d\le\mathrm{depth}-1$, $0\le d\le c$, and gain $\le2v_f+\mathrm{score}(q,\mathrm{weightLog}\,b,c,d)$.
- *light (b).* As in the active case, but gain $\le2v_f+\min(0,\mathrm{depth}-1)$.

**Theorem 3.3 (`Cyclic.localBridge : LocalBridge`; statement LocalBridge.lean:37, proof Cyclic/LocalEstimate.lean:88).** Let $s$ be a shape, $p$ a prime, $q>1$, $d\in\mathbb R$, and $\omega,z,t\in\overline{\mathbb Q}_p$. Assume $\omega$ is a root, $z^n=t$, $t\notin\{0,\pm1\}$, and $\mathrm{Local}(s,p,q,t,d)$. Then:
1. $\mathrm{corr}(\omega,z)\le v_d(p)\log p$;
2. there is a flag $F$ that fits $\mathrm{row}(\omega,z)$ locally, with $\mathrm{Credible}(F,\mathrm{pen}F,q,\;d\log p-2\,\mathrm{corr})$;
3. $w_F>0\Rightarrow\mathrm{cross}(\mathrm{row})\ne0$;
4. if $p\ne n$ and $|t-1|=|t+1|=1$, then $d\le0$, and $d=0$ forces $F$ to be null.

*Proof.* Substitute $t=z^n$. The goal is exactly `Witness` (LocalWitness.lean:49). Treat the three cases of Local separately.

*Inactive case* (`witness_inactive`, LocalInactive.lean:124).
1. From $\mathrm{JExact}(z^n,m,m-D)$ and $v_p(n)=\mathrm{wild}$, get $\mathrm{JExact}(z,\,m/n,\,m/n-D-\mathrm{wild})$ (`JExact.of_pow`).
2. `row_depth` gives $b$ with $\min(0,t)\le b\le\min(0,t)+v_d$. Both row coordinates have valuation at least $b$, and one has valuation exactly $b$. This uses the identities $\det\cdot\mathrm{row}$ in terms of $1$ and $z$.
3. Take $F=\mathrm{id}$ if $\mathrm{row}_0$ is exact, so the pivot is $\mathrm{row}_0$ and the cross is $\mathrm{row}_1$. Otherwise take $F=\binom{0\ 1}{-1\ 0}$.
4. The Wronskian $\mathrm{row}_0\,D\mathrm{row}_1-\mathrm{row}_1\,D\mathrm{row}_0$ equals $\det(\omega)\,Dz$ plus error terms controlled by the jet bounds for $\omega$ and $\omega+e$ (`Root.jet`, LocalRoot.lean:91). It has valuation at least $2\min(0,t)+g$ (`wronskian`).
5. Hence $\mathrm{JBound}(\mathrm{slope},0,g-2a)$ with $a=b-\min(0,t)$ (`JBound.of_wronskian`). By `corr_eq` (LocalWitness.lean:60), $\mathrm{corr}=a\log p$.
6. Close with `Witness.zero` (:77), using the flag with $w=c=0$ and $d'=(g-2a)\log p\le0$. Then $\psi=\int_{1/q}^1 d'\,du/u^2=(q-1)d'$, which is the gain exactly (`Credible.zero`, Gain.lean:68).
7. If $p\ne n$ then $v_d=0$, so $g\le2a\le0$, and $g=0$ gives $d'=0$, so $F$ is null.

*Active case* (`active_slope`, LocalEstimate.lean:61).
1. `exists_near_target` (Directions.lean:139) produces an exact root $x$ with $x^n=\varepsilon_b$, a unimodular flag and a content $M$ such that $\mathrm{row}(\omega,x)=M\alpha$, with $\mathrm{pen}F=\mathrm{weightLog}\,b$ and $\mathrm{JBound}(z-x,\,m-\mathrm{wild},\,m-\mathrm{wild}-1)$. This works as follows:
   - three explicit base targets: `short` with $x=1$, `long_square` with $x=\omega$, and `long_hex` with $x=-1$;
   - rotation of targets by $\omega^2$ (`HasTarget.rotate`);
   - `nearest` (LocalNearest.lean:186): among the $n$ rotations of $x$, the identity $\sum_i\sum_jz^j(x\omega^{2i})^{n-1-j}=nz^{n-1}$ forces one rotation to be close to $z$.
2. `TargetRow.cross_eq` gives $M\cdot\mathrm{cross}(\mathrm{row}(\omega,z))=\det(\omega)(z-x)$, and `pivot_err` gives the pivot error. Together they yield $\mathrm{JBound}(\mathrm{slope},\mathrm{depth},\mathrm{depth}-1)$ (`TargetRow.slope`, :51). They also give $\mathrm{corr}=v_f\log p$, $|z^n-\varepsilon_b|<1$, and $\mathrm{cross}\ne0$, the last because $z^n\ne\varepsilon_b$.
3. `Witness.mark` (LocalWitness.lean:94) rescales $c,d$ by $\log p$ and chooses
$$w=e^{-\sigma/2}\sqrt q\sqrt{d(2c-d)}\qquad(\texttt{chosenW},\ \text{Gain.lean:105}).$$
4. `Credible.chosen` (Gain.lean:111) is the analytic core. Split $\psi=\int\min(w,de^{-t})+\int\min(w,(2c-d)e^{-t})-w\log q$ over $t\in[-\log q,0]$ (`psi_split`). Bound each integral below by $(\log x-\log w+\log q)w+w-x$ (`integral_min`). The choice of $w$ then gives
$$\psi-w\sigma\ge2(w-c)=(q-1)\,\mathrm{score}.$$
   Clauses 3 and 4 of Credible follow from AM–GM.
5. Clause 4 of the theorem is vacuous, since $|z^n-\varepsilon_b|<1$ contradicts $|t\mp1|=1$.

*Light case.* The same target gives the same $\mathrm{corr}=v_f\log p$. Weaken the slope bound to $\mathrm{JBound}(\mathrm{slope},0,g-2v_f)$, which is valid because $g-2v_f\le\mathrm{depth}-1$ and $\mathrm{depth}>0$. Then close with `Witness.zero`. ∎

Trace: `localBridge`, `active_slope`, `TargetRow.{cross_eq,pivot_err,slope}`, `witness_inactive`, `inactive_aux`, `row_depth`, `wronskian`, `JBound.of_wronskian`, `Witness.{zero,mark}`, `corr_eq`, `Credible.{zero,chosen}`, `psi_split`, `integral_min`, `exists_near_target`, `nearest`, `exists_target`, `HasTarget.rotate`, `Root.{padicUnit,val_det,jet,jet_det}` [follows Lean, read]. Jet algebra (`JBound.mul_loss`, `div_loss`, `of_pow`, `peel`; Jets/Algebra, Jets/Peel) [outline from statements].

---

## 4. From the spectral inequality to the prime-sum bound

**Definition 4.1 (`Global`, Cyclic/Global.lean:38).** $\mathrm{Global}(\mathrm{Local})$ states the following. Let:
- $s$ be a shape and $\omega\in\overline{\mathbb Q}$ a root;
- $R\subset\overline{\mathbb Q}$ be finite and avoid $0,\pm1$;
- $R$ be *inverse-stable*: for every $\sigma\in\mathrm{Aut}(\overline{\mathbb Q})$ and $t\in R$, $\sigma t\in R$ if $\sigma\omega=\omega$, and $(\sigma t)^{-1}\in R$ otherwise;
- $a_i,b_i$ (for $i$ in a nonempty finite set $\iota$) satisfy $a_i/b_i\in R$;
- $q>1$, and $g,\mathrm{cap}$ be finitely supported functions on primes;
- for all $i$ and $\sigma:\overline{\mathbb Q}\to\mathbb C$, $\log\bigl(|\sigma a_i|^{2/n}+|\sigma b_i|^{2/n}\bigr)\le A$;
- for every $p$ and $\sigma:\overline{\mathbb Q}\to\overline{\mathbb Q}_p$, there be $d:\iota\to\mathbb R$ with:
  - $\mathrm{Local}(s,p,q,\sigma a_i/\sigma b_i,d_i)$;
  - $\mathrm{padMin}_i\le\mathrm{cap}(p)$, where $\mathrm{padMin}_i=\frac2n\min(v_p\sigma a_i,v_p\sigma b_i)$;
  - $|\iota|\,g(p)\le\sum_i(d_i+\mathrm{padMin}_i)$;
- $9+\sum_p\mathrm{cap}(p)\log p\le A$.

Then
$$\sum_pg(p)\log p\le A+\delta_s+\max\bigl(0,\;\log(n|R|/2)+\mathrm{budget}(q)\bigr),$$
where $\mathrm{budget}(q)=2\log q+2\bigl(\tfrac q{q-1}\log q-\log(q-1)\bigr)-4.83$.

**Theorem 4.2 (`Cyclic.global_of_spectral`, Cyclic/Bridge.lean:96).** $\mathrm{SpectralInequality}\wedge\mathrm{LocalBridge}\Rightarrow\mathrm{Global}(\mathrm{Shape.Local})$.

*Proof (Bridge.lean:96–126).*
1. Choose $z_i$ with $z_i^n=a_i/b_i$.
2. Let $K$ be the Galois closure of $\mathbb Q(\omega,a_i,b_i,z_i)$, with an embedding $f:K\to\overline{\mathbb Q}$ (`exists_field`, using `FiniteGaloisIntermediateField.adjoin`). Pull back $\omega',a',b',z'$.
3. $K$ is totally complex, since $\omega'$ satisfies $\omega^2+e\omega+1=0$, which has no real root (`totally_complex`, `Root.conj_ne`).
4. `cyclic_framed` (BridgeCyclicFrame.lean:175) gives $L\le n|R|/2$ such that $\mathrm{row}(\omega',z)$ is `Framed` with constant $L$ whenever $f(z^n)\in R$. It uses the $\le n|R|$ $n$-th roots of $R$ and the rotation and Galois invariance of that set.
5. Apply `field_bound` (BridgeBounds.lean:216). The archimedean and local hypotheses transfer because every embedding of $K$ extends to $\overline{\mathbb Q}$ (`Emb.exists_comp_eq`).
6. Finish with $\log L\le\log(n|R|/2)$. ∎

Trace: `global_of_spectral`, `exists_field`, `totally_complex`, `cyclic_framed` [follows Lean, read]; `exists_balancing` (BridgeInterpolate.lean:71) [outline from statements].

**Lemma 4.3 (`field_bound`, BridgeBounds.lean:216).** This is Definition 4.1 over $K$, for given frames.

*Proof.*
1. For each place $v$, take $d_v$ from the local hypothesis at $(p_v,\iota_v)$.
2. Set $\mathrm{pay}_i(v)=(d_{v,i}+\mathrm{padMin}_{v,i})\log p_v$. By `single_bound`, each $\mathrm{pay}_i$ is $\le0$ for almost all $v$, and any total $\sum_vn_v\mathrm{pay}_i(v)$ is at most $B=A+\delta_s+\max(0,\log L+\mathrm{budget})$.
3. `combine` (:199): since $|\iota|g(p_v)\log p_v\le\sum_i\mathrm{pay}_i(v)$ and $g$ has finite support, all the payments have finite support. Also $\sum_vn_vg(p_v)\log p_v=\sum_pg(p)\log p$, because $\sum_{v\mid p}n_v=1$ (`total_resPrime`, Weighted.lean:90). Summing over $i$ gives $|\iota|\sum_pg(p)\log p\le|\iota|B$. ∎

**Lemma 4.4 (`single_bound`, BridgeBounds.lean:172).** Fix one $i$ and write $y=\mathrm{row}(\omega,z)$.

*Proof.*
1. `choose_flags` (:125) applies the local bridge at every $v$. This gives:
   - $\mathrm{corr}_v\le v_d\log p_v$;
   - $\mathrm{pay}\le0$ for almost all $v$, namely where $p\ne n$ and $a,b,a/b\pm1$ are $v$-units, so that $\mathrm{padMin}=0$;
   - if $\mathrm{pay}$ has finite support, the flags form an `Admissible` family with gains $g_v=d_v\log p_v-2\,\mathrm{corr}_v$.
2. `total_correction` (:100). With $a=z^nb$:
$$\mathrm{padMin}_v\log p_v+2\,\mathrm{corr}_v=2\delta_v(y)-\tfrac2n\log|b|_v .$$
   By the product formula, its total is $C=2\sum n_v\delta_v(y)+\frac2n\mathbb E_\sigma\log|\sigma b|$. Using `Q_row`, $Q(\mathrm{row}(\omega,z))=\sqrt{4-e^2}\,(1+|z|^2)$, one gets $\mathrm{ht}(y)\le A+\delta_s-C$. Here $\mathrm{ht}(y)=\mathbb E_\sigma\log Q(\sigma y)-2\sum n_v\delta_v(y)$ (`ht`, BridgeFrame.lean:38).
3. Moreover $C\le\sum\mathrm{cap}\log p+2\delta_s$ and $\delta_s\le1$, so $H=A+\delta_s-C\ge8$.
4. Lemma 4.5, applied with this $H$, finishes. ∎

**Lemma 4.5 (`Admissible.bound`, BridgeStability.lean:202).** Let the flags $F_v$:
- fit $y$;
- satisfy $\mathrm{cross}\ne0$ when $w>0$;
- be `Credible` with $\sigma_v=\mathrm{pen}F_v$;
- be null for almost all $v$.

If $y$ is framed with constant $L$, $8\le H$ and $\mathrm{ht}(y)\le H$, then $\sum n_vg_v\le H+\max(0,\log L+\mathrm{budget}\,q)$.

*Proof.* Let $W=\sum n_vw_v$. There are two cases.
- **Small weight**, $W\le\sqrt qH+2(q-1)$. Credible (4) gives $(q-1)\sum n_vg_v\le2(1-q^{-1/2})W\le(q-1)H$, by elementary algebra in $r=\sqrt q$ (`small_bound`).
- **Large weight.** The family is stable with $\rho=W/2-\sqrt qH/2>q-1=\mathrm{width}$ (`stable_of_large`). The key input is `line_le`: the flag mass on any line is at most $\sqrt q\,H/2$. To see this:
  - let $v_0$ minimize the penalty $\sigma$ over the flags on that line;
  - Credible (3) gives $w_v\le\sqrt q\,e^{-\sigma/2}c_v$;
  - `depth_ge` gives $c_v\le-\log|\mathrm{cross}_{F_{v_0}}(y)|_v-\delta_v(y)$, since all these flags share one line;
  - `total_depth` sums this, using the product formula and the Cauchy–Schwarz-type bound $|\sigma\,\mathrm{cross}(y)|^2\le Q(\alpha)Q(\sigma y)$ (`wedge_le`, BridgeMetric.lean:88), to get at most $\mathrm{ht}(y)/2+\sigma$;
  - finally $e^{-\sigma/2}(H/2+\sigma)\le H/2$ for $H\ge8$ (`exp_factor`).

  Lemma 4.6 then gives $\sum n_v(\psi_v-w_v\,\mathrm{pen}_v)\le(q-1)(\mathrm{ht}\,y+\log L+2\log q+4\theta)$. Credible (1) turns the left side into $(q-1)\sum n_vg_v$. The constant is controlled by `budget_lower`: $2\,\mathrm{len}+4\theta\le\mathrm{budget}(q)$. This needs $2\gamma+2\log2\pi\ge4.83$, which comes from $\gamma\ge0.57713$ (`euler_lower`, via Mathlib's `tendsto_harmonic_sub_log`) and $\log2\pi\ge1.83787$ (`log_lower`, via `Real.pi_gt_d6`). ∎

**Lemma 4.6 (`stable_le`, BridgeFrame.lean:262). This is the only place where the spectral inequality is applied.** Let $y$ be framed with constant $L$, the flags stable, null for almost all $v$, and fitting $y$. Then
$$\sum_vn_v\bigl(\psi_v-w_v\,\mathrm{pen}F_v\bigr)\le\mathrm{width}\bigl(\mathrm{ht}(y)+\log L+2\,\mathrm{len}+4\theta\bigr).$$

*Proof.*
1. **The frame.** `Framed` (:56) supplies rows $z_j\ni y$ with $z_{j,0}\ne0$, closed under Galois up to scale, such that for each $\sigma$, $\sum_j\sigma(z_j)^{*}\sigma(z_j)/Q(\sigma z_j)=L\cdot\mathrm{target}$. Here $\mathrm{target}=D^{-1}\binom{2\ \ -e}{-e\ \ 2}$ has determinant 1 (`det_target`).
2. **Integral approximants.** `exists_balanced` (:79, from `exists_balancing`) rescales the $z_j$ Galois-equivariantly to integral rows $u_n(j)\in\mathcal O_K^2$ with $Q(\sigma u_n(j))/n^2\to1$.
3. **Applying the inequality.** For each $n$, `padded_le` (:196) builds an `Input`:
   - $x=u_n(i)$;
   - $L$ consists of all the $u_n(j)$ plus two zero rows;
   - slots come from the Galois orbit.

   Then $\Xi_\sigma=I+\sum_ju_n(j)^{*}u_n(j)$ (`gram`). `input_le` (:177) rewrites `Bound` as
$$\sum n_v(\psi_v-w_vS_v)\le\mathrm{width}\bigl(\mathrm{ht}(x)+\mathbb E_\sigma\mathrm{rebate}_\sigma+2\mathrm{len}+4\theta\bigr),$$
   where $\mathrm{rebate}=\tfrac12\log|\det\Xi|-\log Q(\sigma x)$. Also $\mathrm{ht}$ is invariant under scaling (`ht_smul`).
4. **The limit.** As $n\to\infty$, $\Xi_\sigma/(Ln^2)\to\mathrm{target}$ (`tendsto_gram`). So:
   - $\mathrm{fee}_F(\Xi_\sigma)\to\mathrm{pen}F$, using $\alpha\,\mathrm{adj}(\mathrm{target})\,\alpha^T=Q(\alpha)$ and $\mathrm{pen}=\tfrac12\log Q(\alpha)$ (`tendsto_fees`, `penalty_eq`, BridgeMetric.lean:80,160);
   - $\mathrm{rebate}\to\log L$ (`tendsto_rebate`).

   Pass to the limit with `le_of_tendsto_of_tendsto`. ∎

Trace: `field_bound`, `combine`, `single_bound`, `choose_flags`, `total_correction`, `content_eq`, `corr_eq`, `arch_eq`, `Admissible.bound`, `line_le`, `stable_of_large`, `small_bound`, `exp_factor`, `depth_ge`, `total_depth`, `budget_lower`, `euler_lower`, `log_lower`, `stable_le`, `padded_le`, `input_le`, `tendsto_gram`, `tendsto_rebate`, `Shape.{Q_row,wedge_le,penalty_eq,tendsto_fees,det_target}` [follows Lean, read]; `exists_balancing`, `interpolate`, `round_coeff`, and the frame identity `frame_eq` in BridgeCyclicFrame [outline from statements].

---

## 5. Where to look hardest

**Spectral side.** The real weight is in four places.

1. **The arithmetic tensor product formula.** This is `ColdPrice.exists_pf` (ExtendedRiemannHypothesis/Price/Global.lean:20) and below it `TensorHeight.heightObstruction` (ExtendedRiemannHypothesis/Price/TensorHeight.lean:47). Roughly 63k lines of `Transcendence/` stand behind it. This is genuinely new mathematics: a single "cold price" on tensors that satisfies a product formula over every number field. It deserves the most human scrutiny, starting from the precise `ProductFormulaAt` statement.
2. **Turning that formula into the `System` axioms.** These are `Gauss.existence`, `exists_core`, and `from_inputs` with its zooms and ultrafilters. Especially important is the warm-price product formula `System.pf` with its discount and fee terms.
3. **`NeutralSubstitution.rule`.** It replaces exact taps by flag taps via a PNT-driven choice of primes and Frobenius.
4. **`Calibration.calibrate`.** It is the only source of $j$, $\mathrm{len}$ and $\theta$ on the right-hand side.

Two further review points:
- **The law classes** (`Costs`, `Bose`, `Profiles`, `PenaltyTheory`, `JetAPI`, `SensorFormula`) are Prop-valued interfaces discharged by named theorems. A reviewer should read each interface's fields as theorems in their own right; `Costs` alone has 27.
- **The conventions in the statement** should be checked directly:
  - the $du/u$ measure in $\psi$;
  - the factor 2 relative to the paper;
  - the strict stability margin $\rho>\mathrm{width}$;
  - the fact that the `IsTotallyComplex` hypothesis is never used.

**Cyclic side.** All of it is short and was read in full. The places worth a second look are:
- `stable_le`, where the spectral inequality is applied once per approximant and a limit is taken;
- `Admissible.line_le`, which delivers stability;
- `Credible.chosen`, the integral optimisation;
- `TargetRow.slope` with `nearest`, and `witness_inactive`, the jet estimates;
- the numerical constant 4.83 in `budget`.

**Mathlib results used by name in Part III** include:
- `NumberField.prod_abs_eq_one`, through `Place.product_formula`, the product formula;
- `NumberField.discr_ne_zero`;
- `PadicAlgCl` and `ℂ_[p]` (`Mathlib.NumberTheory.Padics.Complex`);
- `IsUltrametricDist.norm_add_le_max`;
- `IsAlgClosed.exists_pow_nat_eq`;
- `FiniteGaloisIntermediateField.adjoin`;
- `Polynomial.card_nthRoots`;
- `Matrix.det_fin_two` and `Matrix.adjugate_fin_two`;
- `tendsto_harmonic_sub_log`;
- `Real.pi_gt_d6` and `Real.log_two_gt_d9`/`log_two_lt_d9`;
- `MeasureTheory.setIntegral_map` and the `intervalIntegral` API;
- for the PNT: Borel–Carathéodory, the Cauchy integral formula, Fourier inversion, `LSeries`, and `Chebyshev`.
