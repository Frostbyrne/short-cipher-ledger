// sa.c - simulated-annealing substitution solver for short ciphertexts.
// Batch mode: each input line is one ciphertext (whitespace-separated symbol ids 0..S-1).
// Output per line: best_score<TAB>plaintext<TAB>key   (score = mean log10 P per n-gram)
//
// usage: sa LM.bin ORDER MODE RESTARTS ITERS SEED < ciphers.txt
//   MODE: mono  = injective symbol->letter map (simple substitution, <=26 symbols)
//         homo  = arbitrary symbol->letter map (homophonic)
// Deterministic given SEED.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

#define MAXN 4096
#define MAXS 512
static float *lm; static int ORD; static long LMSZ;

static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double urand(void){ return (rnd() >> 11) * (1.0/9007199254740992.0); }

static int NW; static float win[MAXN]; static int occ[MAXS][MAXN]; static int nocc[MAXS]; static int mark[MAXN], stamp = 0, aff[MAXN];
static long MOD;
static inline float wval(const int *ct, int i, const int *key){ long idx = 0; for (int j = 0; j < ORD; j++) idx = idx*26 + key[ct[i+j]]; return lm[idx]; }
static void build_occ(const int *ct, int n, int S){
    NW = n - ORD + 1; for (int s = 0; s < S; s++) nocc[s] = 0;
    for (int w = 0; w < NW; w++) for (int j = 0; j < ORD; j++){ int s = ct[w+j]; if (nocc[s] == 0 || occ[s][nocc[s]-1] != w) occ[s][nocc[s]++] = w; }
}
static double full(const int *ct, const int *key){ double s = 0; for (int w = 0; w < NW; w++){ win[w] = wval(ct, w, key); s += win[w]; } return s; }
// delta of raw sum if key already modified for symbols a,b (b<0 => only a)
static double delta(const int *ct, const int *key, int a, int b, int *na){
    stamp++; int k = 0; double d = 0;
    for (int t = 0; t < nocc[a]; t++){ int w = occ[a][t]; if (mark[w] != stamp){ mark[w] = stamp; aff[k++] = w; } }
    if (b >= 0) for (int t = 0; t < nocc[b]; t++){ int w = occ[b][t]; if (mark[w] != stamp){ mark[w] = stamp; aff[k++] = w; } }
    for (int t = 0; t < k; t++){ int w = aff[t]; d += wval(ct, w, key) - win[w]; }
    *na = k; return d;
}
static void commit(const int *ct, const int *key, int k){ for (int t = 0; t < k; t++){ int w = aff[t]; win[w] = wval(ct, w, key); } }
static double score(const int *ct, int n, const int *key){
    double s = 0; long idx = 0, mod = 1;
    for (int i = 0; i < ORD-1; i++) mod *= 26;
    for (int i = 0; i < n; i++){
        idx = (idx % mod) * 26 + key[ct[i]];
        if (i >= ORD-1) s += lm[idx];
    }
    return s / (n - ORD + 1);
}


// ---- periodic orientation-shift ("rotating key") + simple substitution ----
// symbols must be geometric ids: id = orient*3 + (arcs-1), orient 0..7, so S = 24.
// plaintext letter at i = cur[ (((o - sh[i%P]) & 7) * 3 + a) ]
static int *SHA; // arc shifts (Nihilist mode) or NULL
static double rot_score(const int *ct, int n, const int *cur, const int *sh, int P, int *pl){
    for (int i = 0; i < n; i++){ int o = ct[i] / 3, a = ct[i] % 3; if (SHA) a = (a - SHA[i % P] + 3) % 3; pl[i] = cur[(((o - sh[i % P]) & 7) * 3) + a]; }
    double s = 0; for (int w = 0; w + ORD <= n; w++){ long idx = 0; for (int j = 0; j < ORD; j++) idx = idx*26 + pl[w+j]; s += lm[idx]; }
    return s;
}
static void rot_solve(const int *ct, int n, int P, int R, long IT, int nih){
    int cur[26], sh[64], bcur[26], bsh[64], pl[MAXN], sha[64], bsha[64];
    SHA = nih ? sha : NULL; for (int j = 0; j < 64; j++) sha[j] = bsha[j] = 0;
    double gbest = -1e18; int NWr = n - ORD + 1;
    for (int r = 0; r < R; r++){
        for (int i = 0; i < 26; i++) cur[i] = i;
        for (int i = 25; i > 0; i--){ int j = rnd() % (i+1); int t = cur[i]; cur[i] = cur[j]; cur[j] = t; }
        for (int j = 0; j < P; j++){ sh[j] = (j == 0) ? 0 : rnd() % 8; sha[j] = (j == 0 || !nih) ? 0 : rnd() % 3; }   // shift 0 fixed: global symmetry
        double sc = rot_score(ct, n, cur, sh, P, pl), T0 = 0.08 * NWr;
        for (long it = 0; it < IT; it++){
            double T = T0 * (1.0 - (double)it / IT) + 1e-6;
            int kind = (P > 1 && rnd() % 8 == 0), a = 0, b = 0, j = 0, old = 0;
            int olda = 0;
            if (kind){ j = 1 + rnd() % (P - 1); old = sh[j]; olda = sha[j]; sh[j] = rnd() % 8; if (nih) sha[j] = rnd() % 3; if (sh[j] == old && sha[j] == olda) continue; }
            else { a = rnd() % 24; b = rnd() % 26; if (a == b) continue; int t = cur[a]; cur[a] = cur[b]; cur[b] = t; }
            double ns = rot_score(ct, n, cur, sh, P, pl), d = ns - sc;
            if (d >= 0 || urand() < exp(d / T)){
                sc = ns; if (sc > gbest){ gbest = sc; memcpy(bcur, cur, sizeof cur); memcpy(bsh, sh, sizeof sh); memcpy(bsha, sha, sizeof sha); }
            } else {
                if (kind){ sh[j] = old; sha[j] = olda; } else { int t = cur[a]; cur[a] = cur[b]; cur[b] = t; }
            }
        }
    }
    if (nih) SHA = bsha;
    rot_score(ct, n, bcur, bsh, P, pl);
    printf("%.5f\t", gbest / NWr);
    for (int i = 0; i < n; i++) putchar('A' + pl[i]);
    putchar('\t'); for (int s = 0; s < 24; s++) putchar('A' + bcur[s]);
    putchar(':'); for (int j = 0; j < P; j++){ putchar('0' + bsh[j]); if (nih) putchar('a' + bsha[j]); }
    putchar('\n'); fflush(stdout);
}

int main(int argc, char **argv){
    if (argc < 7){ fprintf(stderr, "usage: sa LM ORDER mono|homo RESTARTS ITERS SEED\n"); return 1; }
    ORD = atoi(argv[2]); LMSZ = 1; for (int i = 0; i < ORD; i++) LMSZ *= 26;
    FILE *f = fopen(argv[1], "rb"); if (!f){ perror("lm"); return 1; }
    lm = malloc(LMSZ * sizeof(float));
    if (fread(lm, sizeof(float), LMSZ, f) != (size_t)LMSZ){ fprintf(stderr, "short lm\n"); return 1; }
    fclose(f);
    if (argc > 7){  // optional noisy channel: each letter replaced by a uniform random letter w.p. e
        double e = atof(argv[7]);
        if (e > 0) for (long i = 0; i < LMSZ; i++) lm[i] = (float)log10((1 - e) * pow(10.0, lm[i]) + e / 26.0);
    }
    int mono = strcmp(argv[3], "mono") == 0;
    int R = atoi(argv[4]); long IT = atol(argv[5]); rs = strtoull(argv[6], 0, 10) * 2654435761ULL + 88172645463325252ULL;
    static char line[1 << 16];
    int ct[MAXN], key[MAXS], best[MAXS], cur[26 + MAXS];
    while (fgets(line, sizeof line, stdin)){
        int n = 0, S = 0; char *p = line, *e;
        for (;;){ long v = strtol(p, &e, 10); if (e == p) break; ct[n++] = v; if (v + 1 > S) S = v + 1; p = e; }
        if (n < ORD){ printf("nan\t\t\n"); continue; }
        if (strncmp(argv[3], "rot", 3) == 0){ rot_solve(ct, n, atoi(argv[3] + 3), R, IT, 0); continue; }
        if (strncmp(argv[3], "nih", 3) == 0){ rot_solve(ct, n, atoi(argv[3] + 3), R, IT, 1); continue; }
        if (mono && S > 26){ fprintf(stderr, "mono needs <=26 symbols\n"); return 1; }
        double gbest = -1e9;
        for (int r = 0; r < R; r++){
            // init
            if (mono){
                for (int i = 0; i < 26; i++) cur[i] = i;
                for (int i = 25; i > 0; i--){ int j = rnd() % (i+1); int t = cur[i]; cur[i] = cur[j]; cur[j] = t; }
                for (int s = 0; s < S; s++) key[s] = cur[s];
            } else for (int s = 0; s < S; s++) key[s] = rnd() % 26;
            build_occ(ct, n, S);
            double sc = full(ct, key), rb = sc;
            double T0 = 0.08 * NW, T;
            for (long it = 0; it < IT; it++){
                T = T0 * (1.0 - (double)it / IT) + 1e-6;
                int a = rnd() % S, b, old_a, old_b = 0, k;
                if (mono){
                    b = rnd() % 26; if (b == a) continue;
                    old_a = cur[a]; old_b = cur[b]; cur[a] = old_b; cur[b] = old_a; key[a] = cur[a]; if (b < S) key[b] = cur[b];
                } else { b = -1; old_a = key[a]; key[a] = rnd() % 26; if (key[a] == old_a) continue; }
                double d = delta(ct, key, a, (mono && b < S) ? b : -1, &k);
                if (d >= 0 || urand() < exp(d / T)){
                    commit(ct, key, k); sc += d;
                    if (sc > rb) rb = sc;
                    if (sc > gbest * NW + 1e-9){ gbest = sc / NW; memcpy(best, key, S * sizeof(int)); }
                } else {
                    if (mono){ cur[a] = old_a; cur[b] = old_b; key[a] = old_a; if (b < S) key[b] = old_b; }
                    else key[a] = old_a;
                }
            }
        }
        printf("%.5f\t", gbest);
        for (int i = 0; i < n; i++) putchar('A' + best[ct[i]]);
        putchar('\t'); for (int s = 0; s < S; s++) putchar('A' + best[s]);
        putchar('\n'); fflush(stdout);
    }
    return 0;
}
