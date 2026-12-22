import json
from PIL import Image, ImageDraw, ImageFont
T,W,H=32,39,40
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
# moveis de cozinha
d=new("bancada",True);R(d,"#d9dde3",(0,3,31,12),"#9aa1ad");R(d,"#f4f0e6",(0,13,31,30),"#b9b2a2");d.line((16,15,16,28),fill="#b9b2a2")
b=tiles[-1]
d=new("pia",True,b);R(d,"#8f99a8",(6,4,25,11),None,3);d.line((16,0,16,7),fill="#5c6473",width=3)
d=new("fogao",True,b);R(d,"#22252c",(2,3,29,12));d.ellipse((5,4,13,11),outline="#e0663f",width=2);d.ellipse((18,4,26,11),outline="#e0663f",width=2);R(d,"#4a4e58",(5,17,26,28))
d=new("microondas",True,b);R(d,"#2b2e36",(3,0,28,13),None,2);R(d,"#6fc0e8",(5,2,20,11))
d=new("geladeira",True);R(d,"#e8ebf0",(3,0,28,31),"#8f99a8",3);d.line((4,12,27,12),fill="#8f99a8");d.line((8,4,8,9),fill="#555",width=2);d.line((8,16,8,24),fill="#555",width=2)
d=new("mesa_prato",True,m);d.ellipse((5,6,21,22),fill="#f5f2ea",outline="#bbb");d.ellipse((9,10,17,18),fill="#e0903f");R(d,"#c9ced6",(24,7,26,24))
# placas e logo
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17)
def fit(sd,text,size,width):
    while sd.textlength(text,font=font.font_variant(size=size))>width: size-=1
    return font.font_variant(size=size)
signs={}
def sliced(key,im,solid,base=None):
    ids=[]
    for j in range(im.height//T):
        row=[]
        for i in range(im.width//T):
            n=f"{key}{i}_{j}";new(n,solid,base);tiles[-1].alpha_composite(im.crop((i*T,j*T,(i+1)*T,(j+1)*T)));row.append(n)
        ids.append(row)
    return ids
for key,text,n in (("leo","LEONARDO FREITAS",5),("samuel","SAMUEL",5),("plan","PLANEJAMENTO",5),("reuniao","REUNIÃO",5),("trab","TRABALHO",5),("desc","DESCANSO",5),("coz","COZINHA",5),("v1","ESTAÇÃO DE VENDAS",5),("v2","ESTAÇÃO DE VENDAS",5)):
    im=Image.new("RGBA",(T*n,T),(0,0,0,0));sd=ImageDraw.Draw(im)
    sd.rounded_rectangle((1,9,T*n-2,31),5,fill="#1f2433",outline="#d9b44a",width=2)
    sd.text((T*n/2,20),text,font=fit(sd,text,17,T*n-12),fill="#fff",anchor="mm")
    signs[key]=sliced(key,im,True,w)[0]
im=Image.new("RGBA",(T*9,T*2),(0,0,0,0));sd=ImageDraw.Draw(im)
sd.rounded_rectangle((0,0,T*9-1,T*2-1),10,fill="#1f2433",outline="#d9b44a",width=4)
sd.text((T*9/2,T),"Diga-Nos",font=fit(sd,"Diga-Nos",46,T*8),fill="#f2c94c",anchor="mm")
painel=sliced("painel",im,True)
im=Image.new("RGBA",(T*7,T*3),(0,0,0,0));sd=ImageDraw.Draw(im)
sd.ellipse((2,2,T*7-3,T*3-3),fill="#33507a",outline="#d9b44a",width=4)
sd.text((T*3.5,T*1.5),"Diga-Nos",font=fit(sd,"Diga-Nos",34,T*5),fill="#fff",anchor="mm")
logo=sliced("logo",im,False)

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
def room(x,y,width,piso,sign,door,sx=4,sy=0,h=10):
    """uma unica porta: ("baixo"|"cima", dx) ou ("esq"|"dir", dy)"""
    fill(floor,x+1,y+1,width-2,h-2,piso)
    fill(walls,x,y,width,1,"parede");fill(walls,x,y+h-1,width,1,"parede");fill(walls,x,y,1,h,"parede");fill(walls,x+width-1,y,1,h,"parede")
    for i,n in enumerate(signs[sign]): put(walls,x+sx+i,y+sy,n)
    side,p=door
    for k in (0,1):
        px,py={"baixo":(x+p+k,y+h-1),"cima":(x+p+k,y),"esq":(x,y+p+k),"dir":(x+width-1,y+p+k)}[side]
        put(walls,px,py,None);put(floor,px,py,piso)
    return x+1,y+1,y
def wallitems(x,wy,items):
    for dx,n in items: put(walls,x+dx,wy,n)
F=lambda x,y,n: put(furn,x,y,n)
# cima: Leonardo, reuniao, Samuel
for ox,sign,tap in ((0,"samuel","tapete_marinho"),(26,"leo","tapete_vinho")):
    x,y,wy=room(ox,0,13,"madeira_escura",sign,("baixo",5))
    wallitems(x,wy,((0,"janela"),(1,"janela"),(2,"quadro_arte"),(8,"quadro_arte"),(9,"janela"),(10,"janela")))
    fill(rug,x+2,y+1,7,6,tap)
    F(x+4,y+2,"mesa");F(x+5,y+2,"mesa_pc");F(x+6,y+2,"mesa_cafe");F(x+5,y+1,"poltrona")
    F(x+4,y+4,"cadeira");F(x+6,y+4,"cadeira")
    for dy in (0,1,2): F(x,y+dy,"estante");F(x+10,y+dy,"estante")
    F(x,y+6,"sofa_e");F(x+1,y+6,"sofa_d");F(x+10,y+5,"abajur");F(x,y+7,"planta");F(x+10,y+7,"flores")
x,y,wy=room(12,0,15,"azul","reuniao",("baixo",6),sx=5)
wallitems(x,wy,((0,"janela"),(1,"janela"),(2,"lousa"),(3,"lousa"),(9,"tv"),(10,"tv"),(11,"janela"),(12,"janela")))
fill(rug,x+2,y+1,9,6,"tapete_marinho")
for i in range(4,9):
    F(x+i,y+3,"mesa_pc" if i==6 else "mesa");F(x+i,y+4,"mesa_cafe" if i in (5,7) else "mesa");F(x+i,y+2,"cadeira");F(x+i,y+5,"cadeira")
F(x+3,y+3,"cadeira");F(x+9,y+4,"cadeira")
for dx,dy,n in ((0,0,"planta"),(12,0,"planta"),(0,7,"flores"),(12,7,"flores")): F(x+dx,y+dy,n)
area("sala-de-reuniao",x,y,13,8)
# meio: trabalho, hall, planejamento
x,y,wy=room(0,13,13,"madeira","trab",("dir",6),h=14)
wallitems(x,wy,((0,"janela"),(1,"janela"),(2,"quadro_arte"),(8,"lousa"),(9,"janela"),(10,"janela")))
for n,(tx,ty) in enumerate(((1,1),(8,1),(1,10),(8,10)),1):
    F(x+tx,y+ty,"mesa_pc");F(x+tx+1,y+ty,"mesa_pc")
    F(x+tx,y+ty-1,"cadeira");F(x+tx,y+ty+1,"cadeira");F(x+tx+1,y+ty+1,"cadeira")
    area(f"mesa-{n}",x+tx-1,y+ty-1,4,3);fill(rug,x+tx-1,y+ty-1,4,3,"tapete_creme")
F(x+5,y,"cafeteira");F(x+5,y+11,"planta")
x,y,wy=room(26,13,13,"areia","plan",("esq",6),h=14)
wallitems(x,wy,((0,"lousa"),(1,"lousa"),(2,"lousa"),(8,"lousa"),(9,"lousa"),(10,"tv")))
fill(rug,x+2,y+3,7,6,"tapete_creme")
for i in range(4,7): F(x+i,y+5,"mesa_pc" if i==5 else "mesa");F(x+i,y+6,"mesa_cafe" if i==5 else "mesa");F(x+i,y+4,"cadeira");F(x+i,y+7,"cadeira")
for dx,dy,n in ((0,0,"estante"),(1,0,"estante"),(10,0,"planta"),(10,11,"planta"),(0,11,"flores")): F(x+dx,y+dy,n)
area("planejamento",x,y,11,12)
# hall da empresa (x 13..25)
for j,row in enumerate(painel):
    for i,n in enumerate(row): put(walls,15+i,14+j,n)
for j,row in enumerate(logo):
    for i,n in enumerate(row): put(rug,16+i,19+j,n)
for px,py,n in ((13,26,"planta"),(25,26,"planta"),(14,25,"sofa_e"),(15,25,"sofa_m"),(16,25,"sofa_d"),(22,25,"sofa_e"),(23,25,"sofa_m"),(24,25,"sofa_d")): F(px,py,n)
fill(start,18,24,3,2,"entrada")
# baixo: descanso, cozinha, estacoes de vendas
x,y,wy=room(0,30,13,"lilas","desc",("cima",2))
wallitems(x,wy,((0,"janela"),(9,"tv"),(10,"janela")))
fill(rug,x+2,y+2,7,4,"tapete_creme")
for dy in (1,6):
    F(x+3,y+dy,"sofa_e")
    for i in (4,5,6): F(x+i,y+dy,"sofa_m")
    F(x+7,y+dy,"sofa_d")
F(x+5,y+3,"mesa_cafe")
for dx,dy,n in ((10,0,"planta"),(0,7,"abajur"),(10,7,"planta"),(0,3,"estante"),(0,4,"estante")): F(x+dx,y+dy,n)
x,y,wy=room(12,30,15,"areia","coz",("cima",2),sx=5)
wallitems(x,wy,((10,"janela"),(11,"janela")))
for i,n in enumerate(("geladeira","bancada","pia","bancada","fogao","bancada","microondas","cafeteira","agua")): F(x+4+i,y,n)
for i in range(4,9): F(x+i,y+4,"mesa_prato");F(x+i,y+3,"cadeira");F(x+i,y+5,"cadeira")
F(x,y+7,"planta");F(x+12,y+7,"flores")
for n,ox,sign in ((1,26,"v1"),(2,32,"v2")):
    x,y,wy=room(ox,30,7,"verde",sign,("cima",2),sx=1,sy=9)
    F(x+1,y+5,"mesa");F(x+2,y+5,"mesa_pc");F(x+3,y+5,"mesa");F(x+2,y+6,"poltrona");F(x,y,"planta");F(x+4,y+5,"abajur")
    area(f"estacao-de-vendas-{n}",x,y,5,8,"silent","bool",True)
# corredores
for px,py in ((1,10),(37,10),(1,29),(37,29)): F(px,py,"planta")
# tema da sala do Leonardo: azul bebe com detalhes em verde (ox=26, linhas 0..9)
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))+(255,)
troca={hx(a):hx(b) for a,b in (
 ("#454b61","#a9d3ee"),("#343a4d","#8cbcdc"),("#636b85","#cfe9fa"),   # paredes
 ("#2f6f73","#4f9d6a"),("#1d4a4d","#35744b"),("#3f8f94","#72bd88"),   # cadeiras
 ("#a4505a","#63ab7a"),("#733640","#3f7d55"),("#8b404a","#4f9268"),("#b9616b","#86c79a"),  # sofa
 ("#d9b44a","#5cab74"),("#2b2b33","#35744b"),   # molduras, placa e poltrona
 ("#8e3f52","#7cbf8e"),("#e0b96a","#eaf7ee"),   # tapete
 ("#9c6b45","#cbe7f8"),("#83562f","#b4d9f0"))}   # piso
novos={}
def tema(g):
    if not g: return 0
    if g not in novos:
        im=tiles[g-1].copy()
        im.putdata([troca.get(p,p) for p in im.getdata()])
        if im.tobytes()==tiles[g-1].tobytes(): novos[g]=g
        else:
            tiles.append(im);novos[g]=len(tiles)
            if g in SOLID: SOLID.add(len(tiles))
    return novos[g]
for L in (floor,rug,walls,furn):
    for y in range(10):
        for x in range(26,39): L[y*W+x]=tema(L[y*W+x])
cols=16
ts=Image.new("RGBA",(cols*T,((len(tiles)+cols-1)//cols)*T),(0,0,0,0))
for i,t in enumerate(tiles): ts.paste(t,((i%cols)*T,(i//cols)*T))
TS="escritorio-tiles-v6.png";ts.save(TS)
def tl(i,n,data): return {"id":i,"name":n,"type":"tilelayer","data":data,"width":W,"height":H,"x":0,"y":0,"opacity":1,"visible":True}
layers=[floor,rug,walls,furn,start]
m={"type":"map","version":"1.10","tiledversion":"1.11.0","orientation":"orthogonal","renderorder":"right-down","infinite":False,
 "compressionlevel":-1,"width":W,"height":H,"tilewidth":T,"tileheight":T,"nextlayerid":7,"nextobjectid":len(areas)+1,
 "properties":[{"name":"mapName","type":"string","value":"Escritorio Leo e Samuel"}],
 "tilesets":[{"firstgid":1,"name":"escritorio","image":TS,"imagewidth":ts.width,"imageheight":ts.height,"tilewidth":T,"tileheight":T,
   "tilecount":cols*ts.height//T,"columns":cols,"margin":0,"spacing":0,
   "tiles":[{"id":i-1,"properties":[{"name":"collides","type":"bool","value":True}]} for i in sorted(SOLID)]}],
 "layers":[tl(i+1,n,L) for i,(n,L) in enumerate(zip(("floor","rugs","walls","furniture","start"),layers))]+
   [{"id":6,"name":"floorLayer","type":"objectgroup","draworder":"topdown","objects":areas,"x":0,"y":0,"opacity":1,"visible":True}]}
json.dump(m,open("escritorio-v6.tmj","w"));json.dump(m,open("escritorio.tmj","w"))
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

# nenhuma area de chamada perto da porta do trabalho (parede x=12, linhas 19-20)
for a in areas:
    if a["name"].startswith("mesa-"):
        ax,ay,aw,ah=(a[k]//T for k in ("x","y","width","height"))
        print(a["name"],"x",ax,ax+aw-1,"y",ay,ay+ah-1,"folga da porta:",max(ay-20,19-(ay+ah-1))-1)
