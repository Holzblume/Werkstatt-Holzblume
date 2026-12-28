"""Erzeugt die SVG-Illustrationen in public/img. Aufruf: python3 tools/illustrationen.py"""
import math, random, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "img")
os.makedirs(OUT, exist_ok=True)

def defs(seed=3):
    return f'''<defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.006 0.18" numOctaves="3" seed="{seed}"/><feColorMatrix type="matrix" values="0 0 0 0 .22  0 0 0 0 .11  0 0 0 0 .04  1.6 0 0 0 -.62"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="grainv" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.18 0.006" numOctaves="3" seed="{seed+5}"/><feColorMatrix type="matrix" values="0 0 0 0 .22  0 0 0 0 .11  0 0 0 0 .04  1.6 0 0 0 -.62"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="soft2"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="burn"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="22"/></filter>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2e1d13"/><stop offset="1" stop-color="#170e09"/></linearGradient>
<linearGradient id="table" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4a2a"/><stop offset=".08" stop-color="#5e3820"/><stop offset="1" stop-color="#2c1a0f"/></linearGradient>
<linearGradient id="poplar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0d7ad"/><stop offset="1" stop-color="#cfa671"/></linearGradient>
<linearGradient id="birch" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9cfa2"/><stop offset="1" stop-color="#b98a55"/></linearGradient>
<radialGradient id="spot" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".42"/><stop offset=".55" stop-color="#e0904a" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<radialGradient id="flame" cx=".5" cy=".65" r=".5"><stop offset="0" stop-color="#fffbe6"/><stop offset=".45" stop-color="#ffd36e"/><stop offset="1" stop-color="#ff9a2e" stop-opacity="0"/></radialGradient>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd27a" stop-opacity=".75"/><stop offset=".4" stop-color="#ffb347" stop-opacity=".25"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>
<linearGradient id="terra" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9a4f2c"/><stop offset=".35" stop-color="#d7845a"/><stop offset="1" stop-color="#7d3c20"/></linearGradient>
<linearGradient id="leafg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7fbf7a"/><stop offset="1" stop-color="#2f6b3e"/></linearGradient>
<linearGradient id="euc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b9d4c6"/><stop offset="1" stop-color="#6f9a88"/></linearGradient>
<linearGradient id="kraft" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9b07c"/><stop offset="1" stop-color="#9c6d3e"/></linearGradient>
</defs>'''

def scene(w, h, tabley, seed=3):
    """wall + spotlight + wooden table"""
    return (f'<rect width="{w}" height="{h}" fill="url(#wall)"/>'
            f'<rect width="{w}" height="{h}" fill="url(#spot)"/>'
            f'<rect y="{tabley}" width="{w}" height="{h-tabley}" fill="url(#table)"/>'
            f'<rect y="{tabley}" width="{w}" height="{h-tabley}" fill="#000" filter="url(#grain)"/>'
            f'<rect y="{tabley}" width="{w}" height="3" fill="#b07a4a" opacity=".6"/>')

def end(w, h):
    return f'<rect width="{w}" height="{h}" fill="url(#vig)"/>'

def svg(w, h, body, seed=3):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{defs(seed)}{body}</svg>'

def leaf(x, y, ang, L, Wd, fill, vein="rgba(255,255,255,.35)", op=1):
    # leaf pointing in direction ang (deg) from base x,y
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})" opacity="{op}">'
            f'<path d="M0 0C{Wd:.1f} {-L*.25:.1f} {Wd*.8:.1f} {-L*.8:.1f} 0 {-L:.1f}C{-Wd*.8:.1f} {-L*.8:.1f} {-Wd:.1f} {-L*.25:.1f} 0 0z" fill="{fill}"/>'
            f'<path d="M0 0L0 {-L*.9:.1f}" stroke="{vein}" stroke-width="{max(1,Wd*.08):.1f}" fill="none"/></g>')

def round_leaf(x, y, r, fill):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*.92:.1f}" fill="{fill}"/><ellipse cx="{x-r*.3:.1f}" cy="{y-r*.3:.1f}" rx="{r*.35:.1f}" ry="{r*.25:.1f}" fill="#fff" opacity=".18"/>'

def euc_sprig(x0, y0, x1, y1, n, r, seed=1):
    rnd = random.Random(seed)
    s = f'<path d="M{x0} {y0}Q{(x0+x1)/2+30} {(y0+y1)/2} {x1} {y1}" stroke="#5d6f4d" stroke-width="3" fill="none"/>'
    for i in range(n):
        t = (i+1)/(n+1)
        x = x0 + (x1-x0)*t + 30*2*t*(1-t)
        y = y0 + (y1-y0)*t
        side = 1 if i % 2 else -1
        rr = r*(1.1-0.4*t)
        s += round_leaf(x+side*rr*.9, y, rr, rnd.choice(["#a9c7b8", "#94b5a5", "#bcd6c8"]))
    return s

def rose(x, y, r, c1, c2):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c2}"/>'
    for k, f in enumerate([.85, .65, .45, .25]):
        a = k*1.3
        s += f'<path d="M{x-r*f:.1f} {y:.1f}A{r*f:.1f} {r*f:.1f} 0 0 1 {x+r*f*math.cos(a):.1f} {y-r*f*math.sin(a)*.6:.1f}" stroke="{c1}" stroke-width="{r*.12:.1f}" fill="none" stroke-linecap="round" opacity=".8"/>'
    s += f'<ellipse cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" rx="{r*.35:.1f}" ry="{r*.22:.1f}" fill="#fff" opacity=".25"/>'
    return s

def shadow(cx, cy, rx, ry, op=.55):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity="{op}" filter="url(#soft)"/>'

LEAF_LOGO = lambda x, y, s, col: (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{col}" stroke-linecap="round">'
    '<path d="M-30 30C-30 -4 -8 -27 30 -30C27 4 5 27 -30 30z" stroke-width="3.2"/><path d="M-30 30L18 -18" stroke-width="2.4"/>'
    '<path d="M-17 17l-3-11M-6 6l-2-11M4 -4l11 1M-8 9l12 2" stroke-width="1.8"/></g>')

# ---------- 1. Holzkarte (4:5) ----------
def holzkarte():
    W, H = 800, 1000
    b = scene(W, H, 760)
    # nail + twine
    b += '<path d="M400 120L300 260M400 120L500 260" stroke="#c9a77a" stroke-width="3" fill="none"/>'
    b += '<circle cx="400" cy="118" r="9" fill="#9a9a9a"/><circle cx="397" cy="115" r="3" fill="#ddd"/>'
    # card shadow
    b += '<rect x="215" y="270" width="390" height="500" rx="14" fill="#000" opacity=".55" filter="url(#soft)"/>'
    b += '<g id="card"><rect x="200" y="250" width="400" height="500" rx="14" fill="url(#poplar)"/></g>'
    b += '<rect x="200" y="250" width="400" height="500" rx="14" fill="#000" filter="url(#grainv)" opacity=".55"/>'
    # burnt laser edge
    b += '<rect x="201.5" y="251.5" width="397" height="497" rx="13" fill="none" stroke="#4a250f" stroke-width="4" filter="url(#burn)"/>'
    # holes + twine through
    for hx in (300, 500):
        b += f'<circle cx="{hx}" cy="275" r="9" fill="#3a1d0c"/><path d="M{hx} 262v26" stroke="#c9a77a" stroke-width="3"/>'
    # engraved frame
    b += '<rect x="235" y="320" width="330" height="395" rx="8" fill="none" stroke="#6b3a1c" stroke-width="1.6" stroke-dasharray="2 5" opacity=".7"/>'
    b += LEAF_LOGO(400, 445, 2.2, "#6b3a1c")
    b += '<text x="400" y="590" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="46" fill="#5a2f14">Für Oma Rosi</text>'
    b += '<text x="400" y="640" text-anchor="middle" font-family="Georgia, serif" font-size="20" letter-spacing="6" fill="#6b3a1c" opacity=".85">FROHE WEIHNACHTEN</text>'
    b += '<path d="M330 668h140" stroke="#6b3a1c" stroke-width="1.4" opacity=".6"/>'
    # eucalyptus + cinnamon on table
    b += shadow(610, 830, 140, 18, .5)
    b += euc_sprig(480, 880, 760, 760, 9, 18, 2)
    b += '<g transform="rotate(-12 200 850)"><rect x="90" y="835" width="190" height="24" rx="12" fill="#8a4a24"/><rect x="90" y="845" width="190" height="4" fill="#6a3418"/><rect x="100" y="860" width="170" height="22" rx="11" fill="#7a3f1c"/></g>'
    # star anise
    cx, cy = 330, 900
    for k in range(8):
        a = k*math.pi/4
        b += f'<ellipse cx="{cx+math.cos(a)*16:.1f}" cy="{cy+math.sin(a)*16:.1f}" rx="15" ry="7" transform="rotate({k*45} {cx+math.cos(a)*16:.1f} {cy+math.sin(a)*16:.1f})" fill="#6a3a1c" stroke="#3d1e0c" stroke-width="1.5"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="6" fill="#3d1e0c"/>'
    b += end(W, H)
    return svg(W, H, b, 7)

# ---------- 2. Holz & Laser (4:3) ----------
def star_path(cx, cy, R, r, n=5, rot=-90):
    pts = []
    for i in range(n*2):
        rr = R if i % 2 == 0 else r
        a = math.radians(rot + i*180/n)
        pts.append(f'{cx+math.cos(a)*rr:.1f},{cy+math.sin(a)*rr:.1f}')
    return 'M' + ' L'.join(pts) + 'Z'

def wood_piece(path, fill="url(#poplar)", grain="grainv"):
    return (f'<path d="{path}" fill="{fill}"/><path d="{path}" fill="#000" filter="url(#{grain})" opacity=".5"/>'
            f'<path d="{path}" fill="none" stroke="#4a250f" stroke-width="3.5" filter="url(#burn)"/>')

def holzlaser():
    W, H = 1200, 900
    b = f'<rect width="{W}" height="{H}" fill="url(#wall)"/><rect width="{W}" height="{H}" fill="url(#spot)"/>'
    # branch
    b += '<path d="M-20 120C200 95 420 140 620 112S1000 90 1220 130" stroke="#3b2414" stroke-width="22" fill="none" stroke-linecap="round"/>'
    b += '<path d="M-20 114C200 89 420 134 620 106S1000 84 1220 124" stroke="#6b4428" stroke-width="5" fill="none" opacity=".7"/>'
    b += '<path d="M780 108c30-30 70-40 110-38" stroke="#3b2414" stroke-width="10" fill="none" stroke-linecap="round"/>'
    for (x, y, a) in [(870, 72, -20), (900, 76, 30), (300, 120, 200), (330, 118, 160)]:
        b += leaf(x, y, a, 46, 14, "#5d7f5a")
    # strings
    items = [(270, 470, "star"), (600, 560, "round"), (930, 440, "heart")]
    for (x, y, k) in items:
        top = 125
        b += f'<path d="M{x} {top}L{x} {y-160}" stroke="#d1b48a" stroke-width="2.5"/>'
    # shadows
    for (x, y, k) in items:
        b += f'<circle cx="{x+24}" cy="{y+24}" r="150" fill="#000" opacity=".45" filter="url(#soft)"/>'
    # star
    sp = star_path(270, 470, 165, 72)
    b += wood_piece(sp)
    b += f'<path d="{star_path(270, 470, 120, 52)}" fill="none" stroke="#6b3a1c" stroke-width="2" stroke-dasharray="3 6"/>'
    for k in range(5):
        a = math.radians(-90 + k*72)
        b += f'<circle cx="{270+math.cos(a)*85:.1f}" cy="{470+math.sin(a)*85:.1f}" r="5" fill="#6b3a1c"/>'
    b += '<circle cx="270" cy="470" r="26" fill="none" stroke="#6b3a1c" stroke-width="2.4"/>'
    for k in range(10):
        a = math.radians(k*36)
        b += f'<path d="M{270+math.cos(a)*30:.1f} {470+math.sin(a)*30:.1f}L{270+math.cos(a)*44:.1f} {470+math.sin(a)*44:.1f}" stroke="#6b3a1c" stroke-width="2"/>'
    b += '<circle cx="270" cy="322" r="7" fill="#2b150a"/>'
    # round slice (tree slice with bark)
    b += '<circle cx="600" cy="560" r="168" fill="#5a3418"/><circle cx="600" cy="560" r="152" fill="url(#birch)"/>'
    for r in range(18, 150, 14):
        b += f'<circle cx="{600+r*.04:.1f}" cy="{560-r*.03:.1f}" r="{r}" fill="none" stroke="#a7783f" stroke-width="1.4" opacity=".55"/>'
    b += '<path d="M600 560l60 -120" stroke="#7a4a22" stroke-width="2" opacity=".4"/>'
    b += '<text x="600" y="545" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="48" fill="#4a230d">Willkommen</text>'
    b += '<text x="600" y="600" text-anchor="middle" font-family="Georgia, serif" font-size="20" letter-spacing="5" fill="#4a230d">FAMILIE HUBER</text>'
    b += LEAF_LOGO(600, 650, .8, "#4a230d")
    b += '<circle cx="600" cy="406" r="7" fill="#2b150a"/>'
    # heart
    hp = 'M930 590C800 500 780 420 830 370C870 330 915 345 930 380C945 345 990 330 1030 370C1080 420 1060 500 930 590Z'
    hp = hp.replace('370C870', '370C870')
    # scale heart via transform
    b += f'<g transform="translate(930 440) scale(1.35) translate(-930 -455)">' + wood_piece(hp) + \
         '<text x="930" y="455" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="30" fill="#4a230d">Anna &amp; Tom</text>' + \
         '<text x="930" y="490" text-anchor="middle" font-family="Georgia, serif" font-size="15" letter-spacing="3" fill="#4a230d">12 · 06 · 2026</text></g>'
    b += '<circle cx="930" cy="322" r="7" fill="#2b150a"/>'
    # a few laser sparks / dust in light
    rnd = random.Random(4)
    for i in range(40):
        b += f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(150, H):.0f}" r="{rnd.uniform(.8, 2.4):.1f}" fill="#ffd9a0" opacity="{rnd.uniform(.15, .5):.2f}"/>'
    b += end(W, H)
    return svg(W, H, b, 11)

# ---------- 3. Topfpflanzen ----------
def monstera_leaf(x, y, ang, L):
    W = L*.75
    s = f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">'
    s += f'<path d="M0 0C{W} {-L*.1:.1f} {W*.95:.1f} {-L*.95:.1f} 0 {-L:.1f}C{-W*.95:.1f} {-L*.95:.1f} {-W} {-L*.1:.1f} 0 0z" fill="url(#leafg)"/>'
    for k in range(1, 4):
        yy = -L*k/4.2
        s += f'<path d="M{W*.95:.1f} {yy-8:.1f}L{W*.35:.1f} {yy+4:.1f}" stroke="#25180f" stroke-width="{L*.03:.1f}" stroke-linecap="round" opacity=".85"/>'
        s += f'<path d="M{-W*.95:.1f} {yy-8:.1f}L{-W*.35:.1f} {yy+4:.1f}" stroke="#25180f" stroke-width="{L*.03:.1f}" stroke-linecap="round" opacity=".85"/>'
    s += f'<path d="M0 -4L0 {-L*.9:.1f}" stroke="#bfe0a8" stroke-width="3" opacity=".6"/></g>'
    return s

def topfpflanzen():
    W, H = 1200, 900
    b = scene(W, H, 690)
    # window light
    b += '<path d="M120 0L420 0L760 690L300 690Z" fill="#ffe3a8" opacity=".07"/>'
    # pot 1 terracotta with monstera (left)
    b += shadow(300, 735, 180, 22)
    for (a, L) in [(-50, 260), (-20, 300), (15, 290), (45, 240), (-75, 200), (70, 200)]:
        b += f'<path d="M300 520Q{300+a*1.2:.0f} {420} {300+math.sin(math.radians(a))*L*.55:.0f} {520-math.cos(math.radians(a))*L*.55:.0f}" stroke="#3f6b3a" stroke-width="5" fill="none"/>'
    for (a, L) in [(-75, 200), (70, 200), (-50, 250), (45, 240), (-20, 280), (15, 270)]:
        px = 300 + math.sin(math.radians(a))*L*.55
        py = 520 - math.cos(math.radians(a))*L*.55
        b += monstera_leaf(px, py+60, a, L*.75)
    b += '<path d="M190 520H410L380 730H220Z" fill="url(#terra)"/><rect x="180" y="505" width="240" height="40" rx="6" fill="#b8643a"/><rect x="180" y="505" width="240" height="8" rx="4" fill="#e09a70" opacity=".6"/>'
    # pot 2 concrete with succulent (middle)
    b += shadow(640, 728, 120, 18)
    b += '<path d="M550 590H730V700Q730 725 705 725H575Q550 725 550 700Z" fill="#8d8a86"/><path d="M550 590H730V610H550Z" fill="#a9a6a1"/><path d="M560 600V715" stroke="#fff" opacity=".15" stroke-width="10"/>'
    cx, cy = 640, 590
    for ring, (n, L, Wd, col) in enumerate([(9, 95, 30, "#6e9f8a"), (8, 75, 26, "#86b8a0"), (6, 52, 20, "#a3cdb5"), (5, 30, 13, "#c6e3cf")]):
        for k in range(n):
            a = k*360/n + ring*17 - 90
            # flatten to look 3/4 view
            b += f'<g transform="translate({cx} {cy}) scale(1 .62)">' + leaf(0, 0, a+90, L, Wd, col, "rgba(255,255,255,.25)") + '</g>'
    b += '<circle cx="640" cy="585" r="6" fill="#e7a4b4"/>'
    # pot 3 wooden crate with trailing ivy (right)
    b += shadow(950, 732, 170, 20)
    b += '<rect x="820" y="560" width="270" height="170" rx="6" fill="#a9754a"/>'
    b += '<rect x="820" y="560" width="270" height="170" rx="6" fill="#000" filter="url(#grain)" opacity=".6"/>'
    for yy in (615, 672):
        b += f'<path d="M820 {yy}H1090" stroke="#5e3a1f" stroke-width="4"/>'
    b += LEAF_LOGO(955, 645, .9, "#4a250f")
    # ivy trailing
    rnd = random.Random(9)
    for (sx, ex, ey) in [(840, 800, 860), (880, 900, 900), (1000, 1050, 880), (1070, 1120, 820), (950, 930, 820)]:
        b += f'<path d="M{sx} 565Q{(sx+ex)/2+30} {650} {ex} {ey}" stroke="#355d33" stroke-width="3" fill="none"/>'
        for t in [i/7 for i in range(1, 8)]:
            x = (1-t)**2*sx + 2*(1-t)*t*((sx+ex)/2+30) + t*t*ex
            y = (1-t)**2*565 + 2*(1-t)*t*650 + t*t*ey
            b += leaf(x, y, rnd.uniform(-160, 160), 30, 13, rnd.choice(["#4f8a4a", "#6aa45f", "#3d7340"]))
    for k in range(14):
        b += leaf(830 + k*19, 562, rnd.uniform(-60, 60), 34, 14, rnd.choice(["#4f8a4a", "#6aa45f", "#3d7340"]))
    b += end(W, H)
    return svg(W, H, b, 5)

# ---------- 4. Geschenkkorb ----------
def geschenkkorb():
    W, H = 1200, 900
    b = scene(W, H, 700)
    b += shadow(600, 770, 330, 30, .6)
    # handle back
    b += '<path d="M330 520C330 180 870 180 870 520" stroke="#7a4f2a" stroke-width="26" fill="none"/>'
    b += '<path d="M330 520C330 180 870 180 870 520" stroke="#b07a44" stroke-width="26" fill="none" stroke-dasharray="14 10"/>'
    # contents (behind front rim)
    # bottle
    b += '<rect x="640" y="250" width="80" height="300" rx="16" fill="#1f4a32"/><rect x="662" y="190" width="36" height="80" rx="6" fill="#1f4a32"/><rect x="658" y="180" width="44" height="20" rx="4" fill="#8a1f2c"/>'
    b += '<rect x="650" y="340" width="60" height="90" rx="4" fill="#efe1c4"/><text x="680" y="392" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="16" fill="#5a2f14">Likör</text>'
    b += '<rect x="650" y="260" width="12" height="260" rx="6" fill="#fff" opacity=".18"/>'
    # honey jar
    b += '<rect x="440" y="370" width="150" height="170" rx="24" fill="#e0a23a"/><rect x="440" y="370" width="150" height="170" rx="24" fill="url(#halo)" opacity=".4"/>'
    b += '<path d="M430 360Q515 320 600 360L590 395H440Z" fill="#c8303f"/><path d="M450 362l15 30M480 352l10 38M520 348l0 42M555 352l-8 38M585 360l-14 32" stroke="#f4e3d0" stroke-width="5" opacity=".75"/>'
    b += '<rect x="458" y="440" width="114" height="60" rx="6" fill="#f6ead2"/><text x="515" y="478" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="22" fill="#5a2f14">Honig</text>'
    b += '<rect x="452" y="400" width="14" height="120" rx="7" fill="#fff" opacity=".25"/>'
    # flowers bouquet left
    rnd = random.Random(3)
    for (x, y, r, c1, c2) in [(370, 330, 40, "#a82838", "#c8303f"), (420, 285, 34, "#d9c3a0", "#f2e6d0"), (330, 400, 30, "#d9c3a0", "#f6efe2"), (790, 330, 34, "#a82838", "#c8303f")]:
        b += f'<path d="M{x} {y}L{x+20} 520" stroke="#4d6b3f" stroke-width="5"/>'
    for (x, y, a) in [(330, 360, -40), (430, 330, 30), (380, 380, -10), (800, 360, 30), (760, 360, -30)]:
        b += leaf(x, y, a, 70, 22, "url(#euc)")
    for (x, y, r, c1, c2) in [(370, 330, 40, "#a82838", "#c8303f"), (420, 285, 34, "#d9c3a0", "#f2e6d0"), (330, 400, 30, "#d9c3a0", "#f6efe2"), (790, 330, 34, "#a82838", "#c8303f")]:
        b += rose(x, y, r, c1, c2)
    # cookies stars
    for (x, y, rr) in [(770, 470, 38), (830, 500, 30)]:
        b += f'<path d="{star_path(x, y, rr, rr*.5)}" fill="#b0672e" stroke="#7a3f18" stroke-width="2"/><path d="{star_path(x, y, rr*.6, rr*.3)}" fill="none" stroke="#fff" stroke-width="2.5" opacity=".8"/>'
    # basket body
    b += '<path d="M290 500H910L860 740Q855 760 830 760H370Q345 760 340 740Z" fill="#a0703f"/>'
    for i, yy in enumerate(range(520, 760, 28)):
        b += f'<path d="M{290+ (yy-500)*.21:.0f} {yy}H{910-(yy-500)*.21:.0f}" stroke="#6e4522" stroke-width="3" opacity=".7"/>'
        off = 0 if i % 2 else 22
        for xx in range(300+off, 900, 44):
            b += f'<ellipse cx="{xx}" cy="{yy+14}" rx="18" ry="11" fill="#c08a52" opacity=".55"/>'
    b += '<rect x="275" y="485" width="650" height="34" rx="17" fill="#c4904f"/><rect x="275" y="485" width="650" height="34" rx="17" fill="none" stroke="#6e4522" stroke-width="3" stroke-dasharray="16 8"/>'
    # bow on handle
    b += '<path d="M600 230C560 190 520 200 530 240C540 270 580 250 600 236Z" fill="#c8303f"/><path d="M600 230C640 190 680 200 670 240C660 270 620 250 600 236Z" fill="#c8303f"/>'
    b += '<path d="M596 238L570 310M604 238L632 305" stroke="#c8303f" stroke-width="12" stroke-linecap="round"/><circle cx="600" cy="236" r="14" fill="#9c1f2e"/>'
    # wooden tag
    b += '<path d="M860 520L960 600" stroke="#d1b48a" stroke-width="3"/>'
    b += '<g transform="rotate(14 990 640)">' + wood_piece('M940 600H1060V690H940L920 645Z') + '<text x="1000" y="653" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="22" fill="#4a230d">Danke!</text></g>'
    b += end(W, H)
    return svg(W, H, b, 9)

# ---------- 5. Saisonale Deko ----------
def pine(x0, y0, x1, y1, seed, dens=34):
    rnd = random.Random(seed)
    s = f'<path d="M{x0} {y0}L{x1} {y1}" stroke="#4a3020" stroke-width="5"/>'
    for i in range(dens):
        t = i/dens
        x = x0 + (x1-x0)*t; y = y0 + (y1-y0)*t
        base = math.degrees(math.atan2(y1-y0, x1-x0))
        for side in (-1, 1):
            a = base + 90 + side*rnd.uniform(35, 65) - 90
            L = rnd.uniform(24, 36)
            col = rnd.choice(["#2f5b3f", "#3c6e4b", "#24493a", "#4a8059"])
            ex = x + math.cos(math.radians(a+side*60))*L; ey = y + math.sin(math.radians(a+side*60))*L
            s += f'<path d="M{x:.1f} {y:.1f}L{ex:.1f} {ey:.1f}" stroke="{col}" stroke-width="3.2" stroke-linecap="round"/>'
    return s

def deko():
    W, H = 1200, 900
    b = scene(W, H, 690)
    # lantern glow
    b += '<circle cx="600" cy="470" r="330" fill="url(#halo)"/>'
    b += shadow(600, 730, 190, 24, .6)
    # lantern
    b += '<path d="M520 230L600 180L680 230Z" fill="#5a3418"/><circle cx="600" cy="168" r="16" fill="none" stroke="#5a3418" stroke-width="7"/>'
    b += '<rect x="480" y="230" width="240" height="30" rx="4" fill="#7a4a26"/>'
    b += '<rect x="495" y="260" width="210" height="420" fill="#ffe7b3" opacity=".16"/>'
    # candle
    b += '<rect x="560" y="520" width="80" height="160" rx="8" fill="#f3e6cc"/><rect x="560" y="520" width="18" height="160" fill="#fff" opacity=".35"/>'
    b += '<path d="M600 520v-14" stroke="#2a1a10" stroke-width="3"/>'
    b += '<ellipse cx="600" cy="478" rx="60" ry="80" fill="url(#halo)"/>'
    b += '<path d="M600 440C620 470 616 500 600 508C584 500 580 470 600 440Z" fill="url(#flame)"/>'
    # lantern frame posts
    for x in (480, 700):
        b += f'<rect x="{x}" y="230" width="20" height="470" fill="#7a4a26"/><rect x="{x}" y="230" width="20" height="470" fill="#000" filter="url(#grainv)" opacity=".5"/>'
    b += '<rect x="470" y="680" width="260" height="30" rx="4" fill="#6a3d1e"/>'
    b += '<path d="M510 280L540 270" stroke="#fff" stroke-width="6" opacity=".25" stroke-linecap="round"/>'
    # pine branches on table
    b += pine(120, 760, 470, 700, 1)
    b += pine(1100, 770, 730, 705, 2)
    b += pine(60, 820, 380, 860, 3, 26)
    # berries
    rnd = random.Random(5)
    for (cx, cy) in [(400, 720), (430, 740), (380, 745), (800, 725), (830, 745), (770, 750)]:
        b += f'<circle cx="{cx}" cy="{cy}" r="12" fill="#c8303f"/><circle cx="{cx-4}" cy="{cy-4}" r="3.5" fill="#fff" opacity=".6"/>'
    # wooden stars
    for (x, y, R, rot) in [(260, 800, 60, -10), (940, 810, 52, 12), (1080, 700, 34, 0)]:
        b += f'<g transform="rotate({rot} {x} {y})">' + wood_piece(star_path(x, y, R, R*.45)) + '</g>'
    # tealights
    for x in (170, 1010):
        b += f'<ellipse cx="{x}" cy="{660 if x==170 else 650}" rx="40" ry="40" fill="url(#halo)"/>'
    b += '<rect x="140" y="660" width="60" height="30" rx="4" fill="#d8d8d8"/><path d="M170 660C176 650 175 640 170 632C165 640 164 650 170 660Z" fill="url(#flame)"/>'
    b += '<rect x="980" y="650" width="60" height="30" rx="4" fill="#d8d8d8"/><path d="M1010 650C1016 640 1015 630 1010 622C1005 630 1004 640 1010 650Z" fill="url(#flame)"/>'
    b += end(W, H)
    return svg(W, H, b, 13)

# ---------- 6. Trauer (16:7) ----------
def trauer():
    W, H = 1600, 700
    b = '<rect width="1600" height="700" fill="#1f2622"/><rect width="1600" height="700" fill="url(#spot)" opacity=".5"/>'
    b += '<rect y="560" width="1600" height="140" fill="#161b18"/>'
    cx, cy, R = 800, 330, 220
    b += f'<ellipse cx="{cx}" cy="600" rx="300" ry="26" fill="#000" opacity=".55" filter="url(#soft)"/>'
    rnd = random.Random(21)
    for i in range(70):
        a = i*360/70 + rnd.uniform(-3, 3)
        r = R + rnd.uniform(-22, 22)
        x = cx + math.cos(math.radians(a))*r; y = cy + math.sin(math.radians(a))*r
        b += leaf(x, y, a + 90 + rnd.uniform(-50, 50), rnd.uniform(60, 85), rnd.uniform(16, 24), rnd.choice(["#3f5a48", "#557461", "#6f8f78", "#2f4639"]), "rgba(255,255,255,.18)")
    for i in range(34):
        a = i*360/34 + 5
        r = R + rnd.uniform(-10, 10)
        x = cx + math.cos(math.radians(a))*r; y = cy + math.sin(math.radians(a))*r
        b += round_leaf(x, y, 14, rnd.choice(["#a9c7b8", "#94b5a5"]))
    # white roses arc at bottom-right
    for i, a in enumerate(range(20, 110, 15)):
        x = cx + math.cos(math.radians(a))*R; y = cy + math.sin(math.radians(a))*R
        b += rose(x, y, 34 - abs(i-3)*2, "#d8d2c4", "#f4f0e6")
    for a in (35, 65, 95):
        x = cx + math.cos(math.radians(a))*(R+40); y = cy + math.sin(math.radians(a))*(R+40)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#f4f0e6"/><circle cx="{x+12:.0f}" cy="{y+6:.0f}" r="4" fill="#f4f0e6"/>'
    # ribbon
    b += '<path d="M700 520C720 560 700 610 660 660L700 668C730 620 750 570 742 525Z" fill="#ece6d8"/>'
    b += '<path d="M760 525C770 575 800 620 850 660L880 640C830 610 800 570 790 520Z" fill="#ddd5c4"/>'
    b += '<text x="1180" y="330" font-family="Georgia, serif" font-style="italic" font-size="34" fill="#e8e2d4" opacity=".85">In Liebe</text>'
    b += '<text x="1180" y="370" font-family="Georgia, serif" font-size="16" letter-spacing="5" fill="#e8e2d4" opacity=".6">UND DANKBARKEIT</text>'
    b += '<rect width="1600" height="700" fill="url(#vig)"/>'
    return svg(W, H, b, 17)

# ---------- 7. Feiern (16:7) ----------
def feiern():
    W, H = 1600, 700
    b = scene(W, H, 430)
    # string lights
    b += '<path d="M-20 60Q400 200 800 70T1620 80" stroke="#3a2a1c" stroke-width="3" fill="none"/>'
    for i in range(19):
        t = i/18
        x = -20 + 1640*t
        # approx curve y
        if t < .5:
            tt = t*2; y = (1-tt)**2*60 + 2*(1-tt)*tt*200 + tt*tt*70
        else:
            tt = (t-.5)*2; y = (1-tt)**2*70 + 2*(1-tt)*tt*(-60) + tt*tt*80
        b += f'<circle cx="{x:.0f}" cy="{y+14:.0f}" r="26" fill="url(#halo)"/><circle cx="{x:.0f}" cy="{y+12:.0f}" r="7" fill="#ffe9b0"/>'
    # tablecloth runner
    b += '<path d="M0 470H1600V530H0Z" fill="#efe6d6" opacity=".9"/><path d="M0 470H1600" stroke="#fff" stroke-width="2" opacity=".6"/>'
    # eucalyptus garland along runner
    b += euc_sprig(0, 470, 820, 470, 22, 16, 4)
    b += euc_sprig(1600, 475, 780, 468, 22, 16, 5)
    # vases with flowers + candles
    rnd = random.Random(8)
    cols = [("#e07a5f", "#f2a489"), ("#f2c14e", "#ffd97a"), ("#e7a4b4", "#f6cbd5"), ("#f4f0e6", "#ffffff")]
    for i, x in enumerate([220, 560, 1040, 1380]):
        b += f'<ellipse cx="{x}" cy="480" rx="60" ry="10" fill="#000" opacity=".35" filter="url(#soft2)"/>'
        b += f'<path d="M{x-30} 400Q{x-44} 450 {x-26} 478H{x+26}Q{x+44} 450 {x+30} 400Z" fill="#cfe3e6" opacity=".55"/>'
        for k in range(5):
            fx = x + rnd.uniform(-60, 60); fy = rnd.uniform(270, 340)
            b += f'<path d="M{x} 420L{fx:.0f} {fy:.0f}" stroke="#4d6b3f" stroke-width="3"/>'
        for k in range(5):
            fx = x + rnd.uniform(-60, 60); fy = rnd.uniform(270, 340)
            c1, c2 = cols[(i+k) % 4]
            for p in range(8):
                a = p*45
                b += f'<ellipse cx="{fx+math.cos(math.radians(a))*13:.1f}" cy="{fy+math.sin(math.radians(a))*13:.1f}" rx="12" ry="6" transform="rotate({a} {fx+math.cos(math.radians(a))*13:.1f} {fy+math.sin(math.radians(a))*13:.1f})" fill="{c2}"/>'
            b += f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="8" fill="#5a3418"/>'
    for x in (390, 800, 1210):
        b += f'<ellipse cx="{x}" cy="330" rx="70" ry="90" fill="url(#halo)"/>'
        b += f'<rect x="{x-14}" y="350" width="28" height="125" rx="4" fill="#f3e6cc"/><path d="M{x} 350C{x+12} 334 {x+10} 318 {x} 306C{x-10} 318 {x-12} 334 {x} 350Z" fill="url(#flame)"/>'
    # place cards (wood)
    for (x, name) in [(300, "Lena"), (700, "Opa Karl"), (1120, "Mia"), (1460, "Jonas")]:
        b += f'<g>' + wood_piece(f'M{x-70} 560H{x+70}L{x+80} 620H{x-80}Z') + f'<text x="{x}" y="600" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="24" fill="#4a230d">{name}</text></g>'
    b += end(W, H)
    return svg(W, H, b, 19)

# ---------- 8. Geschenke (16:7) ----------
def box(x, y, w, h, paper, band, lid=True):
    s = f'<ellipse cx="{x+w/2}" cy="{y+h+6}" rx="{w*.6}" ry="14" fill="#000" opacity=".5" filter="url(#soft2)"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{paper}"/>'
    s += f'<rect x="{x+w*.7}" y="{y}" width="{w*.3}" height="{h}" fill="#000" opacity=".15"/>'
    if lid:
        s += f'<rect x="{x-8}" y="{y-26}" width="{w+16}" height="34" rx="4" fill="{paper}"/><rect x="{x-8}" y="{y+2}" width="{w+16}" height="6" fill="#000" opacity=".15"/>'
    s += f'<rect x="{x+w/2-8}" y="{y-26}" width="16" height="{h+26}" fill="{band}"/>'
    s += f'<path d="M{x+w/2} {y-26}C{x+w/2-50} {y-80} {x+w/2-70} {y-30} {x+w/2} {y-26}Z" fill="none" stroke="{band}" stroke-width="9"/>'
    s += f'<path d="M{x+w/2} {y-26}C{x+w/2+50} {y-80} {x+w/2+70} {y-30} {x+w/2} {y-26}Z" fill="none" stroke="{band}" stroke-width="9"/>'
    return s

def geschenke():
    W, H = 1600, 700
    b = scene(W, H, 520)
    b += '<circle cx="800" cy="330" r="420" fill="url(#halo)" opacity=".5"/>'
    b += box(330, 300, 300, 230, "url(#kraft)", "#c8303f")
    b += box(660, 380, 200, 150, "#2f5b3f", "#e8d9b8")
    b += box(1080, 250, 240, 280, "#efe1c4", "#7a9b70")
    # twine pattern on kraft
    for k in range(6):
        b += f'<circle cx="{370+k*45}" cy="{350+ (k%2)*90}" r="6" fill="#fff" opacity=".35"/>'
    # small bouquet in between
    rnd = random.Random(6)
    for k in range(9):
        x = 960 + rnd.uniform(-60, 60); y = rnd.uniform(220, 330)
        b += f'<path d="M960 520L{x:.0f} {y:.0f}" stroke="#4d6b3f" stroke-width="4"/>'
    for (x, y, a) in [(900, 330, -40), (1020, 330, 40), (960, 300, 0)]:
        b += leaf(x, y, a, 80, 24, "url(#euc)")
    for k in range(7):
        x = 960 + rnd.uniform(-60, 60); y = rnd.uniform(220, 320)
        c = rnd.choice([("#a82838", "#c8303f"), ("#d9c3a0", "#f6efe2"), ("#d47f95", "#e7a4b4")])
        b += rose(x, y, rnd.uniform(22, 30), *c)
    b += '<path d="M915 430L960 520L1005 430Z" fill="url(#kraft)"/><path d="M930 470H990" stroke="#c8303f" stroke-width="7"/>'
    # wood tag on the kraft box
    b += '<path d="M480 300L560 370" stroke="#d1b48a" stroke-width="3"/>'
    b += '<g transform="rotate(-10 590 420)">' + wood_piece('M540 380H660V460H540L520 420Z') + '<text x="600" y="428" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="22" fill="#4a230d">Für dich</text></g>'
    # pinecones
    for (x, y) in [(220, 560), (1420, 570), (1480, 600)]:
        b += f'<ellipse cx="{x}" cy="{y}" rx="32" ry="46" fill="#5e3a1f"/>'
        for r in range(4):
            for c in range(3):
                b += f'<path d="M{x-24+c*16} {y-32+r*20}q8 10 16 0" stroke="#8a5a32" stroke-width="3" fill="none"/>'
    b += pine(0, 600, 300, 640, 9, 22)
    b += pine(1600, 640, 1320, 610, 10, 22)
    b += end(W, H)
    return svg(W, H, b, 23)


# ---------- Trauer-Bibliothek (4:3), eine Illustration je Stück ----------
GREENS = ["#3f5a48", "#557461", "#6f8f78", "#2f4639"]
WHITE, CREAM = ("#cfc8b8", "#f6f2e8"), ("#d3b98e", "#f0dfc0")
ROSE, RED, LILA = ("#b96a7f", "#e9afbd"), ("#5a0f1b", "#a3243a"), ("#6f5a94", "#a994cc")

def bloom(x, y, r, c, rnd):
    """Gefüllte Blüte aus versetzten Blütenblatt-Ringen."""
    line, fill = c
    s = f'<circle cx="{x:.1f}" cy="{y+r*.12:.1f}" r="{r*1.06:.1f}" fill="#000" opacity=".28"/>'
    rot = rnd.uniform(0, 72)
    for dist, size, n in [(.5, .56, 6), (.3, .46, 5), (.13, .32, 4)]:
        for k in range(n):
            a = math.radians(rot + k*360/n)
            px, py = x + math.cos(a)*r*dist, y + math.sin(a)*r*dist
            s += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r*size:.1f}" fill="{fill}" stroke="{line}" stroke-width="{r*.045:.1f}" stroke-opacity=".6"/>'
        rot += 31
    s += f'<path d="M{x-r*.16:.1f} {y:.1f}a{r*.16:.1f} {r*.16:.1f} 0 1 1 {r*.2:.1f} {r*.15:.1f}" fill="none" stroke="{line}" stroke-width="{r*.07:.1f}" stroke-linecap="round"/>'
    return s

def gyp(x, y, rnd, n=7, spread=22):
    """Schleierkraut"""
    s = ''
    for _ in range(n):
        s += f'<circle cx="{x+rnd.uniform(-spread, spread):.1f}" cy="{y+rnd.uniform(-spread, spread):.1f}" r="{rnd.uniform(2.4, 4.4):.1f}" fill="#f7f3ea"/>'
    return s

def calm_scene(w=1200, h=900, floor=700):
    return (f'<rect width="{w}" height="{h}" fill="#1f2622"/><rect width="{w}" height="{h}" fill="url(#spot)" opacity=".55"/>'
            f'<rect y="{floor}" width="{w}" height="{h-floor}" fill="#171c19"/><rect y="{floor}" width="{w}" height="2" fill="#5b6b60" opacity=".5"/>')

def mound(cx, cy, rx, ry, colors, seed, blooms=15, r=40, leaves=80, L=(80, 125)):
    """Gewölbtes Gesteck: Grün strahlt nach außen, Blüten sitzen dicht in der Mitte."""
    rnd = random.Random(seed); s = ''
    for i in range(leaves):
        a = math.radians(rnd.uniform(0, 360)); d = rnd.uniform(.3, .95)
        s += leaf(cx+math.cos(a)*rx*d, cy+math.sin(a)*ry*d, math.degrees(math.atan2(math.sin(a)*ry, math.cos(a)*rx))+90+rnd.uniform(-28, 28), rnd.uniform(*L), rnd.uniform(16, 25), rnd.choice(GREENS), "rgba(255,255,255,.18)")
    for i in range(26):
        a = math.radians(i*360/26 + rnd.uniform(-5, 5))
        s += round_leaf(cx+math.cos(a)*rx*1.05, cy+math.sin(a)*ry*1.1, rnd.uniform(12, 18), rnd.choice(["#a9c7b8", "#94b5a5"]))
        s += gyp(cx+math.cos(a)*rx*.95, cy+math.sin(a)*ry, rnd, 4)
    pts, tries = [], 0
    while len(pts) < blooms and tries < 6000:
        tries += 1
        a = rnd.uniform(0, 2*math.pi); d = math.sqrt(rnd.random())*.86
        x, y = cx+math.cos(a)*rx*d, cy+math.sin(a)*ry*d
        if all((x-q[0])**2 + (y-q[1])**2 > (r*1.3)**2 for q in pts): pts.append((x, y))
    for i, (x, y) in enumerate(sorted(pts, key=lambda q: q[1])):
        s += bloom(x, y, r*rnd.uniform(.82, 1.08), colors[i % len(colors)], rnd)
        if i % 3 == 0: s += gyp(x+r, y-r*.5, rnd, 4, 12)
    return s

def ring_flowers(cx, cy, rx, ry, colors, seed, arc=(0, 360), n=14, r=36, width=26, leaves=110, L=(60, 92)):
    rnd = random.Random(seed); s = ''; items = []
    for i in range(leaves):
        a = i*360/leaves + rnd.uniform(-3, 3); o = rnd.uniform(-width, width)
        x, y = cx+math.cos(math.radians(a))*(rx+o), cy+math.sin(math.radians(a))*(ry+o*ry/rx)
        items.append((y, leaf(x, y, a+90+rnd.uniform(-55, 55), rnd.uniform(*L), rnd.uniform(14, 22), rnd.choice(GREENS), "rgba(255,255,255,.18)")))
        if i % 4 == 0: items.append((y+1, round_leaf(x, y, 13, rnd.choice(["#a9c7b8", "#94b5a5"]))))
    s += ''.join(t for _, t in sorted(items, key=lambda q: q[0]))
    fl = []
    for i in range(n):
        a = math.radians(arc[0] + (arc[1]-arc[0])*i/(n if arc[1]-arc[0] == 360 else n-1)); o = rnd.uniform(-width*.4, width*.4)
        fl.append((cx+math.cos(a)*(rx+o), cy+math.sin(a)*(ry+o*ry/rx), i))
    for x, y, i in sorted(fl, key=lambda q: q[1]):
        s += gyp(x-r*.9, y-r*.6, rnd, 5, 14) + bloom(x, y, r*rnd.uniform(.85, 1.1), colors[i % len(colors)], rnd)
    return s

def ribbon(x, y, l=200, c1="#ece6d8", c2="#d2c9b6"):
    return (f'<path d="M{x} {y}C{x-20} {y+l*.4} {x-50} {y+l*.7} {x-95} {y+l}l52 10C{x-10} {y+l*.75} {x+24} {y+l*.4} {x+28} {y}Z" fill="{c1}"/>'
            f'<path d="M{x-4} {y}C{x+14} {y+l*.4} {x+50} {y+l*.7} {x+92} {y+l}l34-28C{x+76} {y+l*.6} {x+46} {y+l*.35} {x+36} {y}Z" fill="{c2}"/>'
            f'<path d="M{x+12} {y}C{x-60} {y-62} {x-104} {y-10} {x-82} {y+20}C{x-60} {y+40} {x-20} {y+18} {x+12} {y}Z" fill="{c1}"/>'
            f'<path d="M{x+12} {y}C{x+84} {y-62} {x+128} {y-10} {x+106} {y+20}C{x+84} {y+40} {x+44} {y+18} {x+12} {y}Z" fill="{c2}"/><ellipse cx="{x+12}" cy="{y+2}" rx="17" ry="14" fill="{c1}"/>')

def t_svg(body, seed): return svg(1200, 900, calm_scene() + body + end(1200, 900), seed)

def t_kranz():
    b = shadow(600, 790, 300, 26)
    b += ring_flowers(600, 420, 255, 255, [WHITE, CREAM, WHITE], 31, (15, 165), 9, 48, 34, 150, (70, 105))
    return t_svg(b + ribbon(588, 690, 160), 31)

def t_herz():
    rnd = random.Random(32); b = shadow(600, 800, 270, 24)
    def edge(t, k): return 600 + 16*math.sin(t)**3*k, 410 - (13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*k
    for i in range(100):
        t = i*2*math.pi/100; x, y = edge(t, 19.5)
        b += leaf(x, y, math.degrees(math.atan2(y-420, x-600))+90+rnd.uniform(-30, 30), rnd.uniform(55, 85), rnd.uniform(14, 21), rnd.choice(GREENS), "rgba(255,255,255,.18)")
    # Wabenraster, das in die Herzform passt
    keep = []
    for row in range(14):
        for col in range(14):
            x, y = 600 + (col-6.5+(row % 2)*.5)*52, 195 + row*44
            inside = False
            for q in range(120):
                (x1, y1), (x2, y2) = edge(q*math.pi/60, 17), edge((q+1)*math.pi/60, 17)
                if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: inside = not inside
            if inside: keep.append((x+rnd.uniform(-4, 4), y+rnd.uniform(-4, 4)))
    for i, (x, y) in enumerate(sorted(keep, key=lambda q: q[1])):
        b += bloom(x, y, 38*rnd.uniform(.92, 1.08), RED if i % 4 else ROSE, rnd)
        if i % 3 == 0: b += gyp(x+26, y+20, rnd, 4, 9)
    return t_svg(b, 32)

def candle(x, y, h, w=46):
    return (f'<ellipse cx="{x}" cy="{y-28}" rx="120" ry="130" fill="url(#halo)" opacity=".8"/><rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="6" fill="#efe5d0"/><rect x="{x-w/2}" y="{y}" width="{w*.25}" height="{h}" fill="#fff" opacity=".4"/>'
            f'<path d="M{x} {y}v-14" stroke="#2a1a10" stroke-width="3"/><path d="M{x} {y-60}C{x+16} {y-36} {x+13} {y-14} {x} {y-8}C{x-13} {y-14} {x-16} {y-36} {x} {y-60}Z" fill="url(#flame)"/>')

def t_gesteck():
    return t_svg(shadow(600, 740, 430, 34) + candle(600, 280, 330) + mound(600, 620, 340, 105, [CREAM, ROSE, WHITE], 33, 25, 46, 110), 33)

def t_sarg():
    b = shadow(600, 850, 520, 26)
    b += '<path d="M190 540L270 430H930L1010 540Z" fill="#c79a63"/><path d="M160 540H1040L1000 800H200Z" fill="#a97a48"/><path d="M160 540H1040L1036 566H164Z" fill="#d9b27c"/>'
    b += '<path d="M185 640H1015M194 700H1006" stroke="#8a6036" stroke-width="2" opacity=".6"/>'
    for x in (330, 600, 870): b += f'<path d="M{x-46} 660q46 42 92 0" stroke="#4b321c" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return t_svg(b + mound(600, 400, 345, 110, [WHITE, CREAM, WHITE, WHITE], 34, 27, 47, 130, (85, 135)), 34)

def t_urne():
    b = shadow(600, 770, 340, 30)
    back = ring_flowers(600, 670, 235, 74, [ROSE, WHITE], 35, (195, 345), 6, 38, 24, 80)
    urn = ('<path d="M490 330C430 400 440 590 510 700H690C760 590 770 400 710 330Z" fill="url(#birch)"/><path d="M490 330C430 400 440 590 510 700H556C500 580 498 410 540 330Z" fill="#fff" opacity=".12"/>'
           '<path d="M690 700C760 590 770 400 710 330H660C712 410 704 590 640 700Z" fill="#3d220f" opacity=".25"/><rect x="478" y="304" width="244" height="32" rx="12" fill="#8c5e33"/><path d="M505 304C520 262 680 262 695 304Z" fill="#b98a55"/><circle cx="600" cy="262" r="15" fill="#8c5e33"/>'
           + LEAF_LOGO(600, 480, 1.7, "#5a3418"))
    rnd = random.Random(36); front = ''
    for i in range(70):
        a = 5 + i*170/69; x, y = 600+math.cos(math.radians(a))*(240+rnd.uniform(-22, 22)), 670+math.sin(math.radians(a))*(76+rnd.uniform(-16, 16))
        front += leaf(x, y, a+90+rnd.uniform(-60, 60), rnd.uniform(55, 88), rnd.uniform(14, 21), rnd.choice(GREENS), "rgba(255,255,255,.18)")
    for i in range(9):
        a = math.radians(8 + i*164/8); x, y = 600+math.cos(a)*240, 670+math.sin(a)*76
        front += gyp(x-34, y-20, rnd, 5, 13) + bloom(x, y, 41*rnd.uniform(.9, 1.1), [ROSE, WHITE, CREAM][i % 3], rnd)
    return t_svg(b + back + urn + front, 35)

def t_strauss():
    b = shadow(600, 800, 210, 22)
    for i in range(13): b += f'<path d="M{600+(i-6)*17} 420Q600 600 {600-(i-6)*11} 800" stroke="{GREENS[i % 4]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return t_svg(b + mound(600, 350, 225, 175, [WHITE, LILA, WHITE, CREAM], 37, 24, 47, 95) + ribbon(588, 620, 150), 37)

def t_rose():
    rnd = random.Random(38); b = shadow(620, 772, 340, 18)
    b += '<g transform="translate(0 150) rotate(-9 600 480)"><path d="M330 480H985" stroke="#48664f" stroke-width="13" stroke-linecap="round"/>'
    for x, a, l in [(560, 40, 130), (640, 140, 135), (720, 35, 120), (800, 145, 105)]: b += leaf(x, 480, a, l, 38, "#557461", "rgba(255,255,255,.25)")
    b += leaf(405, 480, -62, 95, 15, "#6f8f78") + leaf(405, 480, -118, 95, 15, "#6f8f78")
    b += bloom(345, 480, 100, RED, rnd) + '</g>'
    return t_svg(b + ribbon(700, 612, 150), 38)

def t_grab():
    rnd = random.Random(39); b = shadow(560, 790, 330, 26)
    for i in range(24):
        a = math.radians(-172 + i*164/23); b += pine(520+math.cos(a)*120, 610+math.sin(a)*40, 520+math.cos(a)*330, 620+math.sin(a)*190, 40+i, 18)
    for i in range(34):
        x = 520 + rnd.uniform(-190, 190); h = rnd.uniform(110, 230)*(1-abs(x-520)/420)
        for k in range(13): b += f'<ellipse cx="{x+rnd.uniform(-7, 7):.1f}" cy="{600-h*k/13:.1f}" rx="6.5" ry="8" fill="{rnd.choice(["#b9839f", "#d3a3ba", "#8f5f7d", "#efe6ea"])}"/>'
    b += '<path d="M290 610H750Q735 775 640 785H400Q305 775 290 610Z" fill="#77756f"/><path d="M290 610H750L746 640H294Z" fill="#96938c"/><path d="M330 660Q345 750 410 770" stroke="#fff" stroke-width="10" opacity=".12" fill="none"/>'
    for x in (380, 520, 655):
        b += f'<ellipse cx="{x}" cy="596" rx="40" ry="46" fill="#5e3a1f"/>'
        for r in range(4):
            for c in range(3): b += f'<path d="M{x-30+c*20} {562+r*20}q10 13 20 0" stroke="#9a6b42" stroke-width="4" fill="none"/>'
    b += '<ellipse cx="920" cy="640" rx="190" ry="210" fill="url(#halo)" opacity=".7"/><path d="M860 560H980L970 785H870Z" fill="#8f1d2a"/><path d="M880 600H960L954 770H886Z" fill="#ff7a4a" opacity=".45"/><path d="M920 640C940 676 936 706 920 716C904 706 900 676 920 640Z" fill="url(#flame)"/><rect x="850" y="535" width="140" height="28" rx="6" fill="#b08a3e"/><path d="M866 535Q920 480 974 535Z" fill="#c9a24f"/>'
    return t_svg(b, 39)

os.makedirs(os.path.join(OUT, "trauer"), exist_ok=True)

files = {"holzkarte.svg": holzkarte, "holz-laser.svg": holzlaser, "topfpflanzen.svg": topfpflanzen,
         "geschenkkorb.svg": geschenkkorb, "deko.svg": deko, "trauer.svg": trauer, "feiern.svg": feiern, "geschenke.svg": geschenke,
         "trauer/kranz.svg": t_kranz, "trauer/herz.svg": t_herz, "trauer/gesteck.svg": t_gesteck, "trauer/sarg.svg": t_sarg,
         "trauer/urne.svg": t_urne, "trauer/strauss.svg": t_strauss, "trauer/rose.svg": t_rose, "trauer/grab.svg": t_grab}
for n, f in files.items():
    open(os.path.join(OUT, n), "w").write(f())
    print(n, os.path.getsize(os.path.join(OUT, n)))
