import sys,glob; from PIL import Image
# desenha a VRAM em 4 bits. uso: vram.py ESTADO SAIDA.png
s=open(sys.argv[1],'rb').read(); v=s[0x204ef:0x304ef]; W=64; im=Image.new('L',(W*8,2048//W*8)); px=im.load()
for t in range(2048):
    for y in range(8):
        a,b,c,d=v[t*32+y*2],v[t*32+y*2+1],v[t*32+16+y*2],v[t*32+17+y*2]
        for x in range(8):
            k=7-x; px[t%W*8+x,t//W*8+y]=((a>>k&1)|(b>>k&1)<<1|(c>>k&1)<<2|(d>>k&1)<<3)*17
im.resize((W*16,2048//W*16),0).save(sys.argv[2])
