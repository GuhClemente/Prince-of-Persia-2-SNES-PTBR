# Tira do seu jogo as letras, o quadro PASSWORD e as telas de abertura que o monta.py usa. uso: extrai.py
# O jogo guarda isso comprimido. Em vez de descomprimir, ele roda ate a tela certa e a imagem e lida da memoria de video.
import os, sys, subprocess, shutil, abertura
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = B + '/original/'; T = B + '/trabalho/extrai'; os.makedirs(T, exist_ok=True)
def video(rom, quadros):
    subprocess.run([sys.executable, B + '/ferramentas/roda.py', rom, T, f'w{quadros} r f'], check=True); return open(f'{T}/estado_{quadros:05d}.bin', 'rb').read()[0x204ef:0x304ef]
v = video(O + 'usa.sfc', 2840); open(O + 'fonte.bin', 'wb').write(v[0xA000:0xB000])
for nome, t in (('vazio', 0), ('borda_cima', 0x71), ('borda_baixo', 0x76)): open(f'{O}{nome}.bin', 'wb').write(v[0xA000 + t * 32:0xA020 + t * 32])
# a historia manda mostrar a imagem 0c; numa copia, pede a imagem 0, que e o quadro PASSWORD
D = bytearray(open(O + 'usa.sfc', 'rb').read())
assert D[0x18a8f7:0x18a8fa] == b'\xf7\x0c\xf9'; D[0x18a8f8] = 0
open(T + '/x.sfc', 'wb').write(D); v = video(T + '/x.sfc', 2700); open(O + 'senha_img.bin', 'wb').write(v[0x2000:0x2000 + 0x5a * 64] + v[:0x800])
open(O + 'abertura.bin', 'wb').write(b''.join(abertura.tira(video(O + 'usa.sfc', q), *r) for _, q, *r in abertura.REG))
shutil.rmtree(T); print('Pronto: 6 arquivos em original/')
