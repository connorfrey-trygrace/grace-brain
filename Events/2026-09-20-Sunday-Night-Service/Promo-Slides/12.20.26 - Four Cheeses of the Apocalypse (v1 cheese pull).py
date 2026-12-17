"""Four Cheeses promo, in the Country Night / Curiosity Dinner house layout: real photo, flat Stable Blue box, Lato.
Photo: Adrian Maximiliano Arellano, unsplash.com/photos/x5yy1BDBTQk (Unsplash License)."""
import importlib.util, pathlib
HERE=pathlib.Path(__file__).resolve().parent
W=pathlib.Path("/Users/connorfrey/Library/CloudStorage/Dropbox/Vaults/Grace Brain/Workflows")
photo=next(p for p in (HERE/"dl/pizza-cheese-pull.jpg", HERE/"assets/pizza-cheese-pull.jpg") if p.exists())
F=(W/"assets/fonts").as_uri()
html=f'''<meta charset=utf-8><style>
@font-face{{font-family:L;font-weight:400;src:url('{F}/Lato-Regular.ttf')}}@font-face{{font-family:L;font-weight:900;src:url('{F}/Lato-Black.ttf')}}
*{{margin:0;box-sizing:border-box}}body{{width:1920px;height:1080px;overflow:hidden;font-family:L;color:#fff;background:url('{photo.as_uri()}') 50% 22%/cover}}
.b{{position:absolute;left:400px;width:1120px;top:668px;padding:44px 60px 50px;text-align:center;background:#1C3B6B}}
h1{{font-weight:900;font-size:118px;line-height:1.05;letter-spacing:.012em;white-space:nowrap}}
hr{{border:0;height:5px;background:#fff;width:880px;margin:26px auto 22px}}
p{{font-size:82px;line-height:1.1;letter-spacing:.01em}}
</style><div class=b><h1>The Four Cheeses</h1><hr><p>of the Apocalypse</p></div>'''
sp=importlib.util.spec_from_file_location("d",W/"discussion-slide-build.py");d=importlib.util.module_from_spec(sp);sp.loader.exec_module(d)
d.render(html,HERE/"four-cheeses.png",HERE)
