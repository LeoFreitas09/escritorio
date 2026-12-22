import json
from PIL import Image, ImageDraw, ImageFont
T,W,H=32,49,40
tiles=[];ID={};SOLID=set()
def new(name,solid=False,base=None):
    im=Image.new("RGBA",(T,T),(0,0,0,0)) if base is None else base.copy()
    tiles.append(im);ID[name]=len(tiles)
    if solid: SOLID.add(len(tiles))
    return ImageDraw.Draw(im)
R=lambda d,c,a,o=None,r=0: d.rounded_rectangle(a,r,fill=c,outline=o)
# pisos
d=new("corredor");R(d,"#e4ddcd",(0,0,31,31),"#d6cebb")
for n,a,b in (("madeira","#c4925f","#a9794a"),("madeira_escura","#9c6b45","#83562f")):
    d=new(n);R(d,a,(0,0,31,31))
    for y in (0,8,16,24): d.line((0,y,31,y),fill=b)
    for x,y in ((10,0),(24,8),(6,16),(20,24)): d.line((x,y,x,y+8),fill=b)
for n,a,b in (("azul","#8aa3c4","#7e97b9"),("verde","#97b594","#8cab89"),("lilas","#b0a2c6","#a596bc"),("areia","#d8c49c","#cdb98f"),("grama","#7fae5f","#6f9d50")):
    d=new(n);R(d,a,(0,0,31,31))
    for x in range(4,32,8):
        for y in range(4,32,8): d.point((x,y),fill=b);d.point((x+1,y+1),fill=b)
for n,a,b in (("tapete_vinho","#8e3f52","#e0b96a"),("tapete_marinho","#33507a","#d9d3c0"),("tapete_creme","#e8dcc0","#b98d5a")):
    d=new(n);R(d,a,(0,0,31,31))
    d.polygon([(16,9),(23,16),(16,23),(9,16)],outline=b)
d=new("entrada");R(d,"#d9b44a",(1,1,30,30),"#a9871f",4)
# paredes e itens de parede
def wall():
    d=new("parede",True);R(d,"#454b61",(0,0,31,31),"#343a4d");R(d,"#636b85",(0,0,31,9));return tiles[-1]
w=wall()
d=new("janela",True,w);R(d,"#f2efe6",(3,11,28,29));R(d,"#9fd3ee",(5,13,26,27));d.line((16,13,16,27),fill="#f2efe6",width=2)
d=new("quadro_arte",True,w);R(d,"#d9b44a",(5,11,26,28));R(d,"#f4ead2",(8,14,23,25));d.ellipse((10,15,17,22),fill="#d2643f");d.polygon([(13,25),(18,18),(23,25)],fill="#3f7d6a")
d=new("lousa",True,w);R(d,"#c9ced6",(0,11,31,29));R(d,"#fbfcfd",(2,13,29,27));d.line((5,17,19,17),fill="#2f6fbf",width=2);d.line((5,22,25,22),fill="#c0452f",width=2)
d=new("tv",True,w);R(d,"#15171d",(1,11,30,29),None,2);R(d,"#3d6ea8",(3,13,28,27));d.line((6,24,13,18,18,21,26,15),fill="#bfe3ff",width=2)
# moveis
d=new("mesa",True);R(d,"#8a5a33",(0,2,31,29),"#5a371c",3);d.line((2,5,29,5),fill="#a9764a")
m=tiles[-1]
d=new("mesa_pc",True,m);R(d,"#1c1f27",(6,6,25,19),None,2);R(d,"#6fc0e8",(8,8,23,16));R(d,"#1c1f27",(14,19,17,22));R(d,"#d8d8d8",(8,23,23,27))
d=new("mesa_cafe",True,m);d.ellipse((7,9,17,19),fill="#f5f2ea");d.ellipse((9,11,15,17),fill="#6b3f22");R(d,"#f5f2ea",(20,13,27,26),"#999")
d=new("cadeira");R(d,"#2f6f73",(7,8,24,27),"#1d4a4d",5);R(d,"#3f8f94",(7,4,24,11),None,3)
d=new("poltrona");R(d,"#2b2b33",(4,3,27,29),None,7);R(d,"#d9b44a",(9,11,22,26),None,4)
d=new("sofa_e");R(d,"#a4505a",(2,4,31,29),"#733640",6);R(d,"#8b404a",(2,4,9,29),None,4)
d=new("sofa_m");R(d,"#a4505a",(0,4,31,29),"#733640");R(d,"#b9616b",(2,13,29,26),None,3)
d=new("sofa_d");R(d,"#a4505a",(0,4,29,29),"#733640",6);R(d,"#8b404a",(22,4,29,29),None,4)
d=new("estante",True);R(d,"#6b4427",(0,0,31,31),"#3f2614")
for y in (3,17):
    for i,c in enumerate(("#c0452f","#2f6fbf","#d9b44a","#3f7d45","#8e5aa8","#e8e2d0")): R(d,c,(3+i*4,y+(i%3),5+i*4,y+11))
def vaso(d): d.polygon([(9,19),(23,19),(20,31),(12,31)],fill="#b0623c")
d=new("planta",True);vaso(d)
for a in ((6,6,18,20),(14,4,27,18),(10,0,22,13)): d.ellipse(a,fill="#3f7d45",outline="#2e5f33")
d=new("flores",True);vaso(d);d.ellipse((7,7,25,21),fill="#4c8c4a")
for x,y,c in ((10,8,"#f06292"),(18,6,"#ffd54f"),(15,14,"#ffffff"),(21,13,"#f06292")): d.ellipse((x,y,x+5,y+5),fill=c)
d=new("abajur",True);d.ellipse((4,4,27,27),fill=(255,230,150,110));d.polygon([(10,6),(22,6),(25,18),(7,18)],fill="#f2c94c");d.line((16,18,16,28),fill="#555",width=2);d.ellipse((11,26,21,30),fill="#555")
d=new("cafeteira",True);R(d,"#4a4e58",(5,3,26,30),"#22252c",3);R(d,"#c0452f",(9,7,22,12));R(d,"#1c1f27",(9,16,22,27));R(d,"#f5f2ea",(13,20,19,27))
d=new("agua",True);R(d,"#e8ebf0",(8,14,23,31),"#999",2);R(d,"#7cc4ee",(10,1,21,15),"#3f8fc0",5)
d=new("arvore",True);R(d,"#7a4f2e",(13,20,19,31));d.ellipse((2,1,29,24),fill="#2f6b38",outline="#214c28");d.ellipse((7,4,19,14),fill="#44884a")
d=new("fonte",True);d.ellipse((1,4,30,29),fill="#aab2bd",outline="#6f7884");d.ellipse((5,8,26,25),fill="#6fc0e8");d.ellipse((13,12,18,19),fill="#eaf8ff")
# placas com nome (visiveis no jogo)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17)
signs={}
for key,text in (("leo","LEONARDO FREITAS"),("samuel","SAMUEL"),("plan","PLANEJAMENTO"),("reuniao","REUNIÃO"),("trab","TRABALHO"),("desc","DESCANSO"),("sil","SILÊNCIO"),("jardim","JARDIM")):
    s=Image.new("RGBA",(T*5,T),(0,0,0,0));sd=ImageDraw.Draw(s)
    sd.rounded_rectangle((1,9,T*5-2,31),5,fill="#1f2433",outline="#d9b44a",width=2)
    size=17
    while sd.textlength(text,font=font.font_variant(size=size))>T*5-12: size-=1
    sd.text((T*5/2,20),text,font=font.font_variant(size=size),fill="#fff",anchor="mm")
    ids=[]
    for i in range(5):
        new(f"{key}{i}",True,w);tiles[-1].alpha_composite(s.crop((i*T,0,(i+1)*T,T)));ids.append(f"{key}{i}")
    signs[key]=ids
cols=16
ts=Image.new("RGBA",(cols*T,((len(tiles)+cols-1)//cols)*T),(0,0,0,0))
for i,t in enumerate(tiles): ts.paste(t,((i%cols)*T,(i//cols)*T))
ts.save("escritorio-tiles.png")

grid=lambda:[0]*(W*H)
floor,rug,walls,furn,start=grid(),grid(),grid(),grid(),grid()
def put(L,x,y,n): L[y*W+x]=ID[n] if n else 0
def fill(L,x,y,w,h,n):
    for j in range(y,y+h):
        for i in range(x,x+w): put(L,i,j,n)
fill(floor,0,0,W,H,"corredor")
fill(walls,0,0,W,1,"parede");fill(walls,0,H-1,W,1,"parede");fill(walls,0,0,1,H,"parede");fill(walls,W-1,0,1,H,"parede")
areas=[]
def area(name,x,y,w,h,prop="jitsiRoom",typ="string",val=None):
    areas.append({"id":len(areas)+1,"name":name,"type":"area","x":x*T,"y":y*T,"width":w*T,"height":h*T,"rotation":0,"visible":True,
      "properties":[{"name":prop,"type":typ,"value":val if val is not None else name}]})
def room(col,row,piso,sign,doors=("baixo",)):
    x,y=3+col*15,3+row*12   # parede externa 13x10
    fill(floor,x+1,y+1,11,8,piso)
    fill(walls,x,y,13,1,"parede");fill(walls,x,y+9,13,1,"parede");fill(walls,x,y,1,10,"parede");fill(walls,x+12,y,1,10,"parede")
    for i,n in enumerate(signs[sign]): put(walls,x+4+i,y,n)
    for p in doors:
        if p=="baixo": fill(walls,x+5,y+9,3,1,None)
        if p=="cima":  # porta lateral ao letreiro
            fill(walls,x+1,y,3,1,None)
        if p=="esq": fill(walls,x,y+4,1,3,None)
        if p=="dir": fill(walls,x+12,y+4,1,3,None)
    return x+1,y+1,y   # canto interno, linha da parede de cima
def wallitems(x,wy,items):
    for dx,n in items: put(walls,x+dx,wy,n)
F=lambda x,y,n: put(furn,x,y,n)
# socios
for col,sign,nome,tap in ((0,"leo","sala-leo","tapete_vinho"),(2,"samuel","sala-samuel","tapete_marinho")):
    x,y,wy=room(col,0,"madeira_escura",sign)
    wallitems(x,wy,((0,"janela"),(1,"janela"),(2,"quadro_arte"),(8,"quadro_arte"),(9,"janela"),(10,"janela")))
    fill(rug,x+2,y+1,7,6,tap)
    F(x+4,y+2,"mesa");F(x+5,y+2,"mesa_pc");F(x+6,y+2,"mesa_cafe");F(x+5,y+1,"poltrona")
    F(x+4,y+4,"cadeira");F(x+6,y+4,"cadeira")
    for dy in (0,1,2): F(x,y+dy,"estante");F(x+10,y+dy,"estante")
    F(x,y+6,"sofa_e");F(x+1,y+6,"sofa_d");F(x+10,y+5,"abajur");F(x,y+7,"planta");F(x+10,y+7,"flores")
    area(nome,x,y,11,8)
# planejamento
x,y,wy=room(1,0,"areia","plan")
wallitems(x,wy,((0,"lousa"),(1,"lousa"),(2,"lousa"),(8,"lousa"),(9,"lousa"),(10,"tv")))
fill(rug,x+2,y+1,7,6,"tapete_creme")
for i in range(4,7): F(x+i,y+3,"mesa_pc" if i==5 else "mesa");F(x+i,y+4,"mesa_cafe" if i==5 else "mesa");F(x+i,y+2,"cadeira");F(x+i,y+5,"cadeira")
for dx,dy,n in ((0,0,"estante"),(1,0,"estante"),(10,0,"planta"),(0,7,"flores"),(10,7,"planta")): F(x+dx,y+dy,n)
area("planejamento",x+2,y+1,7,6)
# trabalho: 4 mesas com 3 cadeiras
x,y,wy=room(0,1,"madeira","trab",("baixo","dir"))
wallitems(x,wy,((0,"janela"),(1,"janela"),(2,"quadro_arte"),(8,"lousa"),(9,"janela"),(10,"janela")))
for n,(tx,ty) in enumerate(((1,1),(8,1),(1,5),(8,5)),1):
    F(x+tx,y+ty,"mesa_pc");F(x+tx+1,y+ty,"mesa_pc")
    F(x+tx,y+ty-1,"cadeira");F(x+tx,y+ty+1,"cadeira");F(x+tx+1,y+ty+1,"cadeira")
    area(f"mesa-{n}",x+tx-1,y+ty-1,4,3)
F(x+5,y,"cafeteira");F(x+5,y+7,"planta")
# reuniao no centro
x,y,wy=room(1,1,"azul","reuniao",("baixo","cima","esq","dir"))
wallitems(x,wy,((7+2,"tv"),(10,"tv")))
fill(rug,x+1,y+1,9,6,"tapete_marinho")
for i in range(3,8):
    F(x+i,y+3,"mesa_pc" if i==5 else "mesa");F(x+i,y+4,"mesa_cafe" if i in (4,6) else "mesa");F(x+i,y+2,"cadeira");F(x+i,y+5,"cadeira")
F(x+2,y+3,"cadeira");F(x+8,y+4,"cadeira")
for dx,dy,n in ((0,7,"flores"),(10,7,"flores"),(10,0,"planta")): F(x+dx,y+dy,n)
area("sala-de-reuniao",x,y,11,8)
# descanso
x,y,wy=room(2,1,"lilas","desc",("baixo","esq"))
wallitems(x,wy,((0,"janela"),(1,"quadro_arte"),(2,"janela"),(8,"janela"),(9,"tv"),(10,"janela")))
fill(rug,x+2,y+2,7,4,"tapete_creme")
for base,dy in ((3,1),(3,6)):
    F(x+base,y+dy,"sofa_e");F(x+base+1,y+dy,"sofa_m");F(x+base+2,y+dy,"sofa_m");F(x+base+3,y+dy,"sofa_m");F(x+base+4,y+dy,"sofa_d")
F(x+5,y+3,"mesa_cafe");F(x+10,y+1,"cafeteira");F(x+10,y+2,"agua");F(x+10,y+3,"mesa_cafe")
for dx,dy,n in ((0,0,"planta"),(0,7,"abajur"),(10,7,"planta"),(0,3,"estante"),(0,4,"estante")): F(x+dx,y+dy,n)
# silencio (mesmo arranjo de antes)
x,y,wy=room(0,2,"verde","sil",("cima",))
for dx in (1,4,7,10): F(x+dx,y+5,"mesa");F(x+dx,y+6,"cadeira")
area("sala-silenciosa",x,y,11,8,"silent","bool",True)
# entrada: area aberta no lugar da antiga recepcao
fill(start,23,32,3,2,"entrada")
# jardim
x,y,wy=room(2,2,"grama","jardim",("cima","esq"))
F(x+5,y+3,"fonte")
for dx,dy in ((0,0),(2,1),(9,0),(10,3),(0,7),(3,7),(10,7),(8,6)): F(x+dx,y+dy,"arvore")
for dx,dy in ((4,0),(1,5),(8,1),(6,7),(3,3),(7,3)): F(x+dx,y+dy,"flores")
# corredores
for x in (1,H and W-2):
    for y in (1,14,26,38): F(x,y,"planta")
for x in (16,32):
    for y in (1,38): F(x,y,"flores")

def tl(i,n,data): return {"id":i,"name":n,"type":"tilelayer","data":data,"width":W,"height":H,"x":0,"y":0,"opacity":1,"visible":True}
layers=[floor,rug,walls,furn,start]
m={"type":"map","version":"1.10","tiledversion":"1.11.0","orientation":"orthogonal","renderorder":"right-down","infinite":False,
 "compressionlevel":-1,"width":W,"height":H,"tilewidth":T,"tileheight":T,"nextlayerid":7,"nextobjectid":len(areas)+1,
 "properties":[{"name":"mapName","type":"string","value":"Escritorio Leo e Samuel"}],
 "tilesets":[{"firstgid":1,"name":"escritorio","image":"escritorio-tiles.png","imagewidth":ts.width,"imageheight":ts.height,"tilewidth":T,"tileheight":T,
   "tilecount":cols*ts.height//T,"columns":cols,"margin":0,"spacing":0,
   "tiles":[{"id":i-1,"properties":[{"name":"collides","type":"bool","value":True}]} for i in sorted(SOLID)]}],
 "layers":[tl(i+1,n,L) for i,(n,L) in enumerate(zip(("floor","rugs","walls","furniture","start"),layers))]+
   [{"id":6,"name":"floorLayer","type":"objectgroup","draworder":"topdown","objects":areas,"x":0,"y":0,"opacity":1,"visible":True}]}
json.dump(m,open("escritorio.tmj","w"))
img=Image.new("RGBA",(W*T,H*T))
for L in layers:
    for k,g in enumerate(L):
        if g: img.alpha_composite(tiles[g-1],((k%W)*T,(k//W)*T))
img.save("previa.png")
free=lambda k: walls[k] not in SOLID and furn[k] not in SOLID
s=start.index(ID["entrada"]);seen={s};st=[s]
while st:
    k=st.pop()
    for n in (k+1,k-1,k+W,k-W):
        if 0<=n<W*H and n not in seen and free(n): seen.add(n);st.append(n)
print("inalcancaveis:",[(k%W,k//W) for k in range(W*H) if free(k) and k not in seen])
print("cadeiras sem acesso:",sum(1 for k in range(W*H) if furn[k] in (ID["cadeira"],ID["poltrona"]) and k not in seen))
