"""Implements PREREG.md exactly (statistics S1-S6, families F1-F4, decision rule, calibration)."""
import os, re, random, math, json, statistics as st, itertools, sys, zlib
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = f'{HERE}/..'
PAGE = 148


# ---------------- data ----------------
def codex_pages():
    pages, cur = [], None
    for line in open(f'{ROOT}/data/CS_OCR_TRANSLITERATION.txt', encoding='utf-8', errors='replace'):
        line = line.rstrip('\n')
        if line.startswith('###PAGE'):
            cur = []; pages.append(cur); continue
        if line.startswith('#') or cur is None: continue
        cur += [t for t in line.split() if '?' not in t and '.' not in t]
    return [p for p in pages if p]


def chunk(tokens, n=PAGE):
    return [tokens[i:i + n] for i in range(0, len(tokens) - n + 1, n)]


def language_tokens(lang):
    s = open(f'{ROOT}/../data/lm/{lang}.heldout.txt').read().split()
    return s


# ---------------- statistics ----------------
def ed1(a, b):
    if a == b: return False
    la, lb = len(a), len(b)
    if abs(la - lb) > 1: return False
    if la == lb: return sum(x != y for x, y in zip(a, b)) == 1
    if la > lb: a, b, la, lb = b, a, lb, la
    i = 0
    while i < la and a[i] == b[i]: i += 1
    return a[i:] == b[i + 1:]


def _keys(t):
    wild = {t[:i] + '\x00' + t[i + 1:] for i in range(len(t))}
    dels = {t[:i] + t[i + 1:] for i in range(len(t))}
    return wild, dels


def near_repeats(w, W=50):
    """Exact count of tokens that are not in the previous W tokens but are at edit distance 1
    from one of them. Same definition as ed1() over the window, computed with keys:
    substitution <=> shared wildcard key; insertion/deletion <=> one word equals a deletion of the other."""
    from collections import Counter as C
    wildc, delc, idc = C(), C(), C()
    cache = {}
    near = 0
    for i, t in enumerate(w):
        if t not in cache: cache[t] = _keys(t)
        wild, dels = cache[t]
        if idc[t] == 0:
            if any(wildc[k] for k in wild) or delc[t] or any(idc[d] for d in dels):
                near += 1
        for k in wild: wildc[k] += 1
        for d in dels: delc[d] += 1
        idc[t] += 1
        if i >= W:
            o = w[i - W]; ow, od = cache[o]
            for k in ow: wildc[k] -= 1
            for d in od: delc[d] -= 1
            idc[o] -= 1
    return near


def s_tokens(w):
    c = Counter(w); n = len(w); V = len(c)
    p2 = sum((v / n) ** 2 for v in c.values())
    red = sum(a == b for a, b in zip(w, w[1:])) / (n - 1)
    fr = sorted(c.values(), reverse=True)[:1000]
    xs = [math.log(i + 1) for i in range(len(fr))]; ys = [math.log(f) for f in fr]
    mx, my = st.mean(xs), st.mean(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    near = near_repeats(w)
    return {'S1': V, 'S2': sum(v == 1 for v in c.values()) / V, 'S3': red / p2, 'S5': slope, 'S6': near / n}


def s_pages(pages):
    sets = [set(p) for p in pages]
    jac = lambda a, b: len(a & b) / max(1, len(a | b))
    adj = st.mean(jac(a, b) for a, b in zip(sets, sets[1:]))
    rng = random.Random(len(pages))
    if os.environ.get('S4_DISTINCT'):   # sensitivity analysis: random pairs of DISTINCT pages
        pairs = [rng.sample(range(len(sets)), 2) for _ in range(500)]
        rnd = st.mean(jac(sets[i], sets[j]) for i, j in pairs)
    else:                               # as pre-registered and first run (may pair a page with itself)
        rnd = st.mean(jac(sets[rng.randrange(len(sets))], sets[rng.randrange(len(sets))]) for _ in range(500))
    return adj / max(rnd, 1e-9)


def windows(tokens, pages, rng, n=20):
    res = defaultdict(list)
    for _ in range(n):
        i = rng.randrange(max(1, len(tokens) - 10000))
        for k, v in s_tokens(tokens[i:i + 10000]).items(): res[k].append(v)
        j = rng.randrange(max(1, len(pages) - 60))
        res['S4'].append(s_pages(pages[j:j + 60]))
    return {k: (st.mean(v), st.pstdev(v)) for k, v in res.items()}


# ---------------- generators ----------------
def markov_model(chars, k):
    m = defaultdict(Counter)
    for i in range(k, len(chars)):
        m[chars[i - k:i]][chars[i]] += 1
    return {c: (list(d.keys()), list(d.values())) for c, d in m.items()}


def markov_generate(model, k, n_tokens, rng, seed_text):
    out = seed_text[:k]; words = 0
    while words < n_tokens:
        ctx = out[-k:]
        if ctx not in model: ctx = seed_text[rng.randrange(len(seed_text) - k):][:k]; out += ' ' + ctx
        ks, vs = model[ctx]
        ch = rng.choices(ks, vs)[0]; out += ch
        if ch == ' ': words += 1
    return out.split()


def new_word(model, rng, seed_text, k=3):
    """Generate one word from the order-k character chain, starting from a real word-boundary
    context (the k characters ending in a space at a random position of the Codex text)."""
    while True:
        i = rng.randrange(k, len(seed_text))
        if seed_text[i - 1] == ' ': break
    ctx = seed_text[i - k:i]; w = ''
    while True:
        c = ctx[-k:]
        if c not in model: return w or seed_text[i:].split(' ', 1)[0]
        ks, vs = model[c]; ch = rng.choices(ks, vs)[0]
        if ch == ' ':
            if w: return w
            continue
        w += ch; ctx += ch
        if len(w) > 30: return w


def zipf_lexicon(model3, V, a, n, rng, seed_text):
    lex = set()
    while len(lex) < V: lex.add(new_word(model3, rng, seed_text))
    lex = list(lex); rng.shuffle(lex)
    weights = [1 / (r + 1) ** a for r in range(V)]
    return rng.choices(lex, weights, k=n)


def self_citation(model3, W, m, r, n, rng, seed_text, charfreq):
    chars, cw = zip(*charfreq.items())
    out = [new_word(model3, rng, seed_text) for _ in range(5)]
    while len(out) < n:
        if rng.random() < r:
            out.append(new_word(model3, rng, seed_text)); continue
        w = rng.choice(out[-W:])
        if rng.random() < m:
            op = rng.randrange(3); i = rng.randrange(len(w) + (op == 1))
            c = rng.choices(chars, cw)[0]
            if op == 0 and len(w) > 0: w = w[:i] + c + w[i + 1:]
            elif op == 1: w = w[:i] + c + w[i:]
            elif len(w) > 1: w = w[:i] + w[i + 1:]
        out.append(w)
    return out


# ---------------- decision ----------------
def fit(a, b, keys):
    f = {k: abs(a[k][0] - b[k][0]) <= 3 * max(a[k][1], b[k][1], 1e-9) for k in keys}
    return f, sum(f.values())


def main():
    rng = random.Random(1981)
    pages = codex_pages(); tokens = [t for p in pages for t in p]
    N = len(tokens)
    cw = windows(tokens, pages, rng)
    print('Codex: pages', len(pages), 'tokens', N, {k: round(v[0], 3) for k, v in cw.items()}, flush=True)
    text = ' '.join(tokens)
    charfreq = Counter(text.replace(' ', ''))
    models = {k: markov_model(text, k) for k in (1, 2, 3, 4)}
    fams = {}
    fams['F1 natural language'] = [(lang, (lambda L=lang: language_tokens(L)[:N])) for lang in ['en', 'fr', 'de', 'it', 'es', 'la']]
    fams['F2 character Markov'] = [(f'k={k}', (lambda k=k: markov_generate(models[k], k, N, random.Random(k), text))) for k in (1, 2, 3, 4)]
    fams['F3 iid Zipf lexicon'] = [(f'V={V},a={a}', (lambda V=V, a=a: zipf_lexicon(models[3], V, a, N, random.Random(V + int(a * 10)), text)))
                                    for V, a in itertools.product([5000, 20000, 50000], [0.8, 1.0, 1.2])]
    fams['F4 self-citation'] = [(f'W={W},m={m},r={r}', (lambda W=W, m=m, r=r: self_citation(models[3], W, m, r, N, random.Random(W * 100 + int(m * 10) + int(r * 100)), text, charfreq)))
                                 for W, m, r in itertools.product([10, 50, 200], [0.3, 0.6, 0.9], [0.02, 0.1, 0.3])]
    out = {'codex': cw, 'n_tokens': N, 'n_pages': len(pages), 'families': {}}
    sel = sys.argv[1] if len(sys.argv) > 1 else None
    for fname, members in fams.items():
        if sel and not fname.startswith(sel): continue
        keys = ['S1', 'S2', 'S3', 'S4', 'S5'] + ([] if fname.startswith('F1') else ['S6'])
        rows = []
        for name, gen in members:
            t = gen(); p = pages if False else chunk(t)
            mw = windows(t, p, random.Random(zlib.crc32(name.encode())))
            f, nf = fit(cw, mw, keys)
            z = sum(min(abs(cw[k][0] - mw[k][0]) / max(cw[k][1], mw[k][1], 1e-9), 50) for k in keys)
            rows.append({'member': name, 'stats': mw, 'fits': f, 'n_fit': nf, 'z': z})
            print(f"  {fname} {name}: matched {nf}/{len(keys)} failed={[k for k, v in f.items() if not v]} " +
                  ' '.join(f"{k}={mw[k][0]:.3g}" for k in keys), flush=True)
        rows.sort(key=lambda r: (-r['n_fit'], r['z']))
        best = rows[0]
        # calibration: an independent regeneration of the best member must pass against it
        t2 = None
        if fname.startswith('F1'):
            L = best['member']; s = language_tokens(L); t2 = s[len(s) // 2:len(s) // 2 + N] if len(s) > 2 * N else s[-N:]
        else:
            # independent regeneration: same parameters, different random stream
            nm = best['member']
            if fname.startswith('F2'): k = int(nm.split('=')[1]); t2 = markov_generate(models[k], k, N, random.Random(999 + k), text)
            elif fname.startswith('F3'):
                V, a = nm.replace('V=', '').replace('a=', '').split(','); t2 = zipf_lexicon(models[3], int(V), float(a), N, random.Random(4242), text)
            else:
                W, m, r = [x.split('=')[1] for x in nm.split(',')]; t2 = self_citation(models[3], int(W), float(m), float(r), N, random.Random(5151), text, charfreq)
        c1 = windows(t2, chunk(t2), random.Random(11))
        _, cal = fit(c1, best['stats'], keys)
        out['families'][fname] = {'rows': rows, 'compatible': best['n_fit'] == len(keys), 'best': best['member'],
                                  'calibration_pass': cal == len(keys), 'keys': keys}
        print(f"=> {fname}: compatible={best['n_fit'] == len(keys)} (best {best['member']}, {best['n_fit']}/{len(keys)}), calibration_pass={cal == len(keys)}", flush=True)
    json.dump(out, open(f'{ROOT}/results/seraph_families{"_" + sel if sel else ""}{"_s4distinct" if os.environ.get("S4_DISTINCT") else ""}.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
