# ---------------------------------------------------------------- umbrella shots
LEAFM = mat("leafm", "#5E9A3A", noise=("#4E8430", 5))
LEAF_DRY = mat("leaf_dry", "#A88C48", noise=("#8A7038", 5))
SILK = mat("silk", "#D94A4A", rough=0.6)
PAPERM = mat("paperm", "#F2D9A0", rough=0.8)
WAXED = mat("waxed", "#2E4A3A", rough=0.3, spec=0.6)
BLACKC = mat("blackc", "#202228", rough=0.35, spec=0.5)
STEELR = mat("steelr", "#C9CED3", rough=0.25, metal=1.0)
FOLDC = mat("foldc", "#2F7BE0", rough=0.4)
WETM = mat("wetm", "#3A5A8A", rough=0.3)
RAINM = mat("rain_u", "#8FC9EC", alpha=0.6, emit=0.4)
STREET = mat("street", "#8A8580", noise=("#75706A", 5))
BAGM = mat("bagm", "#7A4A28", noise=("#5E3820", 5))
YEAR = mat("yr_um", "#F2C14E", emit=1.2)
for _m in (YEAR, RAINM):
    _m.shadow_method = "NONE"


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


def rain(t0=1, n=220, seed=1, area=3.5, every=1, through=None):
    """Rain drops falling to the ground; if through=(x,y,r,z) drops inside radius stop at z unless 'soak'."""
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(-area, area), rnd.uniform(-area, area * 0.6)
        s = t0 + i * every
        if s >= N - 2:
            break
        zend = 0.05
        if through and (x - through[0]) ** 2 + (y - through[1]) ** 2 < through[2] ** 2:
            zend = through[3]
        b = ball(0.045, (x, y, 6.5), RAINM, seg=5, squash=3)
        pop_in(b, s, 1)
        key(b, "location", s + 14, (x, y, zend))
        pop_out(b, s + 14, 1)


def walker(x, y, shirt):
    return person(x, y, 0, s=1.5, shirt=shirt)


def umbrella(loc, R, canopy_m, rib_m, ribs=8, h=0.45, shaft=1.4):
    """Open umbrella at loc (top of shaft), returns empty."""
    bpy.ops.object.empty_add(location=loc)
    e = bpy.context.object
    parts = [cyl(R, h, (0, 0, -h / 2 + 0.05), canopy_m, r2=0.03, verts=ribs * 2, smooth=False),
             cyl(0.025, shaft, (0, 0, -shaft / 2), rib_m, verts=8)]
    for k in range(ribs):
        a = math.tau * k / ribs
        parts.append(beam((0, 0, 0.04), (R * math.cos(a), R * math.sin(a), -h + 0.04), 0.015, rib_m))
    for o in parts:
        o.parent = e
    return e


def cam(moves=None, loc=(1.6, -5.4, 2.0), tgt=(0, 0, 1.4)):
    camera(loc, tgt, lens=30, moves=moves or [(1.0, (1.2, -4.8, 1.9), (0, 0, 1.4))])


def shot_leaf():
    m2 = MARKS[2]
    ground()
    for k in range(5):
        x = -3 + k * 1.6
        cyl(0.12, 2.6, (x, 3.5, 1.3), WOOD, verts=8)
        ball(0.9, (x, 3.5, 2.9), LEAFM, seg=10)
    walker(0, 0, mat("tunic", "#C8A860"))
    # big leaf held overhead
    bpy.ops.object.empty_add(location=(0.15, 0, 2.15))
    lf = bpy.context.object
    green = ball(0.75, (0, 0, 0), LEAFM, seg=12, squash=0.12)
    dry = ball(0.6, (0.1, 0, -0.05), LEAF_DRY, seg=8, squash=0.12)
    stem = cyl(0.02, 0.9, (0, 0, -0.45), mat("stem", "#4E7A2E"), verts=6)
    for o in (green, dry, stem):
        o.parent = lf
    dry.hide_render = True
    hide_at(green, m2 + 150)
    show_at(dry, m2 + 150)
    # rips: a chunk flies off in the wind
    chunk = ball(0.3, (0.55, 0, 2.15), LEAFM, seg=8, squash=0.12)
    key(chunk, "location", m2 + 30, (0.55, 0, 2.15))
    key(chunk, "location", m2 + 70, (4.0, 1.0, 3.2))
    key(chunk, "rotation_euler", m2 + 30, (0, 0, 0))
    key(chunk, "rotation_euler", m2 + 70, (2.0, 3.0, 1.0))
    pop_out(chunk, m2 + 70, 4)
    for f in range(m2, m2 + 100, 16):
        key(lf, "rotation_euler", f, (math.radians(10), math.radians(-15), 0))
        key(lf, "rotation_euler", f + 8, (math.radians(-6), math.radians(8), 0))
    rain(t0=4, n=N, seed=1, through=(0.15, 0, 0.6, 2.2))
    cam([(m2 / N, (1.3, -5.0, 1.9), (0, 0, 1.5)), (1.0, (1.0, -4.4, 1.9), (0, 0, 1.6))])


def shot_parasol():
    ground()
    box((6, 0.4, 4), (0, 3.5, 2), mat("palace", "#C9A06A", noise=("#B08A55", 4)))
    walker(0, 0, mat("robe", "#3A6EA5"))
    u = umbrella((0.2, 0, 2.55), 1.0, SILK, WOOD, ribs=16, h=0.35, shaft=1.5)
    sunny = int(N * 0.4)
    sun = ball(0.5, (1.5, 1.5, 3.7), mat("sun_u", "#FFD84A", emit=6.0), seg=16)
    sun.visible_shadow = False
    hide_at(sun, sunny)
    # rain arrives and soaks through: wet patches appear on the canopy, drips under it
    rain(t0=sunny, n=N, seed=2)
    for i in range(6):
        a = math.tau * i / 6
        w = ball(0.18, (0.2 + 0.5 * math.cos(a), 0.5 * math.sin(a), 2.42), WETM, seg=8, squash=0.25)
        show_at(w, sunny + 30 + i * 10)
        d = ball(0.03, (0.2 + 0.4 * math.cos(a), 0.4 * math.sin(a), 2.2), RAINM, seg=5, squash=2)
        for f in range(sunny + 40 + i * 6, N - 12, 18):
            key(d, "location", f, (d.location.x, d.location.y, 2.2))
            key(d, "location", f + 12, (d.location.x, d.location.y, 0.05))
        show_at(d, sunny + 40 + i * 6)
    cam()


def shot_oiled():
    ground(m=STREET)
    for x in (-3.5, 3.5):
        box((2.5, 2.5, 4.5), (x, 4.0, 2.25), mat(f"hs{x}", "#B8A88A"))
    p = walker(0, 0, mat("coat", "#5A4A3A"))
    u = umbrella((0.2, 0, 2.6), 1.15, WAXED, DARK_WOOD, ribs=8, h=0.5, shaft=1.6)
    # heavy: the walker sags and leans under it
    for f in range(1, N, 30):
        key(u, "rotation_euler", f, (0, math.radians(-4), 0))
        key(u, "location", f, (0.2, 0, 2.6))
        key(u, "location", f + 15, (0.25, 0, 2.45))
        key(u, "rotation_euler", f + 15, (0, math.radians(-12), 0))
    rain(t0=2, n=N, seed=3, through=(0.2, 0, 1.15, 2.2))
    cam()


def shot_steel():
    ground(m=STREET)
    for x in (-3.5, 3.5):
        box((2.5, 2.5, 5.5), (x, 4.0, 2.75), mat(f"vs{x}", "#C9C5BD"))
    walker(0, 0, mat("suit", "#2B3440"))
    u = umbrella((0.2, 0, 2.6), 1.15, BLACKC, STEELR, ribs=8, h=0.45, shaft=1.6)
    key(u, "location", 1, (0.2, 0, 2.6))
    # later: closed, long umbrella bumping along, too long to carry easily
    f_close = int(N * 0.55)
    for c in u.children:
        hide_at(c, f_close)
    closed = cyl(0.08, 1.7, (0.55, -0.1, 0.9), BLACKC, r2=0.03, verts=12)
    show_at(closed, f_close)
    closed.rotation_euler = (0, math.radians(-20), 0)
    for f in range(f_close, N, 20):
        key(closed, "rotation_euler", f, (0, math.radians(-20), 0))
        key(closed, "rotation_euler", f + 10, (0, math.radians(-8), 0))
    rain(t0=2, n=f_close, seed=4, through=(0.2, 0, 1.15, 2.2))
    yr = text3d("1852", (0, -0.3, 3.7), size=0.5, m=YEAR)
    pop_in(yr, 8, 8)
    cam()


def shot_folding():
    m1 = MARKS[1]
    box((400, 400, 0.02), (0, 0, -0.01), mat("tablef", "#9B7A55", noise=("#86663F", 6)))
    box((60, 0.3, 30), (0, 3.0, 15), mat("wallf", "#DCE6EA"))
    # handbag
    box((1.4, 0.5, 0.9), (0.6, 0.6, 0.45), BAGM, bevel=0.06)
    torus(0.4, 0.04, (0.6, 0.6, 0.95), BAGM, rot=(math.radians(90), 0, 0))
    # folding umbrella: canopy shrinks, shaft telescopes, then drops in the bag
    u = umbrella((-0.4, 0.6, 2.2), 0.9, FOLDC, STEELR, ribs=8, h=0.35, shaft=1.0)
    f0 = int(N * 0.2)
    f1 = int(N * 0.45)
    key(u, "scale", 1, (1, 1, 1))
    key(u, "scale", f0, (1, 1, 1))
    key(u, "scale", f1, (0.12, 0.12, 0.38))
    key(u, "location", f1, (-0.4, 0.6, 2.2))
    key(u, "location", f1 + 25, (0.6, 0.6, 1.5))
    key(u, "location", f1 + 45, (0.6, 0.6, 0.85))
    yr = text3d("1920s", (0, 1.0, 3.2), size=0.45, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.2, -4.0, 2.0), (0, 0.6, 1.4), lens=30, moves=[(m1 / N, (0.3, -3.4, 1.8), (0.2, 0.6, 1.1)), (1.0, (0.4, -3.8, 2.0), (0.2, 0.6, 1.2))])
