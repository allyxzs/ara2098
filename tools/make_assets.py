#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#e879f9"; ACCENT2 = "#a855f7"
EVENTS = [("Grid batteries",2027,2029,2033),("AI tutors",2027,2030,2035),
          ("Robotaxis",2028,2032,2038),("Cancer blood test",2028,2033,2040),
          ("Home robots",2029,2034,2042),("Moon base",2030,2036,2045),
          ("Lab-grown meat",2030,2038,2050),("Four-day week",2032,2042,2060)]
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))
def frame(t=0.0):
    W,H=1200,750
    img=Image.new("RGB",(W,H),(18,6,26)); d=ImageDraw.Draw(img,"RGBA")
    for y in range(H):
        d.line([(0,y),(W,y)],fill=(int(18+14*y/H),int(6+6*y/H),int(26+22*y/H)))
    d.ellipse([760,-260,1320,300],fill=hx(ACCENT)+(48,))
    d.ellipse([-220,430,360,920],fill=hx(ACCENT2)+(42,))
    d.rounded_rectangle([48,36,640,92],28,fill=(255,255,255,18),outline=(255,255,255,45))
    d.text((72,50),"ARA 2098 · Future Timeline Builder",font=font(25,True),fill=(253,244,255))
    for i,lab in enumerate(["EN","PT","ES"]):
        x=930+i*72
        d.rounded_rectangle([x,36,x+60,92],28,fill=hx(ACCENT) if i==0 else (255,255,255,20))
        d.text((x+16,52),lab,font=font(20,True),fill=(46,16,101) if i==0 else (250,232,255))
    d.text((52,118),"Uncertainty fan · 2027-2060",font=font(30,True),fill=(253,244,255))
    d.rounded_rectangle([48,180,820,690],32,fill=(255,255,255,14),outline=hx(ACCENT)+(120,),width=2)
    def X(year): return 300+(year-2026)/(2062-2026)*470
    for year in range(2030,2061,10):
        d.line([(X(year),215),(X(year),640)],fill=(255,255,255,36),width=1)
        d.text((X(year)-22,650),str(year),font=font(18),fill=hx(ACCENT))
    for i,(name,early,likely,late) in enumerate(EVENTS):
        y=245+i*52
        d.text((76,y-13),name,font=font(19,True),fill=(250,232,255))
        grow=0.75+0.25*t
        d.rounded_rectangle([X(early),y-11,X(early)+(X(late)-X(early))*grow,y+11],11,fill=hx(ACCENT)+(95,))
        r=10+int(3*math.sin(t*6.28+i))
        d.ellipse([X(likely)-r,y-r,X(likely)+r,y+r],fill=hx(ACCENT),outline=(255,255,255),width=3)
        d.text((X(late)+12,y-12),str(likely),font=font(18,True),fill=hx(ACCENT))
    cards=[("EVENTS","8"),("HORIZON","2027-2060"),("AVG CONF.","58.4%")]
    for i,(lab,val) in enumerate(cards):
        y=180+i*132
        d.rounded_rectangle([852,y,1152,y+112],28,fill=(255,255,255,18),outline=(255,255,255,45))
        d.text((880,y+18),lab,font=font(18,True),fill=hx(ACCENT))
        d.text((880,y+48),val,font=font(34,True),fill=(255,255,255))
    return img
def main():
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(0.35).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=140,loop=0)
    print("assets ok")
if __name__=="__main__": main()
