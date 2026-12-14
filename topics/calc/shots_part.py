# ---------------------------------------------------------------- calculator shots
DESKM = mat("desk_c", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_c", "#E7D9C2")
PEB = [mat("peb%d" % i, c, rough=0.6) for i, c in enumerate(["#9A9A9A", "#B5ADA0", "#8E8A82", "#C2B8A8"])]
CLAYC = mat("clay_c", "#C9895A", noise=("#B0744A", 6))
CLAYD = mat("clayd_c", "#7A4A2A")
WOODC = mat("wood_c", "#6B4A2E")
WOODL = mat("woodl_c", "#C9A36A", noise=("#B88F55", 5))
BEAD = mat("bead_c", "#B8322B", rough=0.3)
BEAD2 = mat("bead2_c", "#E2B33C", rough=0.3)
ROD = mat("rod_c", "#D0D4D8", metal=0.9, rough=0.3)
IVORY = mat("ivory_c", "#F2EBD8")
INKC = mat("ink_c", "#1E2126")
CURSOR = mat("cursor_c", "#BFE6FF", alpha=0.4, rough=0.1)
REDLINE = mat("redl_c", "#C8312B", emit=1.0)
BRASS = mat("brass_c", "#C9A040", rough=0.3, metal=0.9)
STEELC = mat("steel_c", "#7A7F87", rough=0.3, metal=0.9)
BLACKC = mat("black_c", "#1E2126", rough=0.3)
LCD = mat("lcd_c", "#9FB58A", rough=0.4)
LCDT = mat("lcdt_c", "#1E2A1E")
KEYM = mat("key_c", "#3A3C40", rough=0.4)
KEYO = mat("keyo_c", "#E3802B", rough=0.4)
SKINC = mat("skin_c", "#E0A982")
YEAR = mat("yr_cn", "#F2C14E", emit=1.2)
YEAR.shadow_method = "NONE"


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


def cam(dx=0.15, lens=28):
    camera((0.0, -2.6, 1.7), (0.0, 0.3, -0.05), lens=lens, moves=[(1.0, (dx, -2.3, 1.6), (dx * 0.5, 0.3, -0.03))])


def year(s):
    t = text3d(s, (0.0, 2.3, 1.25), size=0.32, m=YEAR)
    pop_in(t, 8, 8)


def shot_stones():
    m1, m2 = MARKS[1], MARKS[2]
    desk()
    rnd = random.Random(1)
    peb = []
    # pebbles pile up in rows of ten
    for i in range(60):
        r, c = divmod(i, 10)
        x = -1.0 + c * 0.13 + rnd.uniform(-0.02, 0.02)
        y = 0.75 - r * 0.13 + rnd.uniform(-0.02, 0.02)
        b = ball(0.05, (x, y, 0.04), PEB[i % 4], seg=8, squash=0.7)
        pop_in(b, 6 + i * 4, 3)
        peb.append(b)
    # tally marks on a clay tablet
    box((0.8, 0.5, 0.08), (0.95, 0.45, 0.04), CLAYC, bevel=0.02)
    for i in range(12):
        x = 0.68 + (i % 6) * 0.09 + (0.03 if i % 5 == 4 else 0)
        t = box((0.02, 0.18, 0.01), (x, 0.55 - (i // 6) * 0.22, 0.085), CLAYD, rot=(0, 0, 0.6 if i % 5 == 4 else 0))
        show_at(t, 20 + i * 14)
    # a hand bumps the table: pebbles scatter
    hand = box((0.35, 0.22, 0.12), (-1.8, 0.2, 0.08), SKINC, bevel=0.04)
    fb = m2 + 50
    key(hand, "location", fb - 12, (-1.8, 0.2, 0.08))
    key(hand, "location", fb, (-0.9, 0.3, 0.08))
    key(hand, "location", fb + 12, (-1.8, 0.1, 0.08))
    for b in peb:
        l = tuple(b.location)
        key(b, "location", fb, l)
        key(b, "location", fb + 14, (l[0] + rnd.uniform(0.0, 0.9), l[1] + rnd.uniform(-0.7, 0.2), 0.04))
    camera((0.0, -2.0, 1.5), (0.0, 0.45, -0.1), lens=32, moves=[(1.0, (0.1, -1.8, 1.4), (0.05, 0.45, -0.08))])


def shot_abacus():
    desk()
    W, H = 1.8, 1.0
    for x in (-W / 2, W / 2):
        box((0.08, 0.1, H), (x, 0.5, H / 2), WOODC)
    for z in (0.04, H - 0.04, 0.72):
        box((W, 0.1, 0.08), (0, 0.5, z), WOODC)
    rnd = random.Random(2)
    beads = []
    for k in range(7):
        x = -0.72 + k * 0.24
        cyl(0.012, H, (x, 0.5, H / 2), ROD, verts=6)
        col = []
        for j in range(5):
            b = ball(0.085, (x, 0.5, 0.12 + j * 0.115), BEAD if k % 2 else BEAD2, seg=12, squash=0.6)
            col.append(b)
        top = ball(0.085, (x, 0.5, 0.88), BEAD if k % 2 else BEAD2, seg=12, squash=0.6)
        beads.append((col, top))
    # beads flick up and down as someone calculates
    f = 10
    while f < N - 10:
        k = rnd.randrange(7)
        col, top = beads[k]
        n = rnd.randint(1, 4)
        for j in range(5 - n, 5):
            b = col[j]
            z0 = 0.12 + j * 0.115
            key(b, "location", f, (b.location.x, 0.5, z0))
            key(b, "location", f + 4, (b.location.x, 0.5, z0 + 0.12))
            key(b, "location", f + 30, (b.location.x, 0.5, z0 + 0.12))
            key(b, "location", f + 34, (b.location.x, 0.5, z0))
        f += 9
    camera((0.0, -2.6, 1.6), (0.0, 0.4, 0.3), lens=30, moves=[(1.0, (0.2, -2.3, 1.5), (0.0, 0.4, 0.32))])


def ticks(x0, x1, y, z, n, big_every=5, seed=0, length=0.08):
    for i in range(n + 1):
        x = x0 + (x1 - x0) * math.log10(1 + 9 * i / n)
        L = length * (1.6 if i % big_every == 0 else 1.0)
        box((0.008, L, 0.004), (x, y, z), INKC)


def shot_sliderule():
    desk()
    L = 2.6
    box((L, 0.18, 0.05), (0, 0.55, 0.025), IVORY)
    box((L, 0.18, 0.05), (0, 0.15, 0.025), IVORY)
    ticks(-1.2, 1.2, 0.6, 0.052, 40, seed=1)
    ticks(-1.2, 1.2, 0.1, 0.052, 40, seed=2)
    r = root_obj((0, 0, 0))
    mid = box((L, 0.2, 0.05), (0, 0.35, 0.025), IVORY)
    mid.parent = r
    for i in range(41):
        x = -1.2 + 2.4 * math.log10(1 + 9 * i / 40)
        t = box((0.008, 0.1 if i % 5 else 0.16, 0.004), (x, 0.35, 0.052), INKC)
        t.parent = r
    key(r, "location", 10, (0, 0, 0))
    key(r, "location", 70, (0.72, 0, 0))
    key(r, "location", 130, (0.72, 0, 0))
    key(r, "location", 180, (0.35, 0, 0))
    cur = box((0.12, 0.7, 0.07), (-0.5, 0.35, 0.05), CURSOR)
    line = box((0.006, 0.7, 0.002), (-0.5, 0.35, 0.088), REDLINE)
    for o in (cur, line):
        key(o, "location", 70, (-0.48, 0.35, o.location.z))
        key(o, "location", 110, (0.24, 0.35, o.location.z))
        key(o, "location", 180, (0.24, 0.35, o.location.z))
        key(o, "location", 210, (0.6, 0.35, o.location.z))
    # the answer lands between two marks: only roughly right
    q = text3d("?", (0.34, 0.85, 0.35), size=0.3, m=YEAR)
    pop_in(q, 115, 8)
    year("1620s")
    camera((0.0, -1.7, 1.9), (0.1, 0.4, -0.15), lens=30, moves=[(1.0, (0.2, -1.5, 1.8), (0.2, 0.4, -0.12))])


def root_obj(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def gear(loc, r, teeth, m, rot_axis=1):
    g = root_obj(loc)
    body = cyl(r, 0.06, (0, 0, 0), m, rot=(math.radians(90), 0, 0), verts=24)
    body.parent = g
    for k in range(teeth):
        a = k * math.tau / teeth
        t = box((0.05, 0.065, 0.07), (r * math.cos(a), 0, r * math.sin(a)), m, rot=(0, -a, 0))
        t.parent = g
    return g


def shot_gears():
    desk()
    # heavy brass machine
    box((1.9, 0.8, 0.35), (0, 0.6, 0.175), BRASS, bevel=0.03)
    box((1.9, 0.8, 0.04), (0, 0.6, 0.37), STEELC)
    for k in range(8):
        x = -0.75 + k * 0.2
        box((0.03, 0.4, 0.01), (x, 0.55, 0.395), BLACKC)
        knob = cyl(0.04, 0.05, (x, 0.45, 0.41), BLACKC, verts=10)
        key(knob, "location", 1, (x, 0.45, 0.41))
        key(knob, "location", 20 + k * 6, (x, 0.65 - (k % 3) * 0.08, 0.41))
    for k in range(8):
        cyl(0.05, 0.02, (-0.75 + k * 0.2, 0.9, 0.4), IVORY, verts=12)
    # crank on the side
    bpy.ops.object.empty_add(location=(1.0, 0.6, 0.25))
    cr = bpy.context.object
    arm = box((0.04, 0.04, 0.35), (0, 0, 0.17), STEELC)
    hdl = cyl(0.035, 0.15, (0, -0.08, 0.34), BLACKC, rot=(math.radians(90), 0, 0), verts=8)
    for o in (arm, hdl):
        o.parent = cr
    spin(cr, 0, 6, f0=60, f1=N)
    # exposed gears turning
    g1 = gear((-0.5, 0.18, 0.62), 0.22, 14, BRASS)
    g2 = gear((-0.06, 0.18, 0.62), 0.18, 11, STEELC)
    g3 = gear((0.4, 0.18, 0.62), 0.24, 15, BRASS)
    spin(g1, 1, 6, f0=60, f1=N)
    spin(g2, 1, -7.6, f0=60, f1=N)
    spin(g3, 1, 5.6, f0=60, f1=N)
    for x in (-0.5, -0.06, 0.4):
        box((0.04, 0.04, 0.3), (x, 0.22, 0.45), STEELC)
    year("1851")
    cam()


def digits(txt, x0, y, z, f_on, f_off):
    out = []
    for k, ch in enumerate(txt):
        t = text3d(ch, (x0 + k * 0.085, y, z), size=0.13, m=LCDT, rot=(math.radians(70), 0, 0), extrude=0.002)
        show_at(t, f_on)
        if f_off:
            hide_at(t, f_off)
        out.append(t)
    return out


def shot_pocket():
    m1 = MARKS[1]
    desk()
    rot = math.radians(20)
    body = box((0.7, 1.1, 0.08), (0, 0.2, 0.04), BLACKC, bevel=0.03)
    box((0.58, 0.24, 0.01), (0, 0.56, 0.085), LCD)
    keys = []
    for r in range(5):
        for c in range(4):
            km = KEYO if c == 3 else KEYM
            k = box((0.11, 0.1, 0.04), (-0.21 + c * 0.14, 0.33 - r * 0.13, 0.095), km, bevel=0.015)
            keys.append(k)
    rnd = random.Random(5)
    for i in range(12):
        k = keys[rnd.randrange(len(keys))]
        f = 10 + i * 12
        z = k.location.z
        key(k, "location", f, (k.location.x, k.location.y, z))
        key(k, "location", f + 3, (k.location.x, k.location.y, z - 0.025))
        key(k, "location", f + 6, (k.location.x, k.location.y, z))
    seq = ["12", "125", "3", "35", "4375", "4375"]
    f = 10
    for i, s in enumerate(seq):
        f_off = 10 + (i + 1) * 24 if i < len(seq) - 1 else None
        digits(s, 0.26 - len(s) * 0.085, 0.5, 0.09, f, f_off)
        f = f_off or f
    # it slides into a shirt pocket at the end
    camera((0.0, -1.8, 1.7), (0.0, 0.3, -0.3), lens=32, moves=[(1.0, (0.1, -1.6, 1.6), (0.0, 0.3, -0.28))])
