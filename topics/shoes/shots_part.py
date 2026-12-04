# ---------------------------------------------------------------- shoe shots
SKIN = mat("skin_f", "#E0A982")
LEATHER = mat("leather", "#7A4A28", noise=("#5E3820", 6))
SOLE_L = mat("sole_l", "#A87A4E")
RUBBER = mat("rubber", "#26272B", rough=0.7)
FOAMW = mat("foamw", "#F4F4F2", rough=0.6)
RUNB = mat("runb", "#2F7BE0", rough=0.4)
RUNO = mat("runo", "#FF7A2F", rough=0.4)
WATERM = mat("waterm", "#5CA8E0", rough=0.1, alpha=0.75)
MUDM = mat("mudm", "#6E4A2A", rough=0.6)
SNOW = mat("snow", "#FFFFFF", emit=0.6)
OUCH = mat("ouch", "#FF4D4D", emit=4.0, alpha=0.7)
WOVEN = mat("woven", "#C8A860", noise=("#A88C48", 10))
YEAR = mat("yr_sh", "#F2C14E", emit=1.2)


def foot(loc, covered=False):
    bpy.ops.object.empty_add(location=loc)
    e = bpy.context.object
    parts = [box((1.3, 0.55, 0.32), (-0.05, 0, 0.2), SKIN, bevel=0.1),
             ball(0.29, (0.55, 0, 0.27), SKIN, seg=12),
             cyl(0.24, 1.6, (0.45, 0, 1.15), SKIN, verts=16)]
    for k in range(5):
        parts.append(ball(0.09 - k * 0.008, (-0.75 + k * 0.03, -0.2 + k * 0.1, 0.14), SKIN, seg=8))
    for o in parts:
        o.parent = e
    return e


def attach(e, objs):
    for o in objs:
        o.parent = e


def steps(e, base, f0, f1, period=40, lift=0.7, fwd=0.0):
    x, y, z = base
    k = 0
    for f in range(f0, f1, period):
        key(e, "location", f, (x + fwd * k, y, z + lift))
        key(e, "location", f + period // 2, (x + fwd * k, y, z))
        k += 1


def cam_side(m=None):
    camera((-1.7, -3.2, 1.2), (0, 0, 0.75), lens=30, moves=m or [(1.0, (-1.4, -2.9, 1.1), (0, 0, 0.7))])


def shot_bare():
    m2 = MARKS[2]
    ground()
    rnd = random.Random(4)
    for i in range(26):
        x, y = rnd.uniform(-3, 3), rnd.uniform(-1.5, 3)
        if abs(x) < 1.0 and abs(y) < 0.6:
            continue
        cyl(rnd.uniform(0.08, 0.16), rnd.uniform(0.15, 0.35), (x, y, 0.1), ROCK, r2=0.0, verts=5)
    for x in (-0.4, 0.1):
        cyl(0.12, 0.3, (x, 0.0, 0.12), ROCK, r2=0.0, verts=5)
    f = foot((0, 0, 0.9))
    key(f, "location", 1, (0, 0, 0.9))
    key(f, "location", m2 + 10, (0, 0, 0.9))
    key(f, "location", m2 + 25, (0, 0, 0.3))
    key(f, "location", m2 + 31, (0, 0, 1.2))
    key(f, "rotation_euler", m2 + 25, (0, 0, 0))
    key(f, "rotation_euler", m2 + 31, (0, math.radians(-12), 0))
    o = ball(0.5, (-0.15, -0.1, 0.3), OUCH, seg=12)
    pop_in(o, m2 + 25, 4)
    pop_out(o, m2 + 40, 6)
    cam_side([(m2 / N, (-1.6, -3.1, 1.2), (0, 0, 0.7)), (1.0, (-1.4, -2.8, 1.1), (0, 0, 0.6))])


def shot_sandal():
    ground()
    f = foot((0, 0, 0))
    sole = box((1.65, 0.65, 0.08), (0.0, 0, 0.02), WOVEN)
    straps = [box((0.08, 0.6, 0.38), (x, 0, 0.22), LEATHER) for x in (-0.4, 0.15)]
    straps.append(box((0.5, 0.08, 0.06), (0.45, -0.3, 0.5), LEATHER))
    attach(f, [sole] + straps)
    steps(f, (0, 0, 0.03), 1, int(N * 0.4), period=40, lift=0.4)
    # then cold and mud land right on the toes
    rnd = random.Random(2)
    for i in range(30):
        s = int(N * 0.45) + i * 3
        x = rnd.uniform(-1.0, -0.5)
        m = SNOW if i % 2 else MUDM
        b = ball(0.05 if m is SNOW else 0.07, (x, rnd.uniform(-0.3, 0.3), 2.5), m, seg=6)
        pop_in(b, s, 2)
        key(b, "location", s + 18, (x, b.location.y, 0.25))
    for i in range(6):
        d = ball(0.12, (-0.75 + i * 0.05, -0.25 + i * 0.1, 0.2), MUDM, seg=8, squash=0.5)
        pop_in(d, int(N * 0.55) + i * 6, 6)
    cam_side()


def leather_boot(e, sole_m=SOLE_L):
    parts = [box((1.5, 0.66, 0.45), (-0.05, 0, 0.27), LEATHER, bevel=0.12),
             cyl(0.3, 1.0, (0.45, 0, 0.85), LEATHER, verts=16),
             box((1.6, 0.68, 0.08), (-0.05, 0, 0.04), sole_m)]
    attach(e, parts)
    return parts


def shot_boot():
    ground()
    cyl(1.6, 0.02, (-0.6, 0, 0.01), WATERM, verts=32)
    f = foot((0, 0, 0))
    leather_boot(f)
    key(f, "location", 1, (0.8, 0, 0.6))
    key(f, "location", 30, (0.6, 0, 0.0))
    key(f, "location", 60, (-0.3, 0, 0.0))
    key(f, "rotation_euler", 30, (0, 0, 0))
    key(f, "rotation_euler", 60, (math.radians(-14), math.radians(10), 0))
    key(f, "rotation_euler", 80, (0, 0, 0))
    # soaking through: dark wet patches spread
    for i in range(5):
        w = box((0.22, 0.02, 0.2), (-0.6 + i * 0.25, -0.34, 0.25), mat("wet", "#3A2414"))
        w.parent = f
        pop_in(w, 90 + i * 12, 8)
    cam_side()


def shot_rubber():
    ground()
    cyl(1.6, 0.02, (0, 0, 0.01), WATERM, verts=32)
    f = foot((0, 0, 0))
    parts = leather_boot(f, RUBBER)
    for k in range(7):
        r = box((0.08, 0.7, 0.06), (-0.7 + k * 0.22, 0, -0.02), RUBBER)
        r.parent = f
    key(f, "location", 1, (0, 0, 0.9))
    key(f, "location", 25, (0, 0, 0.9))
    key(f, "location", 36, (0, 0, 0.06))
    rnd = random.Random(5)
    for i in range(16):
        a = math.tau * i / 16
        b = ball(0.05, (0, 0, 0.1), WATERM, seg=6)
        pop_in(b, 36, 2)
        key(b, "location", 36, (0, 0, 0.1))
        key(b, "location", 46, (1.2 * math.cos(a), 0.9 * math.sin(a), 0.7))
        key(b, "location", 58, (1.6 * math.cos(a), 1.2 * math.sin(a), 0.02))
        pop_out(b, 60, 4)
    yr = text3d("1800s", (0, 0.6, 2.0), size=0.4, m=YEAR)
    pop_in(yr, 6, 8)
    cam_side([(1.0, (-1.5, -3.0, 1.0), (0, 0, 0.7))])


def shot_foam():
    m1 = MARKS[1]
    ground(m=mat("track", "#B8553A", noise=("#A0462E", 4)))
    for y in (-1.2, 1.2):
        box((40, 0.06, 0.005), (0, y, 0.005), mat("lane", "#F4F4F2"))
    f = foot((0, 0, 0))
    attach(f, [box((1.5, 0.64, 0.38), (-0.05, 0, 0.45), RUNB, bevel=0.14),
               cyl(0.29, 0.5, (0.45, 0, 0.8), RUNB, verts=16),
               box((0.9, 0.05, 0.08), (-0.1, -0.33, 0.45), RUNO)])
    foam = box((1.62, 0.68, 0.26), (-0.05, 0, 0.13), FOAMW, bevel=0.06)
    foam.parent = f
    s0 = tuple(foam.scale)
    period = 36
    for f0 in range(1, N, period):
        key(f, "location", f0, (0, 0, 0.8))
        key(f, "location", f0 + 16, (0, 0, 0.0))
        key(foam, "scale", f0 + 14, s0)
        key(foam, "scale", f0 + 18, (s0[0], s0[1], s0[2] * 0.55))
        key(foam, "scale", f0 + 26, s0)
        ring = torus(0.7, 0.03, (0, 0, 0.02), mat("ring", "#FFD23F", emit=3.0, alpha=0.8))
        pop_in(ring, f0 + 16, 4)
        pop_out(ring, f0 + 24, 6)
    cam_side([(m1 / N, (-1.6, -3.1, 1.1), (0, 0, 0.6)), (1.0, (-1.8, -3.4, 1.3), (0, 0, 0.6))])
