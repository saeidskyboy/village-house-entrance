"""Generate plan, 3D cutaway and front elevation SVGs for the entrance vestibule.

Coordinates in metres. Plan: x runs along the facade (0 = vestibule side of the
new partition, W = inner face of the end wall), y runs into the house (0 = inner
face of the facade wall). z is height above the finished interior floor.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent

W, D, H = 3.0, 2.6, 3.0          # vestibule inner size, ceiling height
FAC, WALL, PART = 0.20, 0.20, 0.10  # facade / end wall / partition thickness
PLINTH = 0.45                     # floor above outside ground (block plinth)
DOOR = (1.0, 2.0)                 # outer door opening (x)
INNER_DOOR = (1.6, 2.5)           # inner door on the partition (y)
WINDOW = (-3.2, -0.2)             # existing wide window opening in the main room (x)

C = dict(wall="#c9a35a", wallcut="#8c6a2e", floor="#efe6d4", dirty="#b9b2a6", mat="#6b5d4f",
         wood="#a8743f", wood2="#c48b52", white="#f4f1ea", glass="#bcd7e6", line="#333",
         text="#222", accent="#c0392b", ghost="#7a7a7a", green="#4e7d4a")


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="DejaVu Sans, Arial, sans-serif">\n<title>{title}</title>\n'
            f'<rect width="100%" height="100%" fill="white"/>\n{body}\n</svg>\n')


def text(x, y, s, size=13, anchor="middle", weight="normal", fill=None, rot=None):
    t = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{fill or C["text"]}"{t}>{s}</text>')


# ---------------------------------------------------------------- floor plan
def plan():
    S, ox, oy = 110, 470, 120          # px per metre, origin offset
    X = lambda x: ox + x * S
    Y = lambda y: oy + (D - y) * S     # outside (y<0) at the bottom of the drawing

    def rect(x0, y0, x1, y1, fill, stroke=C["line"], sw=1, extra=""):
        return (f'<rect x="{X(min(x0, x1)):.1f}" y="{Y(max(y0, y1)):.1f}" width="{abs(x1 - x0) * S:.1f}" '
                f'height="{abs(y1 - y0) * S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    b = []
    # main room hint (left of partition)
    b.append(rect(-3.6, 0, -PART, D + 0.6, "#f7f7f7", "none"))
    b.append(text(X(-1.9), Y(1.0), "Main room", 16, weight="bold", fill="#666"))
    b.append(text(X(-1.9), Y(0.78), "(stays warm / cool)", 12, fill="#666"))
    # vestibule floor: clean zone + dirty zone
    b.append(rect(0, 0, W, D, C["floor"]))
    b.append(rect(0.45, 0, 2.4, 1.15, C["dirty"], "none"))
    b.append(rect(DOOR[0], 0.05, DOOR[1], 0.85, C["mat"], C["line"]))
    b.append(text(X(1.5), Y(0.42), "recessed mat well", 11, fill="white"))
    b.append(f'<line x1="{X(0.45)}" y1="{Y(1.15)}" x2="{X(2.4)}" y2="{Y(1.15)}" stroke="{C["accent"]}" '
             f'stroke-width="2" stroke-dasharray="6 4"/>')
    b.append(text(X(1.42), Y(1.22), "shoes-off line", 11, "end", fill=C["accent"]))
    b.append(text(X(1.6), Y(1.22), "step up 2–3 cm", 11, "start", fill=C["accent"]))
    b.append(text(X(0.75), Y(1.85), "VESTIBULE /", 15, weight="bold"))
    b.append(text(X(0.75), Y(1.66), "MUDROOM", 15, weight="bold"))
    b.append(text(X(2.0), Y(1.8), f"≈ {W * D:.1f} m²", 13, weight="bold"))
    b.append(text(X(2.0), Y(1.62), f"{W:.1f} × {D:.1f} m", 12))

    # walls
    hatch = C["wallcut"]
    b.append(rect(W, -FAC, W + WALL, D + 0.6, hatch))                 # end wall
    b.append(text(X(W + WALL + 0.12), Y(1.3), "existing end wall", 11, rot=-90))
    b.append(rect(-PART, D, W, D + 0.2, "#9e9e9e"))                    # new back partition
    b.append(rect(-PART, 0, 0, INNER_DOOR[0], "#9e9e9e"))             # new side partition
    b.append(rect(-PART, INNER_DOOR[1], 0, D, "#9e9e9e"))
    # facade: corner column, pier2, door, pier1, window, wall beyond
    b.append(rect(2.7, -FAC, W + WALL, 0, "#666"))                     # column
    b.append(rect(DOOR[1], -FAC, 2.7, 0, hatch))                        # pier 2
    b.append(rect(-0.2, -FAC, DOOR[0], 0, hatch))                       # pier 1
    b.append(rect(WINDOW[0] - 0.4, -FAC, WINDOW[0], 0, hatch))
    b.append(rect(*[WINDOW[0], -FAC, WINDOW[1], 0], C["glass"]))      # window glazing
    b.append(f'<line x1="{X(WINDOW[0])}" y1="{Y(-FAC / 2)}" x2="{X(WINDOW[1])}" y2="{Y(-FAC / 2)}" stroke="{C["line"]}"/>')
    b.append(text(X(-1.7), Y(-0.45), "existing wide window (stays in main room)", 12))

    # outer door: inward, hinged on the end-wall side, leaf parks against the wardrobe side
    hx, r = DOOR[1], DOOR[1] - DOOR[0] - 0.05
    b.append(f'<line x1="{X(hx)}" y1="{Y(0)}" x2="{X(hx)}" y2="{Y(r)}" stroke="{C["line"]}" stroke-width="4"/>')
    b.append(f'<path d="M {X(hx)} {Y(r)} A {r * S} {r * S} 0 0 0 {X(hx - r)} {Y(0)}" fill="none" '
             f'stroke="{C["line"]}" stroke-dasharray="4 3"/>')
    b.append(text(X(0.7), Y(-0.8), "insulated outer door 100 cm", 12, "end", "bold"))
    # inner door on the side partition, opens into the main room (90° turn = air lock)
    iy0, iy1 = INNER_DOOR
    r2 = iy1 - iy0 - 0.05
    b.append(f'<line x1="{X(-PART)}" y1="{Y(iy1)}" x2="{X(-PART - r2)}" y2="{Y(iy1)}" stroke="{C["line"]}" stroke-width="4"/>')
    b.append(f'<path d="M {X(-PART - r2)} {Y(iy1)} A {r2 * S} {r2 * S} 0 0 1 {X(-PART)} {Y(iy0)}" fill="none" '
             f'stroke="{C["line"]}" stroke-dasharray="4 3"/>')
    b.append(text(X(-1.1), Y(2.25), "inner door 90 cm,", 12, "end", "bold"))
    b.append(text(X(-1.1), Y(2.08), "frosted glass + seals", 12, "end"))

    # furniture
    b.append(rect(2.4, 0.25, W, D, C["wood"]))                          # wardrobe
    for k in range(1, 3):
        yy = 0.25 + k * (D - 0.25) / 3
        b.append(f'<line x1="{X(2.4)}" y1="{Y(yy)}" x2="{X(W)}" y2="{Y(yy)}" stroke="{C["line"]}"/>')
    b.append(f'<line x1="{X(2.7)}" y1="{Y(0.3)}" x2="{X(2.7)}" y2="{Y(D - 0.05)}" stroke="#5a3b1c" stroke-dasharray="2 3"/>')
    b.append(text(X(2.7), Y(1.45), "WARDROBE 60 cm, sliding doors", 11, weight="bold", fill="white", rot=-90))
    b.append(rect(1.05, D - 0.35, 2.4, D, C["wood2"]))                 # tall shoe cabinet
    b.append(text(X(1.72), Y(D - 0.22), "tall shoe cabinet 35 cm", 10, weight="bold"))
    b.append(rect(0, 0.2, 0.45, 1.5, C["wood2"]))                      # bench
    for k in range(1, 4):
        yy = 0.2 + k * 1.3 / 4
        b.append(f'<line x1="{X(0)}" y1="{Y(yy)}" x2="{X(0.45)}" y2="{Y(yy)}" stroke="{C["line"]}"/>')
    b.append(text(X(0.24), Y(0.85), "BENCH + shoe drawers", 10, weight="bold", rot=-90))
    b.append(f'<line x1="{X(0.03)}" y1="{Y(0.25)}" x2="{X(0.03)}" y2="{Y(1.45)}" stroke="{C["accent"]}" stroke-width="3"/>')
    b.append(text(X(-0.25), Y(0.45), "hooks + mirror above bench →", 11, "end", fill=C["accent"]))

    # outside landing + steps
    b.append(rect(0.8, -FAC - 1.2, 2.2, -FAC, "#ddd"))
    b.append(text(X(1.5), Y(-0.95), "landing 1.4 × 1.2 m", 11))
    for i in range(3):
        y0 = -FAC - 1.2 - (i + 1) * 0.3
        b.append(rect(0.8, y0, 2.2, y0 + 0.3, "#eee"))
    b.append(text(X(2.35), Y(-1.75), "3 steps × 15 cm down", 11, "start"))
    b.append(text(X(2.35), Y(-1.9), "(plinth ≈ 45 cm)", 11, "start"))
    b.append(text(X(2.4), Y(-1.0), "boot scraper", 10, anchor="start"))
    b.append(f'<rect x="{X(2.25)}" y="{Y(-0.6)}" width="{0.25 * S}" height="{0.25 * S}" fill="#555"/>')
    # roof overhang
    b.append(f'<rect x="{X(-3.6)}" y="{Y(-FAC)}" width="{(W + WALL + 3.6) * S}" height="{1.0 * S}" fill="none" '
             f'stroke="{C["ghost"]}" stroke-dasharray="10 5"/>')
    b.append(text(X(-3.5), Y(-1.12), "existing roof overhang (approx.)", 10, anchor="start", fill=C["ghost"]))

    # dimensions
    def dim_h(x0, x1, y, label):
        return (f'<line x1="{X(x0)}" y1="{y}" x2="{X(x1)}" y2="{y}" stroke="{C["line"]}" marker-start="url(#a)" marker-end="url(#a)"/>'
                + text((X(x0) + X(x1)) / 2, y - 5, label, 11))
    top = Y(D + 0.2) - 18
    b.append(dim_h(0, W, top, f"{W * 100:.0f}"))
    b.append(f'<line x1="{X(W + 0.75)}" y1="{Y(0)}" x2="{X(W + 0.75)}" y2="{Y(D)}" stroke="{C["line"]}" marker-start="url(#a)" marker-end="url(#a)"/>')
    b.append(text(X(W + 0.85), Y(D / 2), f"{D * 100:.0f}", 11, rot=-90))

    # north/outside labels + title + airflow arrow
    b.append(text(X(1.5), Y(-2.45), "OUTSIDE (courtyard)", 14, weight="bold"))
    b.append(f'<path d="M {X(1.5)} {Y(-0.1)} L {X(1.5)} {Y(1.5)} Q {X(1.5)} {Y(2.05)} {X(0.6)} {Y(2.05)} L {X(-0.6)} {Y(2.05)}" '
             f'fill="none" stroke="{C["green"]}" stroke-width="3" opacity="0.6" marker-end="url(#g)"/>')
    b.append(text(X(0.55), Y(2.12), "walking path: no straight line in", 10, "start", fill=C["green"]))
    b.insert(0, '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto-start-reverse">'
                '<path d="M0,1 L4,4 L0,7" fill="none" stroke="#333"/></marker>'
                f'<marker id="g" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{C["green"]}"/></marker></defs>')
    b.append(text(20, 32, "Entrance vestibule (mudroom / air lock) — floor plan, approx. 1:50", 18, "start", "bold"))
    b.append(text(20, 54, "All sizes in cm, estimated from the photo — measure on site before building.", 12, "start", fill="#666"))
    return svg(1000, 760, "\n".join(b), "Entrance vestibule plan")


# ------------------------------------------------------ oblique "dollhouse" cutaway
def cutaway():
    S, ox, oy = 150, 330, 700
    kx, ky = -0.42, 0.40             # depth (y) recedes up-left: we look in from the front-left
    P = lambda x, y, z: (ox + (x + kx * y) * S, oy - (z + ky * y) * S)

    def poly(pts, fill, stroke=C["line"], op=1, sw=1, dash=None):
        d = " ".join(f"{a:.1f},{b:.1f}" for a, b in (P(*p) for p in pts))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" fill-opacity="{op}"{da}/>'

    def box(x0, x1, y0, y1, z0, z1, fill, op=1):
        return [poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], shade(fill, 1.08), op=op),  # top
                poly([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], shade(fill, 0.8), op=op),   # -x side
                poly([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], fill, op=op)]               # front

    def line(a, b2, col=C["line"], sw=1, dash=None):
        (x1, y1), (x2, y2) = P(*a), P(*b2)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"{da}/>'

    def callout(p, tx, ty, s, anchor="start"):
        x, y = P(*p)
        lx = tx if tx > x else tx + len(s) * 8 + 8   # left labels: the leader stops at the end of the text
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{C["accent"]}"/>'
                f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{lx}" y2="{ty}" stroke="{C["accent"]}" stroke-width="1.2"/>'
                + text(tx + 4, ty + 4, s, 13, anchor, "bold"))

    b = []
    g = -PLINTH
    b.append(poly([(-1.4, -2.6, g), (W + 1.6, -2.6, g), (W + 1.6, D + 0.4, g), (-1.4, D + 0.4, g)], "#e8dcc0", "none"))
    # back partition + end wall, full height
    b += box(-PART, W, D, D + 0.2, 0, H, "#e9e4d8")
    b.append(poly([(W, 0, 0), (W, D, 0), (W, D, H), (W, 0, H)], "#e2dccd"))
    b += box(W, W + WALL, -FAC, D + 0.2, H - 0.001, H, C["wallcut"])
    # floor: clean zone, dirty zone, mat well, shoes-off line
    b.append(poly([(0, 0, 0), (W, 0, 0), (W, D, 0), (0, D, 0)], C["floor"]))
    b.append(poly([(0.45, 0, 0), (2.4, 0, 0), (2.4, 1.15, 0), (0.45, 1.15, 0)], C["dirty"], "none"))
    b.append(poly([(DOOR[0], 0.05, 0), (DOOR[1], 0.05, 0), (DOOR[1], 0.85, 0), (DOOR[0], 0.85, 0)], C["mat"]))
    b.append(line((0.45, 1.15, 0), (2.4, 1.15, 0), C["accent"], 2.5, "7 4"))
    # tall shoe cabinet on the back partition (tilt-out drawers, 2 columns)
    b += box(1.05, 2.4, D - 0.35, D, 0, 2.4, C["white"])
    for k in range(1, 6):
        b.append(line((1.05, D - 0.35, k * 0.4), (2.4, D - 0.35, k * 0.4), "#999"))
    b.append(line((1.72, D - 0.35, 0.03), (1.72, D - 0.35, 2.37), "#999"))
    # wardrobe on the end wall: 3 sliding panels + top box
    b += box(2.4, W, 0.25, D, 0, 2.4, C["wood"])
    for k in range(1, 3):
        yy = 0.25 + k * (D - 0.25) / 3
        b.append(line((2.4, yy, 0.04), (2.4, yy, 2.36), "#4a2f15", 1.5))
    b += box(2.4, W, 0.25, D, 2.4, 2.95, C["wood2"])
    # bench with drawers + cushion along the partition
    b += box(0, 0.45, 0.2, 1.5, 0, 0.42, C["wood2"])
    for k in range(1, 4):
        xx = 0.2 + k * 1.3 / 4
        b.append(line((0.45, 0.2, 0.42 * k / 4), (0.45, 0.2, 0.42 * k / 4), "#6b4a26"))
    b.append(line((0.05, 0.2, 0.21), (0.4, 0.2, 0.21), "#6b4a26"))
    b += box(0, 0.45, 0.2, 1.5, 0.42, 0.49, "#6d8fb3")
    # a pair of shoes on the mat and in front of the bench
    for sx, sy in ((1.3, 0.35), (1.42, 0.35), (0.6, 0.55), (0.72, 0.55)):
        b += box(sx, sx + 0.09, sy, sy + 0.27, 0, 0.08, "#3d3d3d")
    # ghost side partition with inner glass door, hooks rail and mirror
    gh = C["ghost"]
    b.append(poly([(0, 0, 0), (0, D, 0), (0, D, H), (0, 0, H)], "#d8d8d8", gh, op=0.25, dash="6 4"))
    b.append(poly([(0, INNER_DOOR[0], 0), (0, INNER_DOOR[1], 0), (0, INNER_DOOR[1], 2.1), (0, INNER_DOOR[0], 2.1)],
                  C["glass"], "#5b7d8f", op=0.75, sw=2))
    b.append(poly([(0.01, 0.45, 1.0), (0.01, 1.25, 1.0), (0.01, 1.25, 1.6), (0.01, 0.45, 1.6)], "#e6f2f7", gh, op=0.9))
    b.append(line((0.02, 0.25, 1.75), (0.02, 1.45, 1.75), "#5a3b1c", 5))
    for k in range(6):
        yy = 0.32 + k * 0.22
        b.append(line((0.02, yy, 1.75), (0.14, yy, 1.68), "#5a3b1c", 3))
    # LED ceiling light (ceiling itself left off)
    lx, ly = P(1.5, 1.3, H)
    b.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="10" fill="#ffe08a" stroke="#c9a400"/>')
    b.append(line((1.5, 1.3, H), (1.5, 1.3, H - 0.25), "#c9a400", 2))
    # outer door leaf open 90 degrees inward, hinged at the end-wall side jamb
    b += box(DOOR[1] - 0.05, DOOR[1], 0, 0.9, 0, 2.15, "#7b4a22", op=0.8)
    # facade: full height shown only as a dashed outline; low stubs + block plinth
    b.append(poly([(-0.2, 0, 0), (W + WALL, 0, 0), (W + WALL, 0, H), (-0.2, 0, H)], "none", gh, dash="8 5"))
    b.append(poly([(DOOR[0], 0, 0), (DOOR[1], 0, 0), (DOOR[1], 0, 2.15), (DOOR[0], 0, 2.15)], "none", gh, dash="3 3"))
    b += box(-0.2, DOOR[0], -FAC, 0, 0, 0.2, C["wall"])
    b += box(DOOR[1], 2.7, -FAC, 0, 0, 0.2, C["wall"])
    b += box(2.7, W + WALL, -FAC, 0, 0, 0.2, "#9a9a9a")
    b += box(-0.2, W + WALL, -FAC, 0, g, 0, "#a8a8a8")
    # outside: landing, three steps, boot scraper
    b += box(0.8, 2.2, -FAC - 1.2, -FAC, g, -0.02, "#d2d2d2")
    for i, top in enumerate((g + 0.30, g + 0.15)):
        y1 = -FAC - 1.2 - i * 0.3
        b += box(0.8, 2.2, y1 - 0.3, y1, g, top, "#e4e4e4")
    b += box(2.35, 2.6, -1.0, -0.8, -0.02, 0.06, "#555")

    R = 960
    b.append(callout((W, 1.6, 2.2), R - 135, 230, "Wardrobe 60 cm", "start"))
    b.append(text(R - 131, 248, "coats, jackets, chador", 11, "start"))
    b.append(callout((2.0, D - 0.35, 1.9), R - 135, 170, "Tall shoe cabinet", "start"))
    b.append(callout((1.5, 1.3, H), R - 135, 120, "LED ceiling light", "start"))
    b.append(callout((0.25, 0.85, 0.47), 40, 560, "Bench + shoe drawers", "start"))
    b.append(callout((0.05, 0.9, 1.75), 40, 330, "Hooks + mirror", "start"))
    b.append(callout((0, 2.05, 1.3), 40, 250, "Inner glass door → main room", "start"))
    b.append(callout((1.5, 0.5, 0), R - 135, 640, "Mat well (dirty zone)", "start"))
    b.append(callout((2.2, 1.15, 0), R - 135, 600, "Shoes-off line", "start"))
    b.append(callout((1.5, -1.0, -0.02), R - 135, 760, "Landing + 3 steps", "start"))
    b.append(text(20, 32, "Entrance vestibule — 3D cutaway, seen from the front-left", 18, "start", "bold"))
    b.append(text(20, 54, "Front wall and inner partition drawn as dashed ghosts so you can see inside. "
                          "Two doors never open together = air lock.", 12, "start", fill="#666"))
    return svg(1000, 880, "\n".join(b), "Entrance vestibule 3D cutaway")


# --------------------------------------------------------------- front view
def front():
    S, ox, gy = 95, 450, 480
    X = lambda x: ox + x * S
    Z = lambda z: gy - (z + PLINTH) * S

    def r(x0, x1, z0, z1, fill, stroke=C["line"], extra=""):
        return (f'<rect x="{X(x0):.1f}" y="{Z(z1):.1f}" width="{(x1 - x0) * S:.1f}" height="{(z1 - z0) * S:.1f}" '
                f'fill="{fill}" stroke="{stroke}" {extra}/>')

    b = [f'<rect x="0" y="{gy}" width="1000" height="140" fill="#e8dcc0"/>']
    b.append(r(-4.0, W + WALL, -PLINTH, 0, "#a8a8a8"))                           # plinth
    b.append(r(-4.0, W + WALL, 0, H, C["wall"]))                                  # brick wall
    for k in range(1, 15):                                                         # brick courses
        z = k * H / 15
        b.append(f'<line x1="{X(-4.0)}" y1="{Z(z)}" x2="{X(W + WALL)}" y2="{Z(z)}" stroke="#b08a45" stroke-width="0.7"/>')
    b.append(r(2.7, W + WALL, -PLINTH, H, "#9a9a9a"))                            # corner column
    b.append(r(-4.4, -4.0, -PLINTH, H, "#9a9a9a"))                               # middle column
    b.append(r(-4.6, W + WALL + 0.1, H, H + 0.35, "#b5b5b5"))                    # roof slab / overhang edge
    b.append(r(WINDOW[0], WINDOW[1], 0.6, 2.5, C["glass"]))                       # big window
    for xx in (WINDOW[0] + 1.0, WINDOW[0] + 2.0):
        b.append(f'<line x1="{X(xx)}" y1="{Z(0.6)}" x2="{X(xx)}" y2="{Z(2.5)}" stroke="{C["line"]}"/>')
    b.append(r(DOOR[0], DOOR[1], 0, 2.15, "#7b4a22"))                             # outer door
    b.append(r(DOOR[0] + 0.15, DOOR[1] - 0.15, 1.45, 1.95, C["glass"]))           # small vision panel
    b.append(f'<circle cx="{X(DOOR[0] + 0.12)}" cy="{Z(1.05)}" r="4" fill="#d4af37"/>')
    b.append(r(DOOR[0], DOOR[1], 2.25, 2.55, C["glass"]))                         # transom light
    b.append(f'<circle cx="{X(2.35)}" cy="{Z(2.3)}" r="7" fill="#ffe08a" stroke="#c9a400"/>')
    b.append(r(0.8, 2.2, -0.15, -0.02, "#d6d6d6"))                                # landing
    b.append(r(0.65, 2.35, -0.30, -0.15, "#e3e3e3"))
    b.append(r(0.5, 2.5, -PLINTH, -0.30, "#ececec"))
    b.append(f'<line x1="{X(-0.2)}" y1="{Z(0)}" x2="{X(-0.2)}" y2="{Z(H)}" stroke="#555" stroke-dasharray="5 4"/>')
    b.append(text(X(-0.2), Z(H) - 50, "new inner partition behind this pier", 11, fill="#555"))
    b.append(text(X(1.5), Z(2.55) - 8, "transom", 10))
    b.append(text(X(1.5), gy + 30, "landing + 3 steps", 12, weight="bold"))
    b.append(text(X(-1.7), gy + 30, "existing wide window → main room", 12, weight="bold"))
    b.append(text(X(1.5), gy + 50, "insulated door 100 × 215 cm", 12))
    b.append(text(X(2.6), Z(2.3) + 4, "wall light", 10, "start"))
    b.append(text(20, 32, "Front view (from the courtyard) — the vestibule hides behind the existing piers", 18, "start", "bold"))
    b.append(text(20, 54, "Façade change is minimal: door, small transom window, light, landing and steps.", 12, "start", fill="#666"))
    return svg(1000, 600, "\n".join(b), "Entrance front view")


def shade(hexcol, f):
    h = hexcol.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return "#" + "".join(f"{max(0, min(255, int(int(h[i:i + 2], 16) * f))):02x}" for i in (0, 2, 4))


if __name__ == "__main__":
    for name, fn in (("plan", plan), ("cutaway", cutaway), ("front", front)):
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", name + ".svg")
