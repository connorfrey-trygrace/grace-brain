import numpy as np, math, random, subprocess, pathlib, importlib.util
from PIL import Image
S=pathlib.Path('.').resolve()
V=pathlib.Path("/Users/connorfrey/Library/CloudStorage/Dropbox/Vaults/Grace Brain")
im=Image.open("/Users/connorfrey/Library/CloudStorage/Dropbox/Sunday Visuals/Pre-Service Slides/Revelation_ProPres_1920x1080.png").convert("RGB").resize((1920,1080))
a=np.asarray(im).astype(float)
# clean sky: smooth 2D polynomial fit to the parts of the art with no lettering
m=np.zeros((1080,1920),bool); m[0:740,:]=1; m[30:700,215:1710]=0
for y0,y1 in((0,38),(95,150),(205,255),(312,345),(565,610),(690,740)): m[y0:y1,:]=1
ys,xs=np.nonzero(m); k=np.random.default_rng(1).choice(len(ys),60000,replace=False); ys,xs=ys[k],xs[k]
def B(y,x):
    y=y/540-1; x=x/960-1
    return np.stack([x**i*y**j for i in range(5) for j in range(5) if i+j<=5],-1)
c,*_=np.linalg.lstsq(B(ys,xs),a[ys,xs],rcond=None)
Y,X=np.mgrid[0:1080,0:1920]; sky=B(Y.ravel(),X.ravel())@c; sky=sky.reshape(1080,1920,3)
from PIL import ImageFilter
cl=im.crop((0,690,1290,998)).resize((1920,390),Image.LANCZOS).transpose(Image.FLIP_LEFT_RIGHT).convert('YCbCr')
y_,cb,cr=cl.split(); cl=Image.merge('YCbCr',(y_.filter(ImageFilter.GaussianBlur(1.2)),cb.filter(ImageFilter.GaussianBlur(70)),cr.filter(ImageFilter.GaussianBlur(70)))).convert('RGB')
a=a.copy(); a[690:]=np.asarray(cl).astype(float)
t=np.clip((Y-690)/90,0,1)[...,None]
out=sky*(1-t)+a*t+np.random.default_rng(2).normal(0,2,(1080,1920,1))
Image.fromarray(np.clip(out,0,255).astype('uint8')).save(S/'plate.png')
# foreground clouds, alpha ramp, to sit in front of the slice
al=np.clip((Y-770)/130,0,1)**1.1*255
Image.fromarray(np.dstack([np.clip(a,0,255),al]).astype('uint8')).save(S/'fg.png')
def pep(x,y,r,s):
    rnd=random.Random(s); d=''.join(f'<circle cx="{x+rnd.uniform(-.6,.6)*r:.0f}" cy="{y+rnd.uniform(-.6,.6)*r:.0f}" r="{rnd.uniform(3,7):.0f}" fill="#8E1F14" opacity=".45"/>' for _ in range(9))
    return f'<g clip-path="url(#ch)"><ellipse cx="{x+5}" cy="{y+12}" rx="{r+3}" ry="{r}" fill="#8a4a10" opacity=".45"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#pp)"/><circle cx="{x}" cy="{y}" r="{r-4}" fill="none" stroke="#8E1F14" stroke-width="6" opacity=".55"/>{d}<path d="M{x-r*.6} {y-r*.35} A{r*.7} {r*.7} 0 0 1 {x+r*.1} {y-r*.7}" stroke="#ffb59a" stroke-width="7" stroke-linecap="round" fill="none" opacity=".55"/></g>'
def leaf(x,y,rot,s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 8C22-34 78-38 108 6C78 44 24 46 0 8Z" fill="#5b3a08" opacity=".35" transform="translate(4 9)"/><path d="M0 0C22-40 78-44 108 0C78 38 24 40 0 0Z" fill="url(#lf)"/><path d="M6 0Q55-8 100 0M34-3L48-20M58-4L72-19M36 -1L50 17M60 -1L73 15" stroke="#bfe08a" stroke-width="3" fill="none" opacity=".7"/></g>'
cheese="M58 150 Q350 60 642 150 L566 372 Q560 396 552 440 Q544 470 530 440 L520 486 L400 800 Q392 830 388 872 Q380 912 366 876 L350 900 Q338 900 330 872 L262 690 Q250 720 244 762 Q236 796 222 758 L206 560 Z"
pizza=f'''<svg viewBox="0 0 700 940" width="700" height="940" overflow="visible"><defs>
<linearGradient id="cz" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#FFD35A"/><stop offset=".55" stop-color="#FFBE38"/><stop offset="1" stop-color="#F59A1E"/></linearGradient>
<linearGradient id="cr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0B469"/><stop offset=".5" stop-color="#D4873A"/><stop offset="1" stop-color="#9A5319"/></linearGradient>
<radialGradient id="pp" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#E5573C"/><stop offset="1" stop-color="#B32A1B"/></radialGradient>
<linearGradient id="lf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6DAA3A"/><stop offset="1" stop-color="#2F6B25"/></linearGradient>
<linearGradient id="sh" x1="0" x2="1"><stop offset=".55" stop-color="#7a2f00" stop-opacity="0"/><stop offset="1" stop-color="#7a2f00" stop-opacity=".32"/></linearGradient>
<clipPath id="ch"><path d="{cheese}"/></clipPath></defs>
<path d="M50 160 Q350 70 650 160 L366 892 Q350 916 334 892Z" fill="#A85B1C" transform="translate(16 8)"/>
<path d="M54 160 Q350 70 646 160 L364 886 Q350 908 336 886Z" fill="#B5301C"/>
<path d="{cheese}" fill="url(#cz)"/>
<g clip-path="url(#ch)" fill="#FFE9A0" opacity=".75"><ellipse cx="330" cy="215" rx="60" ry="20"/><ellipse cx="500" cy="330" rx="34" ry="16"/><ellipse cx="235" cy="430" rx="30" ry="16"/><ellipse cx="390" cy="590" rx="34" ry="15"/><ellipse cx="330" cy="760" rx="18" ry="22"/></g>
{pep(200,255,68,1)}{pep(455,235,70,2)}{pep(330,385,70,3)}{pep(545,395,56,7)}{pep(268,575,60,4)}{pep(425,545,62,5)}{pep(350,715,50,6)}
{leaf(285,285,-25,.95)}{leaf(395,440,18,.8)}{leaf(300,640,30,.65)}
<path d="{cheese}" fill="url(#sh)"/>
<path d="M22 168 Q-8 96 66 72 Q350 -22 634 72 Q708 96 678 168 Q664 200 622 184 Q350 100 78 184 Q36 200 22 168Z" fill="url(#cr)"/>
<path d="M70 104 Q350 14 630 104" stroke="#FFDDA6" stroke-width="16" stroke-linecap="round" fill="none" opacity=".55"/>
<g fill="#7d3d10" opacity=".4"><ellipse cx="170" cy="98" rx="30" ry="11" transform="rotate(-14 170 98)"/><ellipse cx="390" cy="70" rx="38" ry="11"/><ellipse cx="565" cy="116" rx="28" ry="12" transform="rotate(16 565 116)"/></g></svg>'''
rays=''.join(f'<i style="transform:rotate({d}deg)"></i>' for d in range(0,360,20))
F=(V/"Workflows/assets/fonts").as_uri()
html=f'''<meta charset=utf-8><style>
@font-face{{font-family:L;font-weight:700;src:url('{F}/Lato-Bold.ttf')}}@font-face{{font-family:L;font-weight:900;src:url('{F}/Lato-Black.ttf')}}
*{{margin:0;box-sizing:border-box}}body{{width:1920px;height:1080px;overflow:hidden;font-family:L;color:#fff;position:relative;background:url('{S.as_uri()}/plate.png')}}
.d{{position:absolute;inset:0}}.dark{{background:linear-gradient(90deg,rgba(66,22,38,.80) 0%,rgba(82,28,40,.62) 42%,rgba(120,40,30,.12) 68%,transparent 80%)}}
.rm{{position:absolute;inset:0;mix-blend-mode:soft-light;-webkit-mask-image:radial-gradient(circle at 1490px 430px,#000 25%,transparent 62%)}}.rays{{position:absolute;left:1490px;top:430px}}.rays i{{position:absolute;left:0;top:-900px;width:0;height:0;border-left:70px solid transparent;border-right:70px solid transparent;border-top:900px solid #fff3c0;margin-left:-70px;transform-origin:70px 900px;opacity:.6}}
.glow{{position:absolute;left:990px;top:-70px;width:1000px;height:1000px;background:radial-gradient(circle,rgba(255,240,180,.95),rgba(255,214,120,.45) 38%,transparent 68%)}}
.pz{{position:absolute;left:1130px;top:0px;transform:rotate(11deg);filter:drop-shadow(0 26px 34px rgba(90,30,10,.45))}}
.fg{{background:url('{S.as_uri()}/fg.png')}}
.t{{position:absolute;left:110px;top:130px}}
.k{{font-weight:900;font-size:40px;letter-spacing:.2em;color:#FFE3A1}}
h1{{font-weight:900;font-size:178px;line-height:.92;letter-spacing:-.025em;margin:30px 0 0 -7px;text-shadow:0 8px 40px rgba(60,15,20,.45)}}h1 b{{color:#FFD35A}}
.s{{font-weight:900;font-size:66px;line-height:1.16;margin-top:44px}}
.w{{position:absolute;left:110px;bottom:92px;background:#fff;color:#7A2430;border-radius:26px;padding:24px 42px 28px;box-shadow:0 18px 50px rgba(60,15,20,.35)}}
.w b{{display:block;font-weight:900;font-size:76px;line-height:1.05;letter-spacing:-.01em}}.w span{{font-weight:700;font-size:42px}}
</style><div class=glow></div><div class=rm><div class=rays>{rays}</div></div><div class="d dark"></div><div class=pz>{pizza}</div><div class="d fg"></div>
<div class=t><div class=k>WHAT DO YOU WANT TO KNOW?</div><h1>PIZZA <b>+</b><br>REVELATION</h1><div class=s>Fill out a quick survey.<br>Trade it for a slice.</div></div>
<div class=w><b>Sunday, January 3</b><span>Right after the 6 PM service</span></div>'''
sp=importlib.util.spec_from_file_location("d",V/"Workflows/discussion-slide-build.py");d=importlib.util.module_from_spec(sp);sp.loader.exec_module(d)
d.render(html,S/"new.png",S)
