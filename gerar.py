"""Gera o mapa do escritorio diga-nos (WorkAdventure). Precisa de Pillow e de logo-diga-nos.png."""
import json,os
from PIL import Image, ImageDraw, ImageFont
VERSAO="v11"
T,W,H,S=32,39,40,4                      # S = desenho em 4x, reduzido no fim
# paleta da logo
NAVY,SKY="#10233F","#8CCBF5"
NAVY2,NAVY3,AZUL,CEU2,GELO,GELO2,BRANCO,PRATA="#1D3A61","#34557F","#5E97C6","#B9DFF8","#EAF5FD","#D5E9F7","#FFFFFF","#A9BFD3"
GF="/usr/share/fonts/truetype/google-fonts/"
def fonte(nome,tam,peso=None):
    f=ImageFont.truetype(GF+nome,int(tam*S))
    if peso: f.set_variation_by_axes([peso])
    return f
class D:
    """tela em unidades de pixel do mapa"""
    def __init__(s,w,h,base=None):
        s.w,s.h=w,h
        s.im=base.copy() if base else Image.new("RGBA",(w*S,h*S),(0,0,0,0)); s.d=ImageDraw.Draw(s.im)
    def r(s,x,y,w,h,c,o=None,r=0,lw=1):
        s.d.rounded_rectangle((x*S,y*S,(x+w)*S-1,(y+h)*S-1),r*S,fill=c,outline=o,width=int(lw*S) if o else 0);return s
    def e(s,x,y,w,h,c=None,o=None,lw=1):
        s.d.ellipse((x*S,y*S,(x+w)*S-1,(y+h)*S-1),fill=c,outline=o,width=int(lw*S) if o else 0);return s
    def p(s,pts,c): s.d.polygon([(a*S,b*S) for a,b in pts],fill=c);return s
    def l(s,pts,c,lw=1): s.d.line([(a*S,b*S) for a,b in pts],fill=c,width=int(lw*S),joint="curve");return s
    def sombra(s,x,y,w,h,r=4,a=45):
        t=Image.new("RGBA",s.im.size,(0,0,0,0));ImageDraw.Draw(t).rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S),r*S,fill=(16,35,63,a))
        s.im.alpha_composite(t);return s
    def t(s,x,y,txt,f,c,anchor="mm"): s.d.text((x*S,y*S),txt,font=f,fill=c,anchor=anchor);return s
    def out(s): return s.im.resize((s.w,s.h),Image.BOX)

tiles=[];cache={};SOLID=set()
def tile(im,solid):
    k=(im.tobytes(),solid)
    if k not in cache:
        tiles.append(im);cache[k]=len(tiles)
        if solid: SOLID.add(len(tiles))
    return cache[k]
grid=lambda:[0]*(W*H)
floor,rug,walls,furn,start=grid(),grid(),grid(),grid(),grid()
def place(L,x,y,d,solid=False):
    """fatia um desenho em blocos e coloca no mapa"""
    im=d.out()
    for j in range(im.height//T):
        for i in range(im.width//T):
            c=im.crop((i*T,j*T,i*T+T,j*T+T))
            if c.getbbox(): L[(y+j)*W+x+i]=tile(c,solid)
# ---------- pisos ----------
def marmore():
    "placas claras com losangos marinho nas juncoes (cabochao neoclassico)"
    d=D(64,64).r(0,0,64,64,"#F3F8FC")
    d.l([(6,20),(18,12),(30,15),(44,5)],"#E3EDF6",1.2).l([(20,56),(34,46),(52,50),(61,40)],"#E3EDF6",1.2)
    d.r(0,0,64,.8,"#CFDFEC").r(0,0,.8,64,"#CFDFEC")
    for a in (0,64):
        for b in (0,64): d.p([(a-6,b),(a,b-6),(a+6,b),(a,b+6)],NAVY3)
    return d
def xadrez(a,b):
    d=D(64,64).r(0,0,64,64,a).r(32,0,32,32,b).r(0,32,32,32,b)
    for x in (0,32):
        for y in (0,32): d.l([(x+5,y+24),(x+14,y+15),(x+27,y+9)],(255,255,255,90),1)
    return d
def parquet(a,b,c):
    "espinha de peixe"
    d=D(64,64).r(0,0,64,64,a)
    for x in range(0,64,16):
        sobe=(x//16)%2
        for k,y in enumerate(range(-32,96,16)):
            y0,y1=(y+16,y) if sobe else (y,y+16)
            if k%2: d.p([(x,y0),(x+16,y1),(x+16,y1+16),(x,y0+16)],b)
            d.l([(x,y0),(x+16,y1)],c,.8)
        d.l([(x,0),(x,64)],c,.8)
    return d
def liso(a,b):
    d=D(64,64).r(0,0,64,64,a)
    for x in range(8,64,16):
        for y in range(8,64,16): d.p([(x-1.6,y),(x,y-1.6),(x+1.6,y),(x,y+1.6)],b)
    return d
PISO={n:d.out() for n,d in dict(marmore=marmore(),xadrez=xadrez("#F3F8FC","#BFDCF0"),
  parquet=parquet("#C6D8E7","#BBD0E1","#A9C1D5"),parquet_escuro=parquet("#8FA9C1","#839EB8","#7490AB"),
  suave=liso("#D3E7F5","#B4D3EA"),foco=liso("#A9CBE4","#8FB7D6"),mosaico=xadrez("#E4F0F9","#D2E5F3")).items()}
def piso(x,y,w,h,n):
    for j in range(y,y+h):
        for i in range(x,x+w):
            a,b=i%2*T,j%2*T; floor[j*W+i]=tile(PISO[n].crop((a,b,a+T,b+T)),False)
def tapete(x,y,w,h,base,borda,det):
    w*=T;h*=T
    d=D(w,h).r(1,1,w-2,h-2,borda,r=2).r(5,5,w-10,h-10,det,r=1).r(6.5,6.5,w-13,h-13,base,r=1)
    # cantos chanfrados
    for cx in (6.5,w-6.5):
        for cy in (6.5,h-6.5): d.e(cx-7,cy-7,14,14,borda).e(cx-3,cy-3,6,6,det)
    d.r(1,1,w-2,h-2,None,borda,2,5)
    place(rug,x//1,y//1,d)
# ---------- paredes ----------
eh=[[False]*W for _ in range(H)]
def par(x,y,w,h,v=True):
    for j in range(y,y+h):
        for i in range(x,x+w): eh[j][i]=v
itens={}
def desenha_paredes():
    g=lambda i,j: j>=H or (0<=i<W and 0<=j and eh[j][i])
    for j in range(H):
        for i in range(W):
            if not eh[j][i]: continue
            d=D(T,T).r(0,0,T,T,NAVY)
            face=not g(i,j+1)
            if face:                    # frente: cornija, painel e rodape
                d.r(0,9,T,23,"#F7FBFE").r(0,9,T,2,SKY).r(0,11,T,1.2,"#C9DDED")
                for k in range(2,T,6): d.r(k,12.2,3,1.8,"#C9DDED")
                d.r(3,16.5,26,9,None,"#C3D8E9",.6,1).r(0,28.5,T,3.5,NAVY3)
            alt=9 if face else T
            if not g(i-1,j): d.r(0,0,1.6,alt,AZUL)
            if not g(i+1,j): d.r(T-1.6,0,1.6,alt,AZUL)
            if not g(i,j-1): d.r(0,0,T,1.6,AZUL)
            im=d.out()
            walls[j*W+i]=tile(im,True)
    for (x,y),fn in itens.items():
        if not eh[y][x]: continue
        base=tiles[walls[y*W+x]-1]; d=fn()
        im=d.out()
        for i in range(im.width//T):
            b=tiles[walls[y*W+x+i]-1].copy(); b.alpha_composite(im.crop((i*T,0,i*T+T,T))); walls[y*W+x+i]=tile(b,True)
def janela(): return D(32,32).r(4,11,24,18,NAVY2,r=1).r(5.5,12.5,21,15,"#CDEBFD").p([(5.5,27.5),(16,12.5),(21,12.5),(10,27.5)],"#E9F7FF").r(15.2,12.5,1.6,15,NAVY2)
def arte(): return D(32,32).r(5,11,22,18,PRATA).r(6.5,12.5,19,15,GELO).e(9,14,8,8,SKY).e(11.6,16.6,2.8,2.8,NAVY).p([(12,27.5),(20,18),(25.5,27.5)],NAVY2)
def lousa(): return D(32,32).r(0,11,32,18,PRATA).r(1,12.5,30,14.5,BRANCO).l([(5,16.5),(18,16.5)],AZUL,1.6).l([(5,20),(25,20)],NAVY2,1.6).l([(5,23.5),(14,23.5)],SKY,1.6)
def tv(): return D(32,32).r(1,11,30,18,NAVY,r=1.5).r(2.5,12.5,27,14.5,NAVY2).l([(6,24),(12,19),(17,21.5),(26,15)],SKY,1.8)
def pilastra(): return D(32,32).r(9,9,14,3,PRATA).r(11,12,10,17,BRANCO,"#B7CCDE",0,.8).l([(14,13),(14,28)],"#C9DDED",1).l([(18,13),(18,28)],"#C9DDED",1).r(9,28,14,4,PRATA)
def placa(txt):
    f=17
    while fonte("Poppins-Medium.ttf",f).getlength(txt)>146*S: f-=.5
    return lambda: D(160,32).r(1,10,158,21,NAVY,SKY,3,1.4).t(80,20.8,txt,fonte("Poppins-Medium.ttf",min(f,14.5)),BRANCO)
def placa2(a,b): return lambda: D(96,32).r(1,1,94,30,NAVY,SKY,3,1.4).t(48,10.3,a,fonte("Poppins-Medium.ttf",11.5),BRANCO).t(48,22,b,fonte("Poppins-Medium.ttf",11.5),SKY)
# ---------- moveis ----------
assentos=[]
def tampo(w,h):
    w*=T;h*=T
    return D(w,h).sombra(1,5,w-1,h-5).r(1,3,w-2,h-6,NAVY2,r=3).r(1,2,w-2,h-9,"#F6FAFD",PRATA,3,1).l([(8,h-14),(w*.35,8),(w*.6,10)],"#E1ECF5",1)
def pc(d,x,y): return d.r(x+6,y+4,20,13,NAVY,r=1.5).r(x+7.5,y+5.5,17,10,SKY).p([(x+7.5,y+15.5),(x+15,y+5.5),(x+19,y+5.5),(x+11.5,y+15.5)],CEU2).r(x+14,y+17,4,2.5,NAVY3).r(x+9,y+19.5,14,3,PRATA,r=1)
def cafe(d,x,y): return d.e(x+6,y+6,10,10,BRANCO,PRATA,1).e(x+8.5,y+8.5,5,5,NAVY2).r(x+19,y+6,8,11,GELO2,PRATA,.5,.8)
def prato(d,x,y): return d.e(x+6,y+4,17,17,BRANCO,PRATA,1).e(x+10,y+8,9,9,SKY).r(x+26,y+6,1.5,13,PRATA)
def mesa(x,y,w,h,itens_=()):
    d=tampo(w,h)
    for fn,i,j in itens_: fn(d,i*T,j*T)
    place(furn,x,y,d,True)
def cadeira(x,y,enc="n",cor=NAVY2,cor2=NAVY3):
    d=D(32,32).sombra(6,7,21,22,6)
    d.r(7,7,18,18,cor2,cor,5,1.2)
    dict(n=lambda:d.r(6,4,20,6,cor,r=3),s=lambda:d.r(6,22,20,6,cor,r=3),w=lambda:d.r(4,6,6,20,cor,r=3),e=lambda:d.r(22,6,6,20,cor,r=3))[enc]()
    place(furn,x,y,d);assentos.append((x,y))
def poltrona(x,y,enc="n"):
    d=D(32,32).sombra(3,5,27,26,7).r(3,3,26,26,NAVY,r=7)
    if enc=="n": d.r(8,10,16,18,SKY,r=4)
    else: d.r(8,4,16,18,SKY,r=4)
    place(furn,x,y,d);assentos.append((x,y))
def sofa(x,y,n,enc="n",cor=NAVY2,alm=NAVY3):
    w=n*T;d=D(w,32).sombra(2,6,w-3,25,6).r(1,3,w-2,26,cor,r=6)
    lug=(w-14)/n
    for i in range(n): d.r(7+i*lug+.7,(10 if enc=="n" else 4),lug-1.4,18,alm,r=3)
    for i in (0,n-1): d.r(7+i*lug+lug/2-5,(11 if enc=="n" else 11),10,9,SKY,r=2)
    place(furn,x,y,d)
def obj(x,y,d,solid=True): place(furn,x,y,d,solid)
def estante(x,y,w,h):
    d=D(w*T,h*T).r(0,0,w*T,h*T,NAVY).r(0,0,w*T,2,PRATA)
    cs=(SKY,BRANCO,AZUL,GELO2,NAVY3,CEU2,PRATA)
    for yy in range(h*2):
        d.r(2,yy*16+3,w*T-4,12,NAVY2)
        for k in range(int((w*T-6)//4)):
            c=(k*3+yy*2)%7;d.r(3+k*4,yy*16+4+(k+yy)%3,3.2,11-(k+yy)%3,cs[c])
    obj(x,y,d)
FOLHA,FOLHA2="#5F93A8","#87B7C6"
def urna(d): return d.e(7,27,18,4,(16,35,63,50)).p([(9,17),(23,17),(20,26),(12,26)],"#F6FAFD").r(8,15.5,16,2.6,BRANCO,PRATA,1,.6).r(11,26,10,3.5,PRATA,r=.6).l([(13,19),(14,25)],"#C9DDED",1).l([(19,19),(18,25)],"#C9DDED",1)
def topiaria(x,y): obj(x,y,urna(D(32,32)).r(15,11,2,5,NAVY3).e(7,0,18,16,FOLHA).e(10,1.5,8,7,FOLHA2))
def flores(x,y):
    d=urna(D(32,32)).e(6,5,20,12,FOLHA)
    for a,b,c in ((7,4,BRANCO),(13,1,SKY),(19,4,BRANCO),(10,8,SKY),(17,8,CEU2)): d.e(a,b,6,6,c).e(a+2.2,b+2.2,1.6,1.6,NAVY2)
    obj(x,y,d)
def busto(x,y): obj(x,y,D(32,32).e(6,27,20,4.5,(16,35,63,60)).r(9,19,14,11,NAVY2,NAVY,0,.8).r(12,21.5,8,5,None,SKY,0,.8).r(7,17,18,3,BRANCO,PRATA,0,.8).r(7,28,18,3,BRANCO,PRATA,0,.8)
    .p([(9,17),(11,12.5),(21,12.5),(23,17)],"#B4CADD").r(14,9,4,5,"#9DB7CE").e(11.5,1,9,11,"#D9E6F1","#7F9DB8",.8).e(11,.3,10,5,"#8FACC6"))
def coluna(x,y): obj(x,y,D(32,64).e(3,56,26,7,(16,35,63,60)).r(4,54,24,7,"#EAF2F9",PRATA,1,.8).r(6,50,20,5,BRANCO,PRATA,2,.8)
    .r(8,12,16,39,"#FAFCFE",PRATA,0,.8).r(10.5,13,1.6,37,"#CBDDEB").r(14,13,1.6,37,"#D6E4EF").r(17.5,13,1.6,37,"#CBDDEB").r(21,13,2,37,"#BCD1E2")
    .r(5,7,22,6,BRANCO,PRATA,2,.8).e(4,6.5,7,7,"#EAF2F9",AZUL,1).e(21,6.5,7,7,"#EAF2F9",AZUL,1).r(3,2,26,5,"#EAF2F9",PRATA,1,.8))
def luminaria(x,y): obj(x,y,D(32,32).e(3,2,26,26,(140,203,245,70)).e(11,26,10,4,NAVY2).r(15.2,14,1.6,14,NAVY2).p([(11,5),(21,5),(25,16),(7,16)],BRANCO).l([(7,16),(25,16)],SKY,1.6))
def cafeteira(x,y): obj(x,y,D(32,32).sombra(5,6,23,25).r(5,3,21,26,NAVY,r=3).r(8,6,15,5,SKY,r=1).r(9,15,13,12,NAVY3).r(12.5,19,6,7,BRANCO,r=1))
def agua(x,y): obj(x,y,D(32,32).sombra(8,8,18,23).r(8,13,16,17,BRANCO,PRATA,2,1).r(10,1,12,13,SKY,AZUL,4,1).r(14,18,4,3,NAVY2))

# ---------- planta ----------
areas=[]
def area(name,x,y,w,h,prop="jitsiRoom",typ="string",val=None):
    areas.append({"id":len(areas)+1,"name":name,"type":"area","x":x*T,"y":y*T,"width":w*T,"height":h*T,"rotation":0,"visible":True,
      "properties":[{"name":prop,"type":typ,"value":val if val is not None else name}]})
piso(0,0,W,H,"marmore")
par(0,0,W,1);par(0,H-1,W,1);par(0,0,1,H);par(W-1,0,1,H)
def room(x,y,w,chao,sign,porta,sx=4,sy=0,h=10):
    par(x,y,w,1);par(x,y+h-1,w,1);par(x,y,1,h);par(x+w-1,y,1,h)
    piso(x+1,y+1,w-2,h-2,chao)
    lado,p=porta
    for k in (0,1):
        px,py={"baixo":(x+p+k,y+h-1),"cima":(x+p+k,y),"esq":(x,y+p+k),"dir":(x+w-1,y+p+k)}[lado]
        eh[py][px]=False;piso(px,py,1,1,chao)
    itens[(x+sx,y+sy)]=sign
    return x+1,y+1
def parede(x,wy,lst):
    for dx,fn in lst:
        if eh[wy][x+dx]: itens[(x+dx,wy)]=fn
# embaixo: Samuel, reuniao, Leonardo
for ox,nome,tap in ((0,"SAMUEL ROCHA",(NAVY2,NAVY,SKY)),(26,"LEONARDO FREITAS",(SKY,NAVY2,BRANCO))):
    x,y=room(ox,30,13,"parquet_escuro",placa(nome),("cima",2))
    parede(x,y-1,((0,janela),(8,arte),(9,pilastra),(10,janela)))
    tapete(x+2,y+1,7,6,*tap)
    mesa(x+4,y+5,3,1,((pc,1,0),(cafe,2,0)));poltrona(x+5,y+6,"s")
    c=dict(cor=AZUL,cor2=CEU2) if ox==0 else {}
    cadeira(x+4,y+3,"n",**c);cadeira(x+6,y+3,"n",**c)
    estante(x,y,1,3);estante(x+10,y,1,3)
    sofa(x,y+6,2,cor=NAVY,alm=NAVY2);luminaria(x+10,y+5);topiaria(x,y+7);busto(x+10,y+7)
x,y=room(12,30,15,"mosaico",placa("REUNIÃO"),("cima",2),sx=5)
parede(x,y-1,((0,janela),(3,lousa),(9,tv),(10,tv),(11,pilastra),(12,janela)))
tapete(x+2,y+1,9,6,NAVY2,NAVY,SKY)
mesa(x+4,y+3,5,2,((cafe,0,0),(pc,2,0),(cafe,4,0),(cafe,1,1),(cafe,3,1)))
CL=dict(cor=AZUL,cor2=CEU2)
for i in range(4,9): cadeira(x+i,y+2,"n",**CL);cadeira(x+i,y+5,"s",**CL)
cadeira(x+3,y+3,"w",**CL);cadeira(x+9,y+4,"e",**CL)
topiaria(x,y);topiaria(x+12,y);flores(x,y+7);flores(x+12,y+7)
area("sala-de-reuniao",x,y,13,8)
# meio: trabalho, hall, planejamento
x,y=room(0,13,13,"parquet",placa("TRABALHO"),("dir",6),h=14)
parede(x,y-1,((0,janela),(1,pilastra),(2,arte),(8,lousa),(9,pilastra),(10,janela)))
for n,(tx,ty) in enumerate(((1,1),(8,1),(1,10),(8,10)),1):
    tapete(x+tx-1,y+ty-1,4,3,GELO,NAVY2,SKY)
    mesa(x+tx,y+ty,2,1,((pc,0,0),(pc,1,0)))
    cadeira(x+tx,y+ty-1,"n");cadeira(x+tx,y+ty+1,"s");cadeira(x+tx+1,y+ty+1,"s")
    area(f"mesa-{n}",x+tx-1,y+ty-1,4,3)
cafeteira(x+5,y);topiaria(x+5,y+11)
x,y=room(26,13,13,"parquet",placa("PLANEJAMENTO"),("esq",6),h=14)
parede(x,y-1,((0,lousa),(1,lousa),(2,pilastra),(8,pilastra),(9,lousa),(10,tv)))
tapete(x+2,y+3,7,6,SKY,NAVY2,BRANCO)
mesa(x+4,y+5,3,2,((cafe,0,0),(pc,1,0),(cafe,2,1)))
for i in range(4,7): cadeira(x+i,y+4,"n");cadeira(x+i,y+7,"s")
estante(x,y,2,1);topiaria(x+10,y);busto(x+10,y+11);flores(x,y+11)
area("planejamento",x,y,11,12)
# hall (x 13..25)
d=D(11*T,64).sombra(3,4,346,59,3).r(2,1,348,60,BRANCO,NAVY,3,2).r(7,6,338,50,"#F3F9FE",SKY,1,1.2)
f=fonte("Lora-Variable.ttf",21,600)
d.t(176,20,"Não espere oportunidades.",f,NAVY).t(176,43,"Vá buscá-las.",f,"#2F6FA3")
for a in (24,352-24):
    for b in (-1,1): d.l([(a,14),(a+b*6,24),(a+b*6,36),(a,48)],SKY,1.6)
    d.e(a-2.5,28.5,5,5,NAVY)
place(rug,14,14,d)                       # sem colisao
w,h=11*T,5*T
d=D(w,h).r(2,2,w-4,h-4,NAVY,r=76).r(7,7,w-14,h-14,SKY,r=72).r(9,9,w-18,h-18,GELO,r=70)
lg=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"logo-diga-nos.png"));lw=250*S
lg=lg.resize((lw,round(lw*lg.height/lg.width)),Image.LANCZOS)
d.im.alpha_composite(lg,((w*S-lw)//2,(h*S-lg.height)//2-3*S))
place(rug,14,18,d)
for cx in (13,25): coluna(cx,14);coluna(cx,22)
sofa(14,25,3);sofa(22,25,3);topiaria(13,26);topiaria(25,26)
w=D(96,64).r(3,3,90,58,NAVY2,NAVY,3,2).r(8,8,80,48,None,SKY,2,1.2).p([(48,16),(66,32),(48,48),(30,32)],SKY).p([(48,23),(58,32),(48,41),(38,32)],NAVY2)
place(start,18,24,w)
# em cima: descanso, cozinha, vendas
x,y=room(0,0,13,"suave",placa("DESCANSO"),("baixo",2),sx=5,sy=9)
parede(x,0,((0,janela),(2,pilastra),(4,arte),(6,arte),(8,pilastra),(9,tv),(10,janela)))
tapete(x+2,y+2,7,4,NAVY2,NAVY,SKY)
sofa(x+3,y+1,5);sofa(x+3,y+6,5,"s");mesa(x+5,y+3,1,1,((cafe,0,0),))
topiaria(x+10,y);luminaria(x,y+7);topiaria(x+10,y+7);estante(x,y+3,1,2)
x,y=room(12,0,15,"xadrez",placa("COZINHA"),("baixo",2),sx=6,sy=9)
parede(x,0,((0,janela),(1,pilastra),(2,janela)))
d=D(6*T,T).r(0,2,192,12,"#F6FAFD",PRATA,0,1).r(0,13,192,17,NAVY2).r(0,29,192,2,NAVY)
for i in range(6): d.r(i*T+3,15.5,26,12,None,NAVY3,1,1).r(i*T+13,17,6,1.4,SKY)
d.r(38,4,20,8,PRATA,r=2).l([(48,1),(48,7)],NAVY3,2)
d.r(98,3,28,10,NAVY,r=1).e(101,4,8,8,None,SKY,1.4).e(115,4,8,8,None,SKY,1.4)
d.r(163,0,26,12,NAVY,r=1.5).r(165,2,16,8,SKY)
obj(x+4+1,y,d)
obj(x+4,y,D(32,32).r(2,0,28,31,"#F2F7FB",PRATA,2,1).l([(3,12),(29,12)],PRATA,1).r(6,4,1.8,6,NAVY2).r(6,15,1.8,9,NAVY2))
cafeteira(x+11,y);agua(x+12,y)
mesa(x+4,y+4,5,1,[(prato,i,0) for i in range(5)])
for i in range(4,9): cadeira(x+i,y+3,"n");cadeira(x+i,y+5,"s")
topiaria(x,y+7);flores(x+12,y+7)
for n,ox in ((1,26),(2,32)):
    x,y=room(ox,0,7,"foco",placa2("ESTAÇÃO","DE VENDAS"),("baixo",1),sx=3,sy=9)
    parede(x,0,((1,pilastra),(3,pilastra)))
    mesa(x+1,y+2,3,1,((cafe,0,0),(pc,1,0)));poltrona(x+2,y+1);topiaria(x,y);luminaria(x+4,y+2)
    area(f"estacao-de-vendas-{n}",x,y,5,8,"silent","bool",True)
for px,py in ((1,10),(37,10),(1,29),(37,29)): busto(px,py)
desenha_paredes()

# ---------- exportacao ----------
usados=sorted({g for L in (floor,rug,walls,furn,start) for g in L if g});novo={g:i+1 for i,g in enumerate(usados)}
for L in (floor,rug,walls,furn,start): L[:]=[novo.get(g,0) for g in L]
tiles=[tiles[g-1] for g in usados];SOLID={novo[g] for g in SOLID if g in novo}
cols=16
ts=Image.new("RGBA",(cols*T,((len(tiles)+cols-1)//cols)*T),(0,0,0,0))
for i,t in enumerate(tiles): ts.paste(t,((i%cols)*T,(i//cols)*T))
TS=f"escritorio-tiles-{VERSAO}.png";ts.save(TS)
tl=lambda i,n,data:{"id":i,"name":n,"type":"tilelayer","data":data,"width":W,"height":H,"x":0,"y":0,"opacity":1,"visible":True}
layers=[floor,rug,walls,furn,start]
m={"type":"map","version":"1.10","tiledversion":"1.11.0","orientation":"orthogonal","renderorder":"right-down","infinite":False,
 "compressionlevel":-1,"width":W,"height":H,"tilewidth":T,"tileheight":T,"nextlayerid":7,"nextobjectid":len(areas)+1,
 "properties":[{"name":"mapName","type":"string","value":"Escritorio diga-nos"}],
 "tilesets":[{"firstgid":1,"name":"escritorio","image":TS,"imagewidth":ts.width,"imageheight":ts.height,"tilewidth":T,"tileheight":T,
   "tilecount":cols*ts.height//T,"columns":cols,"margin":0,"spacing":0,
   "tiles":[{"id":i-1,"properties":[{"name":"collides","type":"bool","value":True}]} for i in sorted(SOLID)]}],
 "layers":[tl(i+1,n,L) for i,(n,L) in enumerate(zip(("floor","rugs","walls","furniture","start"),layers))]+
   [{"id":6,"name":"floorLayer","type":"objectgroup","draworder":"topdown","objects":areas,"x":0,"y":0,"opacity":1,"visible":True}]}
for n in (f"escritorio-{VERSAO}.tmj","escritorio.tmj"): json.dump(m,open(n,"w"))
img=Image.new("RGBA",(W*T,H*T))
for L in layers:
    for k,g in enumerate(L):
        if g: img.alpha_composite(tiles[g-1],((k%W)*T,(k//W)*T))
img.save("previa.png")
free=lambda k: walls[k] not in SOLID and furn[k] not in SOLID
s=24*W+18;seen={s};st=[s]
while st:
    k=st.pop()
    for n in (k+1,k-1,k+W,k-W):
        if 0<=n<W*H and n not in seen and free(n): seen.add(n);st.append(n)
print("blocos:",len(tiles),"inalcancaveis:",[(k%W,k//W) for k in range(W*H) if free(k) and k not in seen])
print("assentos:",len(assentos),"sem acesso:",sum(y*W+x not in seen for x,y in assentos))
print("colisao na frase/logo:",sum(not free(j*W+i) for i in range(14,25) for j in (14,15,18,19,20,21,22)))
print([(a["name"],a["properties"][0]["name"]) for a in areas])
