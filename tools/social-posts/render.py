#!/usr/bin/env python3
"""Render editorial artwork for Tennis-Schiri and TENNILO Instagram from original logos.

Run inside GitHub Actions with the website repository checked out in ./website.
Produces feed 1080x1350 and story 1080x1920 PNGs. No external stock images.
"""
import json
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE=Path(__file__).resolve().parent
PROJECT=HERE.parents[1]
CONFIG=HERE/"jan-2027-designs.json"
OUT=PROJECT/"social-generated"
WEB=PROJECT/"website"

PALETTES={
"ts":{"bg":"#F5F7F1","ink":"#063C27","accent":"#C9E24B","panel":"#E6EDDD","light":"#D7E4D5","stroke":"#8BA990","logo":WEB/"branding/tennis-schiri-ts09c-light-transparent.png","site":"TENNIS-SCHIRI.DE"},
"tn":{"bg":"#F1F8F7","ink":"#052C4C","accent":"#28D1C0","panel":"#DDF4F0","light":"#CBEBE7","stroke":"#73BEB8","logo":WEB/"public/assets/tennilo-logo.png","site":"TENNILO.DE"}
}
FONT_BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(sz,bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG,sz)

def fitted_font(d,text,size,width,weight=True,min_size=20):
    while size>min_size and max(d.textbbox((0,0),s,font=font(size,weight))[2] for s in text.split("\n"))>width:
        size-=2
    return font(size,weight)

def logo_layer(im,source,x,y,maxwidth):
    logo=Image.open(source).convert("RGBA")
    bbox=logo.getbbox()
    if bbox: logo=logo.crop(bbox)
    scale=min(maxwidth/logo.width,140/logo.height)
    logo=logo.resize((int(logo.width*scale),int(logo.height*scale)),Image.Resampling.LANCZOS)
    im.paste(logo,(x,y),logo)

def artwork(item,kind):
    W=1080
    H=1350 if kind=="feed" else 1920
    palette=PALETTES[item["brand"]]
    image=Image.new("RGB",(W,H),palette["bg"])
    d=ImageDraw.Draw(image)
    # Editorial bars and restrained court-line motifs.
    d.rectangle([0,0,W,24],fill=palette["accent"])
    d.rounded_rectangle([62,72,W-62,H-72],radius=48,outline=palette["light"],width=3)
    d.ellipse([W-290,75,W+310,675],outline=palette["light"],width=20)
    d.ellipse([W-350,15,W+370,735],outline=palette["light"],width=4)
    d.line([(790,125),(790,H-215)],fill=palette["light"],width=5)
    d.line([(790,H-215),(W-80,H-215)],fill=palette["light"],width=5)
    d.rounded_rectangle([80,90,660,235],radius=25,fill="#FFFFFF")
    logo_layer(image,palette["logo"],115,120,515)
    d.rounded_rectangle([80,290 if kind=="feed" else 375,990,355 if kind=="feed" else 440],radius=18,fill=palette["accent"])
    eyebrow_y=308 if kind=="feed" else 392
    eyebrow_font=fitted_font(d,item["eyebrow"],28,860)
    d.text((112,eyebrow_y),item["eyebrow"],font=eyebrow_font,fill=palette["ink"])
    headline_y=390 if kind=="feed" else 520
    title_f=fitted_font(d,item["headline"],92,905)
    line_height=122
    for idx,line in enumerate(item["headline"].split("\n")):
        d.text((88,headline_y+idx*line_height),line,font=title_f,fill=palette["ink"])
    sub_y=headline_y + len(item["headline"].split("\n"))*line_height + 43
    sub_font=fitted_font(d,item["subhead"],46,865,False)
    d.text((90,sub_y),item["subhead"],font=sub_font,fill=palette["ink"])
    # Panel: large feature numbers or 3 compact takeaway rows.
    panel_y=845 if kind=="feed" else 1260
    panel_bottom=1160 if kind=="feed" else 1590
    d.rounded_rectangle([82,panel_y,990,panel_bottom],radius=37,fill=palette["panel"])
    if item.get("metrics"):
        for i,(big,label) in enumerate(item["metrics"]):
            bx=120 + i*445
            d.text((bx,panel_y+43),big,font=font(122,True),fill=palette["ink"])
            ff=fitted_font(d,label,27,370)
            d.text((bx,panel_y+205),label,font=ff,fill=palette["ink"])
        d.line([(536,panel_y+35),(536,panel_bottom-35)],fill=palette["stroke"],width=3)
    else:
        chips=item.get("chips",[])
        for i,tag in enumerate(chips[:3]):
            cy=panel_y+35+i*90
            d.ellipse([123,cy+18,149,cy+44],fill=palette["ink"])
            ff=fitted_font(d,tag,31,770,True,24)
            d.text((177,cy+12),tag,font=ff,fill=palette["ink"])
    # Footer
    foot_y=1221 if kind=="feed" else 1710
    d.line([(87,foot_y-29),(985,foot_y-29)],fill=palette["stroke"],width=3)
    footer_f=fitted_font(d,item["footer"],29,880,False)
    d.text((92,foot_y),item["footer"],font=footer_f,fill=palette["ink"])
    d.text((92,foot_y+59),palette["site"],font=font(28,True),fill=palette["ink"])
    # Tennis-ball brand motif in footer.
    ball_y=H-140
    d.ellipse([916,ball_y,975,ball_y+59],fill=palette["accent"],outline=palette["ink"],width=3)
    d.arc([924,ball_y+8,965,ball_y+52],70,270,fill=palette["ink"],width=3)
    path=OUT/(item["id"]+"-"+kind+".png")
    image.save(path,"PNG",optimize=True)
    print(f"{path.name}: {W}x{H} ({path.stat().st_size} bytes)")
    return path

def main():
    OUT.mkdir(exist_ok=True,parents=True)
    items=json.loads(CONFIG.read_text(encoding="utf-8"))["items"]
    for entry in items:
        for kind in ("feed","story"):
            artwork(entry,kind)

if __name__=="__main__":
    main()
