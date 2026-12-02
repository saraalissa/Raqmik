import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/'
def font(n,s): return ImageFont.truetype(F+n,s)
GOLD=(240,206,128,255); INK=(61,15,39,255)
def flake(d,cx,cy,r,col,w=3):
    for k in range(6):
        a=math.radians(90+k*60); x,y=cx+r*math.cos(a),cy-r*math.sin(a)
        d.line([(cx,cy),(x,y)],fill=col,width=w)
        for s in (-1,1):
            b=a+s*math.radians(40); m=0.6
            mx,my=cx+r*m*math.cos(a),cy-r*m*math.sin(a)
            d.line([(mx,my),(mx+r*.3*math.cos(b),my-r*.3*math.sin(b))],fill=col,width=w)
def band(W,h):
    b=Image.new('RGBA',(W,h)); bd=ImageDraw.Draw(b)
    for y in range(h):
        t=y/(h-1); c=(int(122*(1-t)+40*t),int(18*(1-t)+8*t),int(48*(1-t)+24*t))
        bd.line([(0,y),(W,y)],fill=c+(255,))
    # gentle radial glow top-right
    g=Image.new('L',(W,h),0); ImageDraw.Draw(g).ellipse((W*.55,-h*.6,W*1.3,h*.7),fill=90); g=g.filter(ImageFilter.GaussianBlur(80))
    b.alpha_composite(Image.merge('RGBA',[Image.new('L',(W,h),190),Image.new('L',(W,h),40),Image.new('L',(W,h),80),g]))
    # snow
    rnd=random.Random(7); s=Image.new('RGBA',(W,h),(0,0,0,0)); sd=ImageDraw.Draw(s)
    for i in range(int(W*h/2600)):
        x,y=rnd.uniform(0,W),rnd.uniform(0,h); r=rnd.choice([1.6,2,2.4,3.2]); a=rnd.randint(90,200)
        sd.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,a))
    b.alpha_composite(s); return b
def gold_text(out,txt,f,cx,y):
    d=ImageDraw.Draw(out); tw=d.textlength(txt,font=f); bb=d.textbbox((0,0),txt,font=f); th=bb[3]+20
    mask=Image.new('L',(int(tw)+10,th),0); ImageDraw.Draw(mask).text((5,0),txt,font=f,fill=255)
    grad=Image.new('RGBA',mask.size)
    for yy in range(th):
        u=yy/th; c=(int(255*(1-u)+200*u),int(244*(1-u)+146*u),int(196*(1-u)+52*u))
        ImageDraw.Draw(grad).line([(0,yy),(mask.size[0],yy)],fill=c+(255,))
    grad.putalpha(mask)
    shd=Image.new('RGBA',mask.size,(0,0,0,0)); shd.putalpha(mask.filter(ImageFilter.GaussianBlur(7)).point(lambda v:int(v*.6)))
    out.alpha_composite(shd,(int(cx-tw/2)-1,y+6)); out.alpha_composite(grad,(int(cx-tw/2)-5,y))
def spaced(d,W,y,t,f,fill,sp):
    w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); x=(W-w)/2; x0=x
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
    return x0,w
def offer_block(out,top,scale=1.0,pill='Buy 2, get 1 FREE  ·  Ends Christmas Eve'):
    W,H=out.size; out.alpha_composite(band(W,H-top),(0,top)); d=ImageDraw.Draw(out)
    d.line([(0,top),(W,top)],fill=GOLD,width=4)
    s=scale
    x,w=spaced(d,W,top+int(26*s),'CHRISTMAS OFFER',font('InterDisplay-SemiBold.otf',int(40*s)),GOLD,int(14*s))
    for cx in (x-70*s,x+w+70*s): flake(d,cx,top+int(50*s),20*s,GOLD,3)
    gold_text(out,'3 FOR 2',font('InterDisplay-Black.otf',int(178*s)),W/2,top+int(62*s))
    d=ImageDraw.Draw(out); fp=font('InterDisplay-ExtraBold.otf',int(34*s)); w2=d.textlength(pill,font=fp)
    py=top+int(262*s)
    d.rounded_rectangle(((W-w2)/2-26*s,py,(W+w2)/2+26*s,py+48*s),radius=int(25*s),fill=(244,201,214,255))
    d.text(((W-w2)/2,py+4*s),pill,font=fp,fill=INK)
SRC='/home/user/Raqmik/meva/ads/2026-11-24-bf-overlays/'
# 1) winner feed: keep the photo, swap the Black Friday block for Christmas
img=Image.open(SRC+'winner-feed-BF-gold.jpg').convert('RGBA')
offer_block(img,1040); img.convert('RGB').save('xmas-winner-feed-1080x1350.jpg',quality=95)
# 2) story 9:16: photo top, offer block bottom
ph=Image.open(SRC+'winner-feed-BF-gold.jpg').convert('RGBA').crop((0,0,1080,1040))
st=Image.new('RGBA',(1080,1920),(29,10,18,255)); st.paste(ph,(0,250))
top_band=band(1080,250); st.alpha_composite(top_band,(0,0)); d=ImageDraw.Draw(st)
offer_block(st,1290,scale=1.15)
st.convert('RGB').save('xmas-winner-story-1080x1920.jpg',quality=95)
# 3) gummies vs pill (G3b): replace the button with a Christmas strip
g=Image.open('/tmp/claude-0/-home-user-Raqmik/4220aab9-9909-5327-80df-9bbd8097caa0/scratchpad/ads_dec/g3b-shopnow-feed.jpg').convert('RGBA')
W,H=g.size; top=1170
g.alpha_composite(band(W,H-top),(0,top)); d=ImageDraw.Draw(g); d.line([(0,top),(W,top)],fill=GOLD,width=4)
f1=font('InterDisplay-SemiBold.otf',30); x,w=spaced(d,W,top+22,'CHRISTMAS OFFER',f1,GOLD,11)
for cx in (x-50,x+w+50): flake(d,cx,top+40,15,GOLD,3)
gold_text(g,'3 FOR 2',font('InterDisplay-Black.otf',80),W/2-150,top+68)
d=ImageDraw.Draw(g); fp=font('InterDisplay-ExtraBold.otf',27); t='Buy 2, get 1 FREE'; t2='Ends Christmas Eve'
d.text((W/2+20,top+76),t,font=fp,fill=(255,255,255)); d.text((W/2+20,top+112),t2,font=font('InterDisplay-SemiBold.otf',25),fill=(244,201,214))
g.convert('RGB').save('xmas-gummies-vs-pill-1080x1350.jpg',quality=95)
print(img.size,st.size,g.size)
