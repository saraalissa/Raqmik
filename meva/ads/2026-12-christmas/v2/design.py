from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
FD='/tmp/claude-0/-home-user-Raqmik/4220aab9-9909-5327-80df-9bbd8097caa0/scratchpad/fonts/'
INT='/usr/share/fonts/opentype/inter/'
def pf(size,w='Black',it=False):
    f=ImageFont.truetype(FD+('fi.ttf' if it else 'f.ttf'),size)
    f.set_variation_by_axes([{'Black':900,'Bold':700,'SemiBold':600}.get(w,800)])
    return f
def inter(n,s): return ImageFont.truetype(INT+n,s)
CAV='/home/user/Raqmik/meva/ads/2026-11-24-bf-overlays/Caveat.ttf'
def cav(s):
    f=ImageFont.truetype(CAV,s); f.set_variation_by_name('Bold'); return f
GOLD1=(255,236,178);GOLD2=(214,158,64);PLUM=(61,15,39);BERRY=(150,18,52);CREAM=(255,247,240)
W,H=1080,1350
def base(p):
    return Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
def gold_fill(mask_img):
    w,h=mask_img.size; g=Image.new('RGBA',(w,h))
    d=ImageDraw.Draw(g)
    for y in range(h):
        u=y/max(1,h-1); t=abs(u-.45)*2
        c=tuple(int(GOLD1[i]*(1-t)+GOLD2[i]*t) for i in range(3))
        d.line([(0,y),(w,y)],fill=c+(255,))
    g.putalpha(mask_img); return g
def text_layer(txt,font,fill=None,gold=False,shadow=True,stroke=0):
    tmp=ImageDraw.Draw(Image.new('L',(1,1))); bb=tmp.textbbox((0,0),txt,font=font,stroke_width=stroke)
    w,h=bb[2]-bb[0]+40,bb[3]-bb[1]+40
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((20-bb[0],20-bb[1]),txt,font=font,fill=255,stroke_width=stroke,stroke_fill=255)
    lay=Image.new('RGBA',(w,h),(0,0,0,0))
    if shadow:
        s=Image.new('RGBA',(w,h),(20,4,12,0)); s.putalpha(m.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.55))); lay.alpha_composite(s,(0,4))
    if gold: lay.alpha_composite(gold_fill(m))
    else:
        f=Image.new('RGBA',(w,h),fill+(255,)); f.putalpha(m); lay.alpha_composite(f)
    return lay
def place(img,lay,x,y,anchor='mm'):
    w,h=lay.size
    if anchor=='mm': x,y=x-w//2,y-h//2
    elif anchor=='lm': x,y=x-20,y-h//2
    img.alpha_composite(lay,(int(x),int(y)))
def bottom_fade(img,top,col=(36,6,20),maxa=235):
    h=H-top; f=Image.new('RGBA',(W,h))
    d=ImageDraw.Draw(f)
    for y in range(h):
        u=y/h; a=int(maxa*min(1,(u/0.45))**1.6)
        d.line([(0,y),(W,y)],fill=col+(a,))
    img.alpha_composite(f,(0,top))
def top_fade(img,h,col=(36,6,20),maxa=200):
    f=Image.new('RGBA',(W,h)); d=ImageDraw.Draw(f)
    for y in range(h):
        u=1-y/h; a=int(maxa*u**1.4); d.line([(0,y),(W,y)],fill=col+(a,))
    img.alpha_composite(f,(0,0))
def badge(img,cx,cy,r,lines=('BUY 2','GET 1','FREE'),rot=-10):
    S=r*2+60; b=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(b); c=S/2
    # scalloped rosette
    pts=[]
    for i in range(720):
        a=math.radians(i/2); rr=r+7*math.cos(a*24)
        pts.append((c+rr*math.cos(a),c+rr*math.sin(a)))
    sh=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(sh).polygon([(x,y+8) for x,y in pts],fill=(20,2,10,140)); sh=sh.filter(ImageFilter.GaussianBlur(8)); b.alpha_composite(sh)
    d.polygon(pts,fill=BERRY+(255,))
    m=Image.new('L',(S,S),0); md=ImageDraw.Draw(m); md.ellipse((c-r+14,c-r+14,c+r-14,c+r-14),outline=255,width=4); md.ellipse((c-r+24,c-r+24,c+r-24,c+r-24),outline=255,width=2)
    b.alpha_composite(gold_fill(m))
    f1=inter('InterDisplay-Black.otf',int(r*.34)); f2=pf(int(r*.5),'Black',True)
    l1=text_layer(lines[0],f1,fill=CREAM,shadow=False); l2=text_layer(lines[1],f1,fill=CREAM,shadow=False); l3=text_layer(lines[2],f2,gold=True,shadow=False)
    place(b,l1,c,c-r*.38); place(b,l2,c,c-r*.02); place(b,l3,c,c+r*.40)
    # sparkles
    b=b.rotate(rot,resample=Image.BICUBIC)
    img.alpha_composite(b,(int(cx-S/2),int(cy-S/2)))
def sparkle(img,x,y,s,col=(255,236,178)):
    d=ImageDraw.Draw(img)
    pts=[(x,y-s),(x+s*.22,y-s*.22),(x+s,y),(x+s*.22,y+s*.22),(x,y+s),(x-s*.22,y+s*.22),(x-s,y),(x-s*.22,y-s*.22)]
    d.polygon(pts,fill=col+(255,))
def pill(img,cx,cy,txt,font,bg=CREAM,fg=PLUM,pad=(30,14)):
    d=ImageDraw.Draw(img); bb=d.textbbox((0,0),txt,font=font); w=bb[2]-bb[0]; h=bb[3]-bb[1]
    d.rounded_rectangle((cx-w/2-pad[0],cy-h/2-pad[1]-4,cx+w/2+pad[0],cy+h/2+pad[1]+2),radius=99,fill=bg+(255,))
    d.text((cx-w/2-bb[0],cy-h/2-bb[1]-2),txt,font=font,fill=fg)
OFFER='3 jars £49.98  ·  Free UK delivery  ·  Ends Christmas Eve'

# ---------- A: jar with bow (luxe)
a=base('x1.png'); top_fade(a,300,maxa=150); bottom_fade(a,1010,maxa=225)
place(a,text_layer('THE MËVA CHRISTMAS OFFER',inter('Inter-SemiBold.otf',27),fill=GOLD1,shadow=True),W/2,62)
l1=text_layer('Buy 2, get 1 ',pf(100,'Black',True),fill=CREAM); l2=text_layer('free',pf(118,'Black',True),gold=True)
tw=l1.size[0]+l2.size[0]-22; x0=(W-tw)/2
a.alpha_composite(l1,(int(x0),int(160-l1.size[1]/2))); a.alpha_composite(l2,(int(x0+l1.size[0]-22),int(150-l2.size[1]/2)))
for (x,y,s) in [(140,120,16),(960,70,12),(1010,230,18),(80,250,10)]: sparkle(a,x,y,s)
place(a,text_layer('Two berry gummies a day. 180mg magnesium.',inter('Inter-SemiBold.otf',32),fill=CREAM),W/2,1222)
pill(a,W/2,1292,OFFER,inter('Inter-Bold.otf',27))
a.convert('RGB').save('A-jar-luxe-1080x1350.jpg',quality=95)

# ---------- B: woman laughing (fun)
b=base('x3.png'); bottom_fade(b,930,col=(46,8,26),maxa=235)
badge(b,160,170,136)
for (x,y,s) in [(330,80,16),(60,380,12),(345,330,10)]: sparkle(b,x,y,s)
place(b,text_layer('This one’s for you.',pf(84,'Black',True),fill=CREAM),W/2,1122)
place(b,text_layer('your Christmas treat, 2 gummies a day',cav(52),gold=True),W/2,1200)
pill(b,W/2,1288,OFFER,inter('Inter-Bold.otf',27))
b.convert('RGB').save('B-woman-laugh-1080x1350.jpg',quality=95)

# ---------- C: unboxing (gift)
c=base('x4.png'); bottom_fade(c,960,col=(46,8,26),maxa=240)
badge(c,175,215,145,rot=8)
for (x,y,s) in [(330,110,14),(70,400,12)]: sparkle(c,x,y,s)
place(c,text_layer('Unwrap 3. Pay for 2.',pf(84,'Black',True),fill=CREAM),W/2,1128)
place(c,text_layer('magnesium that tastes like ripe red berries',cav(50),gold=True),W/2,1204)
pill(c,W/2,1288,OFFER,inter('Inter-Bold.otf',27))
c.convert('RGB').save('C-unboxing-1080x1350.jpg',quality=95)
print('ok')
