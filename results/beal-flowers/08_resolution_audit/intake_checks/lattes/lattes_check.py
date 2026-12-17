"""Independent check of Stage 07 (Lattès entry census). Written from scratch;
does not import the package. Method: Jacobian-coordinate doubling of Q=(73,595)
on Y^2=X^3-34992 over Z/p^2, triple (m:n:h)=(Y+324Z^3 : Y-324Z^3 : 6XZ),
test which coordinate vanishes mod p (entry) and whether mod p^2 (order 3 vs >=6).
Hasse bound J = floor(log2(p+1+floor(2 sqrt p)))."""
from math import isqrt
from fractions import Fraction
import sys
B = 34992
# algebraic identities, exact
assert 324**3*2 == 1944*B and 1944 == 9*6**3
def sieve(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2, isqrt(n)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def dbl(P, M):
    X, Y, Z = P  # a=0 curve
    XX=X*X%M; YY=Y*Y%M; S=4*X*YY%M; Mm=3*XX%M
    X3=(Mm*Mm-2*S)%M; Y3=(Mm*(S-X3)-8*YY*YY)%M; Z3=2*Y*Z%M
    return (X3, Y3, Z3)
def triple(P, M):
    X, Y, Z = P; Z3 = Z*Z*Z % M
    return ((Y+324*Z3)%M, (Y-324*Z3)%M, 6*X*Z%M)
# exact rational doubling control: check Jacobian triple matches exact for j<=3
def exact_double(x, y):
    l = Fraction(3*x*x, 2*y); x2 = l*l-2*x; return x2, l*(x-x2)-y
x, y = Fraction(73), Fraction(595)
P = (73, 595, 1)
for j in range(4):
    m, n, h = y+324, y-324, 6*x
    X_, Y_, Z_ = P; tr = (Y_+324*Z_**3, Y_-324*Z_**3, 6*X_*Z_)  # exact integers
    # projective equality check: m*tr_h == h*tr_m etc as rationals
    assert m*tr[2] == h*tr[0] and n*tr[2] == h*tr[1]
    x, y = exact_double(x, y)
    X_, Y_, Z_ = P; XX=X_*X_; YY=Y_*Y_; S=4*X_*YY; Mm=3*XX; X3=Mm*Mm-2*S
    P = (X3, Mm*(S-X3)-8*YY*YY, 2*Y_*Z_)
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
primes = [p for p in sieve(LIM) if p >= 5]
enter = []; latest = None
for p in primes:
    M = p*p
    J = (p+1+isqrt(4*p)).bit_length()-1
    P = (73 % M, 595 % M, 1)
    for j in range(J+1):
        tr = triple(P, M)
        z = [i for i in range(3) if tr[i] % p == 0]
        if z:
            assert len(z) == 1, (p, j, tr)
            i = z[0]; exact3 = tr[i] % M != 0
            enter.append((p, j, 'mnh'[i], exact3)); break
        P = dbl(P, M)
from collections import Counter
print('good primes', len(primes))
print('enter', len(enter), 'excluded', len(primes)-len(enter))
print('by term', dict(Counter(e[2] for e in enter)))
print('exact order three', sum(e[3] for e in enter))
print('first enter after j<=4 controls', sum(1 for e in enter if e[1] > 4))
print('latest', max(enter, key=lambda e: e[1]))
print('seed entries', [e for e in enter if e[1] == 0])
print('all', enter)
