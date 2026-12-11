# ---------------------------------------------------------------- book shots
DESKM = mat("desk_b", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_b", "#E7D9C2")
CLAY = mat("clay_b", "#C9895A", noise=("#B0744A", 6))
CLAYD = mat("clayd_b", "#7A4A2A")
PAPY = mat("papy_b", "#E8D39A", noise=("#D4BC80", 10))
ROD = mat("rod_b", "#6B4A2E")
INKB = mat("ink_b", "#1B2440", rough=0.3)
PAGE = mat("page_b", "#F6F0DE")
COVER = mat("cover_b", "#7A2E22", rough=0.5)
COVER2 = mat("cover2_b", "#2E5A7A", rough=0.5)
COVER3 = mat("cover3_b", "#3F6E3A", rough=0.5)
GOLDB = mat("gold_b", "#D4A845", rough=0.3, metal=0.9)
WOODB = mat("wood_b", "#9B6B3D", noise=("#7E5530", 6))
METALB = mat("metal_b", "#7A7F87", rough=0.3, metal=0.9)
FLAME = mat("flame_b", "#FFB347", emit=6.0)
WAX = mat("wax_b", "#F4EFE2")
DARKB = mat("dark_b", "#1E2126", rough=0.3)
SCREEN = mat("screen_b", "#E9E6DA", emit=0.6)
TEXTL = mat("text_b", "#3A3A3A")
YEAR = mat("yr_bn", "#F2C14E", emit=1.2)
for _m in (YEAR, FLAME):
    _m.shadow_method = "NONE"
COVERS = [COVER, COVER2, COVER3, mat("cover4_b", "#B8862E", rough=0.5), mat("cover5_b", "#5A3A7A", rough=0.5)]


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


def cam(lens=28, end_dx=0.15):
    camera((0.0, -2.6, 1.7), (0.0, 0.3, -0.05), lens=lens, moves=[(1.0, (end_dx, -2.3, 1.6), (end_dx * 0.5, 0.3, -0.03))])


def text_lines(x0, x1, y0, rows, dy, z, m, f0=None, every=2, seed=0, rot=0.0):
    rnd = random.Random(seed)
    objs = []
    f = f0
    for r in range(rows):
        x = x0
        while x < x1:
            w = rnd.uniform(0.05, 0.14)
            o = box((w, 0.025, 0.004), (x + w / 2, y0 - r * dy, z), m)
            objs.append(o)
            if f0 is not None:
                show_at(o, f)
                f += every
            x += w + 0.035
    return objs


def shot_tablet():
    m1, m2 = MARKS[1], MARKS[2]
    desk()
    # a growing pile of heavy tablets on the left
    for k in range(6):
        t = box((0.9, 0.6, 0.14), (-1.15, 0.7, 0.07 + k * 0.15), CLAY, bevel=0.03, rot=(0, 0, math.radians(random.Random(k).uniform(-8, 8))))
        pop_in(t, 6 + k * 14, 6)
    # the tablet being written on
    tab = box((1.1, 0.75, 0.14), (0.1, 0.2, 0.07), CLAY, bevel=0.03)
    stylus = cyl(0.025, 0.9, (0, 0, 0.45), WOODB, verts=6, r2=0.008)
    bpy.ops.object.empty_add(location=(-0.35, 0.42, 0.15))
    st = bpy.context.object
    stylus.parent = st
    stylus.location = (0, 0, 0.45)
    st.rotation_euler = (math.radians(20), math.radians(-25), 0)
    rnd = random.Random(3)
    f = 20
    for r in range(5):
        for c in range(8):
            x, y = -0.35 + c * 0.1, 0.42 - r * 0.11
            key(st, "location", f, (x, y, 0.25))
            key(st, "location", f + 3, (x, y, 0.15))
            w = box((0.06, 0.02, 0.01), (x, y, 0.142), CLAYD, rot=(0, 0, rnd.uniform(-0.8, 0.8)))
            show_at(w, f + 3)
            key(st, "location", f + 5, (x, y, 0.25))
            f += 6
            if f > m2 - 10:
                break
        if f > m2 - 10:
            break
    key(st, "location", m2, (0.8, 0.6, 0.8))
    # a tablet slides off the desk edge and cracks in two on the floor-level desk front
    fall = m2 + 40
    halves = [box((0.45, 0.6, 0.12), (0.9 + dx, -0.4, 0.06), CLAY, bevel=0.03) for dx in (-0.23, 0.23)]
    for h, d in zip(halves, (-1, 1)):
        x = h.location.x
        key(h, "location", 1, (x, -0.4, 1.6))
        key(h, "location", fall, (x, -0.4, 1.6))
        key(h, "location", fall + 10, (x, -0.4, 0.06))
        key(h, "location", fall + 22, (x + d * 0.35, -0.45, 0.06))
        key(h, "rotation_euler", fall + 10, (0, 0, 0))
        key(h, "rotation_euler", fall + 22, (0, 0, d * 0.5))
        show_at(h, fall)
    for i in range(6):
        b = ball(0.04, (0.9, -0.4, 0.06), CLAYD, seg=6)
        pop_in(b, fall + 10, 2)
        key(b, "location", fall + 10, (0.9, -0.4, 0.06))
        key(b, "location", fall + 22, (0.9 + random.Random(i).uniform(-0.6, 0.6), -0.4 + random.Random(i + 9).uniform(-0.4, 0.3), 0.04))
    cam()


def shot_scroll():
    desk()
    # left rod stays, right rod rolls away to the right while the sheet grows
    yc = 0.3
    cyl(0.06, 0.9, (-1.0, yc, 0.06), ROD, rot=(math.radians(90), 0, 0), verts=12)
    sheet = box((1.0, 0.8, 0.006), (-0.5, yc, 0.006), PAPY)
    sheet.scale = (1.0, 0.8, 0.006)
    r2 = cyl(0.12, 0.9, (0.0, yc, 0.12), PAPY, rot=(math.radians(90), 0, 0), verts=14)
    f1 = N - 10
    key(r2, "location", 1, (-0.85, yc, 0.12))
    key(r2, "location", f1, (3.2, yc, 0.12))
    key(sheet, "scale", 1, (0.15, 0.8, 0.006))
    key(sheet, "location", 1, (-0.93, yc, 0.006))
    key(sheet, "scale", f1, (4.2, 0.8, 0.006))
    key(sheet, "location", f1, (1.1, yc, 0.006))
    rnd = random.Random(5)
    # columns of writing appear as the sheet opens
    for c in range(14):
        x = -0.8 + c * 0.3
        f = int(1 + (x + 0.85) / 4.05 * (f1 - 1))
        for r in range(6):
            w = box((0.22, 0.025, 0.004), (x, yc + 0.28 - r * 0.11, 0.012), INKB)
            show_at(w, max(2, f))
    # a reader's finger searching along the text
    hand = box((0.18, 0.12, 0.08), (-0.6, -0.3, 0.06), SKINB, bevel=0.03)
    key(hand, "location", 1, (-0.6, -0.3, 0.06))
    key(hand, "location", N, (1.6, -0.3, 0.06))
    camera((-0.2, -2.6, 1.7), (-0.2, 0.3, -0.05), lens=28, moves=[(1.0, (1.2, -2.4, 1.6), (1.2, 0.3, -0.05))])


SKINB = mat("skin_b", "#E0A982")


def book(loc, w=0.7, d=0.95, h=0.18, m=COVER, rot=0.0):
    x, y, z = loc
    c = box((w, d, h), (x, y, z + h / 2), m, bevel=0.015, rot=(0, 0, rot))
    p = box((w - 0.04, d - 0.06, h - 0.04), (x + 0.02, y, z + h / 2), PAGE, rot=(0, 0, rot))
    return [c, p]


def shot_codex():
    desk()
    # open book: two page blocks on a cover
    box((1.7, 1.1, 0.03), (0, 0.3, 0.015), COVER)
    for x in (-0.42, 0.42):
        box((0.8, 1.0, 0.08), (x, 0.3, 0.07), PAGE)
    # pages flip across the spine
    for i in range(5):
        bpy.ops.object.empty_add(location=(0, 0.3, 0.115))
        hinge = bpy.context.object
        pg = box((0.8, 1.0, 0.004), (0.4, 0, 0), PAGE)
        pg.parent = hinge
        pg.location = (0.4, 0, 0)
        f0 = 8 + i * 12
        key(hinge, "rotation_euler", f0, (0, 0, 0))
        key(hinge, "rotation_euler", f0 + 10, (0, math.radians(-178), 0))
    # then a scribe copies line by line, slowly, by candlelight
    text_lines(0.08, 0.78, 0.72, 7, 0.1, 0.113, INKB, f0=80, every=3, seed=7)
    text_lines(-0.78, -0.08, 0.72, 7, 0.1, 0.113, INKB, seed=8)
    bpy.ops.object.empty_add(location=(0.1, 0.72, 0.13))
    q = bpy.context.object
    qs = cyl(0.015, 0.9, (0, 0, 0.45), mat("quill_b", "#E8D9A8"), verts=6, r2=0.03)
    qv = ball(0.35, (0.04, 0, 0.7), mat("feather_b", "#F3F0E6"), seg=10)
    qv.scale = (0.2, 0.04, 0.8)
    for o in (qs, qv):
        o.parent = q
    q.rotation_euler = (math.radians(20), math.radians(-25), 0)
    f = 80
    for r in range(7):
        key(q, "location", f, (0.1, 0.72 - r * 0.1, 0.13))
        f += 22
        key(q, "location", f, (0.75, 0.72 - r * 0.1, 0.13))
    cyl(0.1, 0.5, (1.2, 0.9, 0.25), WAX, verts=12)
    fl = ball(0.06, (1.2, 0.9, 0.56), FLAME, seg=8, squash=1.8)
    cam()


def shot_press():
    desk()
    # wooden press frame
    for x in (-0.9, 0.9):
        box((0.16, 0.3, 2.2), (x, 0.6, 1.1), WOODB)
    box((2.0, 0.34, 0.2), (0, 0.6, 2.1), WOODB)
    screw = cyl(0.08, 0.8, (0, 0.6, 1.6), METALB, verts=10)
    platen = box((1.0, 0.7, 0.12), (0, 0.6, 1.1), WOODB)
    bed = box((1.1, 0.8, 0.1), (0, 0.6, 0.05), DARKB)
    # metal letters in the bed
    for r in range(5):
        for c in range(8):
            box((0.09, 0.09, 0.04), (-0.4 + c * 0.115, 0.85 - r * 0.12, 0.12), METALB)
    period = 30
    stack_h = 0.0
    k = 0
    f = 20
    while f + period < N:
        key(platen, "location", f, (0, 0.6, 1.1))
        key(platen, "location", f + 8, (0, 0.6, 0.22))
        key(platen, "location", f + 14, (0, 0.6, 1.1))
        key(screw, "location", f, (0, 0.6, 1.6))
        key(screw, "location", f + 8, (0, 0.6, 0.85))
        key(screw, "location", f + 14, (0, 0.6, 1.6))
        # a printed sheet lands on the growing stack
        sh = box((0.7, 0.9, 0.02), (1.25, 0.0, 0.01 + k * 0.022), PAGE)
        pop_in(sh, f + 16, 4)
        for r in range(4):
            box_r = box((0.55, 0.03, 0.003), (1.25, 0.3 - r * 0.15, 0.022 + k * 0.022), INKB)
            show_at(box_r, f + 16)
        k += 1
        f += period
    # cheap books pile up on the left
    for i in range(8):
        for o in book((-1.6, 0.0, i * 0.18), m=COVERS[i % 5], rot=math.radians(random.Random(i).uniform(-8, 8))):
            pop_in(o, 30 + i * 25, 6)
    yr = text3d("1450", (0.0, 2.3, 2.5), size=0.4, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.0, -3.6, 2.6), (0.0, 0.3, 0.35), lens=28, moves=[(1.0, (0.2, -3.3, 2.5), (0.0, 0.3, 0.38))])


def shot_ebook():
    desk()
    # e-reader
    box((0.75, 1.05, 0.05), (0.2, 0.2, 0.025), DARKB, bevel=0.02)
    box((0.62, 0.86, 0.006), (0.2, 0.24, 0.053), SCREEN)
    pages = []
    for p in range(4):
        objs = text_lines(-0.07, 0.47, 0.6, 7, 0.1, 0.058, TEXTL, seed=20 + p)
        pages.append(objs)
    flips = [1, 40, 80, 120]
    for p, objs in enumerate(pages):
        for o in objs:
            if p > 0:
                show_at(o, flips[p])
            if p < 3:
                hide_at(o, flips[p + 1])
    # a tall stack of books shrinks into the reader
    for i in range(10):
        objs = book((-0.75, 0.5, i * 0.18), m=COVERS[i % 5], rot=math.radians(random.Random(i).uniform(-6, 6)))
        for o in objs:
            f = 10 + (9 - i) * 12
            l = tuple(o.location)
            key(o, "location", f, l)
            key(o, "location", f + 12, (0.2, 0.2, 0.1))
            key(o, "scale", f, tuple(o.scale))
            key(o, "scale", f + 12, (0, 0, 0))
    camera((0.0, -2.4, 1.9), (-0.1, 0.3, -0.1), lens=32, moves=[(1.0, (0.1, -2.1, 1.8), (-0.05, 0.3, -0.08))])
