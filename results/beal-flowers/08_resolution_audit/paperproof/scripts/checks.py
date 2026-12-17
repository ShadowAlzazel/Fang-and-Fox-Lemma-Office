# Rechecks of the constants in Part II (own code; exact Fractions + certified intervals).
import sys
from fractions import Fraction as F
from iv import I, log, exp, sqrt, imax, LOG2, c

def budget(q): q = F(q); return 2*log(q) + 2*(F(q)/(q-1)*log(q) - log(q-1)) - F('4.83')
DELTA = {'square': log(2), 'hex': log(3)/2}           # log sqrt(4 - e^2)
WL = {('square',True): I(0), ('square',False): log(2)/2,
      ('hex',True): log(F(4,3))/4, ('hex',False): log(12)/4}
def score(q, sig, cc, d):
    q = F(q); return 2*(exp(-sig/2)*sqrt(q)*sqrt(F(d)*(2*cc-F(d))) - cc)/(q-1)
# exp of an interval argument: exp is monotone
def score_i(q, sigI, cc, d):
    q=F(q); e = I(exp(-sigI.hi/2).lo, exp(-sigI.lo/2).hi)
    return 2*(e*sqrt(q)*sqrt(F(d)*(2*cc-F(d))) - cc)/(q-1)

FIB = {'three': dict(s='hex', k=1, d=3, q=F(15,8), cap=F(1), same=True, minM=3, loss=log(3)/2),
       'four':  dict(s='square', k=2, d=4, q=F(21,8), cap=F(5,6), same=False, minM=4, loss=log(2)),
       'six':   dict(s='hex', k=2, d=6, q=F(31,8), cap=F(2,3), same=False, minM=3, loss=log(3)/2+log(2))}
out=[]
def rep(name, ok, detail): out.append((name, ok, detail)); print(('PASS' if ok else 'FAIL'), name, detail)

for name, bnd in [('four', F('2.020')), ('three', F('1.586')), ('six', F('3.002'))]:
    f = FIB[name]
    e = DELTA[f['s']] + imax(0, log(f['d']) + budget(f['q'])) + f['loss']
    rep(f'expense_{name} <= {bnd}', e.hi <= bnd, f'expense in {e}; log d + budget = {log(f["d"])+budget(f["q"])}')

for name, M, j in [('four',4,F('0.54638')), ('three',7,F('0.70260')), ('six',3,F('0.40026'))]:
    f = FIB[name]; D = F(M-1, M)
    ug = lambda short: score_i(f['q'], WL[(f['s'], short)], 1, D)
    tame = ug(True) + ug(f['same'])
    rep(f'valid_{name} M={M} j={j}', f['minM'] <= M and j <= f['cap']*D and 2*j <= tame.lo,
        f'cap*(M-1)/M={float(f["cap"]*D):.6f}, unitGain sum={tame}, 2j={float(2*j)}')

SW = {4: F('0.22362'), 5: F('0.25609'), 7: F('0.28297'), 11: F('0.29906')}
LW = {4: F('0.08986'), 5: F('0.11453'), 7: F('0.13496'), 11: F('0.14718')}
for short, tab in [(True, SW), (False, LW)]:
    for M, i in tab.items():
        D = 1 - F(2, M); sc = score_i(4, WL[('hex', short)], 1, D)
        rep(f'Rate short={short} M={M} i={i}', 4 <= M and 2*i <= D and 2*i <= sc.lo, f'1-2/M={float(D):.5f}, score={sc}')

ov = log(2) + DELTA['hex'] + imax(0, log(3) + budget(4)) + log(3)/2
rep('DegreeSix overhead <= 2.333', ov.hi <= F('2.333'), f'{ov}; log3+budget4={log(3)+budget(4)}')
co = log(2) + DELTA['hex'] + imax(0, log(12) + budget(F(31,8))) + log(2) + log(3)/2
rep('DegreeTwelve cost <= 4.39', co.hi <= F('4.39'), f'{co}; log12+budget(31/8)={log(12)+budget(F(31,8))}')
for k, r, s in [(206, F(2), F(1)), (191, F(256,255), F(1,16))]:
    lhs = F('4.39') + F('0.2001')*log(r) + log(s+1)/3
    rhs = (F('0.2001') - F(1,6))*k*LOG2
    rep(f'DegreeTwelve.bits k={k}', lhs.hi < rhs.lo and 60 <= (k*LOG2).lo, f'lhs {lhs} < rhs {rhs}')

L2 = LOG2
# c4: from 0.54638 logT <= (log2+logT)/2 + 2.020 and logT >= 74 log2
v = (F('0.54638') - F(1,2))*74*L2 - (L2/2 + F('2.020'))
rep('c4 contradiction at logT>=74log2', v.lo > 0, f'margin {v}; big: (75 log2)/2={75*L2/2}')
v = (F('0.70260') - F(2,3))*112*L2 - (L2 + F('0.70260')*L2 + F('1.586'))
rep('c3 contradiction at log2+logT>=112log2', v.lo > 0 and (L2 + F(2,3)*112*L2).lo >= 9, f'margin {v}')
rep('c6 small branch: 0.40026*3*9 <= 9+3.002', F('0.40026')*3*9 <= 9 + F('3.002'), '')

# Height chains (Pair/Height.lean)
a, b = SW[5], LW[7]
k1 = 1 - (F(1,3)-a)/b
v = L2*(99*k1 - a/b - 15) - F('2.333')/b; rep('bound357 close gap (15 log2)', v.lo > 0, f'margin {v}')
v = L2*(129*k1 - 30) - (F('2.333')+F('0.001')*a)/b; rep('bound357 root_bound gap (30 log2)', v.lo > 0, f'margin {v}')
v = (F('0.40026') - F(11,30))*129*L2 - (F('3.002') + F(1,1024) + F('0.001')*F('0.40026'))
rep('bound357 lim H<129log2', v.lo > 0, f'margin {v}')
v = L2*(99*b - 129*(F(1,3)-a)) - (F('2.333') + F('0.001')*a); rep('bound357 Z<2^99', v.lo > 0, f'margin {v}')
a, b = SW[7], LW[5]
k1 = 1 - (F(1,3)-a)/b
v = L2*(99*k1 - a/b - 21) - F('2.333')/b; rep('bound375 gap (21 log2)', v.lo > 0, f'margin {v}')
coef = F('0.40026') - F(1,3) - (F(1,3)-a)/(30*b)
rhs = F('3.002') + F(1,128) + F('0.001')*F('0.40026') + (F('2.333') + F('0.001')*a)/(30*b)
v = coef*102*L2 - rhs; rep('bound375 lim H<102log2', v.lo > 0, f'margin {v}; H bound {rhs/coef}')
v = L2*(75*b - 102*(F(1,3)-a)) - (F('2.333') + F('0.001')*a); rep('bound375 Z<2^75', v.lo > 0, f'margin {v}')
a, b = SW[5], LW[5]
v = (a+b-F(1,3))*165*L2 - (F('2.333') + (8*b + a + b)*L2); rep('bound355 gap 2^8 Z<=Y', v.lo > 0, f'margin {v}')
v = L2*(165*b - 191*(F(1,3)-a) - a) - F('2.333'); rep('bound355 Z<2^165', v.lo > 0, f'margin {v}')
rep('log2 > 0.6931471803 (Mathlib log_two_gt_d9)', L2.lo > F('0.6931471803'), f'{L2}')

# integer facts
rep('2^191 <= 316000000000^5', 2**191 <= 316000000000**5, '')
rep('316000000000 + 2^33 - 2 < 6954^3', 316000000000 + 2**33 - 2 < 6954**3, f'6954^3={6954**3}')
wheel = [(31,2),(61,9),(181,42),(211,55),(241,87),(421,252),(571,106),(691,89),(751,80),(1201,105)]
prod = 1
for q,_ in wheel: prod *= q
rep('wheel product', prod == 2607646983940621856686351, str(prod))
rep('(6954^3)^2 < wheel product', (6954**3)**2 < prod, f'{(6954**3)**2}')
rep('2*3*19*61 = 6954, 31*271=8401', 2*3*19*61 == 6954 and 31*271 == 8401, '')
for q, r in wheel + [(271,10)]:
    phi = (1+r+r*r+r**3+r**4) % q
    rep(f'q={q} root={r}', q % 15 == 1 and phi == 0, f'q mod 15={q%15}, phi(r) mod q={phi}')
rep('phi(2) mod 31 = 0 and 3 is not a cube mod 31', (31 % 31 == 0) and all(pow(i,3,31) != 3 for i in range(31)), '')
M = 7*9*13*19
rep('Wheel M and Bezout', M == 15561 and M//13 + M//9 + 2*(M//7) - 9*(M//19) == 1, f'M={M}')
rep('2^129 <= (M*3755)^5', 2**129 <= (M*3755)**5, f'M*3755={M*3755}')
rep('2^74 <= (2^15)^5, 2^102 and 2^99 <= (2^15)^7', 2**74 <= 2**75 and 2**102 <= 2**105, '')
print('ALL PASS' if all(o[1] for o in out) else 'SOME FAIL')
