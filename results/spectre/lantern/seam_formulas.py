"""Interior recursion + seam closed forms  ->  star-triple counts; compare with OEIS A400813/A400814."""
from fractions import Fraction as Fr
F = [0, 1]
while len(F) < 200: F.append(F[-1] + F[-2])
L = [2, 1]
while len(L) < 200: L.append(L[-1] + L[-2])
seam = {  # level k >= 3
    "major": (lambda k: Fr(L[3*k-1] - 11, 2), lambda k: F[3*k-1] - 5),
    "minor": (lambda k: Fr(3*F[3*k+1] - 4*F[3*k] - 9, 2), lambda k: F[3*k-2] - 4),
}
oeis = {"major": [0,0,0,18,236,2276,19708,162758,1313592,10478312,83073496,656484378],
        "minor": [0,0,0,10,136,1328,11560,95706,773392,6173216,48958800,386964842]}
measured = {"major": {3: (18,16), 4: (94,84), 5: (416,372), 6: (1780,1592), 7: (7558,6760)},
            "minor": {3: (10,9), 4: (57,51), 5: (256,229), 6: (1099,983), 7: (4670,4177)}}
t = [1, 9]
while len(t) < 60: t.append(8*t[-1] - t[-2])
for kind in ("major", "minor"):
    fS, fG = seam[kind]
    assert all((fS(k), fG(k)) == v for k, v in measured[kind].items()), kind
    S, G = [0, 0, 0], [0, 0, 0]
    for n in range(3, 40):
        S.append(7*S[-1] + G[-1] + fS(n)); G.append(6*S[-2] + G[-1] + fG(n))
    assert S[:12] == oeis[kind], (kind, S[:12])
    rec = all(S[n] == 13*S[n-1] - 44*S[n-2] + 28*S[n-3] + 5*S[n-4] - S[n-5] for n in range(5, 40))
    if kind == "major":
        cf = all(S[n] == Fr(11*t[n-1] + t[n], 30) - Fr(F[3*n+1], 2) + Fr(5, 6) for n in range(1, 40))
    else:
        cf = all(S[n] == Fr(19*t[n-1] - t[n], 30) - Fr(F[3*n], 2) + Fr(2, 3) for n in range(1, 40))
    print(f"{kind}: seam formulas match levels 3-7; counts match OEIS a(0..11); recurrence holds n=5..39: {rec}; OEIS closed form n=1..39: {cf}")
