# compara as fases do original e da versao nova. uso: fases.py ROM_NOVA PASTA n n n
import sys,subprocess,os; from PIL import Image,ImageChops
N=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R,P=sys.argv[1:3]; L=[int(x) for x in sys.argv[3:]]; os.makedirs(P,exist_ok=True)
A='w1440 b3 w400 b3 w100 b3 w200 b3 w200 f w140 f s7 w50 b0 w40 f l7 w60 r f'
def prep(rom,n,k):
    d=bytearray(open(rom,'rb').read()); assert d[0xc7:0xcb]==b'\xad\x0a\x02\xf0'; d[0xc7:0xcc]=bytes([0xa9,n,0,0x80,0x0a]); q=f'{P}/{k}{n}.sfc'; open(q,'wb').write(d); return q
def go(rom,n,k): return subprocess.Popen([sys.executable,N+'/ferramentas/roda.py',prep(rom,n,k),f'{P}/{k}{n}',A.replace('w200 b3 w200 f','w400 f') if n in (0,5) else A],stdout=subprocess.DEVNULL,creationflags=0x4000 if os.name == 'nt' else 0)
for n in L:
    p=[go(N+'/original/usa.sfc',n,'o'),go(R,n,'n')]; [x.wait() for x in p]; r=[]
    fo=sorted(f for f in os.listdir(f'{P}/o{n}') if f[0]=='q'); fn=sorted(f for f in os.listdir(f'{P}/n{n}') if f[0]=='q'); W=Image.new('RGB',(512*4,448*2))
    for i,(a,b) in enumerate(zip(fo,fn)):
        x=Image.open(f'{P}/o{n}/{a}').convert('RGB'); y=Image.open(f'{P}/n{n}/{b}').convert('RGB'); W.paste(x,(512*i,0)); W.paste(y,(512*i,448)); d=ImageChops.difference(x.crop((0,0,512,390)),y.crop((0,0,512,390))); r.append(d.getbbox())
    W.resize((1024,448)).save(f'{P}/par{n:02d}.png'); s=open([f'{P}/n{n}/'+f for f in os.listdir(f'{P}/n{n}') if f.startswith('estado_')][0],'rb').read(); print('indice',n,'fase',s[0x284+0x6be],'imagem do jogo igual:',[z is None for z in r],flush=True)
