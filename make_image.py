from PIL import Image, ImageDraw, ImageFont
import glob
W=H=1024
img=Image.new("RGB",(W,H),(245,240,230))
d=ImageDraw.Draw(img)
def font(names,size):
    for n in names:
        for p in glob.glob(f"/usr/share/fonts/**/{n}",recursive=True):
            return ImageFont.truetype(p,size)
    return ImageFont.load_default()
serif=["LiberationSerif-Bold.ttf","DejaVuSerif-Bold.ttf"]
sans=["LiberationSans-Regular.ttf","DejaVuSans.ttf"]
sansb=["LiberationSans-Bold.ttf","DejaVuSans-Bold.ttf"]
d.rectangle([0,0,W,170],fill=(20,24,36))
d.text((40,28),"THE DAY'S WORLD NEWS",font=font(serif,64),fill=(245,240,230))
d.text((40,108),"Saturday, 5 December 2026",font=font(sans,34),fill=(200,190,170))
items=[
 ("CONFLICT","Gunmen attack a mining camp in Balochistan, Pakistan; hostages held", (176,40,40)),
 ("JUSTICE","Nidal Hasan, Fort Hood gunman, executed by US Army firing squad", (60,60,60)),
 ("TECHNOLOGY","Nvidia CEO Jensen Huang said 'I do not recall' 138 times in released House testimony", (40,120,80)),
]
y=210
for tag,text,col in items:
    d.rectangle([40,y,60,y+150],fill=col)
    d.text((85,y),tag,font=font(sansb,30),fill=col)
    f=font(serif,46)
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)>880: lines.append(cur); cur=w
        else: cur=t
    lines.append(cur)
    for i,l in enumerate(lines): d.text((85,y+46+i*56),l,font=f,fill=(25,25,25))
    y+=250
d.line([40,y+10,984,y+10],fill=(20,24,36),width=4)
d.text((40,y+30),"Sources: NPR, Reuters, Al Jazeera, NBC News (4-5 Dec 2026)",font=font(sans,26),fill=(90,90,90))
img.save("entry.png",optimize=True)
