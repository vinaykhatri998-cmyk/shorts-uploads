# ---------------------------------------------------------------- keyboard shots
DESKM = mat("desk_k", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_k", "#E7D9C2")
PAPER = mat("paper_k", "#F4EEDF")
INK = mat("ink_k", "#1E2A4A")
INKR = mat("inkr_k", "#C8312B", emit=0.6)
FEATHER = mat("feather_k", "#F2F2EE")
TYPEG = mat("typeg_k", "#2F4A3A", rough=0.35)
KEYW = mat("keyw_k", "#F2EBD8", rough=0.4)
RIM = mat("rim_k", "#C9CED4", rough=0.3, metal=0.9)
BLACK = mat("black_k", "#1E2126", rough=0.4)
BEIGE = mat("beige_k", "#D8CDB4", rough=0.5)
BEIGED = mat("beiged_k", "#B9AE95", rough=0.5)
CRT = mat("crt_k", "#0E1A12", emit=0.4)
GREEN = mat("green_k", "#5CFF7A", emit=2.0)
GREEN.shadow_method = "NONE"
SCR = mat("scr_k", "#1C2433", emit=0.6)
KEYP = mat("keyp_k", "#C9D3E0", emit=0.4)
BUBB = mat("bubb_k", "#3B82F6", emit=1.0)
SKINK = mat("skin_k", "#E0A982")
GRASS = mat("grass_k", "#7DB35A", noise=("#6C9E4C", 5))
LEAF = mat("leaf_k", "#4E8C3A")
TRUNK = mat("trunk_k", "#6B4A2E")
YEAR = mat("yr_k", "#F2C14E", emit=1.2)
YEAR.shadow_method = "NONE"


def empty(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def hide_at(o, f):
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=f)


def desk():
    box((12, 6, 1), (0, 0, -0.5), DESKM)
    box((30, 0.3, 20), (0, 2.6, 10), WALLM)


def year(s, loc=(0.0, 2.3, 1.45), size=0.32):
    t = text3d(s, loc, size=size, m=YEAR)
    pop_in(t, 8, 8)


def shot_pen():
    m1, m2 = MARKS[1], MARKS[2]
    desk()
    box((1.3, 1.6, 0.01), (0, 0.45, 0.005), PAPER)
    rnd = random.Random(1)
    # wavy handwritten lines appear slowly, word by word
    pen = empty((-0.5, 1.05, 0.02))
    kid = []
    q = cyl(0.012, 0.9, (0, 0, 0.42), FEATHER, rot=(math.radians(-25), 0, 0), verts=8)
    q.parent = pen
    vane = box((0.08, 0.01, 0.45), (0, 0.12, 0.62), FEATHER, rot=(math.radians(-25), 0, 0))
    vane.parent = pen
    f = 10
    x0, y = -0.5, 1.05
    words = []
    for line in range(7):
        x = x0
        while x < 0.45:
            w = rnd.uniform(0.08, 0.2)
            seg = box((w, 0.012, 0.004), (x + w / 2, y + rnd.uniform(-0.012, 0.012), 0.012), INK, rot=(0, 0, rnd.uniform(-0.08, 0.08)))
            show_at(seg, f)
            key(pen, "location", f - 6, (x, y, 0.02))
            key(pen, "location", f, (x + w, y, 0.02))
            words.append(seg)
            x += w + 0.05
            f += 9
        y -= 0.13
        if f > N - 20:
            break
    # ink smudges on the third beat
    for k in range(5):
        b = ball(0.06, (rnd.uniform(-0.5, 0.4), rnd.uniform(0.4, 1.0), 0.008), INK, seg=10, squash=0.08)
        pop_in(b, m2 + 10 + k * 8, 8, final=(rnd.uniform(1, 2), rnd.uniform(0.6, 1.2), 1))
    qm = text3d("?", (0.4, 1.25, 0.5), size=0.35, m=YEAR)
    pop_in(qm, m2 + 60, 8)
    camera((0.0, -1.6, 1.8), (0.0, 0.55, -0.2), lens=30, moves=[(1.0, (0.15, -1.4, 1.7), (0.05, 0.55, -0.15))])


def shot_typewriter():
    desk()
    # body
    box((1.6, 0.9, 0.3), (0, 0.4, 0.15), TYPEG, bevel=0.05)
    prism_back = box((1.6, 0.4, 0.3), (0, 0.75, 0.35), TYPEG, bevel=0.05)
    keys = []
    for r in range(4):
        for c in range(10 - (r % 2)):
            x = -0.62 + c * 0.135 + (0.067 if r % 2 else 0)
            y = 0.0 + r * 0.11
            z = 0.32 + r * 0.04
            kk = cyl(0.045, 0.05, (x, y, z), KEYW, verts=14)
            torus(0.047, 0.008, (x, y, z + 0.025), RIM)
            keys.append(kk)
    # roller and paper
    cyl(0.09, 1.7, (0, 0.85, 0.6), BLACK, rot=(0, math.radians(90), 0), verts=18)
    page = empty((0, 0.88, 0.6))
    pg = box((1.0, 0.01, 1.0), (0, 0, 0.5), PAPER)
    pg.parent = page
    rnd = random.Random(2)
    ftypo = int(N * 0.5)
    f = 8
    lines = ["DEAR SIR,", "THANK YOU FOR", "YOUR LETTER OF", "THE 4TH. WE ARE"]
    letters = []
    for li, txt in enumerate(lines):
        t = text3d(txt, (-0.0, 0.87, 1.35 - li * 0.11), size=0.075, m=INK if li < 3 else INKR, extrude=0.002)
        show_at(t, f)
        letters.append(t)
        for k in range(6):
            kk = keys[rnd.randrange(len(keys))]
            z = kk.location.z
            key(kk, "location", f + k * 3, (kk.location.x, kk.location.y, z))
            key(kk, "location", f + k * 3 + 1, (kk.location.x, kk.location.y, z - 0.03))
            key(kk, "location", f + k * 3 + 3, (kk.location.x, kk.location.y, z))
        f += 30
    # the typo: red X, the page is ripped out and crumpled
    x1 = box((0.5, 0.012, 0.03), (0.0, 0.86, 1.02), INKR, rot=(0, math.radians(20), 0))
    x2 = box((0.5, 0.012, 0.03), (0.0, 0.86, 1.02), INKR, rot=(0, math.radians(-20), 0))
    for o in (x1, x2):
        show_at(o, ftypo)
    fr = ftypo + 45
    key(page, "location", fr, (0, 0.88, 0.6))
    key(page, "location", fr + 10, (0, 0.88, 1.8))
    for o in letters + [x1, x2]:
        hide_at(o, fr)
    hide_at(pg, fr + 10)
    rnd2 = random.Random(9)
    for k in range(3):
        cb = ball(0.11, (-0.35 + k * 0.35, -0.45 + rnd2.uniform(-0.05, 0.05), 0.1), PAPER, seg=7)
        cb.rotation_euler = (rnd2.uniform(0, 3), rnd2.uniform(0, 3), 0)
        pop_in(cb, fr + 12 + k * 30, 8)
    year("1870s", (0.0, 2.3, 1.75))
    camera((0.4, -2.2, 1.6), (0.0, 0.5, 0.15), lens=30, moves=[(1.0, (0.6, -2.0, 1.55), (0.1, 0.5, 0.2))])


def shot_computer():
    desk()
    # beige monitor and computer box
    box((1.1, 0.9, 0.85), (0, 1.1, 0.75), BEIGE, bevel=0.06)
    box((0.85, 0.02, 0.62), (0, 0.64, 0.78), CRT, bevel=0.03)
    box((1.6, 0.9, 0.3), (0, 1.1, 0.15), BEIGED, bevel=0.03)
    box((1.4, 0.45, 0.06), (0, -0.25, 0.03), BEIGE, bevel=0.02)
    keys = []
    for r in range(4):
        for c in range(14):
            k = box((0.075, 0.075, 0.03), (-0.6 + c * 0.093, -0.4 + r * 0.095, 0.075), BEIGED, bevel=0.008)
            keys.append(k)
    # coiled cable ties the keyboard to the desk
    pts = [(0.0, 0.0, 0.03)]
    for i in range(12):
        pts.append((0.06 * math.sin(i * 1.4), 0.05 + i * 0.07, 0.03 + 0.03 * math.cos(i * 1.4)))
    pts.append((0.0, 0.7, 0.2))
    curve_tube(pts, 0.015, BLACK)
    # green text types onto the screen, a wrong word is erased and retyped
    rnd = random.Random(3)
    def txt(t, li, f0, f1):
        o = text3d(t, (-0.38, 0.625, 0.98 - li * 0.12), size=0.07, m=GREEN, extrude=0.001)
        o.data.align_x = "LEFT"
        show_at(o, f0)
        if f1 < N:
            hide_at(o, f1)

    def press(f):
        kk = keys[rnd.randrange(len(keys))]
        z = kk.location.z
        key(kk, "location", f, (kk.location.x, kk.location.y, z - 0.02))
        key(kk, "location", f + 2, (kk.location.x, kk.location.y, z))

    f = 6
    for li, line in enumerate(["> DEAR MOM,", "> I AM WELL"]):
        for ci in range(1, len(line) + 1):
            txt(line[:ci], li, f, f + 3 if ci < len(line) else N + 1)
            press(f)
            f += 3
    # a typo appears, is erased letter by letter, and fixed
    seq = []
    bad, good = "> SEE YOU SOOM", "> SEE YOU SOON!"
    for ci in range(3, len(bad) + 1):
        seq.append(bad[:ci])
    for ci in range(len(bad) - 1, 9, -1):
        seq.append(bad[:ci])
    for ci in range(11, len(good) + 1):
        seq.append(good[:ci])
    f += 10
    for k, t in enumerate(seq):
        last = k == len(seq) - 1
        txt(t, 2, f, f + 3 if not last else N + 1)
        press(f)
        f += 3 if t != bad else 25
    # "MAT" erased back and retyped as "THE MAT"
    camera((0.3, -2.0, 1.5), (0.0, 0.5, 0.25), lens=30, moves=[(1.0, (0.45, -1.8, 1.45), (0.05, 0.5, 0.3))])


def shot_phone():
    m1 = MARKS[1]
    ground(m=GRASS)
    rnd = random.Random(4)
    for i in range(12):
        x, y = rnd.uniform(-8, 8), rnd.uniform(5, 20)
        cyl(0.15, 1.4, (x, y, 0.7), TRUNK, verts=8)
        ball(rnd.uniform(0.9, 1.4), (x, y, 1.9), LEAF, seg=10)
    P = empty((0, 0, 1.2))
    P.rotation_euler = (math.radians(70), 0, 0)
    ph = box((0.42, 0.86, 0.04), (0, 0, 0), BLACK, bevel=0.04)
    ph.parent = P
    sc = box((0.38, 0.8, 0.005), (0, 0, 0.022), SCR)
    sc.parent = P
    keyz = []
    for r in range(3):
        for c in range(10 - r):
            k = box((0.03, 0.045, 0.004), (-0.16 + c * 0.035 + r * 0.017, -0.18 - r * 0.055, 0.026), KEYP)
            k.parent = P
            keyz.append(k)
    rnd2 = random.Random(6)
    for i in range(4):
        w = rnd2.uniform(0.14, 0.26)
        side = 1 if i % 2 else -1
        b = box((w, 0.07, 0.004), (side * (0.18 - w / 2 - 0.01), 0.3 - i * 0.1, 0.026), BUBB if side > 0 else KEYP)
        b.parent = P
        pop_in(b, 25 + i * 35, 6)
    for f in range(10, N, 6):
        k = keyz[rnd2.randrange(len(keyz))]
        b0 = tuple(k["s0"]) if "s0" in k else tuple(k.scale)
        k["s0"] = b0
        key(k, "scale", f, b0)
        key(k, "scale", f + 2, (b0[0] * 1.6, b0[1] * 1.6, b0[2]))
        key(k, "scale", f + 4, b0)
    hand = box((0.5, 0.25, 0.14), (0, -0.25, -0.07), SKINK, bevel=0.06)
    hand.parent = P
    key(P, "location", 1, (0, 0, 1.2))
    key(P, "location", N, (0.3, 0.6, 1.25))
    key(P, "rotation_euler", 1, (math.radians(70), 0, math.radians(-8)))
    key(P, "rotation_euler", N, (math.radians(65), 0, math.radians(6)))
    year("2007", (0.0, 3.0, 2.3), size=0.35)
    camera((0.7, -3.0, 2.0), (0.05, 0.3, 0.75), lens=42, moves=[(1.0, (0.5, -2.6, 2.0), (0.15, 0.7, 0.75))])
