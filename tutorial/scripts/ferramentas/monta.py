# Monta a versao PT-BR do Prince of Persia 2 (SNES). uso: monta.py SAIDA.sfc   (parte de original/usa.sfc; aumenta de 2 para 4 MB; antes, rode extrai.py)
import sys, os, abertura
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = bytearray(open(B + '/original/usa.sfc', 'rb').read()); assert len(D) == 0x200000; D += b'\xff' * 0x200000
f2 = lambda b, a: (b & 0x7f) * 0x8000 + (a & 0x7fff)
class Asm:
    def __init__(s, org): s.b = bytearray(); s.org = org; s.r = {}; s.fix = []
    def L(s, n): s.r[n] = s.org + len(s.b)
    def __call__(s, *v):
        for x in v:
            if isinstance(x, str): s.fix.append((len(s.b), x)); s.b += b'\0' if x[0] == '>' else b'\0\0'
            else: s.b.append(x)
    def fim(s):
        for p, n in s.fix:
            if n[0] == '>': d = s.r[n[1:]] - (s.org + p + 1); assert -128 <= d < 128, n; s.b[p] = d & 255
            else: s.b[p:p + 2] = s.r[n].to_bytes(2, 'little')
        return bytes(s.b)
def troca(b, a, v, n): p = f2(b, a); assert D[p:p + len(v)] == v, (hex(b), hex(a), D[p:p + len(v)].hex(' ')); assert len(v) == len(n), (len(v), len(n)); D[p:p + len(n)] = n
CE = 0xd000                     # creditos no banco novo
BANCO = 0xc0; NB = 0x40          # banco novo (arquivo 0x200000)
# ---- acentos: letra base + marca na linha de cima (ou cedilha na de baixo). codigos 80-9f no texto; desenhos novos nas posicoes 80-8b da fonte
LETRAS = {'Á': 'A´', 'À': 'A`', 'Â': 'A^', 'Ã': 'A~', 'É': 'E´', 'Ê': 'E^', 'Í': 'I´', 'Ó': 'O´', 'Ô': 'O^', 'Õ': 'O~', 'Ú': 'U´', 'Ç': 'Cç'}
COD = {c: 0x80 + i for i, c in enumerate(LETRAS)}; MARCA = {'´': 0, '`': 1, '^': 2, '~': 3, 'ç': 4}
DES = {0: ['....45..', '...56...'], 1: ['..54....', '...65...'], 2: ['...5....', '..6.6...'], 3: ['...55.4.', '..6.66..'], 4: ['...5....', '....6...', '..65....']}
def lado(nome): return bytearray(open(f'{B}/original/{nome}.bin', 'rb').read())
def desenha(t, lin, y0):          # 4 bits por ponto
    for y, q in enumerate(lin):
        for x, ch in enumerate(q):
            if ch != '.':
                v = int(ch)
                for k in range(4): p = (y0 + y) * 2 + (k & 1) + 16 * (k >> 1); m = 0x80 >> x; t[p] = t[p] & ~m | (m if v >> k & 1 else 0)
    return bytes(t)
fundo = {0: 'vazio', 1: 'borda_cima', 2: 'borda_baixo'}
NOVOS = b''.join(desenha(lado('vazio'), DES[k], 0 if k == 4 else 5) for k in range(5)) + b''.join(desenha(lado('borda_cima'), DES[k], 5) for k in range(4)) + desenha(lado('borda_baixo'), DES[4], 0)   # 80-84 no meio, 85-88 sob a borda, 89 cedilha na borda
# ---- letras avulsas para o menu e marcas para os creditos (mesma fonte da historia, com fundo transparente)
FONTE = open(f'{B}/original/fonte.bin', 'rb').read()
def letra(c):
    t = FONTE[(ord(c) - 32) * 32:][:32]; r = bytearray(32)
    for y in range(8):
        for x in range(8):
            v = sum(((t[16 * p + y * 2 + q] >> (7 - x)) & 1) << (2 * p + q) for p in range(2) for q in range(2)); v = 0 if v == 10 else v
            for p in range(2):
                for q in range(2): r[16 * p + y * 2 + q] |= ((v >> (2 * p + q)) & 1) << (7 - x)
    return bytes(r)
def solto(linhas, altura=16):     # desenho de 16x16 em 4 pedacos (cima esq, cima dir, baixo esq, baixo dir)
    q = [bytearray(32) for _ in range(4)]
    for y, l in enumerate(linhas):
        for x, ch in enumerate(l):
            if ch != '.':
                v = int(ch, 16); t = q[(y >> 3) * 2 + (x >> 3)]
                for k in range(4): t[(y & 7) * 2 + (k & 1) + 16 * (k >> 1)] |= (v >> k & 1) << (7 - (x & 7))
    return q
MENU = 'INCAROPESHMUTFG'; TM = {c: 0x26 + i for i, c in enumerate(MENU)}; Mk = 0x26 + len(MENU)      # posicoes livres da fonte do menu
MENU_D = b''.join(letra(c) for c in MENU) + b''.join(desenha(bytearray(32), DES[k], 0 if k == 4 else 5) for k in range(5))
CRED_D = b''.join(desenha(bytearray(32), DES[k], 0 if k == 4 else 5) for k in range(5))                   # codigos a0-a4 no texto dos creditos
def lista(txt, x=0, y=0xf9):      # palavra do menu = lista de sprites (y, desenho, atributo, x)
    r = b''
    for c in txt:
        b, m = LETRAS.get(c, c + ' ')
        if c != ' ':
            r += bytes([y, TM[b], 0, x & 255])
            if m != ' ': r += bytes([(y + 8 if m == 'ç' else y - 8) & 255, Mk + MARCA[m], 0, x & 255])
        x += 8
    return r + b'\x7f'
SENHA_L = {'E': ['77777777777.', '753112222467', '.72447777747', '.7257...7657', '.724777..77.', '.7144447....', '.7265557....', '.726777..77.', '.7257...7647', '.72677777657', '7667665555 7'.replace(' ', '6'), '77777777777.'],
           'N': ['7777....7777', '75317..75347', '.72147..727.', '.725247.717.', '.7277247727.', '.727.7247 7.'.replace(' ', '2'), '.727..72427.', '.737...7347.', '.747...7557.', '7557...7667.', '7667....767.', '7777.....77.'],
           'H': ['77777..77777', '75347..75347', '.7247..7247.', '.7147..7147.', '.7247777247.', '.7244444447.', '.7355555557.', '.7467777467.', '.7567..7567.', '.7567..7567.', '76667..76667', '77777..77777']}
RODA = {0x60c: solto(SENHA_L['E']), 0x60e: solto(SENHA_L['N']), 0x620: solto(SENHA_L['H']), 0x622: [bytes(32)] * 4}   # W->E  O->N  R->H  D->vazio
# ---- quadro grande "SENHA" (256 cores): S e A sao do proprio jogo; E, N e H seguem o mesmo degrade
IM = open(f'{B}/original/senha_img.bin', 'rb').read(); MAPA = [int.from_bytes(IM[0x5a * 64 + k:][:2], 'little') for k in range(0, 0x800, 2)]
def ponto(X, Y):
    m = MAPA[(8 + (Y >> 3)) * 32 + 7 + (X >> 3)]; t = (m & 0x3ff) * 64; x = X & 7; x = 7 - x if m & 0x4000 else x
    return sum(((IM[t + 16 * p + (Y & 7) * 2 + q] >> (7 - x)) & 1) << (2 * p + q) for p in range(4) for q in range(2))
COR = {y: ponto(8, y) for y in range(5, 35)}
def forma(c):                     # 1 = metal; 17 de largura, linhas 6 a 33
    g = [[0] * 19 for _ in range(40)]
    def cx(x0, x1, y0, y1):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): g[y][x] = 1
    if c == 'H': cx(2, 5, 6, 33); cx(13, 16, 6, 33); cx(5, 13, 18, 20); [cx(a, b, y, y) for a, b in ((1, 6), (12, 17)) for y in (6, 33)]
    if c == 'E': cx(3, 6, 6, 33); cx(2, 16, 6, 7); cx(2, 16, 32, 33); cx(6, 12, 18, 20); cx(15, 16, 8, 10); cx(15, 16, 29, 31); cx(12, 12, 16, 22); cx(14, 14, 8, 8); cx(14, 14, 31, 31)
    if c == 'N':
        cx(2, 4, 6, 33); cx(14, 16, 6, 33); [cx(a, b, y, y) for a, b, y in ((1, 5, 6), (12, 17, 6), (1, 6, 33))]
        for y in range(6, 34): a = 3 + round((y - 6) * 10 / 27); cx(a, a + 3, y, y)
    return g
def glifo(c):
    if c in 'SA':
        a, b = (35, 48) if c == 'S' else (17, 34); r = [[0 if c == 'A' and y < 23 and x < 20 else ponto(x, y) for x in range(a, b)] for y in range(40)]      # sem o pedaco do P vizinho
        return r
    g = forma(c); r = [[0] * 19 for _ in range(40)]
    for y in range(1, 39):
        for x in range(19):
            if g[y][x]: r[y][x] = COR[min(34, max(6, y))]
            elif any(g[y + dy][x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if 0 <= x + dx < 19): r[y][x] = 138
    return r
def quadro():
    P = [glifo(c) for c in 'SENHA']; larg = sum(len(p[0]) for p in P) + 2 * 4; tela = [[0] * 160 for _ in range(40)]; x0 = (144 - larg) // 2 + 4
    for p in P:
        for y in range(40):
            for x, v in enumerate(p[y]): tela[y][x0 + x] = v
        x0 += len(p[0]) + 2
    T = [bytes(64)]; m = [0] * 1024
    for r in range(5):
        for c in range(20):
            t = bytearray(64)
            for y in range(8):
                for x in range(8):
                    v = tela[r * 8 + y][c * 8 + x]
                    for p in range(4):
                        for q in range(2): t[16 * p + y * 2 + q] |= ((v >> (2 * p + q)) & 1) << (7 - x)
            t = bytes(t); T.append(t) if t not in T else None; m[(8 + r) * 32 + 7 + c] = T.index(t)
    assert len(T) <= 0x5a, len(T); return b''.join(T).ljust(0x5a * 64, b'\0'), b''.join(x.to_bytes(2, 'little') for x in m)
QT, QM = quadro()
# ---- creditos: linhas de 32 letras; a marca do acento vai na linha de cima
def creditos():
    a = f2(0x31, 0xada7); L = []
    while D[a]: L.append(bytes(D[a:a + 32])); a += 32
    L = [bytearray(x) for x in L]; TR = {b'A GAME BY': 'UM JOGO DE', b'PRODUCED BY:': 'PRODUÇÃO:', b'ASSISTED BY:': 'ASSISTÊNCIA:', b'PROGRAMMER:': 'PROGRAMAÇÃO:', b'GRAPHICS:': 'GRÁFICOS:', b'MUSICS:': 'MÚSICA:', b'MUSICS ADAPTATION:': 'ADAPTAÇÃO DA MÚSICA:', b'TESTED BY:': 'TESTES:',
          b'SPECIAL THANKS TO (PSYGNOSIS):': 'AGRADECIMENTOS (PSYGNOSIS):', b'SPECIAL THANKS TO (TITUS):': 'AGRADECIMENTOS (TITUS):', b'THE END': 'FIM'}; usados = set()
    def poe(i, txt, x):
        L[i][:] = b' ' * 32; assert x + len(txt) <= 32, txt
        for k, c in enumerate(txt):
            b, m = LETRAS.get(c, c + ' '); L[i][x + k] = ord(b)
            if m != ' ': j = i + 1 if m == 'ç' else i - 1; assert L[j][x + k] in (32, 0xa0 + MARCA[m]), (txt, c, bytes(L[j])); L[j][x + k] = 0xa0 + MARCA[m]
    for i in range(len(L)):
        t = bytes(L[i]).strip(b' ')
        if t in TR and t not in usados:
            usados.add(t); x = len(L[i]) - len(bytes(L[i]).lstrip(b' ')); n = TR[t]; poe(i, n, (32 - len(n)) // 2 if t in (b'A GAME BY', b'THE END') else x)
    assert len(usados) == len(TR), set(TR) - usados
    k = next(i for i, x in enumerate(L) if bytes(x).strip() == b'JORDAN MECHNER'); L[k + 1:k + 1] = [bytearray(b' ' * 32) for _ in range(9)]; poe(k + 6, 'TRADUÇÃO POR', 10); poe(k + 8, '@GUHCLEMENTE', 10)
    return b''.join(map(bytes, L)) + b'\0'
CRED = creditos()
# ---- codigo novo
a = Asm(0x8000)
a.L('trata')                      # entra com a letra em A (8 bits), Y = posicao; volta com C=1 se for comando, senao $27 = desenho e A de 16 bits
a(0xc9, 0xfa, 0xf0, '>limpa', 0xc9, 0xf7, 0x90, '>letra', 0x38, 0x6b)
a.L('limpa')                      # fa: apaga tambem os acentos (linhas 12, 14 e 16 da tela)
a(0xc2, 0x20, 0xda, 0xa2, 54, 0); a.L('l1'); a(0xa9, 0x71, 0, 0x9f, 0x84, 0x04, 0x7f, 0xa9, 0, 0, 0x9f, 0x04, 0x05, 0x7f, 0x9f, 0x84, 0x05, 0x7f, 0xca, 0xca, 0x10, '>l1', 0xfa, 0xe2, 0x20, 0xa9, 0xfa, 0x38, 0x6b)
a.L('letra'); a(0xc2, 0x20, 0x29, 0xff, 0, 0xc9, 0x80, 0, 0xb0, '>ac', 0x38, 0xe9, 0x20, 0, 0x85, 0x27, 0x18, 0x6b)
a.L('ac')                         # acento: desenha a marca e devolve a letra base
a(0xda, 0x29, 0x1f, 0, 0x0a, 0x0a, 0xaa, 0xbf, 'tab', BANCO, 0x85, 0x27, 0xbf, 'tab2', BANCO, 0x48)
a(0xad, 0x22, 0x02, 0x0a, 0x0a, 0x0a, 0x0a, 0x0a, 0x18, 0x6d, 0x20, 0x02, 0x0a, 0xaa, 0x68, 0xc9, 0x84, 0, 0xf0, '>ced')
a(0x48, 0xad, 0x22, 0x02, 0xc9, 0x13, 0, 0xd0, '>meio', 0x68, 0x18, 0x69, 5, 0, 0x80, '>poe'); a.L('meio'); a(0x68); a.L('poe'); a(0x9f, 0xc0, 0xff, 0x7e, 0xfa, 0x18, 0x6b)     # linha de cima = -40h
a.L('ced'); a(0xad, 0x22, 0x02, 0xc9, 0x17, 0, 0xd0, '>c2', 0xa9, 0x89, 0, 0x80, '>c3'); a.L('c2'); a(0xa9, 0x84, 0); a.L('c3'); a(0x9f, 0x40, 0x00, 0x7f, 0xfa, 0x18, 0x6b)
a.L('fonte')                      # depois de carregar a fonte da historia, junta os desenhos novos (posicao 80h)
a(0x22, 0x9b, 0xc0, 0x80, 0x08, 0xc2, 0x30, 0xda, 0xa9, 0x00, 0x58, 0x8d, 0x16, 0x21, 0xa2, 0, 0); a.L('f1'); a(0xbf, 'novos', BANCO, 0x8d, 0x18, 0x21, 0xe8, 0xe8, 0xe0, len(NOVOS) & 255, len(NOVOS) >> 8, 0xd0, '>f1', 0xfa, 0x28, 0x6b)
def manda(rot, alvo, n):          # copia n bytes de "rot" para a VRAM (com a tela apagada)
    a(0xa9, alvo & 255, alvo >> 8, 0x8d, 0x16, 0x21, 0xa2, 0, 0); a.L(rot + '_c'); a(0xbf, rot, BANCO, 0x8d, 0x18, 0x21, 0xe8, 0xe8, 0xe0, n & 255, n >> 8, 0xd0, '>' + rot + '_c')
def gancho(nome, blocos):
    a.L(nome); a(0x22, 0x9b, 0xc0, 0x80, 0x08, 0xc2, 0x30, 0xda); [manda(*b) for b in blocos]; a(0xfa, 0x28, 0x6b)
gancho('menu', [('d_menu', 0x7260, len(MENU_D))]); gancho('cred', [('d_cred', 0x1800, len(CRED_D))])
RB = [(f'd_r{t:x}{h}', t * 16 + 256 * h, 64) for t in RODA for h in (0, 1)]; gancho('roda', RB)
AB = abertura.dados(B)          # telas antes do menu: depois do mapa original, manda os desenhos e os pedacos de mapa novos
a.L('abre'); a(0x22, 0x9b, 0xc0, 0x80, 0x08, 0xc2, 0x30, 0xda)
for q, (t_, m_) in enumerate(AB):
    a(0xa5, 0x3c, 0xc9, q, 0, 0xf0, 3, 0x4c, 'ab_n%d' % q); manda('ab_t%d' % q, 0x2400, len(t_))
    for k, (e_, z_) in enumerate(m_): manda('ab_m%d_%d' % (q, k), e_, len(z_))
    a.L('ab_n%d' % q)
a(0xfa, 0x28, 0x6b)
a.L('img')                        # imagem 0 (PASSWORD) vira SENHA; as outras seguem pelo descompactador do jogo
a(0x08, 0xc2, 0x30, 0xa5, 0x10, 0xc9, 0x10, 0x81, 0xd0, '>i4', 0xa5, 0x11, 0xc9, 0x81, 0xa7, 0xf0, '>i1', 0x80, '>i9')
a.L('i4'); a(0xc9, 0x00, 0x80, 0xd0, '>i9', 0xa5, 0x11, 0xc9, 0x80, 0xa7, 0xd0, '>i9')
a(0xa2, 0, 0); a.L('i3'); a(0xbf, 'q_mapa', BANCO, 0x9f, 0x00, 0x30, 0x7e, 0xe8, 0xe8, 0xe0, len(QM) & 255, len(QM) >> 8, 0xd0, '>i3', 0x28, 0x6b)
a.L('i1'); a(0xa2, 0, 0); a.L('i2'); a(0xbf, 'q_tiles', BANCO, 0x9f, 0x00, 0x30, 0x7e, 0xe8, 0xe8, 0xe0, len(QT) & 255, len(QT) >> 8, 0xd0, '>i2', 0x28, 0x6b)
a.L('i9'); a(0x28, 0x5c, 0x48, 0xcc, 0xb1)
# avisos da fase (as letras da linha de baixo sao poucas: P R E S T A M I N U L F e os numeros)
AV = {c: 0x3e9 + i for i, c in enumerate('PRESTAMINULF')}; AV[' '] = 0
def escreve(txt, pos):
    a(0xa9, pos & 255, pos >> 8, 0x8d, 0x16, 0x21)
    for c in txt: a(0xa9, AV[c] & 255, AV[c] >> 8, 0x8d, 0x18, 0x21)
a.L('aperte'); escreve('APERTE START', 0x32a); a(0x6b)
a.L('tempo'); a(0xad, 0x98, 0x0b, 0x29, 0xff, 0, 0xc9, 1, 0, 0xf0, '>um'); escreve('FALTAM ', 0x329); a(0x80, '>dois'); a.L('um'); escreve(' FALTA ', 0x329); a.L('dois')
a(0xad, 0x98, 0x0b, 0x4a, 0x4a, 0x4a, 0x4a, 0x29, 0x0f, 0, 0x18, 0x69, 0xf5, 0x03, 0x8d, 0x18, 0x21, 0xad, 0x98, 0x0b, 0x29, 0x0f, 0, 0x18, 0x69, 0xf5, 0x03, 0x8d, 0x18, 0x21); escreve(' MIN', 0x332); a(0x6b)
for q, (t_, m_) in enumerate(AB):
    a.L('ab_t%d' % q); a(*t_)
    for k, (e_, z_) in enumerate(m_): a.L('ab_m%d_%d' % (q, k)); a(*z_)
a.L('d_menu'); a(*MENU_D); a.L('d_cred'); a(*CRED_D)
for t in RODA:
    for h in (0, 1): a.L(f'd_r{t:x}{h}'); a(*(RODA[t][2 * h] + RODA[t][2 * h + 1]))
a.L('q_mapa'); a(*QM); a.L('q_tiles'); a(*QT)
a.L('tab')
def par(c): b, m = LETRAS[c]; return (ord(b) - 32).to_bytes(2, 'little') + (0x80 + MARCA[m]).to_bytes(2, 'little')
T4 = b''.join(par(c) for c in LETRAS); a(*T4[:2]); a.L('tab2'); a(*T4[2:]); a.L('novos'); a(*NOVOS)
c = a.fim(); R = a.r; P = f2(NB, 0x8000); D[P:P + len(c)] = c; longe = lambda n: R[n].to_bytes(2, 'little') + bytes([BANCO])
troca(0x31, 0xce0f, bytes.fromhex('302b38e920c22029ff008527'), b'\x22' + longe('trata') + b'\xb0\x27' + b'\xea' * 6)
troca(0x31, 0x9c8f, b'\x22\x9b\xc0\x80', b'\x22' + longe('abre'))
troca(0x31, 0x8be0, b'\x22\x9b\xc0\x80', b'\x22' + longe('fonte'))
troca(0x00, 0x85ca, b'\xa9\xc0\x04\x85\x41\xa2\x40\x01\xa9\x60\x0a', b'\xa9\x80\x04\x85\x41\xa2\xc0\x01\xa9\x40\x0a')      # manda 7 linhas para a tela em vez de 5 (acentos e cedilha)
troca(0x31, 0x8dc9, b'\x22\x9b\xc0\x80', b'\x22' + longe('menu')); troca(0x31, 0x87e3, b'\x22\x9b\xc0\x80', b'\x22' + longe('cred')); troca(0x31, 0x9295, b'\x22\x9b\xc0\x80', b'\x22' + longe('roda'))
for p in (0xcf3f, 0xcf6f): troca(0x31, p, b'\x22\x48\xcc\xb1', b'\x22' + longe('img'))
troca(0x31, 0x87b2, b'\xa9\xad\xb1', b'\xa9' + bytes([CE >> 8, BANCO])); troca(0x31, 0x87b7, b'\xa9\xa7\xad', b'\xa9' + CE.to_bytes(2, 'little')); D[f2(NB, CE):f2(NB, CE) + len(CRED)] = CRED
# roda da senha: S E N H A e tres vazios (aa=S ab=E ac=N ad=H a9=A ae=vazio)
q = f2(0x31, 0x95bb); fim = f2(0x31, 0x95f3); N8 = iter((0xaa, 0xab, 0xac, 0xad, 0xa9, 0xae, 0xae, 0xae)); k = 0
while q < fim:
    assert D[q] == 0xa9 and D[q + 1] in range(0xa8, 0xaf) and D[q + 2] == 0, (hex(q), D[q:q + 3].hex()); D[q + 1] = next(N8); q += 7; k += 1
assert k == 8
# menu
base = f2(0x0f, 0xbd74); LM = [lista('INICIAR'), lista('OPÇÕES'), lista('SENHA'), None, lista('SOM'), lista('ESTÉREO'), lista('MONO'), lista('MÚSICA'), lista('EFEITOS'), lista('SIM'), lista('NÃO')]
livre = [[0xbd74, 0xbe1a], [0xbe3c, 0xbf4a]]
for i, l in enumerate(LM):
    if l:
        r = next(r for r in livre if r[1] - r[0] >= len(l)); D[f2(0x0f, r[0]):f2(0x0f, r[0]) + len(l)] = l; D[0x79e90 + 4 * i:0x79e92 + 4 * i] = r[0].to_bytes(2, 'little'); r[0] += len(l)
# avisos da fase
troca(0x00, 0xbf22, b'\xa9\x2a\x03\x8d\x16', b'\x22' + longe('aperte') + b'\x80'); D[0x3f27] = 0x3f6a - 0x3f28; assert D[0x3f6a:0x3f6c] == b'\x28\x60'
troca(0x00, 0xbf85, b'\xa9\x28\x03\x8d\x16', b'\x22' + longe('tempo') + b'\x60'); assert D[0x4016:0x4018] == b'\xa9\xeb'; D[0x4017] = 0xee; assert D[0x4018:0x401d] == b'\x03\x8d\x18\x21\x60'      # PAUSE -> PAUSA
troca(0x31, 0x9d1d, b'LEVEL 00', b' FASE 00')
# ---- historia: comandos fa=limpa fd x y=posicao f8 f7 n f9=imagem fc n=espera n*32 quadros ff=fim
def pag(L, img=None, minimo=4):        # uma pagina: limpa, imagem, texto e tempo de leitura
    assert len(L) <= 3 and all(len(x) <= 27 for x in L), [len(x) for x in L]; b = b'\xfa' + (b'\xf8\xf7' + bytes([img]) + b'\xf9' if img is not None else b'')
    y = 0x13
    for x in L: b += bytes([0xfd, 3, y]) + bytes(COD.get(ch, ord(ch)) for ch in x); y += 2
    esc = sum(map(len, L)); falta = 90 + 3 * esc; return b + b'\xfc' + bytes([max(minimo, int(-(-falta // 32)))])
CENA = [pag(['NUMA BELA MANHÃ, O PRÍNCIPE', 'CHEGA ÀS PORTAS DA', 'SALA DO TRONO...'], 0x0c), pag(['...E SENTE UM ARREPIO,', 'COMO SE UMA SOMBRA', 'PASSASSE POR ELE.'], 2),
        pag(['ENQUANTO SE APROXIMA', 'DO TRONO...']), pag(['...TODOS NA CORTE', 'OLHAM PARA ELE.'], 1), pag(['A PRINCESA E O SULTÃO', 'NÃO TIRAM OS OLHOS DELE.']), bytes.fromhex('f8f70af9fc04f8f70bf9fc03'),
        pag(['PRINCESA... POR QUE VOCÊ', 'ESTÁ ME OLHANDO ASSIM?'], 1), pag(['COMO OUSA FALAR', 'COM A PRINCESA?'], 4), pag(['GUARDAS! PRENDAM', 'ESSE HOMEM! PRENDAM!'], 6), bytes.fromhex('f8f704f9fc04f8f705f9fc04f8f704f9fc04'),
        pag(['NÃO MACHUQUEM ELE!'], 6), bytes.fromhex('faf8f703f9fc04ff')]
CENAS = {1: CENA,
  3: [pag(['COM O PODER DA CHAMA,', 'O PRÍNCIPE DERROTA', 'O TERRÍVEL VIZIR.'], 0x0d), pag(['DEPOIS, SOBE AS ESCADAS', 'ATÉ O QUARTO', 'DA PRINCESA.']), pag(['A PRINCESA DESPERTA', 'E VÊ, AO SEU LADO,', 'O SEU GRANDE AMOR.'], 0x0e), pag(['OS DOIS VOLTAM', 'AO PALÁCIO... E VIVEM', 'FELIZES PARA SEMPRE.']), b'\xff'],
  4: [pag(['O PRÍNCIPE DEIXA A PÉRSIA', 'DO MESMO JEITO', 'QUE CHEGOU...'], 0x0f), pag(['...ESCONDIDO NUM', 'NAVIO MERCANTE.'], 0x10), pag(['NINGUÉM O CONHECE.', 'TODOS VIRAM A CARA', 'PARA ELE.']), pag(['VENHA ATÉ MIM,', 'PRÍNCIPE...'], 0x11), bytes.fromhex('f8f710f9fafc03f8f709f9fc03f8f712f9fc03ff')],
  5: [pag(['O PRÍNCIPE SOBE NA ESTÁTUA,', 'E O CAVALO GANHA VIDA,', 'COMO POR MAGIA!'], 0x13), pag(['NUM SALTO, O CAVALO', 'LEVANTA VOO E LEVA', 'O PRÍNCIPE ATÉ O TEMPLO.']), b'\xff'],
  6: [pag(['      O TEMPO ACABOU...'], 5), bytes.fromhex('f8fc02ff')]}
E = 0xf400
for i, x in CENAS.items():
    x = b''.join(x); p = f2(NB, E); D[p:p + len(x)] = x; D[0x189cf9 + 4 * i:0x189cfd + 4 * i] = bytes([E >> 8, BANCO, E & 255, E >> 8]); E += len(x)
assert len(c) + 0x8000 <= CE and CE + len(CRED) <= 0xf400 and E <= 0xffff, (hex(len(c) + 0x8000), hex(CE + len(CRED)), hex(E))
D[0x7fd7] = 0x0c; D[0x7fdc:0x7fe0] = b'\xff\xff\0\0'; q = sum(D) & 65535; D[0x7fdc:0x7fe0] = (q ^ 65535).to_bytes(2, 'little') + q.to_bytes(2, 'little')
open(sys.argv[1], 'wb').write(D); print('ok codigo', len(c))
