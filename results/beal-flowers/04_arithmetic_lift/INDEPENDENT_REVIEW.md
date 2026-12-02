# Stage 04 independent mathematical review: the primitive parameter bridge

Reviewed 2026-11-30 for the Fang & Fox Beal continuation. This is a written elementary audit and experiment proposal, not a Beal proof or a Lean receipt. No existing repository or uploaded source has been modified.

## 1. Exact primitive-parameter theorem

Fix integers `x,y,z >= 2`. A primitive positive integer equality means

\[
A^x+B^y=C^z,\qquad A,B,C\in\mathbb Z_{>0},\qquad\gcd(A,B,C)=1.
\]

On such an equality the bases are pairwise coprime: a prime dividing any two bases divides the powered third term, and hence the third base. Thus the powered terms are pairwise coprime as well.

For a rational parameter in lowest terms,

\[
t=a/c\in(0,1),\qquad a,c\in\mathbb Z_{>0},\quad\gcd(a,c)=1,
\qquad b=c-a,
\]

the integers `a,b,c` are positive and pairwise coprime. The following statements are equivalent:

1. There is a primitive positive integer equality of signature `(x,y,z)` with `t=A^x/C^z`.
2. `a` is a perfect `x`th power, `b` is a perfect `y`th power, and `c` is a perfect `z`th power.
3. At every rational prime `p`,

   \[
   x\mid v_p(a),\qquad y\mid v_p(b),\qquad z\mid v_p(c).
   \]

When these hold the primitive lift is unique:

\[
(A,B,C)=\bigl(a^{1/x},\ b^{1/y},\ c^{1/z}\bigr).
\]

**Proof.** In (1), the numerator and denominator `A^x,C^z` are coprime, so uniqueness of a reduced positive fraction gives `a=A^x` and `c=C^z`. The equality gives `b=B^y`. Conversely, the integer roots in (2) give the equality because `a+b=c`; their bases are pairwise coprime because the powered terms are. The equivalence with (3) is unique factorization, including the empty factorization of one. Positive integer roots of a fixed exponent are unique.

**Scope.** This is a bijection between primitive positive solutions at one fixed ordered signature and their reduced rational parameters. It is not a bijection from all nonprimitive sextuples to a parameter, nor an algorithm that excludes the infinite set of admissible parameters. The third exponent `z` must remain attached to the beta–Newton picture, which itself depends only on `(x,y,t)`.

**Unit bases.** One is a perfect `k`th power for every positive integer `k`. Rejecting `a=1` or `b=1` would silently narrow Beal's positive-integer domain. Since `0<a<c`, `c>=2`; an admissible last base is therefore at least two. Primitive `1^3+2^3=3^2` is a useful control.

## 2. The precise role of the powered-term gcd

Start with any exact positive equality of the fixed signature, without assuming primitivity. Write

\[
U=A^x,\quad V=B^y,\quad W=C^z=U+V,
\quad D=\gcd(U,V,W)=\gcd(U,V)=\gcd(U,W).
\]

Reduction gives

\[
a=U/D,\qquad b=V/D,\qquad c=W/D,
\qquad L=\operatorname{lcm}(x,y,z).
\]

The same parameter admits a primitive integer lift at the same signature **if and only if `D` is a perfect `L`th power**, including `D=1`.

**Proof.** The valuation of `a` is `x v_p(A)-v_p(D)`. Thus it is divisible by `x` precisely when `v_p(D)` is divisible by `x`. The analogous conditions for `b,c` give divisibility by all of `x,y,z`, equivalent to divisibility by `L`. The theorem above completes both directions.

When `D=k^L`, the primitive lift is obtained by dividing the bases by `k^(L/x)`, `k^(L/y)`, `k^(L/z)`. These quotients are integers because their powered terms equal `a,b,c`.

This repairs an overbroad reading of the earlier weighted-scaling objection. Scaling destroys uniqueness among representations; it does **not** prevent reduced prime data from deciding whether a primitive representative exists at a fixed signature.

### Controls

| Equality and signature | Powered-term gcd `D` | `L` | Reduced `(a,b,c)` | Primitive lift at that signature? |
|---|---:|---:|---|---|
| `13^2+7^3=2^9` | `1` | `18` | `(169,343,512)` | Yes |
| `6656^2+448^3=8^9` | `2^18` | `18` | `(169,343,512)` | Yes: `(13,7,2)` |
| `3^3+6^3=3^5` | `3^3` | `15` | `(1,8,9)` | No: denominator is not a fifth power |
| `7^3+7^4=14^3` | `7^3` | `12` | `(1,7,8)` | No: middle term is not a fourth power |
| `8^3+8^3=4^5` | `2^9` | `15` | `(1,1,2)` | No: denominator is not a fifth power |

The second row is an exponent-two control showing that a representation with a common divisor can nevertheless normalize to a primitive representation. It is not a Beal counterexample.

## 3. The flower forgets the right-hand exponent

The simplest exact control is

\[
1^3+2^3=3^2,\qquad 3^3+6^3=3^5.
\]

Both produce `t=1/9` and the same beta–Newton map for `(x,y)=(3,3)`. The first is primitive with `z=2`. The second is nonprimitive with `z=5`, and its reduced parameter has no primitive lift with `z=5`. A dynamical statistic of this map alone cannot distinguish those third-exponent labels.

### An all-bases-greater-than-one version

Begin with the primitive exponent-two equality

\[
17^3+2^7=71^2.
\]

Multiplying the three powered terms by `71^63` gives

\[
\bigl(17\,71^{21}\bigr)^3
+\bigl(2\,71^9\bigr)^7
=\bigl(71^{13}\bigr)^5.
\]

The base gcd of this new equality is `71^9`. Its powered-term gcd is `71^63`, since `17^3`, `2^7`, and `71^2` are pairwise coprime. Its new signature is `(3,7,5)`, with `L=105`; the powered gcd is not a 105th power.

Both equalities have

\[
t=4913/5041,\qquad (x,y)=(3,7),\qquad d=9.
\]

The same flower therefore accompanies a primitive `(3,7,2)` control and a nonprimitive `(3,7,5)` equality, all bases greater than one. The reduced denominator is `71^2`; its valuation is divisible by two and not by five. This is a direct visual control for the necessity of carrying `z` in the arithmetic annotation.

No huge factorization is needed to verify this construction: it follows from `4913+128=5041` and exponent arithmetic. It does not create a primitive all-exponents-greater-than-two solution.

## 4. Three valuation rays: an arithmetic skeleton for the flower

For reduced `t=a/c` and `1-t=b/c`, at each prime the valuation pair has one of four forms:

| Prime location | `(v_p(t),v_p(1-t))` | Primitive lift requirement |
|---|---|---|
| `p|a` | `(r,0)`, `r>0` | `x|r` |
| `p|b` | `(0,r)`, `r>0` | `y|r` |
| `p|c` | `(-r,-r)`, `r>0` | `z|r` |
| `p` divides none | `(0,0)` | Automatic |

The three arms are the positive horizontal ray, positive vertical ray, and negative diagonal ray. This gives a literal arithmetic tripod of integer-lattice points, with allowed spacings set by `(x,y,z)` and each prime carrying its own point. The integer lift exists if every occupied prime point is at an allowed spacing.

This diagram is an exact finite annotation for any specified rational parameter, because only primes dividing `abc` matter. It is not a dynamical Julia set or a new proof of a local-global principle.

### Denominator multiplicity and the existing local Green formula

For a primitive admissible lift, `c=C^z`. At any `p>d` dividing `C`, the earlier Stage 03 formula becomes

\[
G_{\mathcal F_t,p}(w,1)=\frac{z\,v_p(C)}d\log p.
\]

Summing only these denominator-prime contributions gives `(z/d) log C_(>d)`, where `C_(>d)` is the part of `C` supported on primes greater than `d`. This is a valid conditional contribution identity for the specified rational lift. It is not automatically a lower bound for the global canonical height: other local contributions and normalization must still be controlled. The denominator-cleared lift gives the corresponding negative coefficient `-z/[d(d-1)]`.

## 5. The signature lattice at one rational point

For `n>1`, let

\[
e(n)=\gcd_{p\mid n}v_p(n).
\]

Then `n` is a perfect positive-integer `k`th power exactly when `k|e(n)`. For a fixed reduced parameter `(a,b,c)`, the admissible exponent triples are therefore the Cartesian product of divisors of `e(a)`, `e(b)`, and `e(c)`, subject to the requested lower bounds. Handle a unit term separately: one permits every exponent.

Examples:

- `(169,343,512)` has maximal exponents `(2,3,9)`. With exponents at least two it admits `(x,y,z)=(2,3,3)` and `(2,3,9)`.
- `(4913,128,5041)` has maximal exponents `(3,7,2)`. It admits `(3,7,2)` and no third exponent greater than two.
- `(1,8,9)` permits arbitrary first exponent, second exponent three, and third exponent two.
- The near-miss ratio `125/343` gives `(a,b,c)=(125,218,343)`, so the complement is not a cube. The real exact-equality ratio `125/341` gives `(125,216,341)`, so its denominator is not a cube.

For the bounded implementation, checking perfect powers can use exact integer roots and requires no prime factorization. Factorization is useful for the small valuation annotations and explanatory controls, rather than a required step in recognizing a supplied parameter. Recognizing one candidate is distinct from excluding the unbounded collection of all candidates.

## 6. What fixed finite congruence filters cannot do

For every integer `M>=2` and every positive signature, the bases

\[
(A,B,C)=(M,M+1,2M+1)
\]

are all greater than one and pairwise coprime. Modulo `M`, their powered terms satisfy

\[
A^x+B^y-C^z\equiv0+1-1=0\pmod M.
\]

For any prescribed finite set of congruence moduli, take `M` to be a common multiple. Thus a fixed finite residue census allowing primitive base-divisibility patterns cannot be globally empty for any signature: the pattern `(0,1,1)` remains.

For a certified non-solution control at every `M`, use signature `(3,3,3)`:

\[
M^3+(M+1)^3-(2M+1)^3=-3M(M+1)(2M+1)\ne0.
\]

This illustrates exact congruence false positives without relying on the Beal conjecture.

**Do not overstate this result.** It concerns any fixed, prescribed finite list of moduli in an unbounded search. It does not say congruences are useless. They are effective necessary filters, and with a bound on the residual a sufficiently large modulus can decide exact equality. It does not rule out input-dependent moduli, descent, infinitely many local conditions, or a stronger arithmetic argument. The witness triple changes when the prescribed modulus changes; no single non-solution triple passes every modulus.

## 7. Suggested exact controls and figures

Use one small control table with `t`, signature, three perfect-power gates, optional valuation points, lifted bases when accepted, and a precise status:

1. The three primitive exponent-two controls `(13,2,7,3,2,9)`, `(7,2,2,5,3,4)`, `(17,3,2,7,71,2)`.
2. The three nonprimitive equalities `(3,3,6,3,3,5)`, `(7,3,7,4,14,3)`, `(8,3,8,3,4,5)`.
3. The shared `t=1/9` comparison under `z=2` and `z=5`.
4. The shared `t=4913/5041` comparison under `z=2` and `z=5`, using the symbolic scaling above.
5. Near miss `t=125/343` and real equality with noninteger last base `t=125/341`, both at `(3,3,3)`.
6. `t=-37/20` is rejected first by the primitive positive-parameter domain. The certified cycle remains valid dynamics; this does not make it an arithmetic Beal parameter.
7. A finite-modulus false-positive family, with the cubic residual checked exactly.

Two complementary pictures would be useful:

- A prime-labelled valuation tripod showing allowed spacings and the exact failed gate for each control. The `z=2` versus `z=5` comparison makes the missing right-hand label visible without changing the complex flower.
- A rational-parameter height sweep with gate bitmasks and a faithful Möbius display. Points on the real interval can be mapped to the unit circle with the same arithmetic annotations. Use separate panels for different `z`, because the beta–Newton plane itself does not vary with `z`.

Any finite scan must state its denominator/base/exponent bounds explicitly. An empty all-gates subset in that scan is not a proof of Beal. A useful summary is: **the normalization has an exact arithmetic inverse on the primitive fixed-signature subset; the still-open task is to prove that subset empty for every Beal signature.**

## 8. Independent finite checks performed

A separate exact-integer check over `2<=x,y,z<=5` and `1<=A,B,C<=12` found 43 ordered equalities, including 20 primitive equalities with exponent-two controls. Every equality satisfied the powered-gcd/perfect-`L` equivalence; every primitive equality was already reduced and passed all three gates. The check used exact binary integer roots and rational reduction, not floating-point root estimates.

The `71`-based identity and its exact base gcd were checked with integer arithmetic. The cubic finite-modulus residual identity and gcd control were checked for `2<=M<=100` as additional finite controls. These checks support the elementary proofs above; they are not substitutes for those proofs or an unbounded Beal search.
