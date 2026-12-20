"""Spring pizza-night schedule: phone (1080x1920) + slide (1920x1080), same cards.
Background = the Pizza + Revelation oven photo under a Stable Blue -> ember wash. Lato, Heather's GC icon unaltered."""
import importlib.util, pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent
W = pathlib.Path("/Users/connorfrey/Library/CloudStorage/Dropbox/Vaults/Grace Brain/Workflows")
sp = importlib.util.spec_from_file_location("d", W / "discussion-slide-build.py"); d = importlib.util.module_from_spec(sp); sp.loader.exec_module(d)
F = (W / "assets/fonts").as_uri()
PHOTO = (HERE / "assets/pizza-oven-fire.jpg").as_uri()
ICON = (W / "assets/brand/GC_Icon_White_RGB.png").as_uri()

EVENTS = [
    ("JAN", "3", "Pizza + Revelation", "Fill out a quick survey. Trade it for a slice."),
    ("FEB", "7", "Pizza + Draw the Beast", "Sketch Revelation's creatures. No art skills needed."),
    ("FEB", "21", "Pizza + Game Night", "Grab a table, pick a game, meet new people."),
    ("MAR", "21", "Pizza + Trivia", "Palm Sunday. Revelation trivia to close the series."),
]

def cards():
    return "".join(
        f'<div class=c><div class=dt><span class=m>{m}</span><span class=n>{n}</span></div>'
        f'<div class=tx><div class=tt>{t}</div><div class=sb>{s}</div></div></div>'
        for m, n, t, s in EVENTS)

BASE = f"""<meta charset=utf-8><style>
@font-face{{font-family:L;font-weight:400;src:url('{F}/Lato-Regular.ttf')}}
@font-face{{font-family:L;font-weight:700;src:url('{F}/Lato-Bold.ttf')}}
@font-face{{font-family:L;font-weight:900;src:url('{F}/Lato-Black.ttf')}}
*{{margin:0;box-sizing:border-box}}
body{{overflow:hidden;font-family:L;color:#fff;position:relative;
 background:linear-gradient(var(--ang),rgba(18,38,72,.93) 0%,rgba(28,59,107,.86) 45%,rgba(110,26,14,.80) 100%),url('{PHOTO}') center/cover;}}
.k{{font-weight:900;color:#2F97A0;letter-spacing:.16em;text-transform:uppercase}}
h1{{font-weight:900;text-transform:uppercase;line-height:.92;letter-spacing:-.01em;text-shadow:0 4px 30px rgba(10,8,20,.5)}}
.c{{display:flex;align-items:center;background:#1C3B6B;border-radius:22px;box-shadow:0 14px 40px rgba(8,10,25,.45)}}
.dt{{display:flex;flex-direction:column;align-items:center;justify-content:center;background:#2F97A0;border-radius:16px;flex:none}}
.m{{font-weight:900;letter-spacing:.14em}} .n{{font-weight:900;line-height:1}}
.tt{{font-weight:900;line-height:1.05}} .sb{{font-weight:700;opacity:.82;line-height:1.2;margin-top:8px}}
.ft{{font-weight:900;line-height:1.15}} .ft span{{display:block;font-weight:700;opacity:.82}}
img.g{{position:absolute;display:block}}
</style>"""

PHONE = BASE + f"""<style>
body{{width:1080px;height:1920px;--ang:180deg}}
.wrap{{position:absolute;inset:0;padding:150px 80px 0}}
.k{{font-size:40px}} h1{{font-size:150px;margin:22px 0 70px -6px}}
.list{{display:flex;flex-direction:column;gap:34px}}
.c{{padding:30px}} .dt{{width:170px;height:170px;margin-right:36px}}
.m{{font-size:34px}} .n{{font-size:84px;margin-top:4px}}
.tt{{font-size:52px}} .sb{{font-size:32px}}
.ft{{position:absolute;left:80px;bottom:150px;font-size:46px}} .ft span{{font-size:36px;margin-top:8px}}
img.g{{right:80px;top:118px;height:110px}}
</style><div class=wrap><div class=k>Sunday Nights at Grace</div><h1>Pizza +<br>Revelation</h1>
<div class=list>{cards()}</div></div>
<div class=ft>7:15 PM, right after Sunday Night Service<span>Back of the auditorium</span></div><img class=g src='{ICON}'>"""

SLIDE = BASE + f"""<style>
body{{width:1920px;height:1080px;--ang:100deg}}
.l{{position:absolute;left:110px;top:0;bottom:0;width:640px;display:flex;flex-direction:column;justify-content:center}}
.k{{font-size:34px}} h1{{font-size:112px;margin:20px 0 44px -4px}}
.ft{{font-size:44px}} .ft span{{font-size:34px;margin-top:8px}}
.list{{position:absolute;right:110px;top:50%;transform:translateY(-50%);width:930px;display:flex;flex-direction:column;gap:26px}}
.c{{padding:24px}} .dt{{width:150px;height:150px;margin-right:34px}}
.m{{font-size:30px}} .n{{font-size:74px;margin-top:4px}}
.tt{{font-size:52px}} .sb{{font-size:31px}}
img.g{{left:110px;bottom:60px;height:100px}}
</style><div class=l><div class=k>Sunday Nights at Grace</div><h1>Pizza +<br>Revelation</h1>
<div class=ft>7:15 PM, right after<br>Sunday Night Service<span>Back of the auditorium</span></div></div>
<div class=list>{cards()}</div><img class=g src='{ICON}'>"""

def shot(html, name, w, h):
    tmp = HERE / (name + ".html"); tmp.write_text(html, encoding="utf-8")
    subprocess.run([d.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--allow-file-access-from-files", "--virtual-time-budget=6000", f"--window-size={w},{h}",
                    f"--screenshot={HERE / (name + '.png')}", tmp.as_uri()], check=True, capture_output=True)
    tmp.unlink()

shot(PHONE, "Pizza Nights Schedule - Phone", 1080, 1920)
shot(SLIDE, "Pizza Nights Schedule - Slide", 1920, 1080)
