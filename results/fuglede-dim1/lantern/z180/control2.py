"""Stronger positive control: A = sum of progressions {c*t : 0 <= c < n} (mod N), plus a few random
extra points, so shadows are rich. The exact model must rebuild a set with the same size and shadow."""
import random, sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
from shadow import shadow, divisors
from realize import solve, rem_table
random.seed(11)
for N in (60, 90, 180):
    D = divisors(N)[1:]; tables = {d: rem_table(d) for d in D}; rows = []
    while len(rows) < 10:
        A = {0}
        for _ in range(random.choice([1, 2, 3])):
            n = random.choice([2, 3, 5]); t = random.randrange(1, N)
            A = {(a + c * t) % N for a in A for c in range(n)}
        if random.random() < 0.3:
            A |= {random.randrange(N)}
        A = sorted(A)
        S = shadow(A, N)
        if len(S) < 2 or len(A) >= N: continue
        st, A2 = solve(N, len(A), S, D, tables, exact=True, limit=120)
        rows.append((len(A), sorted(S), st, bool(A2) and shadow(A2, N) == S))
    print(N, sum(r[3] for r in rows), "/", len(rows), "rebuilt;", [(r[0], len(r[1]), r[2]) for r in rows], flush=True)
