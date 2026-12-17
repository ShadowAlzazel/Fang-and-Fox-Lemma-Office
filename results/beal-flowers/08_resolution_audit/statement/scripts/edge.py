from math import gcd
from functools import reduce
def g3(a,b,c): return reduce(gcd,[a,b,c])
# examples (exact integers)
ex=[(2,3,2,3,2,4),(3,3,6,3,3,5),(7,6,7,7,98,3),(3,2,4,2,5,2)]
for A,x,B,y,C,z in ex:
    print(f"{A}^{x}+{B}^{y}={C}^{z}:",A**x+B**y==C**z,"gcd",g3(A,B,C))
# brute search small box: coprime solutions with all exponents >=3 (expect none) and with one exponent 2 (expect some)
N=60; E=range(2,8)
pw={}
for C in range(1,4000):
    for z in E:
        pw.setdefault(C**z,[]).append((C,z))
hits3=[];hits2=[]
for A in range(1,N):
    for B in range(A,N):
        for x in E:
            for y in E:
                s=A**x+B**y
                for C,z in pw.get(s,[]):
                    if g3(A,B,C)==1:
                        (hits3 if min(x,y,z)>=3 else hits2).append((A,x,B,y,C,z))
print("coprime, all exps>=3, A,B<60, C<4000, exps 2..7:",hits3)
print("coprime with some exponent 2 (first 5):",hits2[:5],len(hits2))
# sign reduction: for nonzero ints, s1*a+s2*b=s3*c with a,b,c>0 implies one of a,b,c is sum of the other two
import itertools
ok=True
for a,b,c in itertools.product(range(1,30),repeat=3):
    for s in itertools.product((1,-1),repeat=3):
        if s[0]*a+s[1]*b==s[2]*c and not (a+b==c or a+c==b or b+c==a): ok=False
print("sign reduction holds on 1..29 box:",ok)
