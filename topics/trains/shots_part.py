# ---------------------------------------------------------------- train shots
BALLAST = mat("ballast_t", "#8E8A82", noise=("#77736B", 8))
SLEEPER = mat("sleeper_t", "#6B4A2E")
RAIL = mat("rail_t", "#B9BDC2", rough=0.3, metal=0.9)
WAGONW = mat("wagon_t", "#9B6B3D", noise=("#7E5530", 6))
COAL = mat("coal_t", "#26262A", rough=0.6)
HORSE = mat("horse_t", "#7A4E2D")
MANE = mat("mane_t", "#3A2617")
LOCO = mat("loco_t", "#1F2226", rough=0.35, metal=0.4)
REDW = mat("redw_t", "#A8322B", rough=0.4)
BRASS = mat("brass_t", "#D4A845", rough=0.3, metal=0.9)
SMOKE = mat("smoke_t", "#8A8A8A", alpha=0.65)
DSMOKE = mat("dsmoke_t", "#4A4A4A", alpha=0.6)
DIESEL = mat("diesel_t", "#E3A22B", rough=0.4)
DIESEL2 = mat("diesel2_t", "#B8322B", rough=0.4)
ELEC = mat("elec_t", "#2E7D5B", rough=0.35)
CREAM = mat("cream_t", "#EFE6CF", rough=0.4)
WINDOW = mat("window_t", "#2C3E57", rough=0.1)
BULLET = mat("bullet_t", "#F4F5F7", rough=0.2)
STRIPE = mat("stripe_t", "#1F4FA8", rough=0.3)
POLE = mat("pole_t", "#5A5E64", rough=0.4, metal=0.6)
WIRE = mat("wire_t", "#2A2C30")
SPARK = mat("spark_t", "#9FD8FF", emit=8.0)
CONCRETE = mat("concrete_t", "#BDB8AE", noise=("#A8A398", 5))
SIGN = mat("sign_t", "#F4F4F2")
SIGNR = mat("signr_t", "#C8312B")
WIND = mat("wind_t", "#DDF1FF", emit=1.5, alpha=0.5)
YEAR = mat("yr_tn", "#F2C14E", emit=1.2)
for _m in (YEAR, SPARK, WIND, SMOKE, DSMOKE):
    _m.shadow_method = "NONE"


def root(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def kids(r, objs):
    for o in objs:
        o.parent = r
    return r


def drive(r, x0, x1, f0=1, f1=None, y=0.0, z=0.0):
    f1 = f1 or N
    key(r, "location", f0, (x0, y, z))
    key(r, "location", f1, (x1, y, z))
    linear(r)


def pos_x(x0, x1, f0, f1, f):
    t = min(1, max(0, (f - f0) / (f1 - f0)))
    return x0 + (x1 - x0) * t


def track(z=0.0, x0=-60, x1=60, sleepers=True):
    L = x1 - x0
    xc = (x0 + x1) / 2
    box((L, 2.0, 0.16), (xc, 0, z + 0.08), BALLAST)
    if sleepers:
        x = x0
        while x < x1:
            box((0.22, 1.6, 0.08), (x, 0, z + 0.2), SLEEPER)
            x += 0.65
    for y in (-0.5, 0.5):
        box((L, 0.08, 0.1), (xc, y, z + 0.29), RAIL)


def wheels(r, xs, rad=0.32, m=None, z=0.33):
    out = []
    for x in xs:
        for y in (-0.55, 0.55):
            w = cyl(rad, 0.1, (x, y, z), m or LOCO, rot=(math.radians(90), 0, 0), verts=16)
            out.append(w)
    kids(r, out)


def wagon(x, coal=True):
    r = root((x, 0, 0))
    objs = [box((2.6, 1.3, 0.12), (0, 0, 0.62), WAGONW)]
    for (dx, dy, sx, sy) in ((0, -0.62, 2.6, 0.08), (0, 0.62, 2.6, 0.08), (-1.26, 0, 0.08, 1.3), (1.26, 0, 0.08, 1.3)):
        objs.append(box((sx, sy, 0.55), (dx, dy, 0.95), WAGONW))
    if coal:
        c = ball(0.9, (0, 0, 1.15), COAL, seg=8)
        c.scale = (1.35, 0.65, 0.35)
        objs.append(c)
    kids(r, objs)
    wheels(r, (-0.85, 0.85), rad=0.3)
    return r


def horse(x):
    r = root((x, 0, 0))
    body = box((1.4, 0.5, 0.55), (0, 0, 1.15), HORSE, bevel=0.1)
    neck = box((0.35, 0.3, 0.7), (0.75, 0, 1.5), HORSE, rot=(0, math.radians(30), 0), bevel=0.05)
    head = box((0.6, 0.26, 0.28), (1.05, 0, 1.75), HORSE, rot=(0, math.radians(20), 0), bevel=0.05)
    mane = box((0.3, 0.1, 0.6), (0.65, 0, 1.6), MANE, rot=(0, math.radians(30), 0))
    tail = box((0.1, 0.1, 0.6), (-0.75, 0, 1.0), MANE, rot=(0, math.radians(-20), 0))
    legs = []
    for i, (dx, dy) in enumerate(((0.5, -0.17), (0.5, 0.17), (-0.5, -0.17), (-0.5, 0.17))):
        lg = box((0.14, 0.14, 0.9), (dx, dy, 0.45), HORSE)
        legs.append(lg)
    kids(r, [body, neck, head, mane, tail] + legs)
    # trot: legs swing
    for i, lg in enumerate(legs):
        ph = (i % 2) * 8
        f = 1
        while f < N:
            key(lg, "rotation_euler", f + ph, (0, math.radians(18), 0))
            key(lg, "rotation_euler", f + ph + 8, (0, math.radians(-18), 0))
            f += 16
    return r, body


def puffs(path_x, z, y, f0, f1, every, m, size=0.35, rise=2.5, seed=0):
    """Smoke puffs released from a moving point (path_x(f) gives its x)."""
    rnd = random.Random(seed)
    f = f0
    while f < f1 - 4:
        x = path_x(f)
        p = ball(size, (x, y, z), m, seg=8)
        key(p, "scale", 1, (0, 0, 0))
        key(p, "scale", max(1, f), (0, 0, 0))
        key(p, "scale", f + 6, (1, 1, 1))
        key(p, "scale", min(N, f + 40), (2.6, 2.6, 2.6))
        key(p, "location", f, (x, y, z))
        key(p, "location", min(N, f + 40), (x - 1.2 + rnd.uniform(-0.3, 0.3), y + rnd.uniform(-0.4, 0.4), z + rise))
        pop_out(p, min(N - 1, f + 40), 1)
        f += every


def steam_loco(x):
    r = root((x, 0, 0))
    objs = [cyl(0.5, 3.0, (0.4, 0, 1.3), LOCO, rot=(0, math.radians(90), 0), verts=20),
            box((3.6, 1.3, 0.25), (0.0, 0, 0.75), LOCO),
            box((1.2, 1.4, 1.6), (-1.4, 0, 1.6), LOCO),
            box((1.4, 1.6, 0.12), (-1.4, 0, 2.45), REDW),
            cyl(0.16, 0.8, (1.5, 0, 2.1), LOCO, verts=12, r2=0.24),
            cyl(0.18, 0.3, (0.6, 0, 1.9), BRASS, verts=12),
            box((0.12, 1.0, 0.5), (1.95, 0, 0.7), REDW)]
    kids(r, objs)
    wheels(r, (-1.2, -0.1, 0.9), rad=0.45, m=REDW, z=0.5)
    return r


def diesel_loco(x):
    r = root((x, 0, 0))
    objs = [box((4.2, 1.4, 1.5), (0, 0, 1.45), DIESEL, bevel=0.08),
            box((4.24, 1.44, 0.3), (0, 0, 0.95), DIESEL2),
            box((1.3, 1.46, 0.5), (1.3, 0, 1.75), WINDOW),
            box((4.4, 1.5, 0.2), (0, 0, 0.62), LOCO),
            box((0.5, 0.5, 0.2), (-0.8, 0, 2.28), LOCO)]
    kids(r, objs)
    wheels(r, (-1.4, -0.7, 0.7, 1.4), rad=0.3)
    return r


def car(x, body_m, stripe_m, length=4.2, nose=False):
    r = root((x, 0, 0))
    objs = [box((length, 1.4, 1.6), (0, 0, 1.5), body_m, bevel=0.12),
            box((length + 0.02, 1.42, 0.18), (0, 0, 1.0), stripe_m),
            box((length - 0.6, 1.44, 0.38), (0, 0, 1.7), WINDOW)]
    if nose:
        n = cyl(0.8, 2.6, (length / 2 + 1.2, 0, 1.35), body_m, rot=(0, math.radians(90), 0), verts=24, r2=0.12)
        n.scale = (0.9, 0.9, 1.0)
        objs += [n, box((1.0, 1.0, 0.3), (length / 2 + 0.55, 0, 1.85), WINDOW, rot=(0, math.radians(-18), 0))]
    kids(r, objs)
    wheels(r, (-length / 2 + 0.6, length / 2 - 0.6), rad=0.28, z=0.42)
    return r


def poles(x0, x1, z=0.0, step=6.0):
    x = x0
    while x <= x1:
        cyl(0.08, 3.4, (x, -1.2, z + 1.7), POLE, verts=8)
        box((0.08, 1.3, 0.08), (x, -0.6, z + 3.3), POLE)
        x += step
    box((x1 - x0, 0.03, 0.03), ((x0 + x1) / 2, 0, z + 3.2), WIRE)


def year(s, loc):
    t = text3d(s, loc, size=0.7, m=YEAR)
    pop_in(t, 8, 8)
    return t


def bullet_scene(x0, x1, f0, f1, ncars=4):
    ground(m=GRASS)
    # viaduct
    box((140, 2.4, 0.3), (0, 0, 2.25), CONCRETE)
    for x in range(-60, 61, 8):
        box((0.7, 1.2, 2.1), (x, 0, 1.05), CONCRETE)
    track(z=2.4, sleepers=False)
    poles(-60, 60, z=2.4, step=8)
    L = 4.6
    cars = []
    for k in range(ncars):
        c = car(0, BULLET, STRIPE, length=L, nose=(k == 0))
        off = -k * (L + 0.15)
        drive(c, x0 + off, x1 + off, f0, f1, z=2.4)
        cars.append(c)
    rnd = random.Random(3)
    for i in range(40):
        f = f0 + i * 4
        if f > f1:
            break
        xs = pos_x(x0, x1, f0, f1, f) + 1.5
        w = box((2.0, 0.03, 0.03), (xs, rnd.choice((-0.9, 0.9)), 2.4 + rnd.uniform(0.6, 2.4)), WIND)
        pop_in(w, f, 2)
        key(w, "location", f, tuple(w.location))
        key(w, "location", f + 10, (w.location.x - 5, w.location.y, w.location.z))
        pop_out(w, f + 10, 2)
    return cars


def shot_intro():
    bullet_scene(2, 50, 1, N, ncars=8)
    for x in range(-30, 40, 7):
        for y in (9, 13):
            house((x + (y % 3), y), s=1.4)
    camera((10, -9, 4.6), (5, 0, 1.4), lens=30, moves=[(1.0, (9, -8, 4.4), (4, 0, 1.5))])


def shot_horse():
    ground(m=GRASS)
    track()
    rnd = random.Random(1)
    for i in range(10):
        hill = ball(4, (rnd.uniform(-30, 30), rnd.uniform(14, 22), -1.5), GRASS, seg=12)
    x0, x1 = -3.0, 3.0
    h, body = horse(0)
    drive(h, x0 + 2.6, x1 + 2.6, 1, N)
    # horse slows: body bobs heavier, sweat
    for k in range(3):
        w = wagon(0)
        drive(w, x0 - k * 2.9, x1 - k * 2.9, 1, N)
    # rope from horse to first wagon
    rope = box((1.3, 0.05, 0.05), (0, 0, 1.0), mat("rope_t", "#7A5A3C"))
    drive(rope, x0 + 1.5, x1 + 1.5, 1, N, z=0.0)
    camera((2.5, -7.5, 3.6), (1.8, 0, -0.3), lens=30, moves=[(1.0, (5.0, -7.0, 3.4), (4.2, 0, -0.3))])


def shot_steam():
    ground(m=GRASS)
    track()
    x0, x1 = -10.0, 8.0
    loco = steam_loco(0)
    drive(loco, x0, x1, 1, N)
    tender = wagon(0)
    drive(tender, x0 - 3.2, x1 - 3.2, 1, N)
    for k in range(4):
        w = wagon(0, coal=(k % 2 == 0))
        drive(w, x0 - 6.1 - k * 2.9, x1 - 6.1 - k * 2.9, 1, N)
    puffs(lambda f: pos_x(x0, x1, 1, N, f) + 1.5, 2.6, 0, 4, N, 7, SMOKE, seed=2)
    # water tower beside the line
    cyl(1.0, 1.6, (6.5, 3.0, 3.6), WAGONW, verts=16)
    for dx, dy in ((-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0.6, 0.6)):
        box((0.12, 0.12, 2.8), (6.5 + dx, 3.0 + dy, 1.4), WAGONW)
    year("1825", (2.0, 4.0, 5.6))
    camera((2.0, -10, 4.6), (-1.0, 0, 0.0), lens=30, moves=[(1.0, (5.0, -9.5, 4.4), (2.5, 0, 0.0))])


def shot_diesel():
    ground(m=GRASS)
    track()
    # tunnel portal in a hill
    hill = ball(9, (10, 0, -3.5), GRASS, seg=20)
    hill.scale = (0.9, 1.0, 0.85)
    portal = box((1.2, 3.0, 4.4), (4.2, 0, 2.2), STONE)
    hole = box((2.0, 2.2, 3.2), (4.2, 0, 1.6), None)
    cut(portal, hole)
    hole2 = box((14, 2.2, 3.2), (11, 0, 1.6), None)
    cut(hill, hole2)
    x0, x1 = -8.0, 8.5
    d = diesel_loco(0)
    drive(d, x0, x1, 1, N)
    for k in range(3):
        c = wagon(0, coal=True)
        drive(c, x0 - 3.6 - k * 2.9, x1 - 3.6 - k * 2.9, 1, N)
    puffs(lambda f: pos_x(x0, x1, 1, N, f) - 0.8, 2.4, 0, 4, N - 30, 6, DSMOKE, size=0.3, rise=1.4, seed=4)
    # fumes pile up at the tunnel mouth
    rnd = random.Random(8)
    for i in range(14):
        p = ball(0.7, (4.2 + rnd.uniform(-1.4, 0.4), rnd.uniform(-1.2, 1.2), 2.6 + rnd.uniform(-0.6, 1.4)), DSMOKE, seg=10)
        pop_in(p, int(N * 0.45) + i * 6, 14)
    camera((0.0, -10.0, 4.4), (0.8, 0, 0.2), lens=30, moves=[(1.0, (1.0, -9.5, 4.2), (1.8, 0, 0.3))])


def shot_electric():
    ground(m=GRASS)
    track()
    poles(-30, 30, step=6)
    x0, x1 = -9.0, 2.0
    cars = []
    for k in range(3):
        c = car(0, ELEC, CREAM, length=4.2)
        drive(c, x0 - k * 4.35, x1 - k * 4.35, 1, N)
        cars.append(c)
    panto = box((0.06, 0.8, 0.8), (0, 0, 2.75), POLE, rot=(math.radians(0), math.radians(35), 0))
    drive(panto, x0, x1, 1, N)
    sp = ball(0.09, (0, 0, 3.15), SPARK, seg=8)
    drive(sp, x0 + 0.2, x1 + 0.2, 1, N)
    # speed sign before a sharp curve
    cyl(0.05, 1.8, (5.0, -1.6, 0.9), POLE, verts=8)
    cyl(0.45, 0.06, (5.0, -1.62, 2.1), SIGNR, rot=(math.radians(90), 0, 0), verts=24)
    cyl(0.36, 0.07, (5.0, -1.64, 2.1), SIGN, rot=(math.radians(90), 0, 0), verts=24)
    t = text3d("60", (5.0, -1.7, 1.96), size=0.36, m=mat("signt_t", "#1E2126"))
    # the track bends away after the sign
    for k in range(8):
        a = math.radians(9 * (k + 1))
        cx, cy = 7.0, 8.0
        x, y = cx + 8 * math.sin(a), cy - 8 * math.cos(a)
        box((1.2, 2.0, 0.16), (x, y, 0.08), BALLAST, rot=(0, 0, a))
        for dy in (-0.5, 0.5):
            box((1.2, 0.08, 0.1), (x - dy * math.sin(a), y + dy * math.cos(a), 0.29), RAIL, rot=(0, 0, a))
    camera((-4.0, -9.5, 4.4), (-4.0, 0, 0.3), lens=30, moves=[(1.0, (2.0, -9.5, 4.4), (3.0, 0, 0.4))])


def shot_bullet():
    m1 = MARKS[1]
    bullet_scene(-4, 33, 1, N, ncars=10)
    year("1964", (1.5, 4.0, 6.6))
    for x in range(-20, 30, 9):
        house((x, 12), s=1.4)
    camera((-1.0, -11, 5.6), (1.0, 0, 1.9), lens=30, moves=[(m1 / N, (0.0, -10.5, 5.4), (2.0, 0, 1.9)), (1.0, (2.0, -9.5, 5.0), (3.5, 0, 2.0))])
