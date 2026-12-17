"""Jan 3 Pizza + Revelation promo: real oven photo, light shafts pulled from its own flames, ember-to-Stable-Blue wash, Lato.
Photo: Fabrizio Pullara, unsplash.com/photos/vHRFraV4U00 (Unsplash License). Needs numpy + pillow."""
import importlib.util, pathlib
import numpy as np
from PIL import Image, ImageFilter
HERE=pathlib.Path(__file__).resolve().parent
W=pathlib.Path("/Users/connorfrey/Library/CloudStorage/Dropbox/Vaults/Grace Brain/Workflows")
photo=next(p for p in (HERE/"dl/pizza-oven-fire.jpg", HERE/"assets/pizza-oven-fire.jpg") if p.exists())
X0=480; PW=1640
im=Image.open(photo).convert("RGB"); ph=im.resize((PW,round(PW*im.height/im.width)),Image.LANCZOS)
c=Image.new("RGB",(1920,1080)); c.paste(ph,(X0,0)); a=np.asarray(c).astype(float)/255
yy,xx=np.mgrid[0:1080,0:1920]
# feather the photo's left edge into black
a*=np.clip((xx-X0)/420,0,1)[...,None]**1.3
# light shafts: zoom-blur the flames outward from the heart of the fire
lum=a@np.array([.3,.59,.11]); hi=a*np.clip((lum-.55)/.3,0,1)[...,None]*(yy<560)[...,None]
cx,cy=X0+PW*.56,300
src=Image.fromarray((np.clip(hi,0,1)*255).astype("uint8")); acc=np.zeros_like(a); wt=0
for i in range(260):
    s=1+i*.0095; w=.9905**i
    acc+=w*np.asarray(src.transform((1920,1080),Image.AFFINE,(1/s,0,cx-cx/s,0,1/s,cy-cy/s),Image.BILINEAR)).astype(float)/255; wt+=w
acc=np.asarray(Image.fromarray((np.clip(acc/wt,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)/255
rays=np.clip((acc-.05)*1.9,0,1)*np.array([1.0,.62,.30])
glow=np.exp(-(((xx-cx)/760)**2+((yy-cy)/520)**2))[...,None]*np.array([.42,.13,.03])
base=1-(1-np.clip(a*1.04,0,1))*(1-rays*.55)*(1-glow*.35)
# wash: Stable Blue on the left rising through ember red into the fire
t=np.clip(xx/1250,0,1)[...,None]; t=t*t*(3-2*t)
navy=np.array([28,59,107])/255*.62; ember=np.array([150,34,18])/255
wash=navy*(1-t)+ember*t; k=(1-t)*.97
out=base*(1-k)+wash*k+rays*k*.35
out*=1-.45*np.clip((yy-820)/260,0,1)[...,None]
out+=np.random.default_rng(3).normal(0,.008,(1080,1920,1))
Image.fromarray((np.clip(out,0,1)*255).astype("uint8")).save(HERE/"bg3.png")
F=(W/"assets/fonts").as_uri()
html=f'''<meta charset=utf-8><style>
@font-face{{font-family:L;font-weight:400;src:url('{F}/Lato-Regular.ttf')}}@font-face{{font-family:L;font-weight:900;src:url('{F}/Lato-Black.ttf')}}
*{{margin:0;box-sizing:border-box}}body{{width:1920px;height:1080px;overflow:hidden;font-family:L;color:#fff;background:url('{(HERE/"bg3.png").as_uri()}')}}
.t{{position:absolute;left:110px;top:0;height:1080px;display:flex;flex-direction:column;justify-content:center;text-shadow:0 3px 22px rgba(10,14,32,.55)}}
h1{{font-weight:900;font-size:140px;line-height:1;letter-spacing:.005em;text-transform:uppercase;margin-left:-6px}}
hr{{border:0;height:5px;background:#fff;width:560px;margin:40px 0 34px}}
p{{font-size:66px;line-height:1.22}}
</style><div class=t><h1>Jan 3<br>Pizza +<br>Revelation</h1><hr><p>The Four Cheeses<br>of the Apocalypse</p></div>'''
sp=importlib.util.spec_from_file_location("d",W/"discussion-slide-build.py");d=importlib.util.module_from_spec(sp);sp.loader.exec_module(d)
d.render(html,HERE/"pizza-rev.png",HERE); (HERE/"bg3.png").unlink()
