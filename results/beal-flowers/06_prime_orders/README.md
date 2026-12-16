# Beal flowers, Stage 06. Prime orders under doubling

Fang & Fox Lemma Office · December 2026

Stage 04 reads prime orders on the three rays of a reduced parameter \(t=a/c\) with \(a+b=c\). Stage 05 transports arithmetic data through covers and gives an exact two-cube descent. This stage adds the local two-layer measurement from the December 14 manuscripts and finds an explicit elliptic doubling sequence along which prime orders persist. [Stage 04](../04_arithmetic_lift/README.md) · [Stage 05](../05_transport_pullback/README.md) · [Beal's conjecture and primes of order three](https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026)

## A 3-full sum can fail the power test

An integer is 3-full when every prime that divides it has order at least three. A perfect \(k\)th power requires **every** such order to be divisible by \(k\). To enumerate the 3-full numbers up to a bound, write each uniquely as \(u^3v^4w^5\), where \(v,w\) are squarefree and coprime. Prime orders congruent to 1 modulo 3 contribute a fourth power and those congruent to 2 contribute a fifth power. All remaining powers belong to \(u^3\).

The census through \(10^{10}\) enumerated 8,348 numbers, including 1. With the two summands unordered, it found exactly one primitive sum of three 3-full terms in that range.

\[
271^3+9\cdot438^3=919^3.
\]

The middle term has factorization \(2^3 3^5 73^3\). Its maximal perfect-power exponent is \(\gcd(3,5,3)=1\). The replay independently generated the census by ordered products of distinct prime powers and looked for sums by largest term first. Both enumerations agreed on every integer and sum. The census includes all positive integer terms with largest term at most \(10^{10}\).

## Two layers on the tripod

For a rational contact coordinate, let \(c=m=v_p(t_{\rm local})>0\) with \(v_p(p)=1\). Use \(t\) at 0, \(1-t\) at 1, and \(1/t\) at infinity. The manuscript's clipped first-jet order is

\[
d=\begin{cases}
m-1 & p\nmid m,\\
m & p\mid m.
\end{cases}
\qquad
I_2(\lambda)=\min(\lambda,d,2c-\lambda).
\]

The plot restricts the isolated window to \(0\le\lambda\le 2c\). Its plateau runs from \(d\) to \(2c-d\). At a prime \(p\ge5\), contact orders 3 and 4 have plateaus of heights 2 and 3. At \(p=3\), contact order 3 gives a triangle with peak 3. In the displayed arithmetic example the actual contact at \(p=3\) has order 5 and clipped order 4. The code checks 264 pure prime-power coefficients and 600 rational unit and reciprocal cases exactly. A further 180 checks compare two numerical evaluations of the isolated window gain. These calculations use the local clipped-order formula. A global comparison also needs the simultaneous frequency conditions and the archimedean terms. [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/tree/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026)

![Valuation tripod with the order-five prime at 3 and the isolated two-layer windows](prime_orders.png)

## An explicit transport of prime orders

Use the preprint's point \(Q=(73,595)\) on \(Y^2=X^3-34992\). At \(2^jQ\), set \(x=(Y+324)/(6X)\) and \(y=(Y-324)/(6X)\). Their difference of cubes is 9. Clearing the least common denominator gives signed integers \(m,n\) and a positive integer \(h\) with \(m^3-n^3=9h^3\). Moving negative terms and taking magnitudes gives a positive primitive sum. The doubling recurrence gives \(v_2(h)=j+1\), so the corresponding sums grow without bound. At every step \(9h^3\) has orders 5 at 3 and 3 at 73. It stays outside the perfect powers.

There is a transport rule for every \(p\ge5\). A prime dividing one cube moves to the other cube at the next doubling with the same order. A prime dividing \(9h^3\) stays on that term with the same order. Thus the set of primes occurring to exact order three only grows along the sequence. The checked doubling points give largest terms of 30, 119, 474, 1,894, and 7,575 bits. [Derivation](TRANSPORT_PROOF.md) · [Exact cases](prime_order_results.json)

## Comparing with the height inequalities

Write \(P_3(T)=\prod_{p\ge5,\,v_p(T)=3}p\) and \(M=\max T_i\). The preprint's Theorem 1.2 gives

\[
M < 2^{65}\bigl(P_3(T_i)P_3(T_j)\bigr)^{37500/5027}
\quad(i\ne j),
\qquad
M < 2^{42}\bigl(P_3(T_1)P_3(T_2)P_3(T_3)\bigr)^{17550000/4362877}.
\]

The census lies below both constant thresholds. The elliptic controls go past them. At \(2Q\), the complete factorization verifies all three pair inequalities and the total inequality with \(M>2^{65}\). For larger samples, scanning primes through \(10^6\) gives a partial radical. A positive lower margin certifies the inequality from those factors alone. An inconclusive margin gives an implied lower bound on the size of the unscanned radical under Theorem 1.2. Certified logarithm intervals come from the bit length of integer 64th powers. [Replay data](prime_order_results.json)

| Point | Bits in largest term | Number of order-three primes found | Height inequalities certified from scanned primes |
| --- | ---: | ---: | ---: |
| \(Q\) | 30 | 3 | 4 of 4 |
| \(2Q\) | 119 | 13 | 4 of 4 |
| \(4Q\) | 474 | 19 | 4 of 4 |
| \(8Q\) | 1,894 | 31 | 0 of 4 |
| \(16Q\) | 7,575 | 42 | 0 of 4 |

At \(16Q\), the total inequality implies the product of exact-order-three primes beyond the scan has base-two logarithm greater than 1,396. This is a conditional lower bound from the paper's theorem. The scan and the transport recurrence independently establish the 42 primes already found.

Andrew Sutherland's independent kernel checks cover the separate Lean theorem for Beal. The local measurements, printed height inequalities, and finite experiment in this folder use the paper's argument as their reference. [Independent verification report](https://math.mit.edu/~drew/beal/) · [OpenAI formalization scope](https://github.com/openai/math/blob/main/lean/docs/385.md)

## An independent finite two-cube check

The paper's finite two-cube reduction searches Eisenstein roots with \(4\le k\le40\) and \(N(\alpha)^k<2^{112}\). Our implementation uses trace coordinates and applies an exact primitive-root filter before testing powers. It enumerated 82,990,853 roots, matching the published root count, and retained 37,832,096 under the filter. There were 74 exact trace hits, each with a zero cube base, so the specified finite domain had zero primitive nonzero hits. The bound is on a power of the Eisenstein norm. The paper supplies the global argument that makes this finite search relevant. [Filter proof, integer safety, and replay](CUBE_FILTER.md)

## Replay

Run these commands from this directory.

```sh
python3 replay.py --verify
python3 prime_jet.py --output /tmp/fang-and-fox-prime-jet-results.json
cmp prime_jet_results.json /tmp/fang-and-fox-prime-jet-results.json
```

The numerical replay uses the Python standard library. To regenerate the figure, install Matplotlib and run `python3 plot_prime_orders.py`.
