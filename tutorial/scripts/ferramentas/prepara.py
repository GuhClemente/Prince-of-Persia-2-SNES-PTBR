# Confere se original/usa.sfc e a versao certa do jogo. uso: prepara.py
import os, sys, hashlib
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/original/usa.sfc'
if not os.path.exists(P): sys.exit('Falta o arquivo original/usa.sfc')
D = open(P, 'rb').read()
if len(D) % 1024 == 512: D = D[512:]; print('Cabecalho de 512 bytes encontrado e retirado.'); troca = True
else: troca = False
if hashlib.md5(D).hexdigest() != '8eb86c3a88c4faa2cb17e53854f665e2': sys.exit('Essa nao e a versao deste tutorial (americana, sem modificacao).')
if troca: open(P, 'wb').write(D)
print('Tudo certo, pode seguir.')
