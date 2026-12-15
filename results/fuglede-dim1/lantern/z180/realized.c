/* Every realized (shadow, size) pair in Z_N, by exhaustive enumeration with exact integer arithmetic.
   For each divisor d > 1 of N we keep A(X) mod Phi_d(X) as an integer vector and walk all 2^L subsets of the
   low L elements in Gray-code order (one element toggled per step), on top of a fixed prefix of the high
   N - L elements given on the command line, so the 2^(N-L) prefixes can run in parallel.
   Output: one line "mask k" per realized pair (bit i of mask <-> i-th divisor > 1 of N, increasing).
   usage: realized N L prefix */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 40
static int N, nd, dv[MAXN], ph[MAXN];
static int rem[MAXN][MAXN][MAXN]; /* rem[i][x][c]: coefficient c of X^x mod Phi_{dv[i]} */
static int acc[MAXN][MAXN], nz[MAXN];
static unsigned char seen[1 << 20][MAXN + 1];

static void polydiv(int *num, int dn, const int *den, int dd, int *quo) { /* exact, den monic */
    for (int i = dn - dd; i >= 0; i--) {
        int c = num[i + dd]; quo[i] = c;
        for (int j = 0; j <= dd; j++) num[i + j] -= c * den[j];
    }
}

int main(int argc, char **argv) {
    N = atoi(argv[1]); int L = atoi(argv[2]); long prefix = atol(argv[3]);
    static int cyc[MAXN + 1][MAXN + 1]; static int deg[MAXN + 1];
    for (int d = 1; d <= N; d++) if (N % d == 0) {
        int num[MAXN + 2]; memset(num, 0, sizeof num); num[0] = -1; num[d] = 1; int dn = d;
        for (int e = 1; e < d; e++) if (d % e == 0) {
            int quo[MAXN + 2]; memset(quo, 0, sizeof quo);
            polydiv(num, dn, cyc[e], deg[e], quo);
            for (int i = 0; i <= dn; i++) if (num[i]) { fprintf(stderr, "inexact division\n"); return 1; }
            dn -= deg[e]; memcpy(num, quo, sizeof quo);
        }
        deg[d] = dn; memcpy(cyc[d], num, sizeof(int) * (dn + 1));
        if (d > 1) { dv[nd] = d; ph[nd] = dn; nd++; }
    }
    for (int i = 0; i < nd; i++) {
        int f = ph[i], r[MAXN + 1]; memset(r, 0, sizeof r); r[0] = 1;
        for (int x = 0; x < N; x++) {
            for (int c = 0; c < f; c++) rem[i][x][c] = r[c];
            for (int c = f; c > 0; c--) r[c] = r[c - 1]; r[0] = 0;          /* multiply by X */
            int lead = r[f]; for (int c = 0; c <= f; c++) r[c] -= lead * cyc[dv[i]][c];
        }
    }
    int k = 0;
    for (int x = L; x < N; x++) if (prefix >> (x - L) & 1) {
        k++; for (int i = 0; i < nd; i++) for (int c = 0; c < ph[i]; c++) acc[i][c] += rem[i][x][c];
    }
    for (int i = 0; i < nd; i++) { nz[i] = 0; for (int c = 0; c < ph[i]; c++) nz[i] += acc[i][c] != 0; }
    unsigned long long cur = 0, steps = 1ULL << L;
    for (unsigned long long s = 0; s < steps; s++) {
        if (s) {
            int b = __builtin_ctzll(s); int sg = (cur >> b & 1) ? -1 : 1; cur ^= 1ULL << b; k += sg;
            for (int i = 0; i < nd; i++) {
                int *a = acc[i], *rr = rem[i][b], z = nz[i];
                for (int c = 0; c < ph[i]; c++) { int o = a[c]; int n = o + sg * rr[c]; a[c] = n; z += (n != 0) - (o != 0); }
                nz[i] = z;
            }
        }
        int mask = 0; for (int i = 0; i < nd; i++) if (!nz[i]) mask |= 1 << i;
        seen[mask][k] = 1;
    }
    for (int m = 0; m < (1 << nd); m++) for (int kk = 0; kk <= N; kk++) if (seen[m][kk]) printf("%d %d\n", m, kk);
    return 0;
}
