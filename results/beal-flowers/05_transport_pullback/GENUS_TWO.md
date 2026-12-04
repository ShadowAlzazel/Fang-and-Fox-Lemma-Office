# Two views of the degree-15 cover

Write \(R_0=6T^2-15T+10\) and \(R_1=6T^2+3T+1\). On the smooth projective normalization of \(V^3=R_0/R_1\), the map to the T-line has degree 3. The two quadratics are squarefree and disjoint. Their four simple zeros or poles show that the ratio is not a cube even over \(\mathbb C(T)\). The map has four ramification points of index 3 and no others, including at infinity. Thus \(2g-2=-6+8=2\).

Compose this map with \(t=\beta_{3,3}(T)\), which has degree 5. Each of 0 and 1 has five geometric preimages of index 3. Above infinity there are three points of index 5. This exhausts ramification and gives the stated degree-15 cover of the marked target. The counts here are over an algebraic closure.

## What field contains the lift?

In the function field put \(w=TV/(T-1)\). The beta identities give \(w^3=t/(t-1)\). The map from the w-line to the t-line has degree 3. Consequently the map from this curve to the w-line has degree 5. Every rational w has a point in its fiber defined over a field of degree at most five. The field can change with w. If \(t=A^3/C^5\) and \(1-t=B^3/C^5\), choose \(w=-A/B\) and a root of \(\beta(T)=t\). Then \(V=-(A/B)(T-1)/T\) belongs to \(\mathbb Q(T)\). In particular, producing a point of degree at most five imposes no additional restriction on the rational w by itself. At \(T=1/2,V=1\) even a rational point on the cover gives \(t=1/2\), whose reduced denominator fails the fifth-power test. The arithmetic descent in [CUBE_DESCENT.md](CUBE_DESCENT.md) supplies a different construction with rational lifts and explicit integer gates.

## Two triangles of branch points

The same curve has an exact hyperelliptic model. With \(a=6(V^3-1)\), \(b=3V^3+15\), \(c=V^3-10\), its equation reads \(aT^2+bT+c=0\). Completing the square with \(Y=2aT+b\) gives

\[
Y^2=b^2-4ac=-15V^6+354V^3-15.
\]

Recover \(T=(Y-b)/(2a)\) when \(V^3\ne1\). Birational equivalence refers to the smooth projective models. The sextic is squarefree. The six branch points have cubed coordinates

\[
\eta_\pm=\frac{59\pm24\sqrt6}{5},\qquad \eta_+\eta_-=1.
\]

Each triple lies on a circle of radius \(\sqrt[3]{\eta_\pm}\), spaced by 120 degrees. Rotation by a cube root of unity permutes each triple. Inversion exchanges the two triples and sends \((V,Y)\) to \((1/V,Y/V^3)\). The equation explains both symmetries seen in the figure. These are branch points for the projection onto V. The three parameter loops in the explorer move sheets of the different projection onto t.

![Reciprocal branch triangles and the finite Newton transport test](transport_obstruction.png)

## A golden field common to every rational fiber

For the degree-five beta polynomial, a direct discriminant calculation gives

\[
\operatorname{Disc}_T(\beta_{3,3}(T)-t)=5\,[900t(1-t)]^2.
\]

For each rational t other than 0 or 1, the splitting field contains a square root of the discriminant by the Vandermonde identity. Hence it contains \(\sqrt5\), and with it the golden ratio. This remains true if the polynomial factors. It holds at the Stage 04 square-denominator control, the same parameter considered with z=5, and ordinary parameters like t=1/2. The common quadratic field records a real property of the flower. To distinguish an integer signature, any field criterion must use information that varies on these controls. For odd x,y the Stage 03 discriminant formula similarly reduces, modulo rational squares, to \((-1)^{(d-1)/2}d\), with \(d=x+y-1\), away from the collision values. At d=9 this square class is trivial.

Over the complex parameter line the five sheets have geometric monodromy \(A_5\). Small loops around 0 and 1 based at a **common** regular parameter give two 3-cycles. They generate a transitive group because the domain with the preimages of the branch values deleted is connected. Their supports therefore meet in exactly one sheet. After a simultaneous relabelling of sheets they can be taken as \((1\,2\,3),(3\,4\,5)\). The supplied finite group calculation generates exactly the 60 even permutations. This proof uses based loops, independently of the explorer's local colour numbering at different starting parameters. Arithmetic permutations of a specialized fiber are a separate question. [Exact group and discriminant tests](spectral_field.py) · [Results](spectral_field_results.json)

The curve, its ramification counts and symmetries have symbolic checks in [genus_two_cover.py](genus_two_cover.py) and [hyperelliptic_flower.py](hyperelliptic_flower.py). For published arithmetic of the fixed (3,3,5) signature, see [Bruin (2000)](https://doi.org/10.1007/10722028_9).
