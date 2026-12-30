# Telas antes do menu: licenciado por / APRESENTA / UM JOGO DE / PROGRAMACAO (c) 1995. Devolve desenhos e mapas novos.
# usa original/abertura.bin (letras do proprio jogo, tiradas da memoria de video)
import os
REG = [('jogo', 780, 13, 20, 9, 11), ('jordan', 780, 9, 24, 14, 17), ('titus', 1020, 7, 25, 10, 12), ('psy', 570, 7, 25, 21, 23)]      # nome, quadro, colunas, linhas
def tira(v, c0, c1, r0, r1):      # v = memoria de video; devolve um byte por ponto
    def px(X, Y):
        k = ((Y >> 3) * 32 + (X >> 3)) * 2; m = v[k] | v[k + 1] << 8; t = 0x2000 + (m & 0x3ff) * 32; x = X & 7; y = Y & 7; x = 7 - x if m & 0x4000 else x; y = 7 - y if m & 0x8000 else y
        return sum(((v[t + 16 * p + y * 2 + q] >> (7 - x)) & 1) << (2 * p + q) for p in range(2) for q in range(2))
    return bytes(px(x, y) for y in range(r0 * 8, r1 * 8) for x in range(c0 * 8, c1 * 8))
def telas(base):
    b = open(base + '/original/abertura.bin', 'rb').read(); G = {}; p = 0
    for n, _, c0, c1, r0, r1 in REG: w = (c1 - c0) * 8; h = (r1 - r0) * 8; G[n] = [b[p + y * w:p + y * w + w] for y in range(h)]; p += w * h
    assert p == len(b)
    def corta(g, y0, h=10):       # separa as letras pelas colunas vazias
        L = []; at = None
        for x in range(len(g[0]) + 1):
            cheio = x < len(g[0]) and any(g[y][x] for y in range(y0, y0 + h))
            if cheio and at is None: at = x
            if not cheio and at is not None: L.append([g[y][at:x] for y in range(y0, y0 + h)]); at = None
        return L
    def grau(l, cheio): return [[None if not v else min(2, max(0, cheio(v))) for v in q] for q in l]      # 0 = cheio, 1 e 2 = cantos
    J = dict(zip('JORDANMECHNER', corta(G['jordan'], 7))); assert len(corta(G['jordan'], 7)) == 13; F = {k: grau(l, lambda v: v - 9) for k, l in J.items()}
    g_ = corta(G['jogo'], 3); assert len(g_) == 5, len(g_); F['G'] = grau(g_[1], lambda v: {2: 2, 5: 1}.get(v, 0))
    t_ = corta(G['titus'], 0); assert len(t_) == 17, len(t_); F['P'] = grau(t_[6], lambda v: 8 - v); F['1'] = grau(t_[13], lambda v: 5 - v); F['9'] = grau(t_[14], lambda v: 5 - v); F['5'] = grau(t_[16], lambda v: 4 - v)
    arte = lambda q: [[None if c == '.' else int(c) for c in l] for l in q]
    F['U'] = arte(['00..00'] * 8 + ['100001', '210012']); F['©'] = arte(['..000000..', '.0......0.', '0..0000..0', '0.00.....0', '0.00.....0', '0.00.....0', '0.00.....0', '0..0000..0', '.0......0.', '..000000..'])
    TIL = arte(['.00..0', '0..00.']); CED = arte(['..00..', '...00.', '..00..'])
    def linha(txt, x, y, pts, cor):
        for c in txt:
            if c == ' ': x += 6; continue
            l = F[{'Ç': 'C', 'Ã': 'A'}.get(c, c)]; K = [(0, l)] + ([(-3, TIL)] if c == 'Ã' else []) + ([(10, CED)] if c == 'Ç' else [])
            for dy, d in K:
                for j, q in enumerate(d):
                    for i, v in enumerate(q):
                        if v is not None: pts[x + i, y + dy + j] = cor(x + i, y + dy + j, v)
            x += len(l[0]) + 2
        return x
    larg = lambda t: sum(6 if c == ' ' else len(F[{'Ç': 'C', 'Ã': 'A'}.get(c, c)][0]) + 2 for c in t) - 2
    R = []
    # 0: licenciado por
    LC = {'l': ['96..', '85..', '75..', '63..', '53..', '33..', '23..', '1332', '.122'], 'i': ['96', '53', '..', '96', '85', '75', '63', '23', '12'], 'c': ['', '', '.9862', '96332', '73...', '63...', '53...', '13332', '.1222'],
          'e': ['', '', '.9886.', '963332', '83..32', '633332', '53....', '13332.', '.1222.'], 'n': ['', '', '98762.', '853332', '75..32', '63..32', '33..32', '23..32', '12..22'], 'a': ['', '', '.9864', '96333', '83.33', '33.32', '33.32', '13332', '.1222'],
          'd': ['...95', '...75', '.9864', '96333', '83.33', '33.32', '33.32', '13332', '.1222'], 'o': ['', '', '.986.', '96333', '83.33', '63.32', '53.32', '13332', '.122.'], 'p': ['', '', '9865.', '85352', '73.32', '63.32', '53.32', '33332', '3322.', '32...', '32...', '22...'], 'r': ['', '', '9862', '8533', '75..', '63..', '33..', '23..', '12..']}
    VC = [0, 2, 3, 4, 5, 6, 7, 8, 9, 11]; pts = {}; T = 'licenciado por'; w = sum(5 if c == ' ' else max(map(len, LC[c])) + 1 for c in T) - 1; x = 131 - w // 2
    for c in T:
        if c == ' ': x += 5; continue
        for j, q in enumerate(LC[c]):
            for i, ch in enumerate(q):
                if ch != '.': pts[x + i, 80 + j] = VC[int(ch)]
        x += max(map(len, LC[c])) + 1
    R.append((pts, 0, 10, 12, 10, 22))
    # 1: APRESENTA (fundo 15; o miolo das letras e a cor 0, que o jogo colore linha a linha)
    g = G['psy']; W = len(g[0]); meio = {}
    def trechos(q):               # pedacos seguidos de letra numa linha
        L = []; at = None
        for x in range(W + 1):
            c = x < W and q[x] != 15
            if c and at is None: at = x
            if not c and at is not None: L.append((at, x)); at = None
        return L
    TR = [trechos(g[y]) for y in range(14)]; fimT = TR[1][-2][1]
    for y in range(14):           # tira o S final: quantos pedacos do fim de cada linha sao dele
        n = {0: 0, 6: 2, 7: 3, 13: 0}.get(y, 1)
        for a_, b_ in TR[y][:len(TR[y]) - n]:
            for x in range(a_, min(b_, fimT) if y == 0 else b_): meio[x, y] = g[y][x]
    cheia = set()
    for y in range(11):           # A: duas pernas inclinadas e a travessa
        e = 8 - y * 8 // 10; d = 13 + y * 8 // 10
        for x in range(e, d + 1):
            if x < e + 5 or x > d - 5 or y < 2 or 6 <= y <= 7: cheia.add((x, y + 1))
    A = {}
    for (x, y) in cheia:
        A[x, y] = 0
        for dx, dy, c in ((-1, 0, 6), (0, -1, 6), (1, 0, 9), (0, 1, 9)):
            if (x + dx, y + dy) not in cheia: A.setdefault((x + dx, y + dy), c)
    def encosta(fixo, movel, passo):      # aproxima ate faltar um ponto de fundo entre as letras
        o = passo * 200; viz = {(x + a, y + b_) for x, y in fixo for a in (-1, 0, 1) for b_ in (-1, 0, 1)}
        while not any((x + o - passo, y) in viz for x, y in movel): o -= passo
        return {(x + o, y): v for (x, y), v in movel.items()}
    tudo = {**encosta(meio, A, -1), **meio, **encosta(meio, A, 1)}; x0 = min(x for x, _ in tudo); x1 = max(x for x, _ in tudo); o = 128 - (x0 + x1 + 1) // 2
    R.append(({(x + o, y + 168): v for (x, y), v in tudo.items()}, 15, 21, 23, 4, 28))
    # 3: UM JOGO / DE
    pts = {}; cor = lambda x, y, v: 2 if v == 2 else 5 if v == 1 else 6 + ((x ^ y) >> 1 & 1)
    linha('UM JOGO', 130 - larg('UM JOGO') // 2, 75, pts, cor); R.append((pts, 0, 9, 11, 9, 24)); pts = {}
    cor = lambda x, y, v: 2 if v == 2 else 6 if v == 1 else 7 + ((x ^ y) >> 1 & 1); linha('DE', 130 - larg('DE') // 2, 96, pts, cor); R.append((pts, 0, 12, 14, 9, 24))
    # 2: PROGRAMACAO (c) 1995, com o brilho no meio como no original
    pts = {}; T = 'PROGRAMAÇÃO © 1995'; w = larg(T); x0 = 128 - w // 2
    cor = lambda x, y, v: max(1, 4 + round(4 * (1 - abs((x - x0) / w * 2 - 1)) ** .7) - v); linha(T, x0, 80, pts, cor); R.append((pts, 0, 9, 12, 4, 28))
    return R                      # (pontos, fundo, linha0, linha1, coluna0, coluna1)
def dados(base, primeiro=0x140):  # devolve [desenhos, [(endereco na VRAM, mapa)]] para cada tela 0-3
    S = [[[], []] for _ in range(4)]
    for n, (pts, fundo, r0, r1, c0, c1) in zip((0, 1, 3, 3, 2), telas(base)):
        T, M = S[n]; fora = [q for q in pts if not (c0 * 8 <= q[0] < c1 * 8 and r0 * 8 <= q[1] < r1 * 8)]; assert not fora, (n, fora[:4])
        for r in range(r0, r1):
            m = b''
            for c in range(c0, c1):
                t = bytearray(32); usado = False
                for y in range(8):
                    for x in range(8):
                        v = pts.get((c * 8 + x, r * 8 + y), fundo); usado |= v != fundo
                        for k in range(4): t[y * 2 + (k & 1) + 16 * (k >> 1)] |= (v >> k & 1) << (7 - x)
                t = bytes(t)
                if usado and t not in T: T.append(t)
                m += (primeiro + T.index(t) if usado else 0).to_bytes(2, 'little')
            M.append((r * 32 + c0, m))
    return [(b''.join(T), M) for T, M in S]