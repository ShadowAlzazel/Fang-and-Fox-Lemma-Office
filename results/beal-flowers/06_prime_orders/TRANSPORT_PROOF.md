# Prime orders along the dyadic elliptic sequence

Let \(B=34992=2^4 3^7\), let \(R=(X,Y)=2^j(73,595)\) on \(Y^2=X^3-B\), and let \(R'=(X',Y')=2R\). Define the tangent slope \(s=3X^2/(2Y)\). Then

\[
X'=s^2-2X=\frac{X(X^3+8B)}{4(X^3-B)},\qquad
Y'=s(X-X')-Y.
\]

The preprint's rational map has coordinates \(x=(Y+324)/(6X)\) and \(y=(Y-324)/(6X)\). It gives \(x^3-y^3=9\). Let \(h\) be their least common positive denominator, and set \(m=hx\), \(n=hy\). At 3 the tangent slope is divisible by 3 because \(X,Y\) start as units and remain units after doubling. Thus \(v_3(x)=v_3(y)=-1\), so \(3\mid h\). A prime dividing any two of \(m^3,n^3,9h^3\) would divide all three, hence would divide \(m,n,h\). The least common denominator excludes this. Consequently the signed relation \(m^3-n^3=9h^3\) gives a positive primitive sum after moving terms.

## Primes on the cube terms

Let \(p\ge5\) divide \(m\) or \(n\). Primitivity makes the other base and \(h\) units. Exactly one of \(x,y\) therefore has positive order. The inverse formulas \(X=108/(x-y)\) and \(Y=324(x+y)/(x-y)\) show that both \(X,Y\) are units. Set \(F=X^3-4B=(Y+324)(Y-324)\). The two factors cannot both vanish modulo \(p\), so the positive order of the cube base equals \(v_p(F)\).

The tangent formula gives

\[
X'-X=\frac{-3XF}{4(X^3-B)}.
\]

Thus \(X'\equiv X\pmod p\) and \(Y'\equiv-Y\pmod p\). Also

\[
\frac{X'^3-4B}{X^3-4B}
=1-\frac{3X(X'^2+X'X+X^2)}{4(X^3-B)}
\equiv 1-\frac{9X^3}{4(X^3-B)}\equiv -2\pmod p.
\]

The ratio is a unit. The positive order persists and the sign change of \(Y\) exchanges the two factors. The new denominator is a unit at \(p\) because the new \(X\) is a unit. This proves the cube-to-cube transport with the same prime order.

## Primes on the term with coefficient nine

If \(p\ge5\) divides \(h\), then \(k=v_p(X)\ne0\). Indeed if \(X\) is a unit then \(Y\) is integral and both map coordinates are integral. If \(k<0\), then \(v_p(Y)=3k/2<0\). The numerator and denominator in the rational formula for \(X'\) have orders \(4k\) and \(3k\) respectively. Thus \(v_p(X')=k\), and \(v_p(x)=v_p(y)=k/2\) remains the same. If \(k>0\), then \(Y\) is a unit and \(Y^2-324^2\equiv-4B\pmod p\) is a unit. Both numerators of the rational map are units. In the formula for \(X'\), the two factors \(X^3+8B\) and \(4(X^3-B)\) are units. Hence \(v_p(X')=k\), and the common order \(-k\) of the two map coordinates remains the same. In either case \(v_p(h)\) persists.

At the seed, \(73\) divides \(h\) exactly once, so it keeps order 3 in \(9h^3\). The computation at 3 gives order 5 there for every step. The two orders have gcd one. At 2, \(v_2(X)=-2j\) and \(v_2(Y)=-3j\) by induction. The terms \(s^2\) and \(-2X\) have orders \(-2j-2\) and \(1-2j\), so the new \(X\) has order \(-2(j+1)\). This gives \(v_2(h)=j+1\), including the seed by direct evaluation. The bit length grows without bound since the largest term is at least \(9h^3\). Sign changes can switch which term is largest. The arithmetic transport follows the two labeled cube bases and the term with coefficient nine.

We used the curve and rational map from Proposition 7.4 of the December 14 manuscript. The restriction to dyadic multiples gives the explicit recurrence above. [Beal's conjecture and primes of order three](https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026)
