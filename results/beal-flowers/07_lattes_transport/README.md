# Beal flowers, Stage 07. Prime entry under a Lattès map

The dyadic sequence from Stage 06 carries an exact rational map on the same three marked points \(0,1,\infty\) used in the earlier flower experiments. The map determines whether a good prime ever enters the sequence, which term it divides first, and whether its first term order is exactly three. All three decisions use arithmetic modulo \(p^2\) and a finite stopping bound. [Stage 06](../06_prime_orders/README.md)

## The quartic and its rational quotient

Put \(B=34992\) and \(Q=(73,595)\) on \(E:Y^2Z=X^3-BZ^3\). The preprint's map is the projective change

\[
(m:n:h)=(Y+324Z:Y-324Z:6X).
\]

Its determinant has absolute value \(3888=2^4 3^5\), so it is invertible over the rationals and over \(\mathbb Z/p^r\mathbb Z\) for \(p\ge5\). Expanding the cubes gives

\[
(Y+324Z)^3-(Y-324Z)^3
=1944(Y^2Z+BZ^3)
=1944 X^3
=9(6X)^3.
\]

The initial triple is \((919,271,438)\). This construction and point come from Proposition 7.4. [OpenAI, *Beal's conjecture and primes of order three*](https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026)

Doubling in the cubic \(m^3-n^3=9h^3\) gives the quartic map

\[
(m,n,h)\longmapsto
\bigl(n(m^3+9h^3),\ m(n^3-9h^3),\ h(m^3+n^3)\bigr).
\]

To see the tangent construction, set \(A=m^3\), \(C=-9h^3\), and \(D=-n^3\), so \(A+D+C=0\). The third tangent intersection is \((m(D-C),n(C-A),h(A-D))\). Its coordinates satisfy the tangent equation because \(A(D-C)+D(C-A)+C(A-D)=0\). They satisfy the cubic because \(A(D-C)^3+D(C-A)^3+C(A-D)^3\) is a multiple of \(A+D+C\). The tangent rule takes the inverse of that point. The inverse is \((m,n,h)\mapsto(n,m,-h)\), inherited from \(Y\mapsto -Y\) on \(E\). The overall sign can be chosen to keep \(h>0\).

Set \(t=m^3/(9h^3)\). Then \(t-1=n^3/(9h^3)\). The quartic induces a degree-four rational map on the complex projective line.

\[
f(t)=\frac{(t-1)(t+1)^3}{(2t-1)^3},
\qquad
f(t)-1=\frac{t(t-2)^3}{(2t-1)^3}.
\]

In projective coordinates with \(t=u/v\), the update is

\[
[u:v]\longmapsto[(u-v)(u+v)^3:v(2u-v)^3].
\]

The two coordinates have no common zero in characteristic zero or at primes \(p\ge5\). This formula therefore handles the pole and infinity without division. The map is a Lattès map since it descends from doubling on \(E\). Its critical points are \(-1,2,\tfrac12\), each of local degree three. The derivative in the finite chart is

\[
f'(t)=\frac{2(t-2)^2(t+1)^2}{(2t-1)^4}.
\]

The critical points land at \(0,1,\infty\), respectively. The points \(0,1\) form a two-cycle and infinity is fixed. In local coordinates, the single-step multipliers on those points are all \(8\). The two-cycle thus has complex multiplier \(64\). At every \(p\ge5\), the same multipliers are units.

## Exact entry and persistence

For a prime \(p\ge5\), a primitive triple has at most one nonunit coordinate. If that coordinate is \(m\), \(n\), or \(h\), then the term order is the order of \(t\), \(t-1\), or \(1/t\), respectively. Each is three times the order of the base because \(9\) is a unit. At the seed, testing the base modulo \(p^2\) directly determines whether its order is one.

At a first entry after the seed, \(t\), \(t-1\), and the denominator of \(t\) are units at the preceding step. Exactly one of the following three contact factors can vanish modulo \(p\). Each displayed term order holds with ordinary integer-normalized \(v_p\).

| First term | Preceding \(t\bmod p\) | Contact factor | Term order at entry |
| --- | --- | --- | ---: |
| \(m^3\) | \(-1\) | \(t+1\) | \(3v_p(t+1)\) |
| \(n^3\) | \(2\) | \(t-2\) | \(3v_p(t-2)\) |
| \(9h^3\) | \(1/2\) | \(2t-1\) | \(3v_p(2t-1)\) |

These expressions follow by factoring \(f(t)\), \(f(t)-1\), and \(1/f(t)\) at the three critical points. The other factors are units at every \(p\ge5\). Given a projective representative \([u:v]\) at the preceding step, \(v\) is a unit, so it suffices to test \(u+v\), \(u-2v\), or \(2u-v\) modulo \(p^2\). A nonzero residue modulo \(p^2\) certifies term order three. A zero residue certifies term order at least six.

After entry, the valuation is preserved. Near \(0\), the formula for \(f(t)-1\) is \(t\) times a unit. Near \(1\), the formula for \(f(t)\) is \(t-1\) times a unit. Near infinity, writing \(w=1/t\) gives

\[
1/f(1/w)=w\frac{(2-w)^3}{(1-w)(1+w)^3}.
\]

Thus the prime keeps its order and alternates between the two cube terms, or stays on \(9h^3\). The control triples remain primitive. When all input bases are units at \(p\ge5\), the three quartic multipliers can vanish only at the distinct residues in the table. If \(p\mid m\), then \(n^3\equiv-9h^3\bmod p\) and \(m'\) and \(h'\) are units. If \(p\mid n\), then \(m^3\equiv9h^3\bmod p\) and \(n'\) and \(h'\) are units. If \(p\mid h\), then \(m^3\equiv n^3\bmod p\) and \(m'\) and \(n'\) are units. At 2 and 3, \(h\) is divisible and \(m,n\) are units initially. That property persists in the quartic, which keeps both cube bases units.

## A finite stopping bound for every good prime

The coordinate-zero points in the cubic map are precisely \(E[3]\), the points killed by multiplication by 3. The \(h=0\) line gives \(O\) and the affine points with \(X=0\). The \(m=0\) and \(n=0\) lines give \(Y=\mp324\) and \(X^3=4B\) in the affine chart. These affine points satisfy the 3-division polynomial \(3X(X^3-4B)\). Equivalently the tangent formula gives \(X(2R)=X(R)\), \(Y(2R)=-Y(R)\) at all of them. The calculation is valid in good characteristic, since \(Y\) is a unit at these affine points.

Let \(N\) be the order of \(Q\bmod p\) in \(E(\mathbb F_p)\). The order after \(j\) doublings is \(N/\gcd(N,2^j)\). A first entry therefore occurs exactly when \(N=2^a\) or \(N=3\cdot 2^a\), and occurs at \(j=a\). In the first case the reduction is \(O\). In the second case it is nonzero 3-torsion.

The same relation distinguishes orders in the lift to \(p^2\). Each coordinate-zero line meets the curve transversely at these points because \(3\) and \(9\) are units. These intersections lift to the 3-torsion over \(\mathbb Z/p^2\mathbb Z\). Consequently an entry has exact term order three if and only if the point of first entry is killed by 3 modulo \(p\) and survives multiplication by 3 modulo \(p^2\). Equivalently \([N]Q\) is nonidentity modulo \(p^2\). The latter criterion uses \(N\) in place of \(3\cdot 2^a\), whose quotient by \(N\) is either \(1\) or \(3\), a unit on the reduction kernel.

Hasse's bound gives \(N\le p+1+\lfloor 2\sqrt p\rfloor\). It is therefore enough to test \(j=0\) through \(\lfloor\log_2(p+1+\lfloor2\sqrt p\rfloor)\rfloor\). The program does this with \(O(\log p)\) modular updates per prime. This bounds the first hit for a specified prime, including primes that never hit, without computing the full group order. The census enumerates the primes within its stated bound.

## Replay results

| Quantity | Count |
| --- | ---: |
| Good primes \(5\le p\le10^6\) | 78,496 |
| Enter at some dyadic step | 69 |
| Excluded at every dyadic step | 78,427 |
| First enter after the Stage 06 controls at \(j\le4\) | 27 |
| Enter with exact term order three | 69 |
| First enter \(m^3\), \(n^3\), or \(9h^3\) | 9, 9, 51 |

The latest entry in this census is \(p=786431\) at \(j=17\), on \(9h^3\). At \(j=16\), the finite parameter satisfies \(t\equiv219238481672\pmod{p^2}\). Thus \(2t-1\equiv557553p\pmod{p^2}\), with \(557553\) a unit, directly certifying order three. The calculation uses only residues through this stage.

The rational map agrees with an independent quartic recurrence modulo \(p^2\) on all 78,496 primes. The replay also checks 237 finite-field point orders and 392,480 prime-step decisions against the exact Stage 06-sized controls. The five exact control sizes are 30, 119, 474, 1,894, and 7,575 bits. Their order-three prime counts through \(10^6\) are 3, 13, 19, 31, and 42, matching Stage 06. [Complete entry census](lattes_results.json)

![Critical and periodic points beside the exact first-entry counts](lattes_entries.png)

The \(p^2\) test has a separate control at \(p=5\). Both seeds \(Q\) and \([5]Q\) reduce to the same point of order two. At the seed their \(t\) residues modulo \(25\) are \(8\) and \(13\), respectively. The first double therefore hits the \(h\) term in both cases. The contact \(2t-1\) has order one for \(Q\) and at least two for \([5]Q\). Exact rational doubling verifies the respective term orders \(3\) and \(6\).

The census concerns the fixed \(Q\) orbit and the bounded prime range. The separate \([5]Q\) control shows how a lift changes the order while leaving the reduced point and entry time the same. The dyadic sums remain 3-full, with orders \(5\) at \(3\) and \(3\) at \(73\) on \(9h^3\). Those orders have gcd one, so that term has no perfect-power exponent above one. [Stage 06 transport proof](../06_prime_orders/TRANSPORT_PROOF.md)

## Replay

Run from this directory with Python 3.10 or later and its standard library.

~~~sh
python3 lattes_transport.py --verify
~~~

To try a different inclusive prime limit, use a separate output file.

~~~sh
python3 lattes_transport.py --prime-limit 2000000 --output /tmp/lattes-2000000.json
~~~
