"""Generates the SVG artwork for the README. Edit DONE / IN_PROGRESS then run:  python gen_assets.py"""
import random, math
random.seed(26)

# ---------- EDIT THESE AS YOU PROGRESS ----------
DONE = [1, 2]
IN_PROGRESS = [3]
# ------------------------------------------------

DAYS = ["Operating Systems","Password Security","Phishing","Linux","OSINT","AI Fundamentals",
"Web Fundamentals","Web Security","Web Security","Web Security","AI Security","Web Security",
"Blue Team","Malware","Network Traffic","Log Analysis","Forensics","Blue Team",
"Offensive","Enumeration","Priv Esc","AI Security","Cloud","Capstone"]

FONT = "Georgia, 'Times New Roman', serif"
MONO = "'Courier New', Consolas, monospace"

def snow(n, w, h, rmax=3.2):
    out = []
    for _ in range(n):
        x = random.uniform(0, w); r = random.uniform(1, rmax)
        d = random.uniform(7, 16); b = -random.uniform(0, d)
        sway = random.uniform(10, 30); op = random.uniform(.45, .95)
        out.append(f'<circle r="{r:.1f}" cx="{x:.0f}" cy="-10" fill="#fff" opacity="{op:.2f}">'
                   f'<animate attributeName="cy" from="-10" to="{h+10}" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="cx" values="{x:.0f};{x+sway:.0f};{x-sway:.0f};{x:.0f}" dur="{d/1.6:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')
    return "\n".join(out)

def stars(n, w, h):
    out = []
    for _ in range(n):
        x = random.uniform(0, w); y = random.uniform(0, h*.55); r = random.uniform(.6, 1.6)
        d = random.uniform(1.5, 4)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff6c8">'
                   f'<animate attributeName="opacity" values="1;.15;1" dur="{d:.1f}s" begin="{-random.uniform(0,d):.1f}s" repeatCount="indefinite"/></circle>')
    return "\n".join(out)

COLORS = ["#ff3b3b", "#ffd24a", "#3ddc84", "#4cc3ff", "#ff7ad9"]

def tree(cx, base, scale=1.0, seed=0):
    random.seed(seed)
    tiers = [(0, 60, 95), (-45, 105, 90), (-85, 145, 85)]  # (y offset from top, half width, height)
    parts = [f'<g transform="translate({cx},{base}) scale({scale})">',
             '<rect x="-12" y="-4" width="24" height="34" fill="#4a2c17"/>']
    y = -230
    lights = []
    for i, (hw, wd, ht) in enumerate([(0, 62, 100), (0, 95, 105), (0, 128, 110)]):
        top = -250 + i*72
        parts.append(f'<polygon points="0,{top} {-wd},{top+ht} {wd},{top+ht}" fill="url(#pine)"/>')
        parts.append(f'<polygon points="0,{top} {-wd},{top+ht} {-wd+18},{top+ht} 0,{top+22}" fill="#fff" opacity=".12"/>')
        for _ in range(7):
            t = random.uniform(.15, .9); side = random.choice([-1, 1])
            lx = side * wd * t * random.uniform(.2, .9) ; ly = top + ht*t*.95
            c = random.choice(COLORS); d = random.uniform(.8, 2.2)
            lights.append(f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="4.5" fill="{c}" filter="url(#glow)">'
                          f'<animate attributeName="opacity" values="1;.2;1" dur="{d:.1f}s" begin="{-random.uniform(0,d):.1f}s" repeatCount="indefinite"/></circle>')
    parts += lights
    parts.append('<polygon points="0,-286 7,-266 28,-266 11,-254 17,-234 0,-246 -17,-234 -11,-254 -28,-266 -7,-266" fill="#ffd24a" filter="url(#glow)">'
                 '<animate attributeName="opacity" values="1;.6;1" dur="2.4s" repeatCount="indefinite"/></polygon>')
    parts.append('</g>')
    return "\n".join(parts)

DEFS = '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050b1f"/><stop offset=".6" stop-color="#0d2a3f"/><stop offset="1" stop-color="#14503f"/></linearGradient>
<linearGradient id="pine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f7a4d"/><stop offset="1" stop-color="#0d4a30"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe9a0"/><stop offset=".5" stop-color="#f4c430"/><stop offset="1" stop-color="#ffe9a0"/></linearGradient>
<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfe6f5"/></linearGradient>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>'''

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n{DEFS}\n{body}\n</svg>'

# ---------------- BANNER ----------------
def banner():
    W, H = 1200, 440
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', stars(70, W, H),
         '<circle cx="1040" cy="95" r="46" fill="#fff8d6" filter="url(#glow)"/><circle cx="1058" cy="85" r="42" fill="#0a1d33"/>',
         '<path d="M0 330 Q150 270 300 320 T600 310 T900 300 T1200 320 V440 H0Z" fill="#12354a" opacity=".8"/>',
         tree(85, 405, .68, 1), tree(1115, 408, .7, 2), tree(190, 425, .4, 3), tree(1010, 425, .42, 4),
         f'<path d="M0 392 Q300 360 600 385 T1200 375 V{H} H0Z" fill="url(#snowg)"/>',
         # title
         f'<text x="600" y="150" text-anchor="middle" font-family="{MONO}" font-size="20" fill="#7be0a8" letter-spacing="6">$ sudo ./wareville --christmas</text><rect x="880" y="134" width="12" height="20" fill="#7be0a8"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>',
         f'<text x="600" y="235" text-anchor="middle" font-family="{FONT}" font-size="68" font-weight="bold" fill="url(#gold)" filter="url(#glow)" letter-spacing="3">ADVENT OF CYBER</text>',
         f'<text x="600" y="305" text-anchor="middle" font-family="{FONT}" font-size="52" font-weight="bold" fill="#ffffff" letter-spacing="18">2026</text>',
         '<rect x="430" y="325" width="340" height="3" rx="2" fill="#ff3b3b"/>',
         f'<text x="600" y="362" text-anchor="middle" font-family="{MONO}" font-size="26" fill="#ffd9d9" letter-spacing="4">127.0.0.1 Alone</text>',
         snow(90, W, H)]
    return svg(W, H, "\n".join(b))

# ---------------- GARLAND DIVIDER ----------------
def divider():
    W, H = 1200, 60
    b = ['<path d="M0 10 Q 50 42 100 10 T 200 10 T 300 10 T 400 10 T 500 10 T 600 10 T 700 10 T 800 10 T 900 10 T 1000 10 T 1100 10 T 1200 10" fill="none" stroke="#1d6b45" stroke-width="3"/>']
    for i in range(24):
        x = 25 + i*50; y = 10 + 17*math.sin(math.pi*((x % 100)/100)) if False else None
        seg = (x % 100) / 100
        y = 10 + 32*math.sin(math.pi*seg)*0.62 + 2
        c = COLORS[i % len(COLORS)]; d = 1 + (i % 4)*.5
        b.append(f'<line x1="{x}" y1="{y-2:.0f}" x2="{x}" y2="{y+6:.0f}" stroke="#1d6b45" stroke-width="2"/>'
                 f'<ellipse cx="{x}" cy="{y+13:.0f}" rx="6" ry="8" fill="{c}" filter="url(#glow)">'
                 f'<animate attributeName="opacity" values="1;.25;1" dur="{d}s" begin="{-i*.3:.1f}s" repeatCount="indefinite"/></ellipse>')
    return svg(W, H, "\n".join(b))

# ---------------- ADVENT CALENDAR ----------------
def calendar():
    W, H = 1200, 550
    done = len(DONE); pct = done/24
    b = [f'<rect width="{W}" height="{H}" rx="24" fill="#0b1b2e"/>',
         f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="22" fill="none" stroke="url(#gold)" stroke-width="3"/>',
         stars(35, W, 120),
         f'<text x="600" y="58" text-anchor="middle" font-family="{FONT}" font-size="36" font-weight="bold" fill="url(#gold)" letter-spacing="3">THE ADVENT CALENDAR</text>',
         f'<rect x="350" y="78" width="500" height="14" rx="7" fill="#1c3550"/>',
         f'<rect x="350" y="78" width="{500*pct:.0f}" height="14" rx="7" fill="#3ddc84"/>',
         f'<text x="600" y="115" text-anchor="middle" font-family="{MONO}" font-size="16" fill="#b9d6ee">{done} / 24 doors opened</text>']
    dw, dh, gap = 120, 112, 20
    x0 = (W - (8*dw + 7*gap))//2; y0 = 140
    for i in range(24):
        n = i+1; r, c = divmod(i, 8); x = x0 + c*(dw+gap); y = y0 + r*(dh+gap)
        if n in DONE:
            fill, stroke, tc, sub, circ = "#1f7a4d", "#7be0a8", "#ffffff", "OPENED", "#0b1b2e"
        elif n in IN_PROGRESS:
            fill, stroke, tc, sub, circ = "#d9a21b", "#ffe9a0", "#2b1a00", "IN PROGRESS", "#fff3c4"
        else:
            fill, stroke, tc, sub, circ = "#9b1c2c", "#e8566a", "#ffe9ec", "LOCKED", "#0b1b2e"
        anim = ''
        if n in IN_PROGRESS:
            anim = '<animate attributeName="opacity" values="1;.7;1" dur="1.6s" repeatCount="indefinite"/>'
        b.append(f'<g>{anim}<rect x="{x}" y="{y}" width="{dw}" height="{dh}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
                 f'<rect x="{x+dw/2-6}" y="{y}" width="12" height="{dh}" fill="{stroke}" opacity=".35"/>'
                 f'<rect x="{x}" y="{y+dh/2-6}" width="{dw}" height="12" fill="{stroke}" opacity=".35"/>'
                 f'<circle cx="{x+dw/2}" cy="{y+44}" r="27" fill="{circ}" opacity=".55"/>'
                 f'<text x="{x+dw/2}" y="{y+54}" text-anchor="middle" font-family="{FONT}" font-size="30" font-weight="bold" fill="{tc}">{n:02d}</text>'
                 f'<text x="{x+dw/2}" y="{y+90}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{tc}">{DAYS[i]}</text>'
                 f'<text x="{x+dw/2}" y="{y+105}" text-anchor="middle" font-family="{MONO}" font-size="8" letter-spacing="2" fill="{tc}" opacity=".75">{sub}</text></g>')
    b.append(snow(30, W, H, 2.4))
    return svg(W, H, "\n".join(b))

# ---------------- CYPHER CREEK ----------------
def creek():
    W, H = 1200, 300
    b = ['<defs><linearGradient id="ice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06122b"/><stop offset="1" stop-color="#1a4a72"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#ice)"/>', stars(50, W, H),
         '<polygon points="0,300 180,180 300,235 460,150 640,240 800,165 980,230 1100,185 1200,235 1200,300" fill="#2b6a99" opacity=".7"/>',
         '<polygon points="460,150 432,182 452,176 466,192 482,174 494,180" fill="#fff" opacity=".9"/><polygon points="800,165 774,194 792,189 804,203 820,188 830,193" fill="#fff" opacity=".9"/>',
         '<polygon points="0,300 120,190 260,260 420,170 600,270 760,190 940,270 1100,200 1200,260 1200,300" fill="#0d2c4a"/>',
         '<path d="M0 285 Q300 262 600 282 T1200 276 V300 H0Z" fill="#e8f4fc"/>',
         f'<text x="600" y="105" text-anchor="middle" font-family="{FONT}" font-size="64" font-weight="bold" fill="#e8f7ff" filter="url(#glow)" letter-spacing="10">CYPHER CREEK</text>',
         f'<text x="600" y="148" text-anchor="middle" font-family="{MONO}" font-size="20" fill="#8fd3ff" letter-spacing="6">THE SIDE QUEST  /  10 EXTRA CHALLENGES</text>',
         snow(55, W, H)]
    return svg(W, H, "\n".join(b))

# ---------------- FOOTER ----------------
def footer():
    W, H = 1200, 200
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', stars(40, W, H),
         tree(160, 215, .5, 7), tree(1040, 215, .5, 8),
         f'<path d="M0 165 Q300 140 600 160 T1200 152 V{H} H0Z" fill="url(#snowg)"/>',
         f'<text x="600" y="70" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="bold" fill="url(#gold)" letter-spacing="4">Happy Hacking &amp; Merry Christmas</text>',
         f'<text x="600" y="110" text-anchor="middle" font-family="{MONO}" font-size="16" fill="#b9d6ee" letter-spacing="3">learn . investigate . solve . repeat</text>',
         snow(45, W, H)]
    return svg(W, H, "\n".join(b))

for name, fn in [("banner", banner), ("divider", divider), ("calendar", calendar), ("cypher-creek", creek), ("footer", footer)]:
    open(f"assets/{name}.svg", "w").write(fn())
print("done")
