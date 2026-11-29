/* Clique number of the shadow graph G_S = Cay(Z_N, {t : ord(t) in S}) for every shadow S.
 * S runs over all subsets of the nontrivial divisors of N (bit i = i-th divisor > 1, increasing).
 * Output: one byte per shadow mask (omega <= N <= 255), written to stdout.
 * Max clique: bitset branch and bound with greedy colouring (Tomita-style MCQ), seeded with the
 * largest clique number among the one-smaller shadows (G_S grows with S).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#include <unistd.h>
#ifndef W
#define W 4            /* bitset words: N <= 64*W (W=4: N <= 256; W=12: N <= 768) */
#endif
#define MAXN (64 * W)
typedef struct { uint64_t w[W]; } bs;
static int N, nd, divs[64], ordidx[MAXN];
static unsigned char dd[MAXN][MAXN];  /* order index of a - b */

static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }
static inline int empty(const bs *a) { for (int i = 0; i < W; i++) if (a->w[i]) return 0; return 1; }
static inline int first(const bs *a) { for (int i = 0; i < W; i++) if (a->w[i]) return i * 64 + __builtin_ctzll(a->w[i]); return -1; }
static inline void clr(bs *a, int v) { a->w[v >> 6] &= ~(1ULL << (v & 63)); }
static inline void set(bs *a, int v) { a->w[v >> 6] |= 1ULL << (v & 63); }
static void expand(bs P, int size, const bs *adj, int *best, int ub) {
    if (*best >= ub) return;
    int order[MAXN], color[MAXN], cnt = 0, k = 0;
    bs U = P;
    while (!empty(&U)) {
        k++;
        bs Q = U;
        while (!empty(&Q)) {
            int v = first(&Q);
            clr(&U, v); clr(&Q, v);
            for (int i = 0; i < W; i++) Q.w[i] &= ~adj[v].w[i];
            order[cnt] = v; color[cnt] = k; cnt++;
        }
    }
    for (int i = cnt - 1; i >= 0; i--) {
        if (size + color[i] <= *best) return;
        int v = order[i];
        bs NP; for (int j = 0; j < W; j++) NP.w[j] = P.w[j] & adj[v].w[j];
        if (empty(&NP)) { if (size + 1 > *best) *best = size + 1; }
        else expand(NP, size + 1, adj, best, ub);
        if (*best >= ub) return;
        clr(&P, v);
    }
}
int main(int argc, char **argv) {
    N = atoi(argv[1]);
    if (N < 2 || N > MAXN) { fprintf(stderr, "N must be in [2, %d]; rebuild with -DW=<words>\n", MAXN); return 1; }
    nd = 0;
    for (int d = 2; d <= N; d++) if (N % d == 0) divs[nd++] = d;
    for (int t = 1; t < N; t++) { int o = N / gcd(t, N); for (int i = 0; i < nd; i++) if (divs[i] == o) ordidx[t] = i; }
    for (int a = 0; a < N; a++) for (int b = 0; b < N; b++) dd[a][b] = a == b ? 255 : ordidx[((a - b) % N + N) % N];
    long M = 1L << nd;
    unsigned char *om = calloc(M, 1);
    char ck[256], ckt[256], lv[256];
    snprintf(ck, sizeof ck, "om_%d.ckpt", N); snprintf(ckt, sizeof ckt, "om_%d.ckpt.tmp", N); snprintf(lv, sizeof lv, "om_%d.level", N);
    int start = 0;
    FILE *fl = fopen(lv, "r"), *fc = fopen(ck, "rb");
    if (fl && fc) {
        int last; if (fscanf(fl, "%d", &last) == 1 && fread(om, 1, M, fc) == (size_t)M) { start = last + 1; fprintf(stderr, "resuming after popcount %d\n", last); }
    }
    if (fl) fclose(fl); if (fc) fclose(fc);
    for (int pc = start; pc <= nd; pc++) {
        #pragma omp parallel for schedule(dynamic, 16)
        for (long m = 0; m < M; m++) {
            if (__builtin_popcountl(m) != pc) continue;
            int lb = 1, nv = 0, vert[MAXN], best, idx_of[MAXN];
            bs adj[MAXN];
            for (int b = 0; b < nd; b++) if (m >> b & 1) { int v = om[m ^ (1L << b)]; if (v > lb) lb = v; }
            for (int t = 1; t < N; t++) if (m >> ordidx[t] & 1) { idx_of[t] = nv; vert[nv++] = t; }
            if (!nv) { om[m] = 1; continue; }
            for (int i = 0; i < nv; i++) {
                memset(&adj[i], 0, sizeof(bs));
                for (int j = 0; j < nv; j++) if (i != j && (m >> dd[vert[i]][vert[j]] & 1)) set(&adj[i], j);
            }
            bs P; memset(&P, 0, sizeof P);
            for (int i = 0; i < nv; i++) set(&P, i);
            int ub = nv;                                   /* clique inside N(0) has at most nv vertices */
            long full = M - 1, cm = full ^ m;
            if (__builtin_popcountl(cm) < pc && om[cm] > 0) {  /* complement level already done */
                int u = N / om[cm] - 1;                    /* omega(G_S) * omega(G_{S^c}) <= N  (vertex-transitive) */
                if (u < ub) ub = u;
            }
            best = lb - 1;
            if (best > ub) { fprintf(stderr, "BOUND VIOLATION at mask %ld: lb %d > ub %d\n", m, lb, ub + 1); exit(3); }
            /* Symmetry: x -> u x (u a unit mod N) preserves G_S and fixes 0, and moves any second clique
               vertex t of order d onto N/d. So only the |S| vertices N/d need to be tried second. */
            (void)P;
            for (int b = 0; b < nd && best < ub; b++) if (m >> b & 1) {
                int r = idx_of[N / divs[b]];
                if (best < 1) best = 1;
                expand(adj[r], 1, adj, &best, ub);
            }
            om[m] = (unsigned char)(best + 1);
        }
        FILE *f = fopen(ckt, "wb"); fwrite(om, 1, M, f); fflush(f); fsync(fileno(f)); fclose(f); rename(ckt, ck);
        f = fopen(lv, "w"); fprintf(f, "%d\n", pc); fflush(f); fsync(fileno(f)); fclose(f);
        fprintf(stderr, "popcount %d done (checkpoint saved)\n", pc);
    }
    fwrite(om, 1, M, stdout);
    return 0;
}
