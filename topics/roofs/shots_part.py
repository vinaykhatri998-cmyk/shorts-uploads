# ---------------------------------------------------------------- roof shots
TILE_R = mat("tile_r", "#B5543C", noise=("#9A4430", 4))
SHING = mat("shing", "#5A5E66", noise=("#4A4E55", 6))
PANEL = mat("panel", "#1E3A6E", rough=0.15, metal=0.4)
PANEL_L = mat("panel_l", "#9FB8D8", rough=0.2, metal=0.6)
RAIN = mat("rain", "#8FC9EC", alpha=0.7, emit=0.5)
SUNM = mat("sunm", "#FFD84A", emit=6.0)
HEAT = mat("heat", "#FF8A3D", emit=3.0, alpha=0.7)
RAY = mat("ray", "#FFE27A", emit=4.0)
ZAP = mat("zap", "#7FE3FF", emit=5.0)
WINLIT = mat("winlit", "#FFD98A", emit=0.0)
BEAMW = mat("beamw", "#7A4E2A", noise=("#5E3A1E", 6))
CRACKM = mat("crackm", "#2A1A10")
SNOWM = mat("snowm", "#FFFFFF", emit=0.5)
YEAR = mat("yr_rf", "#F2C14E", emit=1.2)
SUNM.shadow_method = "NONE"
YEAR.shadow_method = "NONE"
HEAT.shadow_method = "NONE"
RAY.shadow_method = "NONE"

W, H, Z0 = 3.6, 1.5, 2.0   # roof span (y), height, eave height


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=f - 1)
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def house_body(m, door="#4A3322"):
    box((4.0, 3.2, 2.0), (0, 0, 1.0), m, bevel=0.03)
    box((0.7, 0.05, 1.3), (0.9, -1.62, 0.65), mat("door_r", door))
    w = box((0.8, 0.05, 0.6), (-0.9, -1.62, 1.2), WINLIT)
    return w


def roof(m, extra=0.0):
    r = prism(W + extra, 4.4 + extra, H, (0, 0, Z0), m)
    r.rotation_euler = (0, 0, math.radians(90))
    return r


def on_slope(t, x, off=0.05):
    """Point on the -y (camera-facing) slope; t=0 eave, t=1 ridge."""
    a = math.atan2(H, W / 2)
    y = -W / 2 + t * W / 2
    z = Z0 + t * H
    return (x, y - math.sin(a) * off, z + math.cos(a) * off), a


def cam_house(moves=None):
    camera((-4.5, -9.0, 3.2), (0, 0, 2.0), lens=30, moves=moves or [(1.0, (-3.6, -8.2, 3.0), (0, 0, 2.0))])


def rain(t0, n=80, every=2, seed=1, t1=None):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(-3, 3), rnd.uniform(-3, 1.5)
        s = t0 + i * every
        if t1 and s > t1:
            break
        b = ball(0.05, (x, y, 6), RAIN, seg=6, squash=2.5)
        pop_in(b, s, 2)
        key(b, "location", s + 20, (x, y, 0.1))
        pop_out(b, s + 20, 2)


def shot_thatch():
    m2 = MARKS[2]
    ground()
    house_body(MUD)
    roof(STRAW, extra=0.5)
    rain(4, n=m2 + 60, every=1)
    # leaks: drips under the roof onto the wall
    for i in range(5):
        p = ball(0.13, (-1.4 + i * 0.6, -1.62, 1.6 - (i % 2) * 0.3), mat("damp", "#5E4630"), seg=8, squash=0.2)
        p.rotation_euler = (math.radians(90), 0, 0)
        pop_in(p, m2 - 30 + i * 8, 8)
    # a spark sets it alight
    sp = ball(0.06, (1.6, -3.0, 0.4), FLAME_CORE, seg=6)
    pop_in(sp, m2 + 110, 2)
    key(sp, "location", m2 + 110, (1.6, -3.0, 0.4))
    key(sp, "location", m2 + 130, on_slope(0.3, 0.8)[0])
    pop_out(sp, m2 + 132, 2)
    for k, (t, x) in enumerate([(0.3, 0.8), (0.45, 0.2), (0.25, -0.5), (0.55, 1.4), (0.4, -1.3)]):
        loc, _ = on_slope(t, x, 0.1)
        for o in flame(loc, s=2.2, seed=k):
            show_at(o, m2 + 132 + k * 10)
    cam_house([(m2 / N, (-3.8, -8.4, 3.0), (0, 0, 2.0)), (1.0, (-3.0, -7.6, 3.0), (0.3, -0.5, 2.2))])


def shot_tiles():
    ground()
    house_body(mat("plaster", "#E9DCC6"))
    roof(TILE_R)
    for r in range(7):
        t = 0.06 + r * 0.14
        loc, a = on_slope(t, 0, 0.06)
        cyl(0.09, 4.4, loc, TILE_R, rot=(0, math.radians(90), 0), verts=10)
    # thick beams under the eaves at the gable end
    for x in (-2.15, 2.15):
        beam((x, -W / 2 - 0.1, Z0), (x, 0, Z0 + H), 0.22, BEAMW)
        beam((x, W / 2 + 0.1, Z0), (x, 0, Z0 + H), 0.22, BEAMW)
        box((0.3, W + 0.4, 0.3), (x, 0, Z0 + 0.05), BEAMW)
    # frost then cracks
    rnd = random.Random(3)
    for i in range(24):
        t, x = rnd.uniform(0.05, 0.9), rnd.uniform(-2, 2)
        loc, _ = on_slope(t, x, 0.16)
        s = ball(0.06, loc, SNOWM, seg=6)
        pop_in(s, int(N * 0.5) + i * 2, 5)
    for i, (t0, x0, t1, x1) in enumerate([(0.2, -0.6, 0.45, -0.2), (0.45, -0.2, 0.55, -0.6), (0.3, 1.0, 0.6, 1.3)]):
        c = beam(on_slope(t0, x0, 0.17)[0], on_slope(t1, x1, 0.17)[0], 0.03, CRACKM)
        pop_in(c, int(N * 0.7) + i * 6, 6)
    cam_house()


def shot_shingles():
    ground(m=GRASS)
    house_body(mat("siding", "#DCE6EA"), door="#3A6EA5")
    roof(mat("felt", "#3A3A3E"))
    rows, cols = 8, 7
    for r in range(rows):
        t = 0.05 + r * 0.12
        for c in range(cols):
            x = -1.95 + c * 0.65 + (0.3 if r % 2 else 0)
            if x > 2.0:
                continue
            loc, a = on_slope(t, x, 0.05)
            s = box((0.6, 0.48, 0.03), loc, SHING, rot=(a, 0, 0))
            pop_in(s, 6 + r * 9 + c * 2, 4)
    sun = ball(0.55, (1.3, -3.0, 4.9), SUNM, seg=16)
    sun.visible_shadow = False
    for i in range(20):
        s = int(N * 0.55) + i * 4
        x = random.Random(i).uniform(-1.6, 1.6)
        stream([(1.3, -3.0, 4.9), on_slope(0.5, x, 0.1)[0]], 1, HEAT, t0=s, every=4, travel=16, r=0.06)
    yr = text3d("1900s", (0, -2.2, 4.6), size=0.6, m=YEAR)
    yr.visible_shadow = False
    pop_in(yr, 8, 8)
    cam_house([(1.0, (-3.4, -8.4, 3.4), (0, 0, 2.4))])


def shot_solar():
    m1 = MARKS[1]
    ground(m=GRASS)
    win = house_body(mat("siding2", "#DCE6EA"), door="#3A6EA5")
    roof(SHING)
    for r in range(3):
        for c in range(4):
            loc, a = on_slope(0.15 + r * 0.27, -1.5 + c * 1.0, 0.07)
            p = box((0.92, 0.85, 0.05), loc, PANEL, rot=(a, 0, 0))
            pop_in(p, 6 + (r * 4 + c) * 4, 5)
    sun = ball(0.55, (1.3, -3.0, 4.9), SUNM, seg=16)
    sun.visible_shadow = False
    for i in range(30):
        x = random.Random(i).uniform(-1.6, 1.6)
        stream([(1.3, -3.0, 4.9), on_slope(0.5, x, 0.1)[0]], 1, RAY, t0=60 + i * 4, every=4, travel=14, r=0.05)
    # power runs down into the house
    stream([on_slope(0.1, 1.9, 0.1)[0], (2.05, -1.65, 1.8), (2.05, -1.65, 0.6)], 30, ZAP, t0=80, every=6, travel=20, r=0.06)
    beam(on_slope(0.05, 1.95, 0.05)[0], (2.05, -1.65, 0.5), 0.025, BLACK)
    glow_ramp(WINLIT, 100, 120, 3.0)
    cam_house([(m1 / N, (-3.4, -8.2, 3.2), (0, 0, 2.2)), (1.0, (-3.8, -9.0, 3.6), (0, 0, 2.4))])
