# A rational descent for two cubes

Stage 04 recognizes a primitive point at a supplied parameter. The degree-15 beta cover constructed in this stage can lift a rational parameter to a field of degree up to five. Factoring the original powered sum gives a separate route that sends a hypothetical solution to a point over **the rationals**. The right-hand exponent enters its curve equation.

Fix coprime positive A and B, and suppose \(A^3+B^3=C^n\), \(n\ge2\). Set

\[
S=A+B,\quad Q=A^2-AB+B^2,\quad D=B-A.
\]

We can order A and B so D is nonnegative. Then \(SQ=C^n\) and \(4Q=S^2+3D^2\). Modulo S, \(Q\equiv3B^2\), while B is coprime to S. Hence \(\gcd(S,Q)=\gcd(S,3)\). If 3 divides S, substituting \(A=S-B\) gives \(Q=S^2-3SB+3B^2\), so its 3-adic valuation is exactly one.

With \(\delta=[3\mid S]\), the factor valuations force *exactly* the following form for positive u,v:

\[
 S=3^{(n-1)\delta}u^n,\qquad Q=3^\delta v^n,\qquad C=3^\delta uv.
\]

Indeed all other prime exponents in either factor are multiples of n. In the shared-prime branch the exponent in S is \(-1\bmod n\). Conversely the displayed factor equalities give the required power. In both branches \(\gcd(u,v)=1\) and \(3\nmid v\). Every prime dividing v is 1 modulo 6. To see this, such a prime p divides Q and is different from 3. The residue \(-A/B\) in \(\mathbb F_p^\times\) is a nontrivial cube root of unity, since p cannot also divide S. Thus \(3\mid p-1\), and p is odd.

Put \(X=v/u^2\), \(Y=D/u^n\). Substituting in \(4Q=S^2+3D^2\) gives two fixed curves defined over \(\mathbb Q\), each carrying a rational point.

| Case | Curve carrying the rational point | Positive-base range |
|---|---|---|
| \(3\nmid S\) | \(3Y^2=4X^n-1\) | \(0\le Y<1\) |
| \(3\mid S\) | \(Y^2=4X^n-3^{2n-3}\) | \(0\le Y<3^{n-1}\) |

For odd n at least five the smooth projective models are hyperelliptic of genus \((n-1)/2\). The degree-n polynomial on each right side is squarefree and has an additional branch point at infinity. At n=5 these are two fixed genus-two curves over \(\mathbb Q\). The reduced denominator of X is a square. An eligible point must recover positive u,v, integral D and two coprime positive integers \((S-D)/2,(S+D)/2\). This gives a converse with explicit checks. For instance \((X,Y)=(1,1)\) satisfies the first curve for every n and reconstructs a zero base.

**Two positive controls.** For \(11^3+37^3=228^2\), the common-prime branch gives \((u,v,X,Y)=(4,19,19/16,13/8)\). For \(56^3+65^3=671^2\), the coprime-factor branch gives \((11,61,61/121,9/121)\). The signs follow the choice \(D=B-A\).

**Computed comparison.** For every n from 2 through 9, [cube_descent.py](cube_descent.py) enumerates u,v with the bounds deduced from \(1\le A\le B\le300\) and reconstructs A,B. A separate loop counts direct powers for all 27,398 coprime pairs at each n. The lists agree exactly. There are four unordered lifts at n=2 and zero within the box for each other n. All coordinates and ranges are in [cube_descent_results.json](cube_descent_results.json). These data test the transformations. The global fixed-signature result for n=5 comes from Bruin's published work. [Nils Bruin, On Powers as Sums of Two Cubes (2000)](https://doi.org/10.1007/10722028_9)

## Extending the factor split

Let an odd prime \(\ell\) divide both input exponents. Write the original summands as \(a^\ell,b^\ell\). For primitive bases, a and b are coprime. Let \(S=a+b\) and \(Q=(a^\ell+b^\ell)/S\). Expansion at \(a=-b\) gives \(Q\equiv\ell b^{\ell-1}\pmod S\). When \(\ell\mid S\), expand \((S-b)^\ell\) to see that the term \(\ell b^{\ell-1}\) has valuation one and all higher terms in Q have valuation at least two. The middle binomial coefficients are divisible by \(\ell\), and the final \(S^{\ell-1}\) has valuation at least two. Thus \(\gcd(S,Q)=\gcd(S,\ell)\). For \(\delta=[\ell\mid S]\), the two exact factors become

\[
S=\ell^{(n-1)\delta}u^n,\qquad Q=\ell^\delta v^n.
\]

For any prime p dividing v, the order of \(-a/b\bmod p\) is exactly \(\ell\), and consequently \(p\equiv1\pmod{2\ell}\). Set \(h=(b-a)/S\), \(X=v/u^{\ell-1}\). Direct substitution gives a fixed equation over \(\mathbb Q\) for each signature and branch,

\[
  2^\ell X^n=\ell^{\delta((n-1)(\ell-1)-1)}
  \big((1+h)^\ell+(1-h)^\ell\big).
\]

If the original exponents exceed \(\ell\), their additional power gates on a and b must still be enforced. The program checked the factor gcd, exceptional valuation, residue order and homogeneous identities on 834 coprime pair/signature cases at \(\ell=3,5,7\), including 1,382 prime-divisor checks. The exact arguments establish the statements for arbitrary odd prime \(\ell\).

A possible proof target is to classify the rational points on one such fixed curve satisfying its denominator, prime-class, sign and power gates. For n=5 the known answer provides a benchmark. The fixed-curve reduction does not yield a classification uniform in the exponents, or address signatures without a shared odd prime by this factorization.
