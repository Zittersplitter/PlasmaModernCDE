#!/usr/bin/env python3
"""Generator fuer Aurorae-Fensterdekorationen im modernisierten CDE-Stil.

Erzeugt pro Palette ein Theme-Verzeichnis unter ./build/<Name>/
Aufruf: python3 gen.py
"""
import os
import shutil

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")

# Name, Anzeigename, aktiv Rahmen, inaktiv Rahmen, aktiv Text, inaktiv Text, Close-Hover
PALETTES = [
    ("CDE-Modern-Classic", "CDE Modern Classic", "#8f4f6e", "#a9aebd", "#ffffff", "#2b2f3b", "#b03a2e"),
    ("CDE-Modern-Slate",   "CDE Modern Slate",   "#2f5f8f", "#bcc2cb", "#ffffff", "#27303a", "#b03a2e"),
    ("CDE-Modern-Desert",  "CDE Modern Desert",  "#8a6a49", "#cbc2b2", "#ffffff", "#3a3226", "#b03a2e"),
    ("CDE-Modern-Charcoal","CDE Modern Charcoal","#4d5866", "#33383f", "#f2f2f2", "#9aa0a8", "#b03a2e"),
]

# Geometrie (px)
B = 4          # Rahmenbreite links/rechts/unten und Titel-Rand oben
TH = 18        # Titelhoehe (= Buttonhoehe)
TB = 2         # Abstand Titel -> Fensterinhalt
TOP = B + TH + TB  # 30

# Bevel-Overlays (farbunabhaengig)
HI = 'fill="#ffffff" fill-opacity="0.38"'
SH = 'fill="#000000" fill-opacity="0.28"'
OUTL = 'fill="#000000" fill-opacity="0.55"'
WELL = 'fill="#000000" fill-opacity="0.10"'


def r(x, y, w, h, attr):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {attr}/>'


def frame_parts(c):
    """Liefert dict elementname -> (w, h, svg-inhalt) fuer eine Rahmenfarbe."""
    F = f'fill="{c}"'
    p = {}
    # top: 1 x TOP, wird horizontal gestreckt
    p["top"] = (1, TOP, "".join([
        r(0, 0, 1, TOP, F),
        r(0, 0, 1, 1, OUTL),
        r(0, 1, 1, 1, HI),
        r(0, B - 1, 1, 1, SH),          # obere Kante der Titelmulde
        r(0, B, 1, TH, WELL),           # Titelmulde
        r(0, B + TH, 1, 1, HI),         # untere Kante der Mulde
        r(0, TOP - 1, 1, 1, SH),        # eingelassene Kante zum Inhalt
    ]))
    p["topleft"] = (B, TOP, "".join([
        r(0, 0, B, TOP, F),
        r(0, 0, B, 1, OUTL), r(0, 0, 1, TOP, OUTL),
        r(1, 1, B - 1, 1, HI), r(1, 1, 1, TOP - 1, HI),
        r(B - 1, B - 1, 1, TH + 1, SH), r(B - 1, B - 1, 1, 1, SH),
        r(1, B - 1, B - 2, 0, SH),
        r(B - 1, TOP - 1, 1, 1, SH),
    ]))
    p["topright"] = (B, TOP, "".join([
        r(0, 0, B, TOP, F),
        r(0, 0, B, 1, OUTL), r(B - 1, 0, 1, TOP, OUTL),
        r(0, 1, B - 2, 1, HI),
        r(B - 2, 1, 1, TOP - 1, SH),
        r(0, B - 1, 1, 1, SH),
        r(0, B, 1, TH + 1, HI),
        r(0, TOP - 1, 1, 1, HI),
    ]))
    p["left"] = (B, 1, "".join([
        r(0, 0, B, 1, F), r(0, 0, 1, 1, OUTL), r(1, 0, 1, 1, HI), r(B - 1, 0, 1, 1, SH),
    ]))
    p["right"] = (B, 1, "".join([
        r(0, 0, B, 1, F), r(0, 0, 1, 1, HI), r(B - 2, 0, 1, 1, SH), r(B - 1, 0, 1, 1, OUTL),
    ]))
    p["bottom"] = (1, B, "".join([
        r(0, 0, 1, B, F), r(0, 0, 1, 1, HI), r(0, B - 2, 1, 1, SH), r(0, B - 1, 1, 1, OUTL),
    ]))
    p["bottomleft"] = (B, B, "".join([
        r(0, 0, B, B, F),
        r(0, 0, 1, B, OUTL), r(1, 0, 1, B - 1, HI),
        r(B - 1, 0, 1, 1, SH),
        r(1, B - 2, B - 1, 1, SH), r(0, B - 1, B, 1, OUTL),
    ]))
    p["bottomright"] = (B, B, "".join([
        r(0, 0, B, B, F),
        r(0, 0, 1, 1, HI),
        r(B - 2, 0, 1, B - 1, SH), r(B - 1, 0, 1, B, OUTL),
        r(0, B - 2, B - 2, 1, SH), r(0, B - 1, B, 1, OUTL),
    ]))
    p["center"] = (1, 1, r(0, 0, 1, 1, F))
    return p


ORDER = ["topleft", "top", "topright", "left", "center", "right",
         "bottomleft", "bottom", "bottomright"]


def decoration_svg(active, inactive):
    out, y = [], 0
    for prefix, color in (("decoration", active), ("decoration-inactive", inactive)):
        parts = frame_parts(color)
        x = 0
        for name in ORDER:
            w, h, body = parts[name]
            out.append(f'<g id="{prefix}-{name}" transform="translate({x},{y})">{body}</g>')
            x += w + 4
        y += TOP + 4
    # Kanten strecken statt kacheln
    out.append(f'<rect id="hint-stretch-borders" x="0" y="{y}" width="1" height="1" fill="none"/>')
    return svg(200, y + 2, "".join(out))


def svg(w, h, body):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges">{body}</svg>\n')


# ---------- Buttons ----------
S = TH  # 22x22


def raised_box(x, y, w, h, fill, sunken=False):
    a, b = (SH, HI) if sunken else (HI, SH)
    return "".join([
        r(x, y, w, h, f'fill="{fill}"'),
        r(x, y, w, 1, a), r(x, y, 1, h, a),
        r(x, y + h - 1, w, 1, b), r(x + w - 1, y, 1, h, b),
    ])


def glyph(kind, dx, dy, fill, sunken):
    """Glyphen im CDE-Sinn: kleine erhabene Bloecke."""
    g = []
    if kind == "minimize":        # kleines Quadrat
        g.append(raised_box(8 + dx, 8 + dy, 6, 6, fill, sunken))
    elif kind == "maximize":      # grosses Quadrat
        g.append(raised_box(5 + dx, 5 + dy, 12, 12, fill, sunken))
    elif kind == "restore":       # mittleres Quadrat, eingelassen
        g.append(raised_box(7 + dx, 7 + dy, 8, 8, fill, not sunken))
    elif kind == "shade":         # Balken oben
        g.append(raised_box(5 + dx, 6 + dy, 12, 4, fill, sunken))
    elif kind == "alldesktops":   # vier Punkte
        for gx, gy in ((6, 6), (12, 6), (6, 12), (12, 12)):
            g.append(raised_box(gx + dx, gy + dy, 4, 4, fill, sunken))
    elif kind == "keepabove":
        g.append(raised_box(5 + dx, 5 + dy, 12, 3, fill, sunken))
        g.append(raised_box(8 + dx, 10 + dy, 6, 6, fill, sunken))
    elif kind == "keepbelow":
        g.append(raised_box(8 + dx, 6 + dy, 6, 6, fill, sunken))
        g.append(raised_box(5 + dx, 14 + dy, 12, 3, fill, sunken))
    elif kind == "help":
        g.append(raised_box(9 + dx, 5 + dy, 4, 8, fill, sunken))
        g.append(raised_box(9 + dx, 14 + dy, 4, 3, fill, sunken))
    elif kind == "close":         # gepraegtes x
        def x_path(ox, oy, col, op):
            return (f'<path d="M{6.5+ox} {6.5+oy} L{15.5+ox} {15.5+oy} M{15.5+ox} {6.5+oy} '
                    f'L{6.5+ox} {15.5+oy}" stroke="{col}" stroke-opacity="{op}" '
                    f'stroke-width="2" fill="none" shape-rendering="geometricPrecision"/>')
        hi, sh = ("#000000", "#ffffff") if sunken else ("#ffffff", "#000000")
        g.append(x_path(dx + 1, dy + 1, hi, 0.35))
        g.append(x_path(dx, dy, sh, 0.55))
    return "".join(g)


def mix(hexc, other, t):
    a = [int(hexc[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(other[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def button_svg(kind, active, inactive, close_hover):
    states = []
    for suffix, c in (("", active), ("-inactive", inactive)):
        hov = close_hover if kind == "close" else mix(c, "#ffffff", 0.14)
        states += [
            ("active" if not suffix else "inactive", c, False, 1.0),
            ("hover" + suffix, hov, False, 1.0),
            ("pressed" + suffix, mix(c, "#000000", 0.10), True, 1.0),
            ("deactivated" + suffix, c, False, 0.35),
        ]
    out = []
    for i, (sid, fill, sunken, op) in enumerate(states):
        x = i * (S + 4)
        d = 1 if sunken else 0
        body = raised_box(0, 0, S, S, fill, sunken)
        body += f'<g opacity="{op}">{glyph(kind, d, d, fill, sunken)}</g>'
        out.append(f'<g id="{sid}-center" transform="translate({x},0)">{body}</g>')
    return svg(len(states) * (S + 4), S, "".join(out))


BUTTONS = ["close", "minimize", "maximize", "restore", "shade",
           "alldesktops", "keepabove", "keepbelow", "help"]


def rc(name, at, it):
    return f"""[General]
ActiveTextColor={at}
InactiveTextColor={it}
TitleAlignment=Center
TitleVerticalAlignment=Center
Animation=120
UseTextShadow=false
Shadow=false

[Layout]
BorderLeft={B}
BorderRight={B}
BorderBottom={B}
TitleEdgeTop={B}
TitleEdgeBottom={TB}
TitleEdgeLeft={B}
TitleEdgeRight={B}
TitleBorderLeft=6
TitleBorderRight=6
TitleHeight={TH}
ButtonWidth={S}
ButtonHeight={S}
ButtonSpacing=0
ButtonMarginTop=0
ExplicitButtonSpacer=6
PaddingTop=0
PaddingBottom=0
PaddingLeft=0
PaddingRight=0
TitleEdgeTopMaximized=0
TitleEdgeBottomMaximized=0
TitleEdgeLeftMaximized=0
TitleEdgeRightMaximized=0
TitleBorderLeftMaximized=6
TitleBorderRightMaximized=6
"""


def metadata(dirname, display):
    return f"""[Desktop Entry]
Name={display}
Comment=Moderne Interpretation des CDE-Fensterrahmens
X-KDE-PluginInfo-Author=Marcel
X-KDE-PluginInfo-Name={dirname}
X-KDE-PluginInfo-Version=1.0
X-KDE-PluginInfo-Category=
X-KDE-PluginInfo-Depends=
X-KDE-PluginInfo-License=GPL-3.0-or-later
X-KDE-PluginInfo-EnabledByDefault=true
"""


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    for dirname, display, ac, ic, at, it, ch in PALETTES:
        d = os.path.join(OUT, dirname)
        os.makedirs(d)
        w = lambda f, s: open(os.path.join(d, f), "w").write(s)
        w("metadata.desktop", metadata(dirname, display))
        w(dirname + "rc", rc(dirname, at, it))
        w("decoration.svg", decoration_svg(ac, ic))
        for b in BUTTONS:
            w(b + ".svg", button_svg(b, ac, ic, ch))
        print("ok", dirname)


if __name__ == "__main__":
    main()
