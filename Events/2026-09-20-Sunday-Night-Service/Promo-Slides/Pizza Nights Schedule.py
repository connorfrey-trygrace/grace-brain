"""Winter Sunday Night schedule (every Sunday 1/3-3/21): phone (1080x1920) + slide (1920x1080), same cards.
Source of dates: Trackers/Milestones.md + the pizza-nights draft (2026-12-20). Background = flat dark navy (no photo).
Brand book palette only (Reference/Grace-Brand-Guideline.md): Active Blue #2F97A0 pizza, Cloud Gray #E3E3E3 Bible Lab,
Cinder Gray #ABABAB Curiosity Dinner + registration badge, Stable Blue #1C3B6B cards. #0E1F3A/#132A4D = darkened Stable Blue for the page. Lato, Heather's GC icon unaltered."""
import importlib.util, pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent
W = pathlib.Path("/Users/connorfrey/Library/CloudStorage/Dropbox/Vaults/Grace Brain/Workflows")
sp = importlib.util.spec_from_file_location("d", W / "discussion-slide-build.py"); d = importlib.util.module_from_spec(sp); sp.loader.exec_module(d)
F = (W / "assets/fonts").as_uri()
PHOTO = (HERE / "assets/pizza-oven-fire.jpg").as_uri()
ICON = (W / "assets/brand/GC_Icon_White_RGB.png").as_uri()

# (month, day, title, optional note, kind, optional tag pill)
EVENTS = [
    ("JAN", "3",  "Pizza + Revelation", "", "pz", ""),
    ("JAN", "10", "Bible Lab", "", "lab"),
    ("JAN", "17", "Curiosity Dinner", "By registration", "din"),
    ("JAN", "24", "Country Night at Inspira", "", ""),
    ("JAN", "31", "Bible Lab", "", "lab"),
    ("FEB", "7",  "Pizza + Revelation", "", "pz", "Game Night"),
    ("FEB", "14", "Super Bowl Party", "Service at 5 PM", ""),
    ("FEB", "21", "Pizza + Revelation", "", "pz", "Mark the Beast"),
    ("FEB", "28", "Curiosity Dinner", "By registration", "din"),
    ("MAR", "7",  "Bible Lab", "", "lab"),
    ("MAR", "14", "Curiosity Dinner", "By registration", "din"),
    ("MAR", "21", "Pizza + Revelation", "Palm Sunday", "pz", "Trivia"),
]

def card(m, n, t, note, pz, tag=""):
    cls = "nt reg" if note == "By registration" else "nt"
    nt = f'<span class="{cls}">{note}</span>' if note else ''
    tg = f'<span class="nt tag">{tag}</span>' if tag else ''
    return f'<div class="c {pz}"><div class=dt><span class=m>{m}</span><span class=n>{n}</span></div><div class=tt>{t}{tg}{nt}</div></div>'

def cards(evs): return "".join(card(*e) for e in evs)

BASE = f"""<meta charset=utf-8><style>
@font-face{{font-family:L;font-weight:700;src:url('{F}/Lato-Bold.ttf')}}
@font-face{{font-family:L;font-weight:900;src:url('{F}/Lato-Black.ttf')}}
*{{margin:0;box-sizing:border-box}}
body{{overflow:hidden;font-family:L;color:#fff;position:relative;
 background:linear-gradient(var(--ang),#0E1F3A 0%,#132A4D 100%);}}
.k{{font-weight:900;color:#2F97A0;letter-spacing:.16em;text-transform:uppercase}}
h1{{font-weight:900;text-transform:uppercase;line-height:.92;letter-spacing:-.01em}}
.c{{display:flex;align-items:center;background:#1C3B6B;border-radius:18px;box-shadow:0 10px 30px rgba(8,10,25,.4)}}
.dt{{display:flex;flex-direction:column;align-items:center;justify-content:center;background:rgba(255,255,255,.12);border-radius:12px;flex:none}}
.pz .dt{{background:#2F97A0}} .lab .dt{{background:#E3E3E3;color:#1C3B6B}} .din .dt{{background:#ABABAB;color:#1C3B6B}}
.m{{font-weight:900;letter-spacing:.14em}} .n{{font-weight:900;line-height:1}}
.tt{{font-weight:900;line-height:1.05}} .nt{{display:block;font-weight:700;opacity:.75}}
.tt .tag{{opacity:1;font-weight:900;color:#fff;background:#2F97A0;border-radius:999px;padding:4px 16px 6px;vertical-align:middle;letter-spacing:.02em}}
.tt .reg{{opacity:1;font-weight:900;color:#1C3B6B;background:#ABABAB;border-radius:999px;padding:4px 16px 6px;vertical-align:middle;letter-spacing:.02em}}
.ft{{font-weight:900;line-height:1.15}}
img.g{{position:absolute;display:block}}
</style>"""

PHONE = BASE + f"""<style>
body{{width:1080px;height:1920px;--ang:180deg}}
.wrap{{position:absolute;inset:0;padding:120px 80px 0}}
.k{{font-size:34px}} h1{{font-size:108px;margin:14px 0 48px -4px}}
.list{{display:flex;flex-direction:column;gap:14px}}
.c{{height:104px;padding:0 14px}} .dt{{width:96px;height:80px;margin-right:28px}}
.m{{font-size:20px}} .n{{font-size:40px;margin-top:2px}}
.tt{{font-size:42px}} .tt .nt{{display:inline;font-size:28px;margin-left:14px}}
.ft{{position:absolute;left:80px;bottom:90px;font-size:42px}}
img.g{{right:80px;bottom:72px;height:96px}}
</style><div class=wrap><div class=k>Grace Winter 2027</div><h1>Sunday Nights</h1>
<div class=list>{cards(EVENTS)}</div></div>
<div class=ft>After the 6PM service</div><img class=g src='{ICON}'>"""

SLIDE = BASE + f"""<style>
body{{width:1920px;height:1080px;--ang:100deg}}
.hd{{position:absolute;left:110px;top:80px}}
.k{{font-size:32px}} h1{{font-size:104px;margin-top:12px}}
.cols{{position:absolute;left:110px;right:110px;top:340px;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(6,94px);gap:14px 40px}}
.c{{padding:0 12px}} .dt{{width:88px;height:74px;margin-right:24px}}
.m{{font-size:18px}} .n{{font-size:36px;margin-top:2px}}
.tt{{font-size:38px}} .tt .nt{{display:inline;font-size:28px;margin-left:16px}}
.ft{{position:absolute;right:110px;top:150px;font-size:40px;text-align:right}}
img.g{{right:110px;top:66px;height:72px}}
</style><div class=hd><div class=k>Grace Winter 2027</div><h1>Sunday Nights</h1></div>
<div class=ft>After the 6PM service</div><img class=g src='{ICON}'>
<div class=cols>{cards(EVENTS)}</div>"""

def shot(html, name, w, h):
    tmp = HERE / (name + ".html"); tmp.write_text(html, encoding="utf-8")
    subprocess.run([d.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--allow-file-access-from-files", "--virtual-time-budget=6000", f"--window-size={w},{h}",
                    f"--screenshot={HERE / (name + '.png')}", tmp.as_uri()], check=True, capture_output=True)
    tmp.unlink()

shot(PHONE, "Pizza Nights Schedule - Phone", 1080, 1920)
shot(SLIDE, "Pizza Nights Schedule - Slide", 1920, 1080)
