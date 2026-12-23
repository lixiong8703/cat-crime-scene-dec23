"""Scene: a proud cat presents its crime scene, wordlessly.

The room treats the mess as a crime scene (striped barrier tape across
the foreground, blank evidence cones) while the cat sits chin-high on
its clean rug, one paw raised in a presenter gesture toward the
overturned flowerpot and spilled coffee, a flower from the pot tucked
behind its ear. No text anywhere.
"""
import math

from canvas import C

INK = C("#2b2118")
WALL = C("#f6e7c8")
WALLD = C("#ecd9ae")
TEAL = C("#2e7f7a")
TEALD = C("#22635f")
FLOOR = C("#b57e4e")
FLOORD = C("#9a683c")
RUG = C("#3d8b84")
RUGD = C("#2f6f6a")
CREAM = C("#fff4e0")
ORANGE = C("#f29b38")
ORANGED = C("#d97c1e")
STRIPE = C("#c96a12")
PINK = C("#ff8fab")
PINKD = C("#e75480")
TERRA = C("#c65d33")
TERRAD = C("#a34a26")
SOIL = C("#5a3a22")
SOILD = C("#422a16")
LEAF = C("#3f9e4d")
LEAFD = C("#2e7d3a")
COFFEE = C("#7c4a20")
COFFEEL = C("#a06a33")
WHITE = C("#ffffff")
YELLOW = C("#ffd23f")
CONE = C("#f26722")


def leaf(cv, x, y, length, angle, col=LEAF):
    """Pointed-oval leaf from (x, y) pointing along angle (radians)."""
    dx, dy = math.cos(angle), math.sin(angle)
    px_, py_ = -dy, dx
    tip = (x + dx * length, y + dy * length)
    mid = (x + dx * length * 0.5, y + dy * length * 0.5)
    w = length * 0.30
    pts = [(x, y),
           (mid[0] + px_ * w, mid[1] + py_ * w),
           tip,
           (mid[0] - px_ * w, mid[1] - py_ * w)]
    cv.poly(pts, col)
    cv.line(x, y, tip[0], tip[1], 4, LEAFD)


def cone(cv, x, y, s=1.0):
    """Blank evidence cone (no numbers, no lettering)."""
    cv.ellipse(x, y + 4 * s, 34 * s, 9 * s, INK, alpha=60)
    cv.opoly([(x - 30 * s, y), (x + 30 * s, y), (x + 26 * s, y - 12 * s),
              (x - 26 * s, y - 12 * s)], CONE, INK, ow=6)
    cv.opoly([(x - 24 * s, y - 10 * s), (x + 24 * s, y - 10 * s),
              (x + 7 * s, y - 72 * s), (x - 7 * s, y - 72 * s)], CONE, INK, ow=6)
    cv.poly([(x - 16 * s, y - 34 * s), (x + 16 * s, y - 34 * s),
             (x + 12 * s, y - 50 * s), (x - 12 * s, y - 50 * s)], WHITE)


def room(cv):
    cv.rect(0, 0, 1024, 648, WALL)
    cv.rect(0, 648, 1024, 376, FLOOR)
    cv.rect(0, 628, 1024, 22, TEALD)                    # skirting line
    for i, y in enumerate((712, 782, 858, 942)):        # floorboards
        cv.line(0, y, 1024, y, 5, FLOORD, alpha=160)
    for x in (140, 430, 720, 950):
        cv.line(x, 648, x - 90, 1024, 4, FLOORD, alpha=110)
    # crooked picture frame, knocked askew (blank canvas, no text)
    cx, cy, a = 800, 215, math.radians(9)
    def rot(x, y):
        return (cx + x * math.cos(a) - y * math.sin(a),
                cy + x * math.sin(a) + y * math.cos(a))
    cv.opoly([rot(-150, -105), rot(150, -105), rot(150, 105), rot(-150, 105)],
             TEAL, INK, ow=8)
    cv.poly([rot(-128, -84), rot(128, -84), rot(128, 84), rot(-128, 84)], CREAM)
    cv.disc(*rot(55, -38), 30, YELLOW)                  # little sun in picture
    cv.poly([rot(-128, 84), rot(-40, 6), rot(30, 84)], LEAF)
    cv.poly([rot(-10, 84), rot(70, 22), rot(128, 84)], LEAFD)
    # rug: the cat's clean island
    cv.ellipse(420, 848, 352, 102, INK, alpha=70)
    cv.oellipse(420, 838, 348, 100, RUG, INK, ow=5)
    cv.ellipse(420, 838, 292, 78, RUGD)
    cv.ellipse(420, 838, 238, 58, RUG)


def mess(cv):
    # soil spill spreading from the pot mouth toward the cat
    cv.ellipse(640, 766, 148, 40, SOIL)
    cv.ellipse(588, 780, 90, 28, SOILD)
    for (x, y, r) in ((560, 772, 15), (620, 758, 12), (700, 800, 14),
                      (520, 800, 10), (665, 772, 9), (745, 782, 11),
                      (600, 812, 8), (480, 822, 7)):
        cv.disc(x, y, r, SOILD)
        cv.disc(x - r * 0.3, y - r * 0.3, r * 0.45, SOIL)
    for (x, y, r) in ((468, 838, 9), (512, 826, 11), (552, 842, 8)):
        cv.disc(x, y, r, SOILD)
    leaf(cv, 492, 858, 52, 3.6)
    # sprawled plant: stems flopping out of the pot, leaves everywhere
    for (ex, ey, lx, ly, ang) in ((562, 652, 512, 620, 2.9), (584, 706, 528, 724, 3.4),
                                  (600, 632, 556, 586, 2.4), (628, 748, 588, 792, 3.9),
                                  (646, 656, 616, 606, 2.0)):
        cv.bezier((700, 705), ((700 + ex) / 2, ey - 26), (ex, ey), 9, LEAFD, taper=0.5)
        leaf(cv, ex, ey, 78, ang)
        leaf(cv, lx, ly, 58, ang + 0.7, LEAFD)
    # overturned flowerpot on its side, mouth facing the cat
    cv.ellipse(800, 788, 150, 30, INK, alpha=60)
    cv.opoly([(706, 612), (884, 642), (884, 758), (706, 788)], TERRA, INK, ow=7)
    cv.poly([(706, 612), (884, 642), (884, 676), (706, 650)], TERRAD, alpha=120)
    cv.oellipse(706, 700, 40, 90, TERRAD, INK, ow=6)    # rim
    cv.ellipse(706, 700, 27, 74, SOILD)                 # dark mouth + soil
    cv.ellipse(700, 730, 20, 38, SOIL)
    # broken shard
    cv.opoly([(838, 806), (902, 788), (918, 824), (862, 838)], TERRA, INK, ow=6)
    # spilled coffee cup on its side, puddle spreading
    cv.ellipse(762, 894, 184, 38, COFFEE)
    cv.ellipse(720, 887, 118, 26, COFFEEL)
    cv.ellipse(832, 902, 68, 15, COFFEEL, alpha=170)
    for (x, y, r) in ((565, 900, 12), (930, 884, 10), (880, 922, 8)):
        cv.disc(x, y, r, COFFEE)
    cv.opoly([(604, 818), (712, 800), (724, 892), (620, 908)], WHITE, INK, ow=7)
    cv.poly([(618, 848), (716, 832), (720, 860), (622, 876)], TEAL)   # cup band
    cv.arc(720, 846, 32, 28, -1.2, 1.2, 11, INK)        # handle
    cv.arc(720, 846, 32, 28, -1.2, 1.2, 6, WHITE)
    cv.ellipse(724, 846, 13, 40, COFFEE)                # coffee at the lip
    cone(cv, 938, 862, 1.0)


def cat(cv):
    # tail curling around the front of the rug island
    cv.bezier((238, 786), (128, 812), (148, 902), 46, INK, taper=0.8)
    cv.bezier((238, 786), (128, 812), (148, 902), 36, ORANGE, taper=0.8)
    for (x, y) in ((176, 822), (152, 862)):
        cv.line(x - 15, y, x + 15, y - 6, 13, STRIPE)
    cv.disc(148, 902, 19, CREAM)
    # haunches + upright proud body
    cv.ellipse(392, 862, 215, 40, INK, alpha=70)
    cv.oellipse(392, 728, 192, 168, ORANGE, INK, ow=6)
    cv.oellipse(392, 606, 152, 196, ORANGE, INK, ow=6)
    cv.oellipse(238, 852, 52, 28, ORANGE, INK, ow=5)    # hind paw
    cv.ellipse(392, 668, 98, 148, CREAM)                # chest / belly
    for s in (-1, 1):                                   # flank stripes
        for i, y in enumerate((640, 700, 760)):
            cv.arc(392 + s * 150, y, 34, 20, -0.6 if s > 0 else 2.5,
                   0.6 if s > 0 else 3.7, 11, STRIPE)
    # planted front leg (left) with soil-dusted paw
    cv.bezier((330, 692), (306, 770), (314, 840), 56, INK, taper=0.82)
    cv.bezier((330, 692), (306, 770), (314, 840), 46, ORANGE, taper=0.82)
    cv.oellipse(318, 852, 44, 26, CREAM, INK, ow=5)
    for dx in (-16, 16):
        cv.line(318 + dx, 842, 318 + dx, 858, 5, INK)
    cv.disc(292, 862, 6, SOIL)
    # raised presenter paw toward the mess ("ta-da")
    cv.bezier((492, 626), (584, 626), (652, 584), 62, INK, taper=0.85)
    cv.bezier((492, 626), (584, 626), (652, 584), 50, ORANGE, taper=0.85)
    cv.oellipse(674, 578, 48, 44, CREAM, INK, ow=6)     # paw presented palm-up
    cv.ellipse(674, 590, 20, 15, PINK)
    for dx in (-27, 0, 27):
        cv.ellipse(674 + dx, 556, 11, 13, PINK)
    # ears
    cv.opoly([(262, 300), (252, 168), (368, 238)], ORANGE, INK, ow=7)
    cv.opoly([(522, 300), (532, 168), (416, 238)], ORANGE, INK, ow=7)
    cv.poly([(282, 278), (276, 200), (340, 240)], PINK)
    cv.poly([(502, 278), (508, 200), (444, 240)], PINK)
    # head, chin lifted
    cv.oellipse(392, 372, 172, 148, ORANGE, INK, ow=6)
    cv.ellipse(392, 452, 104, 72, CREAM)                # muzzle / chin
    for dx in (-44, 0, 44):                             # forehead stripes
        cv.line(392 + dx, 238, 392 + dx, 282, 13, STRIPE)
    for s in (-1, 1):                                   # cheek stripes
        cv.line(392 + s * 138, 400, 392 + s * 104, 412, 11, STRIPE)
        cv.line(392 + s * 132, 440, 392 + s * 100, 446, 11, STRIPE)
    # flower from the pot tucked behind the right ear
    fx, fy = 540, 232
    for k in range(6):
        a = k * math.pi / 3 + 0.4
        cv.oellipse(fx + 30 * math.cos(a), fy + 30 * math.sin(a), 24, 24,
                    PINK, INK, ow=4)
    cv.oellipse(fx, fy, 19, 19, YELLOW, INK, ow=4)
    leaf(cv, fx + 18, fy + 34, 44, 1.1)
    # innocent side-eye: pupils slid away from the mess, brows raised
    for ex in (322, 462):
        cv.oellipse(ex, 372, 42, 48, WHITE, INK, ow=5)
        cv.disc(ex - 17, 366, 18, INK)                  # pupils slid away
        cv.disc(ex - 23, 359, 6, WHITE)
        cv.ellipse(ex, 324, 46, 21, ORANGE)             # proud half-lids
        cv.arc(ex, 350, 44, 20, math.pi * 1.08, math.pi * 1.92, 8, INK)
        cv.arc(ex, 306, 40, 18, math.pi * 1.18, math.pi * 1.82, 9, INK)
    # nose + tiny smug smile, soil smudge on cheek
    cv.opoly([(374, 424), (410, 424), (392, 444)], PINKD, INK, ow=5)
    cv.arc(374, 450, 20, 13, 0.15, math.pi * 0.7, 7, INK)
    cv.arc(412, 444, 22, 15, math.pi * 0.2, math.pi * 0.8, 7, INK)  # smirk
    for (x, y, r) in ((268, 452, 9), (288, 468, 6), (252, 472, 5)):
        cv.disc(x, y, r, SOIL, alpha=200)
    cv.ellipse(292, 430, 30, 17, PINK, alpha=110)       # blush
    cv.ellipse(492, 430, 30, 17, PINK, alpha=110)
    for s in (-1, 1):                                   # whiskers
        for dy in (-12, 6, 24):
            cv.line(392 + s * 78, 438 + dy, 392 + s * 196, 428 + dy * 2,
                    5, INK, alpha=170)


def tape(cv):
    """Wordless striped barrier tape across the foreground."""
    y0l, y0r, h = 938, 884, 54
    cv.poly([(0, y0l), (1024, y0r), (1024, y0r + h), (0, y0l + h)], YELLOW)
    slope = (y0r - y0l) / 1024.0
    for x in range(-80, 1100, 92):                      # black diagonal stripes
        pts = [(x, y0l + slope * x), (x + 44, y0l + slope * (x + 44)),
               (x + 44 - 30, y0l + slope * (x + 44) + h),
               (x - 30, y0l + slope * x + h)]
        # clip stripe to tape band by drawing only inside via row spans:
        cv.poly(pts, INK)
    # redraw tape edges over stripe spill, then ink borders
    cv.line(0, y0l, 1024, y0r, 7, INK)
    cv.line(0, y0l + h, 1024, y0r + h, 7, INK)


def draw(cv):
    room(cv)
    mess(cv)
    cat(cv)
    cone(cv, 96, 904, 0.95)
    tape(cv)
