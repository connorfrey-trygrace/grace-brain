"""Pizza + Revelation promo, all four pizza Sundays (rev 12-20: dates + time, Heather's unaltered white icon): real oven photo, light shafts pulled from its own flames, ember-to-Stable-Blue wash, Lato.
Photo: Fabrizio Pullara, unsplash.com/photos/vHRFraV4U00 (Unsplash License). Needs numpy + pillow."""
import importlib.util, pathlib
import numpy as np
from PIL import Image, ImageFilter
HERE=pathlib.Path(__file__).resolve().parent
W=pathlib.Path("/Users/connorfrey/Library/CloudStorage/Dropbox/Vaults/Grace Brain/Workflows")
photo=next(p for p in (HERE/"dl/pizza-oven-fire.jpg", HERE/"assets/pizza-oven-fire.jpg") if p.exists())
im=Image.open(photo).convert("RGB"); H=round(1920*im.height/im.width)
DY=130
c=Image.new("RGB",(1920,1080)); c.paste(im.resize((1920,H),Image.LANCZOS),(0,DY)); c=c.filter(ImageFilter.GaussianBlur(1.2))
a=np.asarray(c).astype(float)/255
yy,xx=np.mgrid[0:1080,0:1920]
a*=np.clip((yy-DY)/120,0,1)[...,None]
lum=(a*np.array([.3,.59,.11])).sum(-1)
# light shafts: zoom-blur the flames outward from the heart of the fire
hi=a*np.clip((lum-.55)/.3,0,1)[...,None]*(yy<700)[...,None]
cx,cy=1150,460
src=Image.fromarray((np.clip(hi,0,1)*255).astype("uint8")); acc=np.zeros_like(a); wt=0
for i in range(260):
    z=1+i*.0095; w=.9905**i
    acc+=w*np.asarray(src.transform((1920,1080),Image.AFFINE,(1/z,0,cx-cx/z,0,1/z,cy-cy/z),Image.BILINEAR)).astype(float)/255; wt+=w
acc=np.asarray(Image.fromarray((np.clip(acc/wt,0,1)*255).astype("uint8")).filter(ImageFilter.GaussianBlur(3))).astype(float)/255
rays=np.clip((acc-.04)*2,0,1)*np.array([1.0,.55,.25])
# wash: Stable Blue on the left into ember red, heavy enough that the photo is only atmosphere
t=np.clip((xx-100)/1500,0,1)[...,None]; t=t*t*(3-2*t)
wash=np.array([28,59,107])/255*.62*(1-t)+np.array([120,24,14])/255*t
top=np.clip((800-yy)/220,0,1)[...,None]          # 1 behind the title, 0 over the pizza
k=(.94*(1-t)+.66*t)*top+(.90*(1-t)**1.6+.12)*(1-top)
photo_dim=.55*top+.74*(1-top)
out=a*photo_dim*(1-np.clip(k,0,1))+wash*np.clip(k,0,1)+rays*.40*(.35+.65*top)
out*=1-.45*np.clip((yy-900)/180,0,1)[...,None]
out+=np.random.default_rng(3).normal(0,.008,(1080,1920,1))
Image.fromarray((np.clip(out,0,1)*255).astype("uint8")).save(HERE/"bg3.png")
g=Image.open(W/"assets/brand/GC_Icon_White_RGB.png").convert("RGBA"); g=g.crop(g.getchannel("A").getbbox()); g.save(HERE/"g3.png")
F=(W/"assets/fonts").as_uri()
html=f'''<meta charset=utf-8><style>
@font-face{{font-family:L;font-weight:400;src:url('{F}/Lato-Regular.ttf')}}@font-face{{font-family:L;font-weight:900;src:url('{F}/Lato-Black.ttf')}}
*{{margin:0;box-sizing:border-box}}body{{width:1920px;height:1080px;overflow:hidden;font-family:L;color:#fff;background:url('{(HERE/"bg3.png").as_uri()}')}}
.t{{position:absolute;left:110px;top:0;height:1080px;display:flex;flex-direction:column;padding-top:62px;text-shadow:0 4px 34px rgba(16,8,20,.6)}}
.d{{font-weight:900;font-size:76px;line-height:1;letter-spacing:.05em;margin-bottom:26px;color:#2F97A0}}
h1{{font-weight:900;font-size:250px;line-height:.9;letter-spacing:-.012em;text-transform:uppercase;margin-left:-12px}}
p{{font-weight:900;font-size:50px;line-height:1.1;letter-spacing:.16em;text-transform:uppercase;white-space:nowrap;margin-top:36px}}
.w{{position:absolute;left:110px;bottom:70px;font-weight:900;font-size:58px;line-height:1.1;text-shadow:0 4px 30px rgba(16,8,20,.7)}}
.g{{position:absolute;right:70px;bottom:62px;height:110px}}
</style><div class=t><div class=d>JAN 3 &middot; FEB 7 &middot; FEB 21 &middot; MAR 21</div><h1>Pizza +<br>Revelation</h1><p>The Four Cheeses of the Apocalypse</p></div><div class=w>7:15 PM, right after Sunday Night Service</div><img class=g src='{(HERE/"g3.png").as_uri()}'>'''
sp=importlib.util.spec_from_file_location("d",W/"discussion-slide-build.py");d=importlib.util.module_from_spec(sp);sp.loader.exec_module(d)
d.render(html,HERE/"Pizza and Revelation - Winter Dates.png",HERE); (HERE/"bg3.png").unlink(); (HERE/"g3.png").unlink()
