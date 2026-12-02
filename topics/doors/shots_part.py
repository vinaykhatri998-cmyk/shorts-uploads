# ---------------------------------------------------------------- door shots
HIDE = mat("hide", "#8A6040", noise=("#6E4A2E", 6))
REED = mat("reed", "#C8A860", noise=("#A88C48", 10))
DOORW = mat("doorw", "#7A4E2A", noise=("#5E3A1E", 7))
WINDM = mat("windm", "#F4F8FF", alpha=0.6, emit=0.4)
GLASST = mat("glasst", "#9FC7E0", rough=0.1, alpha=0.45, metal=0.2)
FACADE = mat("facade", "#C9C5BD", noise=("#B4B0A8", 3))
CARD = mat("card", "#C49A5C", noise=("#A9824A", 5))
GOATM = mat("goat", "#EDE6DA")
YEAR = mat("yr_d", "#F2C14E", emit=1.2)


def walls(m, back=True):
    """Small house, front wall at y=0 with a 1.0 x 1.7 doorway at x=0."""
    box((1.5, 0.3, 2.2), (-1.25, 0, 1.1), m)
    box((1.5, 0.3, 2.2), (1.25, 0, 1.1), m)
    box((1.0, 0.3, 0.5), (0, 0, 1.95), m)
    box((0.3, 3.0, 2.2), (-1.85, 1.5, 1.1), m)
    box((0.3, 3.0, 2.2), (1.85, 1.5, 1.1), m)
    if back:
        box((4.0, 0.3, 2.2), (0, 3.0, 1.1), m)
    prism(4.6, 3.6, 1.2, (0, 1.5, 2.2), STRAW)
    box((3.4, 2.8, 0.02), (0, 1.5, 0.01), mat("floor_in", "#5E4630"))


def wind(t0, y_end, n=40, every=5, seed=1, x=0.0):
    rnd = random.Random(seed)
    for i in range(n):
        z = rnd.uniform(0.5, 1.6)
        dx = rnd.uniform(-0.35, 0.35)
        stream([(x - 2.5 + dx, -5.0, z + 0.3), (x + dx, -1.0, z), (x + dx * 0.5, y_end, z - 0.1)], 1, WINDM,
               t0=t0 + i * every, every=every, travel=26, r=0.045)


def walker(path, s=1.1, shirt=None):
    p = person(0, 0, 0, s=s, shirt=shirt)
    for f, (x, y) in path:
        key(p, "location", f, (x, y, 0.3 * s))
    return p


def shot_hole():
    m2 = MARKS[2]
    ground()
    walls(MUD)
    wind(4, 2.4, n=60, every=5)
    # a goat wanders straight in
    bpy.ops.object.empty_add(location=(0.8, -3.6, 0))
    g = bpy.context.object
    body = box((0.42, 0.9, 0.42), (0, 0, 0.62), GOATM, bevel=0.05)
    head = ball(0.17, (0, -0.55, 0.85), GOATM, seg=10)
    parts = [body, head]
    for lx in (-0.14, 0.14):
        for ly in (-0.32, 0.32):
            parts.append(cyl(0.05, 0.45, (lx, ly, 0.22), mat("goatleg", "#8A7A68"), verts=8))
    for hx in (-0.07, 0.07):
        parts.append(cyl(0.025, 0.2, (hx, -0.6, 1.02), BLACK, verts=6))
    for p in parts:
        p.parent = g
    key(g, "location", 1, (0.8, -3.6, 0))
    key(g, "location", m2, (0.8, -3.6, 0))
    key(g, "location", m2 + 80, (0.0, -0.6, 0))
    key(g, "location", N, (0.0, 1.6, 0))
    scatter_rocks(14, (-5, 5), (-6, -1), seed=2)
    camera((2.8, -7.2, 2.0), (0, 0.4, 1.25), lens=28,
           moves=[(m2 / N, (2.2, -6.4, 1.8), (0, 0.2, 1.15)), (1.0, (1.4, -5.6, 1.6), (0, 0.4, 1.05))])


def shot_curtain():
    ground()
    walls(MUD)
    bpy.ops.object.empty_add(location=(0, -0.2, 1.7))
    piv = bpy.context.object
    hide = box((1.05, 0.04, 1.65), (0, 0, -0.83), HIDE)
    hide.parent = piv
    for k in range(5):
        r = cyl(0.025, 1.6, (-0.4 + k * 0.2, -0.03, -0.82), REED, verts=6)
        r.parent = piv
    beam((-0.7, -0.2, 1.72), (0.7, -0.2, 1.72), 0.05, WOOD)
    # sways in the wind, then gets shoved aside
    sw = int(N * 0.55)
    for f in range(1, sw, 24):
        key(piv, "rotation_euler", f, (math.radians(9), 0, 0))
        key(piv, "rotation_euler", f + 12, (math.radians(3), 0, 0))
    key(piv, "rotation_euler", sw + 10, (math.radians(70), 0, 0))
    key(piv, "rotation_euler", sw + 45, (math.radians(70), 0, 0))
    key(piv, "rotation_euler", N, (math.radians(6), 0, 0))
    wind(2, -0.4, n=40, every=5)
    walker([(1, (1.3, -3.6)), (sw - 30, (0.1, -1.2)), (sw + 40, (0.0, 1.4)), (N, (0.0, 1.8))],
           shirt=mat("sh_c", "#C8553D"))
    camera((2.4, -6.2, 1.8), (0, 0.2, 1.2), lens=28, moves=[(1.0, (1.8, -5.4, 1.6), (0, 0.2, 1.1))])


def shot_wood():
    ground()
    walls(STONE)
    piv = hinge_door(-0.5, -0.05, 1.0, 1.7, DOORW)
    key(piv, "rotation_euler", 1, (0, 0, math.radians(-100)))
    key(piv, "rotation_euler", 40, (0, 0, math.radians(-100)))
    key(piv, "rotation_euler", 62, (0, 0, 0))
    # hinges
    for z in (0.3, 1.4):
        box((0.12, 0.06, 0.18), (-0.5, -0.16, z), IRON)
    # heavy bar drops into brackets, then a lock appears
    for x in (-0.62, 0.62):
        box((0.12, 0.14, 0.24), (x, -0.22, 0.95), IRON)
    bar = box((1.5, 0.12, 0.14), (0, -0.28, 1.6), DARK_WOOD)
    key(bar, "location", 1, (0, -0.28, 1.6))
    pop_in(bar, 70, 6)
    key(bar, "location", 82, (0, -0.28, 1.6))
    key(bar, "location", 96, (0, -0.28, 1.02))
    lk = box((0.18, 0.08, 0.24), (0.3, -0.2, 0.75), BRASS)
    pop_in(lk, 120, 8)
    wind(80, -0.5, n=30, every=5, seed=3)
    camera((2.2, -6.0, 1.8), (0, 0.1, 1.15), lens=28, moves=[(1.0, (1.2, -4.8, 1.5), (0, 0.0, 1.05))])


def city_bg():
    rnd = random.Random(7)
    for k in range(7):
        h = rnd.uniform(9, 18)
        box((3.5, 3.5, h), (-12 + k * 4.2, 14 + rnd.uniform(0, 4), h / 2), mat(f"bld{k}", ("#B8BEC6", "#A9B3BD", "#C4BBAE")[k % 3]))


def facade(gap):
    """Building front at y=0 with an opening of width `gap` centred at x=0, 2.6 high."""
    W = 14.0
    side = (W - gap) / 2
    box((side, 0.4, 7.0), (-(gap / 2 + side / 2), 0.2, 3.5), FACADE)
    box((side, 0.4, 7.0), ((gap / 2 + side / 2), 0.2, 3.5), FACADE)
    box((gap, 0.4, 4.4), (0, 0.2, 2.6 + 2.2), FACADE)
    box((W, 6, 7.0), (0, 3.4, 3.5), FACADE)
    for r in range(2):
        for c in range(6):
            x = -6 + c * 2.4
            if abs(x) < gap / 2 + 0.6:
                continue
            box((1.2, 0.05, 1.1), (x, -0.02, 3.6 + r * 1.8), mat("win_f", "#6E8FAA", rough=0.2, metal=0.3))


def shot_revolving():
    ground(m=CONCRETE)
    city_bg()
    facade(2.4)
    # dark lobby behind the door
    box((2.4, 0.1, 2.6), (0, 0.45, 1.3), BLACK)
    # revolving door: glass drum + 4 glass wings
    cyl(1.25, 0.12, (0, 0, 2.66), CHROME, verts=32)
    for s in (-1, 1):
        box((0.08, 1.4, 2.6), (s * 1.2, -0.3, 1.3), CHROME)
    bpy.ops.object.empty_add(location=(0, -0.3, 0))
    hub = bpy.context.object
    for k in range(4):
        a = math.tau * k / 4 + math.radians(20)
        w = box((1.1, 0.05, 2.4), (0.55 * math.cos(a), 0.55 * math.sin(a), 1.25), GLASST, rot=(0, 0, a))
        e = box((0.05, 0.08, 2.4), (1.08 * math.cos(a), 1.08 * math.sin(a), 1.25), CHROME)
        for o in (w, e):
            o.parent = hub
    cyl(0.06, 2.5, (0, -0.3, 1.25), CHROME, verts=10)
    spin(hub, 2, 1.0)
    # cold wind blows at it and stops at the glass
    wind(6, -1.4, n=55, every=5, seed=5)
    for i in range(3):
        walker([(1, (-0.7 - i * 0.4, -6 - i * 1.5)), (int(N * 0.35) + i * 50, (-0.6, -1.7)), (int(N * 0.35) + i * 50 + 1, (-0.6, 8))],
               shirt=mat(f"rv{i}", ("#3A6EA5", "#C8553D", "#4E8C5A")[i]))
    yr = text3d("1888", (0, -1.2, 3.6), size=0.7, m=YEAR)
    pop_in(yr, 10, 8)
    camera((3.6, -9.5, 2.4), (0, 0, 1.8), lens=28, moves=[(1.0, (2.4, -8.0, 2.2), (0, 0, 1.6))])


def shot_sliding():
    m1 = MARKS[1]
    ground(m=CONCRETE)
    city_bg()
    facade(2.6)
    box((2.6, 0.1, 2.6), (0, 0.5, 1.3), mat("shop_in", "#E8E2D4", emit=0.3))
    # shelves inside
    for x in (-0.8, 0.8):
        box((0.6, 0.3, 1.6), (x, 0.8, 0.8), mat("shelf", "#5E8FC2"))
    # sensor
    box((0.5, 0.12, 0.14), (0, -0.05, 2.75), BLACK)
    sens = ball(0.04, (0, -0.12, 2.75), GLOW_GREEN, seg=8)
    # two glass panels slide apart
    f_open = int(N * 0.25)
    f_close = int(N * 0.62)
    for s in (-1, 1):
        bpy.ops.object.empty_add(location=(0, 0, 0))
        e = bpy.context.object
        g = box((1.3, 0.05, 2.6), (s * 0.65, -0.05, 1.3), GLASST)
        fr = box((0.06, 0.08, 2.6), (s * 0.03, -0.05, 1.3), CHROME)
        for o in (g, fr):
            o.parent = e
        key(e, "location", 1, (0, 0, 0))
        key(e, "location", f_open, (0, 0, 0))
        key(e, "location", f_open + 20, (s * 1.25, 0, 0))
        key(e, "location", f_close, (s * 1.25, 0, 0))
        key(e, "location", f_close + 20, (0, 0, 0))
    # shopper with arms full of boxes
    sh = walker([(1, (0.0, -6.5)), (f_open + 10, (0.0, -1.6)), (f_close - 10, (0.0, 1.0))], s=1.2,
                shirt=mat("sh_sl", "#3A6EA5"))
    for k in range(3):
        b = box((0.42, 0.32, 0.26), (0, 0, 0), CARD)
        b.parent = sh
        b.location = (0, -0.32, 0.05 + k * 0.27)
    yr = text3d("1954", (0, -1.2, 3.7), size=0.7, m=YEAR)
    pop_in(yr, 10, 8)
    camera((2.8, -9.0, 2.2), (0, -0.4, 1.6), lens=28,
           moves=[(m1 / N, (1.8, -7.0, 2.0), (0, 0, 1.4)), (1.0, (2.4, -8.5, 2.6), (0, 0, 1.8))])
