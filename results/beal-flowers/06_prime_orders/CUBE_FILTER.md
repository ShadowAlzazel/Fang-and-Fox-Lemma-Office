# An independent primitive-root finite check

The companion [cube_filter.cpp](cube_filter.cpp) checks the bounded two-cube reduction using an independently written implementation and an early primitive-input filter. The spectral height theorem makes the finite range relevant to an unrestricted Beal argument.

## Precise domain

Write the Eisenstein root as

\[
\alpha=(t+d\sqrt{-3})/2=a+b\zeta,
\quad b=d,\quad a=(t+d)/2.
\]

Up to a unit and conjugation, the closed sector `t>=3d>=0`, with `t=d mod 2`, contains a representative of every nonzero root. For every integer exponent `4<=k<=40`, the program enumerates this sector with

\[
N(\alpha)^k<2^{\mathtt{bits}},\qquad 1\le\mathtt{bits}\le112.
\]

The cutoff applies to the **power of the root's norm**.

For `j=0,1` and all six units, form `beta=u*rho^j*alpha^k`, with `rho=sqrt(-3)`. If `beta=(u0+v0*sqrt(-3))/2`, the reconstructed cube bases are

\[
x=(v_0-u_0)/2,\quad y=(-u_0-v_0)/2,\quad S=x+y=-u_0.
\]

Keep `S>0`, test whether `3^j*S=z^k` is an exact positive integer power, then exclude `xy=0`. The identity `N(beta)=3^j*N(alpha)^k` gives

\[
x^3+y^3=S\,N(\beta)=(N(\alpha)z)^k.
\]

Testing all six units and retaining positive `S` includes both signs of the cube bases. The count includes every representative on the boundary rays, including duplicates.

## Why the early filter is exact

The implemented filter is

\[
\gcd(a,b)=1,\qquad a+b\not\equiv0\pmod3,
\]

or equivalently `gcd((t+d)/2,d)==1 && t%3!=0`.

For a rational prime `p!=3`, the Eisenstein integer `p` divides `beta` exactly when both conjugate prime factors above a split prime divide it, or when the inert prime divides it. Multiplication by units and powers of `rho` preserves these prime divisibilities, as does raising to `k`. Therefore `p|a,b` is equivalent to `p` dividing both reconstructed bases.

At the prime above 3, `rho` divides `alpha` exactly when `a+b=0 mod 3`. If it does, `ord_rho(beta)=j+k*ord_rho(alpha)>=4`, so the rational integer 3 divides both bases. If it does not, this order is `j<=1`, and 3 does not divide both bases. Therefore, for the tested `k>=4` and `j=0,1`, the filter is **equivalent** to `gcd(x,y)=1`, independently of the unit.

The self-test checks this equivalence for every enumerated root, both `j` values, and all six units at six smaller norm bounds. It separately compares filtered and unfiltered primitive-hit counts.

## Integer safety and an exact direct identity check

All calculations use integers. Binary search locates the norm cutoff with a division guard before each multiplication and checks both adjacent endpoints.

The program uses checked signed 128-bit intermediate arithmetic for quadratic multiplication before narrowing to signed 64-bit coefficients. At the largest bound, `|alpha|^k<2^56`; multiplying by `rho` and units still leaves the reconstructed bases below `2^58` in absolute value. The code checks this bound on successful nonzero candidates. Quadratic products fit in signed 128 bits; target-generation products fit in unsigned 128 bits.

The finite target list contains every positive `k`th power below `2^60`. A residue filter modulo 65520 rejects impossible list members; all survivors are checked by exact binary search. The trace bound follows from

\[
3^j|S|\le 2\,3^{3j/2}|\alpha|^k<6\sqrt3\,2^{56}<2^{60}.
\]

For each successful nonzero trace test, the program also checks the signed cube identity directly modulo each of

\[
2^{61}-1,\qquad2^{61}-3,\qquad2^{61}-5.
\]

These odd moduli are pairwise coprime because their differences are 2 or 4. Their product exceeds `2^180`. The enforced bounds imply

\[
|x^3+y^3-(N(\alpha)z)^k|<2^{176}.
\]

Agreement in all three moduli proves equality as integers by the Chinese remainder theorem. Modular products use unsigned 128-bit integers and stay below `2^122`.

## Reproduce

```bash
g++ -std=c++17 -O3 -Wall -Wextra cube_filter.cpp -o /tmp/beal_cube_filter
/tmp/beal_cube_filter --self-test
/tmp/beal_cube_filter 112
```

The self-test passed at bit bounds 1, 8, 16, 24, 40, and 56. At bound 56 it enumerated 6,306 root choices, retained 2,789 primitive roots, checked 75,672 root/unit equivalences, and found 173 nonzero unfiltered matches. The exact primitive-input filter removed all 173.

The full `bits=112` run passed.

| Quantity | Count |
|---|---:|
| Root choices before filtering | 82,990,853 |
| Eligible primitive root choices | 37,832,096 |
| Positive corrected/unit trace tests | 226,992,539 |
| Exact target hits | 74 |
| Hits with both cube bases nonzero | 0 |
| Primitive nonzero solutions | 0 |

The 74 exact hits are the two trivial zero-base cases for each of 37 exponents. The unfiltered root count agrees with the published root census. The counts refer to enumeration choices. The result certifies the stated finite domain, with the global height inequalities supplied by the paper. [Per-exponent run output](cube_filter_results.txt)

The source also compiled cleanly with GCC's undefined-behavior sanitizer, and the complete six-bound self-test passed in that build. The full bound was run using the optimized build; it was not repeated under the sanitizer.

## Primary comparison source

The published search uses the same mathematical norm-bounded reduction and its Python checker supplies a second coordinate basis. This implementation tests the primitive-input equivalence and applies it before the finite trace search. [OpenAI computational supplement](https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/verification/finite)
