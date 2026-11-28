"""Generate original abstract concept covers; no external project assets used."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, random
from pathlib import Path
P=Path(__file__).parent/'public/assets'
P.mkdir(parents=True,exist_ok=True)
W,H=1200,760
random.seed(41)
def base(color):
    im=Image.new('RGB',(W,H),(9,8,16)); glow=Image.new('RGB',(W,H))
    d=ImageDraw.Draw(glow)
    for r in range(580,0,-6):
        f=(1-r/580)**1.5
        d.ellipse((600-r,350-r*.7,600+r,350+r*.7),fill=tuple(int(c*f) for c in color))
    return Image.blend(im,glow,.75)
def lineglow(im, fn, color):
    layer=Image.new('RGBA',im.size); d=ImageDraw.Draw(layer);fn(d,color)
    im=Image.alpha_composite(im.convert('RGBA'),layer.filter(ImageFilter.GaussianBlur(18)))
    return Image.alpha_composite(im,layer)
def ring(d,center,r,tilt,color,width=2):
    pts=[]
    for i in range(241):
        a=i/240*math.tau;x=r*math.cos(a);y=r*.32*math.sin(a)
        pts.append((center[0]+x*math.cos(tilt)-y*math.sin(tilt),center[1]+x*math.sin(tilt)+y*math.cos(tilt)))
    d.line(pts,fill=color,width=width)
for name,color in [('vr',(65,32,119)),('mercy',(105,20,40)),('dream',(27,59,95)),('piano',(55,35,98)),('draw',(28,75,89)),('blocks',(64,39,106))]:
    im=base(color);d=ImageDraw.Draw(im)
    for i in range(65):
        x=random.randrange(W);y=random.randrange(H);d.point((x,y),fill=(70,62,87))
    if name=='vr':
        im=lineglow(im,lambda d,c:[ring(d,(600,410),r,t,c) for r,t in [(440,-.3),(370,.35),(270,-.8)]],(128,81,217,150))
        d=ImageDraw.Draw(im)
        for i in range(12):
            d.line((i*140-250,760,600+(i-5)*55,430),fill=(90,58,135,100))
        for y in [480,510,550,610,700]:d.line((0,y,1200,y),fill=(100,60,155,65))
        # Abstract headset, intentionally labelled conceptual in the website.
        d.rounded_rectangle((370,242,845,475),radius=85,fill=(39,31,57),outline=(179,150,229),width=3)
        d.rounded_rectangle((388,255,825,444),radius=71,fill=(20,16,33),outline=(94,68,137),width=3)
        d.arc((390,128,824,402),180,360,fill=(128,103,169),width=20)
        d.ellipse((445,292,587,415),fill=(32,23,51),outline=(159,106,240),width=4)
        d.ellipse((635,292,777,415),fill=(32,23,51),outline=(159,106,240),width=4)
        d.ellipse((479,315,556,392),fill=(53,32,83),outline=(198,166,247),width=2)
        d.ellipse((668,315,745,392),fill=(53,32,83),outline=(198,166,247),width=2)
        d.line((430,456,785,456),fill=(140,91,211),width=4)
    elif name=='mercy':
        for i in range(8):
            k=i*36;d.rectangle((155+k,70+k//2,1045-k,710-k//2),outline=(65+i*13,23+i*3,38+i*4),width=2)
        d.polygon([(510,610),(524,284),(590,226),(670,284),(688,610)],fill=(6,5,10))
        im=lineglow(im,lambda d,c:d.line((598,180,598,640),fill=c,width=5),(232,64,77,200))
    elif name=='dream':
        for i in range(9):
            k=i*35;d.rectangle((200+k,70+k//2,1000-k,730-k//2),outline=(31+i*7,60+i*9,76+i*10),width=2)
        d.rectangle((510,233,690,640),fill=(148,190,207))
        d.polygon([(510,233),(644,270),(644,616),(510,640)],fill=(16,31,44))
        d.polygon([(510,640),(690,640),(925,760),(215,760)],fill=(45,72,92))
        im=lineglow(im,lambda d,c:d.line((690,233,690,640),fill=c,width=4),(172,220,236,220))
    elif name=='piano':
        for i in range(18):
            x=140+i*51;y=440-int(math.sin(i*.5)*65)
            d.polygon([(x,y),(x+42,y-13),(x+42,y+130),(x,y+143)],fill=(164,152,185),outline=(210,197,232))
            if i%7 not in [2,6]:d.rectangle((x+31,y-12,x+54,y+72),fill=(18,13,29),outline=(89,67,125))
        im=lineglow(im,lambda d,c:d.line([(x,250+math.sin(x/80)*60) for x in range(120,1080)],fill=c,width=3),(168,116,250,210))
    elif name=='draw':
        for j in range(14):
            pts=[]
            for i in range(300):
                a=i/299*math.tau;r=150+j*12+30*math.sin(a*3+j*.13)
                pts.append((600+r*math.cos(a),380+r*.75*math.sin(a)))
            d.line(pts,fill=(60+j*8,115+j*6,140+j*6),width=2)
        d.line((810,120,618,400),fill=(192,211,233),width=18)
        d.polygon([(605,420),(608,380),(632,396)],fill=(176,131,243))
    else:
        for x,y,s in [(440,260,170),(660,390,150),(275,465,110)]:
            d.polygon([(x,y-s),(x+s,y-s//2),(x,y),(x-s,y-s//2)],fill=(136,91,205),outline=(197,161,248))
            d.polygon([(x-s,y-s//2),(x,y),(x,y+s),(x-s,y+s//2)],fill=(44,28,72),outline=(118,77,179))
            d.polygon([(x,y),(x+s,y-s//2),(x+s,y+s//2),(x,y+s)],fill=(74,44,115),outline=(154,104,217))
    im.convert('RGB').save(P/f'{name}.webp',quality=88,method=6)
cover=base((83,42,137));d=ImageDraw.Draw(cover)
font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',86)
small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',29)
d.text((90,242),'NOMAD STUDIOS',font=font,fill=(245,245,250))
d.text((96,370),'B E Y O N D   T H E   L I M I T S',font=small,fill=(196,181,253))
d.line((95,454,1100,454),fill=(139,92,246),width=3)
cover.resize((1200,630)).save(P/'social-cover.png',optimize=True)
print('Created six original WebP covers and social cover.')
