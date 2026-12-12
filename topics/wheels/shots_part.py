# ---------------------------------------------------------------- wheel shots
DIRT = mat("dirt_w", "#B89466", noise=("#A07E54", 5))
LOGM = mat("log_w", "#7A5232", noise=("#64422A", 8))
STONEB = mat("stoneb_w", "#B9B2A3", noise=("#A39C8E", 5))
WOODW = mat("wood_w", "#9B6B3D", noise=("#7E5530", 6))
WOODD = mat("woodd_w", "#6B4A2E")
IRON = mat("iron_w", "#3A3C40", rough=0.4, metal=0.7)
RUBBER = mat("rubber_w", "#1C1D21", rough=0.7)
OX = mat("ox_w", "#5A4636")
HORSEW = mat("horse_w", "#7A4E2D")
MANEW = mat("mane_w", "#3A2617")
ROCKW = mat("rock_w", "#8E8A82", noise=("#77736B", 6))
CHIP = mat("chip_w", "#C49A6A")
REDW = mat("red_w", "#A8322B", rough=0.4)
YEAR = mat("yr_wn", "#F2C14E", emit=1.2)
YEAR.shadow_method = "NONE"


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


def scene(rocks=0, seed=1):
    ground(m=DIRT)
    box((400, 60, 0.02), (0, 34, 0.0), GRASS)
    rnd = random.Random(seed)
    for i in range(8):
        h = ball(rnd.uniform(3, 6), (rnd.uniform(-30, 30), rnd.uniform(18, 26), -2), GRASS, seg=12)
    for i in range(rocks):
        ball(rnd.uniform(0.08, 0.16), (rnd.uniform(-12, 14), rnd.choice((-0.8, 0.8)) + rnd.uniform(-0.15, 0.15), 0.03), ROCKW, seg=6, squash=0.6)


def wheel_hub(parent, loc, r, kind, distance):
    """kind: solid | spoked | iron | tire. Spins to match `distance` travelled."""
    hub = root((0, 0, 0))
    hub.parent = parent
    hub.location = loc
    objs = []
    if kind == "solid":
        objs.append(cyl(r, 0.18, (0, 0, 0), WOODW, rot=(math.radians(90), 0, 0), verts=16))
        for a in (0, 60, 120):
            objs.append(box((2 * r * 0.95, 0.19, 0.06), (0, 0, 0), WOODD, rot=(0, math.radians(a), 0)))
        objs.append(cyl(r * 0.18, 0.24, (0, 0, 0), WOODD, rot=(math.radians(90), 0, 0), verts=10))
    else:
        rim_m = {"spoked": WOODW, "iron": IRON, "tire": RUBBER}[kind]
        tr = {"spoked": 0.06, "iron": 0.06, "tire": 0.13}[kind]
        objs.append(torus(r - tr, tr, (0, 0, 0), rim_m, rot=(math.radians(90), 0, 0)))
        if kind == "iron":
            objs.append(torus(r - 0.13, 0.05, (0, 0, 0), WOODW, rot=(math.radians(90), 0, 0)))
        if kind == "tire":
            objs.append(torus(r - 0.27, 0.035, (0, 0, 0), REDW, rot=(math.radians(90), 0, 0)))
        for k in range(6):
            objs.append(box((0.04, 0.04, 2 * (r - tr)), (0, 0, 0), WOODW if kind != "tire" else IRON, rot=(0, k * math.pi / 6, 0)))
        objs.append(cyl(r * 0.15, 0.2, (0, 0, 0), WOODD, rot=(math.radians(90), 0, 0), verts=10))
    kids(hub, objs)
    spin(hub, 1, distance / (math.tau * r), base=(0, 0, 0))
    return hub


def animal(x, m=HORSEW, s=1.0):
    r = root((x, 0, 0))
    body = box((1.4 * s, 0.55 * s, 0.6 * s), (0, 0, 1.15 * s), m, bevel=0.1)
    neck = box((0.35 * s, 0.3 * s, 0.6 * s), (0.75 * s, 0, 1.45 * s), m, rot=(0, math.radians(35), 0), bevel=0.05)
    head = box((0.55 * s, 0.28 * s, 0.3 * s), (1.0 * s, 0, 1.6 * s), m, rot=(0, math.radians(20), 0), bevel=0.05)
    legs = [box((0.15 * s, 0.15 * s, 0.9 * s), (dx * s, dy * s, 0.45 * s), m) for dx, dy in ((0.5, -0.18), (0.5, 0.18), (-0.5, -0.18), (-0.5, 0.18))]
    kids(r, [body, neck, head] + legs)
    return r, legs


def trot(legs, period=16, amp=20):
    for i, lg in enumerate(legs):
        f = 1 + (i % 2) * period // 2
        while f < N:
            key(lg, "rotation_euler", f, (0, math.radians(amp), 0))
            key(lg, "rotation_euler", f + period // 2, (0, math.radians(-amp), 0))
            f += period


def shot_rollers():
    m1, m2 = MARKS[1], MARKS[2]
    scene()
    R = 0.25
    bx0, bx1 = -3.0, 3.0
    blk = box((3.0, 1.6, 1.2), (0, 0, 0), STONEB, bevel=0.05)
    drive(blk, bx0, bx1, 1, N, z=2 * R + 0.6)
    bx = lambda f: bx0 + (bx1 - bx0) * (f - 1) / (N - 1)
    logs = [cyl(R, 1.9, (0, 0, R), LOGM, rot=(math.radians(90), 0, 0), verts=12) for _ in range(3)]
    xs = [bx0 - 1.0, bx0, bx0 + 1.0]
    carry = [None, None, None]
    carrier = person(0, 0, 0, s=1.4, shirt=mat("carrier_w", "#C8553D"))
    cx = bx0 - 2.2
    for f in range(1, N + 1, 3):
        b = bx(f)
        for i in range(3):
            if carry[i] is None and xs[i] < b - 1.65:
                carry[i] = (f, xs[i], b + 1.75 + 0.3)
            if carry[i] is not None:
                f0, xa, xb = carry[i]
                t = (f - f0) / 45
                if t >= 1:
                    xs[i] = xb
                    carry[i] = None
                    z = R
                else:
                    xs[i] = xa + (xb - xa) * t
                    z = R + 1.6 * math.sin(math.pi * t)
                    cx = xs[i]
                key(logs[i], "location", f, (xs[i], -1.4 if 0 < t < 1 else 0, z))
            else:
                xs[i] += (bx1 - bx0) / (N - 1) * 3 * 0.5
                key(logs[i], "location", f, (xs[i], 0, R))
                key(logs[i], "rotation_euler", f, (math.radians(90), -xs[i] / R, 0))
        if all(c is None for c in carry):
            cx = cx + (b - 2.2 - cx) * 0.2
        key(carrier, "location", f, (cx, -1.4, 0.42))
    for k, y in enumerate((-0.45, 0.45)):
        p = person(0, 0, 0, s=1.4, shirt=mat(f"push{k}", ("#3A6EA5", "#4E8C5A")[k]))
        drive(p, bx0 - 1.75, bx1 - 1.75, 1, N, y=y, z=0.42)
    camera((-1.0, -9.5, 3.6), (-2.0, 0, 0.2), lens=30, moves=[(1.0, (3.0, -9.5, 3.6), (2.0, 0, 0.2))])


def cart(kind, r_wheel, dist, x0):
    c = root((x0, 0, 0))
    z = r_wheel
    objs = [box((2.2, 1.3, 0.12), (0, 0, z + 0.25), WOODW), box((2.2, 0.08, 0.4), (0, -0.62, z + 0.5), WOODW),
            box((2.2, 0.08, 0.4), (0, 0.62, z + 0.5), WOODW), box((1.8, 0.08, 0.08), (1.9, 0, z + 0.3), WOODD)]
    kids(c, objs)
    for y in (-0.78, 0.78):
        wheel_hub(c, (0, y, z), r_wheel, kind, dist)
    return c


def shot_solid():
    scene()
    x0, x1 = -4.0, 1.5
    c = cart("solid", 0.55, x1 - x0, x0)
    drive(c, x0, x1, 1, N)
    sacks = [ball(0.3, (0.0, 0, 1.3), mat("sack_w", "#D6C08A"), seg=10, squash=0.8), ball(0.3, (-0.5, 0.2, 1.3), mat("sack_w", "#D6C08A"), seg=10, squash=0.8)]
    kids(c, sacks)
    ox, legs = animal(0, OX, s=1.15)
    drive(ox, x0 + 3.6, x1 + 3.6, 1, N)
    trot(legs, period=34, amp=12)
    camera((-0.5, -8.5, 3.4), (-0.2, 0, -0.1), lens=30, moves=[(1.0, (1.5, -8.5, 3.4), (1.8, 0, -0.1))])


def chariot(kind, r_wheel, dist, x0):
    c = root((x0, 0, 0))
    z = r_wheel
    objs = [box((1.0, 1.4, 0.1), (0, 0, z + 0.05), WOODW), box((0.08, 1.4, 0.7), (0.5, 0, z + 0.4), REDW), box((1.0, 0.08, 0.5), (0, -0.68, z + 0.3), REDW),
            box((1.0, 0.08, 0.5), (0, 0.68, z + 0.3), REDW), box((1.8, 0.08, 0.08), (1.3, 0, z + 0.3), WOODD)]
    kids(c, objs)
    for y in (-0.8, 0.8):
        wheel_hub(c, (0, y, z), r_wheel, kind, dist)
    p = person(0, 0, 0, s=1.2, shirt=mat("rider_w", "#3A6EA5"))
    p.parent = c
    p.location = (-0.1, 0, z + 0.1)
    return c


def shot_spoked():
    scene(rocks=40, seed=3)
    x0, x1 = -9.0, 6.0
    c = chariot("spoked", 0.55, x1 - x0, x0)
    drive(c, x0, x1, 1, N)
    h, legs = animal(0)
    drive(h, x0 + 2.6, x1 + 2.6, 1, N)
    trot(legs, period=10, amp=26)
    # wood chips fly off the rim as it grinds over the rocks
    rnd = random.Random(5)
    for i in range(18):
        f = 60 + i * 9
        if f > N - 10:
            break
        x = x0 + (x1 - x0) * (f - 1) / (N - 1)
        ch = box((0.07, 0.05, 0.03), (x, -0.8, 0.05), CHIP)
        pop_in(ch, f, 2)
        key(ch, "location", f, (x, -0.85, 0.05))
        key(ch, "location", f + 10, (x - rnd.uniform(0.4, 1.0), -0.95 - rnd.uniform(0, 0.4), 0.35))
        key(ch, "location", f + 18, (x - rnd.uniform(1.0, 1.5), -1.1, 0.03))
    camera((-4.0, -9.0, 3.4), (-4.0, 0, -0.1), lens=30, moves=[(1.0, (5.0, -9.0, 3.4), (5.0, 0, -0.1))])


def shot_iron():
    scene(rocks=0)
    rnd = random.Random(8)
    rx = [-6 + i * 1.3 + rnd.uniform(-0.2, 0.2) for i in range(12)]
    for x in rx:
        for y in (-0.8, 0.8):
            ball(0.16, (x, y, 0.04), ROCKW, seg=6, squash=0.7)
    x0, x1 = -6.0, 4.0
    c = cart("iron", 0.6, x1 - x0, x0)
    p = person(0, 0, 0, s=1.2, shirt=mat("rider_i", "#4E8C5A"))
    p.parent = c
    p.location = (-0.2, 0, 0.95)
    # every rock jolts the cart and rider
    key(c, "location", 1, (x0, 0, 0))
    f = 1
    while f < N:
        x = x0 + (x1 - x0) * (f - 1) / (N - 1)
        bump = any(abs(x - r) < 0.12 for r in rx)
        key(c, "location", f, (x, 0, 0.16 if bump else 0))
        key(c, "rotation_euler", f, (0, math.radians(rnd.uniform(-4, 4) if bump else 0), 0))
        key(p, "location", f, (-0.2, 0, 1.1 if bump else 0.95))
        f += 2
    h, legs = animal(0)
    drive(h, x0 + 3.7, x1 + 3.7, 1, N)
    trot(legs, period=16, amp=20)
    camera((-2.5, -8.5, 3.4), (-2.0, 0, -0.1), lens=30, moves=[(1.0, (2.5, -8.5, 3.4), (3.0, 0, -0.1))])


def shot_tire():
    scene(rocks=0)
    rnd = random.Random(8)
    rx = [-6 + i * 1.3 + rnd.uniform(-0.2, 0.2) for i in range(14)]
    for x in rx:
        for y in (-0.8, 0.8):
            ball(0.16, (x, y, 0.04), ROCKW, seg=6, squash=0.7)
    x0, x1 = -6.0, 4.5
    c = cart("tire", 0.6, x1 - x0, x0)
    drive(c, x0, x1, 1, N)
    p = person(0, 0, 0, s=1.2, shirt=mat("rider_t", "#C8553D"))
    p.parent = c
    p.location = (-0.2, 0, 0.95)
    h, legs = animal(0)
    drive(h, x0 + 3.7, x1 + 3.7, 1, N)
    trot(legs, period=16, amp=20)
    yr = text3d("1888", (0.0, 6.0, 4.0), size=0.8, m=YEAR)
    pop_in(yr, 8, 8)
    camera((-2.5, -8.5, 3.4), (-2.0, 0, -0.1), lens=30, moves=[(1.0, (3.0, -8.5, 3.4), (3.5, 0, -0.1))])
