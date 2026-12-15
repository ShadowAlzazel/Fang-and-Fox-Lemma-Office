"""Fiber lemma. N = p^a M, gcd(p, M) = 1, 1 <= j <= a. If p^j is not in the shadow of A but every p^j d'
(d' | M, d' > 1) is, then |A| >= M.
Proof: for a character e of order p^j of Z_{p^a}, h_e(x) = sum_r e(r) 1_A(r, x) on Z_M has vanishing Fourier
transform at every nontrivial character (those are the conditions Phi_{p^j d'} | A), so h_e is constant; p^j not
in the shadow means sum_x h_e(x) != 0, so the constant is nonzero and every fiber {(r, x)} meets A.
Hence a pair (S, k) with such S and k < M is impossible."""
import json, sys

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]

def fiber_obstruction(N, S, k):
    S = set(S)
    for p in [q for q in range(2, N + 1) if N % q == 0 and all(q % r for r in range(2, q))]:
        a, M = 0, N
        while M % p == 0: M //= p; a += 1
        for j in range(1, a + 1):
            pj = p ** j
            if pj in S: continue
            if all(pj * d in S for d in divisors(M)[1:]) and k < M:
                return (p, j, M)
    return None

if __name__ == "__main__":
    N = int(sys.argv[1]); pairs = json.load(open(sys.argv[2]))["pairs"]
    D = divisors(N)[1:]
    hit = [(m, k, fiber_obstruction(N, [D[i] for i in range(len(D)) if m >> i & 1], k)) for m, k in pairs]
    closed = [h for h in hit if h[2]]
    print(f"{len(closed)} of {len(pairs)} pairs closed by the fiber lemma")
    for m, k, why in closed[:5]:
        print("  e.g. k =", k, "S =", [D[i] for i in range(len(D)) if m >> i & 1], "-> p^j =", why[0] ** why[1], ", needs |A| >=", why[2])


def fiber_bound(N, S, k):
    """Generalized fiber lemma. With p^j not in S, T = {d' | M, d' > 1 : p^j d' not in S} are the orders where the
    Fourier transform of h (on Z_M) may be nonzero besides the trivial character. For a subgroup K of Z_M of order
    kappa, averaging h over cosets of K kills every character nontrivial on K, i.e. every order not dividing M/kappa.
    If no d' in T divides M/kappa, the coset averages equal the nonzero mean, so every coset of K meets a fiber of A,
    and |A| >= M/kappa. Returns the best (p^j, M, kappa, bound) with bound > k, else None."""
    S = set(S)
    best = None
    for p in [q for q in range(2, N + 1) if N % q == 0 and all(q % r for r in range(2, q))]:
        a, M = 0, N
        while M % p == 0: M //= p; a += 1
        for j in range(1, a + 1):
            pj = p ** j
            if pj in S: continue
            T = [d for d in divisors(M)[1:] if pj * d not in S]
            for kappa in divisors(M):
                if all((M // kappa) % d for d in T):
                    bound = M // kappa
                    if bound > k and (best is None or bound > best[3]):
                        best = (pj, M, kappa, bound)
                    break  # smallest kappa gives the largest bound
    return best
