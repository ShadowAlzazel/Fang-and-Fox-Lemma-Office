# Beal flowers, Stage 05. Transport and rational descent

Fang & Fox Lemma Office · December 2026

A root can be followed continuously as the beta parameter moves. Newton iteration on a fixed fiber fails a stronger test: it cannot preserve all the finite arithmetic markings of the beta pullback when the two left exponents are at least three. To carry the right-hand exponent into an arithmetic proof, we constructed an explicit marked cover and a separate descent over the rational numbers.

[Open the offline, two-plane root explorer](index.html) · [3SAT companion experiment](../../3sat-affine-boundary/README.md) · [Stage 04 in the Office](https://github.com/ShadowAlzazel/Fang-and-Fox-Lemma-Office/blob/18a61c285bfc5edb6f37dcff91663062e5708bd4/results/beal-flowers/04_arithmetic_lift/README.md)

## Which transport is possible?

For the target \((\mathbb P^1;0:x,1:y,\infty:z)\), a local degree e above a point of weight m requires source weight divisible by \(m/\gcd(m,e)\). This is the marked-curve convention used by Darmon. The beta polynomial has degree \(d=x+y-1\). Its minimal source weights are 1 at the anchors 0 and 1, x at each of the other y−1 zeros, y at each of the other x−1 preimages of 1, and \(z/\gcd(z,d)\) at infinity. Keep the full target signature. For instance z=3 and z=15 give identical minimal sources when d=5. [Darmon's M-curves and the generalized Fermat equation](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/04.Aisenstadt-prize/paper.pdf)

Weighted Riemann–Hurwitz gives \(d\chi_{\rm target}-\chi_{\rm source}=(d-\gcd(z,d))/z\). For x,y ≥ 3 the source has characteristic at most −2/3. A degree D>1 marked self-map would require \(\chi\le D\chi\), impossible for negative χ. At (3,3,3), the unmarked point 0 maps to infinity of weight 3 with Newton local degree 2, immediately violating divisibility. At (3,3,5) infinity has weight 1. Exact preimage polynomials at t=1/2 locate 20 finite violations instead. This refutes a global preservation hypothesis for the dynamics at all parameters regardless of their arithmetic status. [Derivation](PROOF.md) · [Polynomial certificates](transport_results.json) · [Independent checks](audit_review.json)

## Eigenvalues and the golden field

The companion eigenvalues are the roots r of \(\beta(r)=t\). At a simple root the Newton multiplier is zero. Changing t moves the root at rate \(r'=1/\beta'(r)\). At x=y=3, t=r=1/2, the three quantities are **1/2, 0 and 8/15**. A loop about either branch value cycles three of the five roots. A loop about both cycles all five. Ramification proves the cycle types and the numerical paths show how the branches move. The earlier certified four-cycle also retains its multiplier under a Möbius change of state coordinates. [Eigenvalue and dynamics notes](EIGEN_HOLOMORPHIC_NOTES.md)

![Continuation around the beta branch values](root_transport.png)

There is a precise golden-ratio connection. At every rational t other than 0 or 1, the degree-five polynomial has discriminant \(5[900t(1-t)]^2\). Its splitting field therefore contains \(\mathbb Q(\sqrt5)\), including at ordinary control parameters. The geometric sheet permutations generate \(A_5\). The constant quadratic field by itself cannot select a primitive Beal parameter. [Proof and controls](GENUS_TWO.md) · [Exact spectral calculations](spectral_field_results.json)

## Two arithmetic routes for (3,3,5)

| Construction | Output from a hypothetical primitive equality | Remaining arithmetic work |
|---|---|---|
| Marked beta cover | A point on a genus-two curve over a field of degree at most five | The curve already gives such points above every rational w. Additional field or integer constraints are essential. |
| Factor \(A^3+B^3=(A+B)(A^2-AB+B^2)\) | A **rational** point on one of two fixed genus-two curves, with explicit lift conditions | Determine rational points passing the denominator, prime, integrality and positivity conditions. |

The first curve has a degree-15 map to the target and branch points arranged in two reciprocal triangles in its hyperelliptic coordinate. Its signed lift is exact. [GENUS_TWO.md](GENUS_TWO.md)

The second route uses the fact that the factor gcd can only be 1 or 3. For general right exponent n this yields either \(3Y^2=4X^n-1\) or \(Y^2=4X^n-3^{2n-3}\). An odd prime shared by both left exponents gives a related two-branch factorization. A finite exact comparison recovered the same lists as direct powering on 27,398 coprime base pairs at every n from 2 to 9. The case n=5 is a calibration against Bruin's published theorem. The missing step for general signatures is a uniform arithmetic exclusion. [Descent, reconstruction and generalization](CUBE_DESCENT.md) · [Bruin's theorem for the fourth and fifth powers](https://doi.org/10.1007/10722028_9)

## Reproduce

Extract the new files at the Fang & Fox repository root with Stage 04 present. From this folder run:

```sh
python3 -m pip install -r requirements.txt
python3 transport_lab.py
python3 transport_lab.py --verify transport_results.json
python3 weighted_controls.py
python3 counterexample_probe.py
python3 eigen_dynamics_lab.py
python3 genus_two_cover.py
python3 hyperelliptic_flower.py
python3 spectral_field.py
python3 cube_descent.py
python3 audit_review.py
node validate_explorer.js
python3 plot_transport.py
```

The eigenvalue program computes its own decimal illustration. The earlier rational interval proof can be rerun from [Stage 03](../03_arithmetic_audit/cycle_certificate.py). The HTML embeds sample paths and runs offline. Its Node validator checks the actual page logic and root residuals. All group orders, factor splits, gcd identities and model counts in the reports use exact arithmetic. Numerical root coordinates and orbit illustrations are labelled separately. The Office's independent review covers Stages 00–04. [Office review at the baseline commit](https://github.com/ShadowAlzazel/Fang-and-Fox-Lemma-Office/blob/18a61c285bfc5edb6f37dcff91663062e5708bd4/results/beal-flowers/OFFICE_REVIEW.md)
